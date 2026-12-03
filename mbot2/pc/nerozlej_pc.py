# Nerozlej: aplikácia na notebooku. Nastavenia jazdy sa posielajú do auta cez Wi-Fi
# a výsledky jázd sa zobrazujú v tabuľke a ukladajú do vysledky.csv.
#
# Spustenie:  python nerozlej_pc.py      (treba len Python 3, tkinter je jeho súčasťou)
# Postup a riešenie problémov: mbot2/pc/README.md
#
# Jazdu sa dá spustiť a zastaviť z notebooku aj tlačidlami na aute. Notebook
# auto neriadi: jazdu po čiare a zastavenie pred prekážkou robí auto samo.

import csv
import os
import queue
import socket
import threading
import time

PORT = 5005
AUTO_ZIVE_S = 3.0          # po takom čase bez správy z auta ukazujeme, že sa neozýva
POTVRDENIE_S = 3.0         # do takej doby má auto potvrdiť nové nastavenia
SUBOR_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vysledky.csv")

DOVODY = {                 # dôvod konca jazdy z auta -> text v tabuľke
    "ciel": "cieľ", "bez ciary": "bez čiary", "cas": "časový limit",
    "zaseknute": "zaseknuté", "senzor": "chyba senzora", "stop PC": "Stop z notebooku",
}

STAVY = {                  # stav auta z HELLO -> text v hlavičke
    "menu": "v menu", "jazda": "jazdí", "lopta": "čaká na loptičku",
    "vysledok": "ukazuje výsledok", "start": "štartuje…",
}

STLPCE_VYSLEDKU = (        # kľúč v správe, nadpis v tabuľke
    ("cas", "Čas [s]"), ("otrasy", "Otrasy"), ("spicka", "Špička"),
    ("dovod", "Koniec"), ("lopta", "Loptička"), ("uspech", "Úspech"),
)


# ---------------------------------------------------------------------------
# Správy (rovnaký formát ako v mbot2/nerozlej.py)
# ---------------------------------------------------------------------------
def dekoduj(text):
    vysledok = {}
    for cast in text.split(";"):
        if "=" in cast:
            kluc, hodnota = cast.split("=", 1)
            vysledok[kluc.strip()] = hodnota.strip()
    return vysledok


def zakoduj(slovnik):
    return ";".join("{}={}".format(k, v) for k, v in slovnik.items())


class Nastavenie:
    def __init__(self, kluc, text, dole, hore, krok, jednotka):
        self.kluc, self.text, self.jednotka = kluc, text, jednotka
        self.desatinne = "." in krok
        prevod = float if self.desatinne else int
        self.dole, self.hore, self.krok = prevod(float(dole)), prevod(float(hore)), prevod(float(krok))
        self.moznosti = jednotka.split(",") if kluc == "trasa" else None

    def hodnota(self, text):
        cislo = float(text)
        return round(cislo, 1) if self.desatinne else int(round(cislo))

    def zobraz(self, hodnota):
        if self.moznosti:
            i = int(hodnota)
            return self.moznosti[i] if 0 <= i < len(self.moznosti) else str(hodnota)
        return ("{:.1f}".format(hodnota) if self.desatinne else str(hodnota)) + (
            " " + self.jednotka if self.jednotka else "")


def citaj_definiciu(text):
    """'kluc|text|min|max|krok|jednotka;...' -> zoznam Nastavenie."""
    nastavenia = []
    for cast in text.split(";"):
        polia = cast.split("|")
        if len(polia) == 6:
            try:
                nastavenia.append(Nastavenie(*polia))
            except ValueError:
                pass
    return nastavenia


def cislo_csv(text):
    """Desatinná čiarka, aby slovenský Excel čítal čísla ako čísla."""
    try:
        float(text)
        return text.replace(".", ",")
    except ValueError:
        return text


class Protokol:
    """Stav spojenia bez okna, aby sa dal testovať. Vstup: prijate(), výstup: správy na poslanie."""

    def __init__(self):
        self.auto = None            # adresa auta (ip, port)
        self.posledne = None        # čas poslednej správy z auta
        self.verzia = ""
        self.nastavenia = []        # definícia z auta
        self.v_aute = {}            # aktuálne hodnoty v aute
        self.prijate_id = set()
        self.odoslane = None        # (čas, slovník) posledného SET, kým auto nepotvrdí
        self.stav_auta = ""         # menu, jazda, lopta, vysledok (z HELLO)

    def prijate(self, text, odkial, teraz):
        """Spracuje správu. Vráti (odpovede na poslanie, udalosť pre okno alebo None)."""
        self.auto, self.posledne = odkial, teraz
        odpovede, udalost = [], None
        if text.startswith("HELLO "):
            data = dekoduj(text[6:])
            self.verzia = data.pop("v", "")
            self.stav_auta = data.pop("stav", "menu")
            self.v_aute = data
            odpovede.append("PC")
            if not self.nastavenia:
                odpovede.append("DEF?")
            if self.odoslane is not None:
                udalost = ("potvrdene", self.odoslane[1], dict(data))
                self.odoslane = None
            else:
                udalost = ("hello", None, dict(data))
        elif text.startswith("DEF "):
            self.nastavenia = citaj_definiciu(text[4:])
            udalost = ("definicia", None, None)
        elif text.startswith("RES "):
            data = dekoduj(text[4:])
            cislo = data.get("id", "")
            odpovede.append("ACK " + cislo)
            if cislo and cislo not in self.prijate_id:
                self.prijate_id.add(cislo)
                udalost = ("vysledok", None, data)
        return odpovede, udalost

    def nastav(self, hodnoty, teraz):
        self.odoslane = (teraz, dict(hodnoty))
        return "SET " + zakoduj(hodnoty)

    def spusti(self, hodnoty, teraz):
        """Nastavenia a štart naraz; auto ich prevezme v menu aj na obrazovke výsledku."""
        self.stav_auta = "start"
        return [self.nastav(hodnoty, teraz), "START"]

    def stav(self, teraz):
        if self.posledne is None:
            return "caka"
        if self.odoslane is not None and teraz - self.odoslane[0] > POTVRDENIE_S:
            self.odoslane = None
            return "nepotvrdilo"
        if teraz - self.posledne < AUTO_ZIVE_S:
            return "zive"
        # počas jazdy auto nič neposiela, to je v poriadku
        return "jazda" if self.stav_auta in ("jazda", "start") else "ticho"


def moje_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))   # nič sa neposiela, len sa zistí sieťovka
        return s.getsockname()[0]
    except OSError:
        return "nezistená"
    finally:
        s.close()


class Siet:
    """UDP socket a vlákno, ktoré prijaté správy dáva do fronty pre okno."""

    def __init__(self, port=PORT):
        self.s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.s.bind(("0.0.0.0", port))
        self.s.settimeout(0.5)
        self.fronta = queue.Queue()
        self.bezi = True
        threading.Thread(target=self._citaj, daemon=True).start()

    def _citaj(self):
        while self.bezi:
            try:
                data, odkial = self.s.recvfrom(1024)
            except socket.timeout:
                continue
            except OSError:
                if not self.bezi:
                    return
                continue      # Windows hlási chybu po neúspešnom odoslaní, ignorujeme ju
            self.fronta.put((data.decode(errors="replace"), odkial))

    def posli(self, text, kam):
        try:
            self.s.sendto(text.encode(), kam)
        except OSError:
            pass

    def zavri(self):
        self.bezi = False
        self.s.close()


# ---------------------------------------------------------------------------
# Okno
# ---------------------------------------------------------------------------
def spusti_okno():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    class Okno(tk.Tk):
        def __init__(self):
            super().__init__()
            self.title("Nerozlej – nastavenia a výsledky")
            self.geometry("1040x760")
            self.protokol = Protokol()
            self.ok = False
            try:
                self.siet = Siet()
            except OSError:
                messagebox.showerror("Nerozlej", "Port %d je obsadený. Nebeží ešte iný program "
                                     "(napr. test spojenia)? Zavri ho a spusti znova." % PORT)
                self.destroy()
                return
            self.ok = True
            self.premenne = {}
            self.v_aute_popisy = {}
            self.vysledky = []
            self._postav()
            self.protocol("WM_DELETE_WINDOW", self._koniec)
            self.after(100, self._slucka)

        # --- rozloženie ---
        def _postav(self):
            hore = ttk.Frame(self, padding=8)
            hore.pack(fill="x")
            ttk.Label(hore, text="IP notebooku: %s   (zapíš ju do PC_IP v nerozlej.py)" % moje_ip(),
                      font=("Segoe UI", 10, "bold")).pack(side="left")
            self.stav = tk.Label(hore, text="Auto: čakám…", fg="white", bg="#c0392b", padx=8)
            self.stav.pack(side="right")

            telo = ttk.Frame(self, padding=8)
            telo.pack(fill="both", expand=True)
            self.ram_nast = ttk.LabelFrame(telo, text="Nastavenia jazdy", padding=8)
            self.ram_nast.pack(side="left", fill="y")
            ttk.Label(self.ram_nast, text="Čakám, kým sa auto ozve…\n\nAuto musí byť zapnuté,\n"
                      "pripojené na rovnakú Wi-Fi\na mať otvorené menu.").pack()

            prave = ttk.LabelFrame(telo, text="Výsledky jázd", padding=8)
            prave.pack(side="left", fill="both", expand=True, padx=(8, 0))
            self.tabulka_ram = ttk.Frame(prave)
            self.tabulka_ram.pack(fill="both", expand=True)
            self.tabulka = None
            dole = ttk.Frame(prave)
            dole.pack(fill="x", pady=(6, 0))
            self.rekord = ttk.Label(dole, text="Rekord: –", font=("Segoe UI", 10, "bold"))
            self.rekord.pack(side="left")
            ttk.Button(dole, text="Uložiť ako CSV…", command=self._uloz_ako).pack(side="right")
            ttk.Button(dole, text="Vymazať tabuľku", command=self._vymaz).pack(side="right", padx=4)
            ttk.Label(prave, text="Každý výsledok sa hneď pridá aj do " + SUBOR_CSV,
                      foreground="#666").pack(anchor="w")

        def _postav_nastavenia(self):
            for w in self.ram_nast.winfo_children():
                w.destroy()
            self.premenne.clear()
            self.v_aute_popisy.clear()
            for i, n in enumerate(self.protokol.nastavenia):
                nadpis = n.text + (" [%s]" % n.jednotka if n.jednotka and not n.moznosti else "")
                ttk.Label(self.ram_nast, text=nadpis).grid(row=2 * i, column=0, sticky="w", pady=(6, 0))
                if n.moznosti:
                    var = tk.IntVar(value=0)
                    ram = ttk.Frame(self.ram_nast)
                    ram.grid(row=2 * i + 1, column=0, sticky="w")
                    for j, nazov in enumerate(n.moznosti):
                        ttk.Radiobutton(ram, text=nazov, variable=var, value=j).pack(side="left")
                else:
                    var = tk.DoubleVar(value=n.dole) if n.desatinne else tk.IntVar(value=n.dole)
                    tk.Scale(self.ram_nast, from_=n.dole, to=n.hore, resolution=n.krok,
                             orient="horizontal", length=260, variable=var).grid(row=2 * i + 1, column=0, sticky="w")
                self.premenne[n.kluc] = var
                popis = tk.Label(self.ram_nast, text="v aute: –", fg="#555")
                popis.grid(row=2 * i + 1, column=1, sticky="w", padx=8)
                self.v_aute_popisy[n.kluc] = popis
            r = 2 * len(self.protokol.nastavenia) + 2
            tlacidla = ttk.Frame(self.ram_nast)
            tlacidla.grid(row=r, column=0, columnspan=2, sticky="we", pady=(12, 0))
            ttk.Button(tlacidla, text="Poslať do auta", command=self._posli).pack(side="left")
            ttk.Button(tlacidla, text="Načítať z auta", command=self._nacitaj).pack(side="left", padx=6)
            self.hlaska = ttk.Label(self.ram_nast, text="", wraplength=330)
            self.hlaska.grid(row=r + 1, column=0, columnspan=2, sticky="w", pady=(8, 0))

            jazda = ttk.LabelFrame(self.ram_nast, text="Jazda", padding=8)
            jazda.grid(row=r + 2, column=0, columnspan=2, sticky="we", pady=(12, 0))
            self.tl_start = ttk.Button(jazda, text="▶ Štart", command=self._start)
            self.tl_stop = ttk.Button(jazda, text="■ Stop", command=self._stop)
            self.tl_ostala = ttk.Button(jazda, text="Loptička ostala", command=lambda: self._prikaz("LOPTA 1"))
            self.tl_spadla = ttk.Button(jazda, text="Loptička spadla", command=lambda: self._prikaz("LOPTA 0"))
            self.tl_menu = ttk.Button(jazda, text="Do menu", command=lambda: self._prikaz("MENU"))
            self.tl_start.grid(row=0, column=0, sticky="we", padx=2, pady=2)
            self.tl_stop.grid(row=0, column=1, sticky="we", padx=2, pady=2)
            self.tl_menu.grid(row=0, column=2, sticky="we", padx=2, pady=2)
            self.tl_ostala.grid(row=1, column=0, sticky="we", padx=2, pady=2)
            self.tl_spadla.grid(row=1, column=1, sticky="we", padx=2, pady=2)
            ttk.Label(jazda, text="Štart pošle aj nastavenia. Auto pred jazdou odpočíta 3 s.\n"
                      "Tlačidlá na aute fungujú stále, B jazdu vždy zastaví.",
                      foreground="#666").grid(row=2, column=0, columnspan=3, sticky="w", pady=(6, 0))
            self._nacitaj()
            self._postav_tabulku()

        def _postav_tabulku(self):
            if self.tabulka is not None:
                return
            stlpce = [("n", "#")] + list(STLPCE_VYSLEDKU) + [
                (n.kluc, n.text) for n in self.protokol.nastavenia]
            self.stlpce = stlpce
            self.tabulka = ttk.Treeview(self.tabulka_ram, columns=[k for k, _ in stlpce],
                                        show="headings", height=18)
            for k, nadpis in stlpce:
                self.tabulka.heading(k, text=nadpis)
                self.tabulka.column(k, width=40 if k == "n" else 78, anchor="center")
            self.tabulka.tag_configure("ok", background="#e8f6ec")
            self.tabulka.tag_configure("zle", background="#fbeaea")
            posuv = ttk.Scrollbar(self.tabulka_ram, orient="horizontal", command=self.tabulka.xview)
            self.tabulka.configure(xscrollcommand=posuv.set)
            self.tabulka.pack(fill="both", expand=True)
            posuv.pack(fill="x")
            for v in self.vysledky:
                self._pridaj_riadok(v)

        # --- akcie ---
        def _hodnoty_z_okna(self):
            return {n.kluc: n.hodnota(self.premenne[n.kluc].get()) for n in self.protokol.nastavenia}

        def _posli(self):
            if self.protokol.stav(time.monotonic()) == "caka" or self.protokol.auto is None:
                self.hlaska.config(text="Auto ešte nie je pripojené.", foreground="#c0392b")
                return
            text = self.protokol.nastav(self._hodnoty_z_okna(), time.monotonic())
            self.siet.posli(text, self.protokol.auto)
            self.hlaska.config(text="Posielam…", foreground="#555")

        def _start(self):
            if self.protokol.auto is None:
                return
            for text in self.protokol.spusti(self._hodnoty_z_okna(), time.monotonic()):
                self.siet.posli(text, self.protokol.auto)
            self.hlaska.config(text="Štartujem…", foreground="#555")

        def _stop(self):
            if self.protokol.auto is None:
                return
            for _ in range(3):      # STOP je dôležitý, pošle sa viackrát
                self.siet.posli("STOP", self.protokol.auto)

        def _prikaz(self, text):
            if self.protokol.auto is not None:
                self.siet.posli(text, self.protokol.auto)

        def _obnov_tlacidla(self, stav):
            pripojene = stav in ("zive", "jazda")
            s = self.protokol.stav_auta if pripojene else ""
            povolene = {
                self.tl_start: s in ("menu", "vysledok"),
                self.tl_stop: self.protokol.auto is not None,
                self.tl_ostala: s == "lopta",
                self.tl_spadla: s == "lopta",
                self.tl_menu: s == "vysledok",
            }
            for tl, ano in povolene.items():
                tl.state(["!disabled"] if ano else ["disabled"])

        def _nacitaj(self):
            for n in self.protokol.nastavenia:
                if n.kluc in self.protokol.v_aute:
                    try:
                        self.premenne[n.kluc].set(n.hodnota(self.protokol.v_aute[n.kluc]))
                    except ValueError:
                        pass

        def _obnov_v_aute(self):
            for n in self.protokol.nastavenia:
                if n.kluc not in self.protokol.v_aute or n.kluc not in self.premenne:
                    continue
                try:
                    hodnota = n.hodnota(self.protokol.v_aute[n.kluc])
                    ine = abs(hodnota - n.hodnota(self.premenne[n.kluc].get())) > 1e-6
                except (ValueError, tk.TclError):
                    continue
                self.v_aute_popisy[n.kluc].config(text="v aute: " + n.zobraz(hodnota),
                                                  fg="#d35400" if ine else "#555")

        def _vysledok(self, data):
            data["n"] = str(len(self.vysledky) + 1)
            data["kedy"] = time.strftime("%Y-%m-%d %H:%M:%S")
            self.vysledky.append(data)
            self._zapis_csv(SUBOR_CSV, [data], pripoj=True)
            if self.tabulka is not None:
                self._pridaj_riadok(data)

        def _pridaj_riadok(self, v):
            nastavenia = {n.kluc: n for n in self.protokol.nastavenia}
            riadok = []
            for k, _ in self.stlpce:
                hodnota = v.get(k, "")
                if k in ("lopta", "uspech"):
                    hodnota = "áno" if hodnota == "1" else "nie"
                elif k == "dovod":
                    hodnota = DOVODY.get(hodnota, "tlačidlo B" if hodnota.startswith("stop") else hodnota)
                elif k in nastavenia and hodnota != "":
                    try:
                        hodnota = nastavenia[k].zobraz(nastavenia[k].hodnota(hodnota))
                    except ValueError:
                        pass
                riadok.append(hodnota)
            self.tabulka.insert("", "end", values=riadok, tags=("ok" if v.get("uspech") == "1" else "zle",))
            self.tabulka.yview_moveto(1)
            casy = [float(x["cas"]) for x in self.vysledky if x.get("uspech") == "1"]
            self.rekord.config(text="Rekord: %.1f s" % min(casy) if casy else "Rekord: –")

        def _zapis_csv(self, cesta, riadky, pripoj=False):
            kluce = ["n", "kedy", "id"] + [k for k, _ in STLPCE_VYSLEDKU] + [
                n.kluc for n in self.protokol.nastavenia]
            for r in riadky:
                kluce += [k for k in r if k not in kluce]
            novy = not (pripoj and os.path.exists(cesta))
            try:
                with open(cesta, "a" if pripoj else "w", newline="", encoding="utf-8-sig") as f:
                    w = csv.writer(f, delimiter=";")
                    if novy:
                        w.writerow(kluce)
                    for r in riadky:
                        w.writerow([cislo_csv(r.get(k, "")) for k in kluce])
            except OSError as e:
                messagebox.showwarning("Nerozlej", "Výsledok sa nepodarilo uložiť do CSV:\n%s" % e)

        def _uloz_ako(self):
            cesta = filedialog.asksaveasfilename(defaultextension=".csv",
                                                 filetypes=[("CSV", "*.csv")],
                                                 initialfile="nerozlej_vysledky.csv")
            if cesta:
                self._zapis_csv(cesta, self.vysledky)

        def _vymaz(self):
            if self.tabulka is not None:
                self.tabulka.delete(*self.tabulka.get_children())
            self.vysledky = []
            self.rekord.config(text="Rekord: –")

        # --- hlavná slučka ---
        def _slucka(self):
            teraz = time.monotonic()
            while True:
                try:
                    text, odkial = self.siet.fronta.get_nowait()
                except queue.Empty:
                    break
                odpovede, udalost = self.protokol.prijate(text, odkial, teraz)
                for o in odpovede:
                    self.siet.posli(o, odkial)
                if udalost is None:
                    continue
                druh, poslane, data = udalost
                if druh == "definicia":
                    self._postav_nastavenia()
                elif druh == "potvrdene":
                    self._nacitaj()
                    zmenene = [n.text for n in self.protokol.nastavenia
                               if n.kluc in poslane and n.kluc in data
                               and abs(float(poslane[n.kluc]) - float(data[n.kluc])) > 1e-6]
                    if zmenene:
                        self.hlaska.config(text="Auto prevzalo nastavenia ✓ a upravilo: " + ", ".join(zmenene)
                                           + " (rozsah alebo najkratšia brzdná dráha).", foreground="#d35400")
                    else:
                        self.hlaska.config(text="Auto prevzalo nastavenia ✓", foreground="#27ae60")
                elif druh == "vysledok":
                    self._vysledok(data)
            stav = self.protokol.stav(teraz)
            if stav == "nepotvrdilo":
                self.hlaska.config(text="Auto nepotvrdilo nastavenia. Je v hlavnom menu? Skús znova.",
                                   foreground="#c0392b")
                stav = self.protokol.stav(teraz)
            texty = {
                "caka": ("Auto: čakám…", "#c0392b"),
                "zive": ("Auto: %s – %s (v%s)" % (
                    STAVY.get(self.protokol.stav_auta, self.protokol.stav_auta),
                    self.protokol.auto[0] if self.protokol.auto else "", self.protokol.verzia), "#27ae60"),
                "jazda": ("Auto: jazdí", "#2980b9"),
                "ticho": ("Auto sa neozýva (test senzorov, zoznam výsledkov alebo výpadok Wi-Fi)", "#d35400"),
            }
            text, farba = texty.get(stav, texty["ticho"])
            self.stav.config(text=text, bg=farba)
            if self.premenne:
                self._obnov_v_aute()
                self._obnov_tlacidla(stav)
            self.after(100, self._slucka)

        def _koniec(self):
            self.siet.zavri()
            self.destroy()

    okno = Okno()
    if okno.ok:
        okno.mainloop()


if __name__ == "__main__":
    spusti_okno()