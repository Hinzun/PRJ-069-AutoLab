# Nerozlej: program pre mBot2 (CyberPi), MicroPython.
# Nahráva sa v mBlocku 5 v režime Upload, postup je v mbot2/README.md.
# Správanie opisuje docs/moznost-nerozlej.md, kapitola Program na aute.
#
# Ovládanie: joystick hore/dole vyberá riadok, doľava/doprava mení hodnotu,
# podržaním sa hodnota mení opakovane a po chvíli rýchlejšie.
# Tlačidlo A (štvorec) spustí jazdu, tlačidlo B (trojuholník) jazdu zastaví
# alebo vráti späť do menu.
# Na displeji je text bez diakritiky, lebo nevieme, či ju písmo CyberPi zvládne.

from time import sleep

import cyberpi
import mbot2
import mbuild

VERZIA = "0.4"

# Značky tlačidiel na displeji: A má na CyberPi štvorec, B trojuholník.
ZNAK_A = "A"
ZNAK_B = "B"

# ---------------------------------------------------------------------------
# Konštanty, ktoré sa dolaďujú na aute (pozri README, prvá návšteva v labe)
# ---------------------------------------------------------------------------
SMER_CIARY = 1        # ak auto pri sledovaní čiary uteká od čiary, zmeň na -1
STOP_CM = 8           # pri tejto vzdialenosti od prekážky auto stojí
MIN_BRZDA_80_CM = 35  # najkratšia brzdná dráha pri rýchlosti 80 %, pri nižšej klesá so štvorcom
MIN_VYKON = 15        # najnižší výkon v %, pri ktorom sa auto ešte pohne
CIARA_STRATENA_S = 1.5  # po takom čase bez čiary auto zastaví
MAX_JAZDA_S = 60      # bezpečnostný limit dĺžky jazdy
PERIODA_S = 0.02      # perióda riadiacej slučky
TEST_VYKON = 30       # výkon pri skúšobnej jazde v teste senzorov

# Kontrola ultrazvukového senzora počas jazdy
BLIZKO_CM = 30        # bližšie než toto sa skok v meraní berie ako chyba senzora
SKOK_CM = 30          # o toľko môže meranie naraz narásť, kým je auto blízko
ZASEKNUTE_S = 2.0     # auto má výkon, ale vzdialenosť sa toľko sekúnd nemení
ZASEKNUTE_CM = 2      # zmena menšia než toto sa neráta ako pohyb
ZASEKNUTE_DOSAH_CM = 100  # ďalej senzor meria nespoľahlivo, kontrola sa nerobí

# Menu
VIDITELNE_POLOZKY = 7     # koľko položiek menu sa zmestí na displej naraz
OPAKUJ_PO_S = 0.4         # po takom čase podržania sa hodnota začne meniť opakovane
OPAKUJ_KAZDYCH_S = 0.12   # perióda opakovania
ZRYCHLI_PO_S = 1.5        # po takom čase podržania sa opakovanie zrýchli
OPAKUJ_RYCHLO_S = 0.04    # perióda zrýchleného opakovania

# Spojenie s notebookom (voliteľné, mbot2/pc/README.md). Keď je WIFI_MENO prázdne,
# auto sa ovláda len joystickom. Z notebooku sa dá nastaviť, spustiť a zastaviť jazda
# a zadať loptička; tlačidlá na aute fungujú stále. Počas jazdy auto zo siete číta
# len príkaz STOP, nič neposiela.
# Meno a heslo Wi-Fi vpíš len do kópie, ktorú nahrávaš do auta. Repozitár je verejný,
# preto tu musia ostať prázdne.
WIFI_MENO = ""
WIFI_HESLO = ""
PC_IP = ""             # IP adresa notebooku, vypíše ju program na notebooku
PC_PORT = 5005
WIFI_CAKAJ_S = 15     # ako dlho auto po zapnutí čaká na Wi-Fi
HELLO_S = 1.0         # ako často auto posiela notebooku svoje nastavenia
PC_ZIVE_S = 3.0       # po takom čase bez správy z notebooku ho berieme ako odpojený
RES_OPAKUJ_S = 0.5    # po takom čase sa výsledok, ktorý notebook nepotvrdil, pošle znova
RES_POKUSY = 20       # koľkokrát najviac sa jeden výsledok pošle

TRASA_NAZVY = ("Ciara", "Rovno")

# Parametre, ktoré nastavuje hráč: kľúč, text na displeji, min, max, krok, predvolené, jednotka.
# Poradie zodpovedá priebehu jazdy: rozjazd, zákruty, brzdenie.
# Najnižšia rýchlosť je MIN_VYKON, aby nastavená rýchlosť vždy auto pohla.
PARAMETRE = (
    ("rychlost", "Rychlost", MIN_VYKON, 80, 1, 40, "%"),
    ("rozjazd", "Rozjazd", 0.0, 3.0, 0.1, 1.0, "s"),
    ("zatacanie", "Sila zatacania", 1, 100, 1, 40, ""),
    ("zakruty", "Rychl. v zakr.", 10, 100, 1, 100, "%"),
    ("brzdenie", "Brzdna draha", 0, 60, 1, 20, "cm"),   # spodnú hranicu dvíha min_brzdna_draha
    ("trasa", "Trasa", 0, 1, 1, 0, ""),
)
POLOZKY_MENU = len(PARAMETRE) + 2   # parametre, Vysledky, Test senzorov
POLOZKA_VYSLEDKY = len(PARAMETRE)
POLOZKA_TEST = len(PARAMETRE) + 1
MAX_HISTORIA = 6
JOYSTICK = ("up", "down", "left", "right")


# ---------------------------------------------------------------------------
# Čistá logika (bez hardvéru, testuje sa na PC v mbot2/test/)
# ---------------------------------------------------------------------------
def obmedz(hodnota, dole, hore):
    if hodnota < dole:
        return dole
    if hodnota > hore:
        return hore
    return hodnota


def predvolene_hodnoty():
    return {p[0]: p[5] for p in PARAMETRE}


def min_brzdna_draha(rychlost):
    """Najkratšia brzdná dráha v cm, na ktorej auto pri danej rýchlosti stihne spomaliť.

    Dráha potrebná na zastavenie rastie so štvorcom rýchlosti (pohybová energia),
    preto MIN_BRZDA_80_CM × (rychlost / 80)², zaokrúhlené nahor:
    15 % -> 2 cm, 40 % -> 9 cm, 60 % -> 20 cm, 80 % -> 35 cm.
    """
    cm = MIN_BRZDA_80_CM * rychlost * rychlost / 6400.0
    cele = int(cm)
    return cele if cele == cm else cele + 1


def platne_hodnoty(hodnoty):
    """Vráti kópiu, v ktorej je každý parameter v povolenom rozsahu."""
    vysledok = {}
    for kluc, _text, dole, hore, _krok, predvolene, _jednotka in PARAMETRE:
        vysledok[kluc] = obmedz(hodnoty.get(kluc, predvolene), dole, hore)
    vysledok["brzdenie"] = max(vysledok["brzdenie"], min_brzdna_draha(vysledok["rychlost"]))
    return vysledok


def zmen_parameter(hodnoty, index, smer):
    """Posunie parameter s indexom o jeden krok (smer +1 alebo -1).

    Brzdná dráha nejde pod minimum pre nastavenú rýchlosť. Keď hráč zvýši
    rýchlosť, brzdná dráha sa podľa potreby predĺži sama.
    """
    kluc, _text, dole, hore, krok, _predvolene, _jednotka = PARAMETRE[index]
    if kluc == "brzdenie":
        dole = min_brzdna_draha(hodnoty["rychlost"])
    nova = obmedz(hodnoty[kluc] + smer * krok, dole, hore)
    if isinstance(krok, float):
        nova = round(nova, 1)   # aby sa po mnohých krokoch 0.1 nenahromadila chyba
    hodnoty[kluc] = nova
    if kluc == "rychlost":
        hodnoty["brzdenie"] = max(hodnoty["brzdenie"], min_brzdna_draha(nova))
    return nova


def text_parametra(index, hodnoty):
    kluc, text, _dole, _hore, _krok, _predvolene, jednotka = PARAMETRE[index]
    hodnota = hodnoty[kluc]
    if kluc == "trasa":
        return "{} {}".format(text, TRASA_NAZVY[int(hodnota)])
    if isinstance(hodnota, float):
        return "{} {:.1f}{}".format(text, hodnota, jednotka)
    return "{} {}{}".format(text, hodnota, jednotka)


def prvy_viditelny(vyber, pocet=POLOZKY_MENU, viditelne=VIDITELNE_POLOZKY):
    """Index prvej položky na displeji; vybraná položka je čo najbližšie k stredu."""
    return obmedz(vyber - viditelne // 2, 0, max(0, pocet - viditelne))


class Opakovanie:
    """Joystick: krok pri stlačení, pri podržaní opakovane a potom rýchlejšie."""

    def __init__(self):
        self.od = None
        self.dalsie = 0.0
        self.cakaj_pustenie = False

    def obnov(self, drzane):
        """Po návrate do menu sa ignoruje smer, ktorý je ešte držaný."""
        self.od = None
        self.cakaj_pustenie = drzane

    def krok(self, drzane, teraz):
        if not drzane:
            self.od = None
            self.cakaj_pustenie = False
            return False
        if self.cakaj_pustenie:
            return False
        if self.od is None:
            self.od = teraz
            self.dalsie = teraz + OPAKUJ_PO_S
            return True
        if teraz >= self.dalsie:
            rychlo = teraz - self.od >= ZRYCHLI_PO_S
            self.dalsie = teraz + (OPAKUJ_RYCHLO_S if rychlo else OPAKUJ_KAZDYCH_S)
            return True
        return False


def faktor_rozjazdu(t, rozjazd_s):
    """0 až 1: ako ďaleko je rozjazd po t sekundách."""
    if rozjazd_s <= 0:
        return 1.0
    return obmedz(t / rozjazd_s, 0.0, 1.0)


def faktor_brzdenia(vzdialenost_cm, brzdenie_cm, stop):
    """0 až 1: plný výkon ďaleko od prekážky, lineárne spomalenie na brzdnej dráhe."""
    if vzdialenost_cm <= stop:
        return 0.0
    if brzdenie_cm <= 0:
        return 1.0
    return obmedz((vzdialenost_cm - stop) / brzdenie_cm, 0.0, 1.0)


def faktor_zakruty(odchylka, zakruty_pct):
    """0.1 až 1: spomalenie podľa toho, ako ďaleko je auto od stredu čiary.

    Pri odchýlke 100 ide auto na zakruty_pct percent výkonu, na čiare na plný.
    """
    mimo = obmedz(abs(odchylka), 0, 100) / 100.0
    return 1.0 - (1.0 - zakruty_pct / 100.0) * mimo


def cielovy_vykon(rychlost, f_rozjazd, f_brzda, f_zakruty=1.0):
    """Výkon v %, ktorý má auto mať.

    Zastaviť môže len rozjazd na začiatku a brzdenie. Pri pohybe je výkon aspoň
    MIN_VYKON (inak by motory stáli pod prúdom) a nikdy nie viac než rychlost.
    """
    faktor = min(f_rozjazd, f_brzda)
    if faktor <= 0:
        return 0
    return min(rychlost, max(MIN_VYKON, rychlost * faktor * f_zakruty))


def vykon_kolies(zaklad, odchylka, zatacanie, smer=SMER_CIARY):
    """P regulátor sledovania čiary.

    odchylka je -100 až 100 zo senzora (záporná: auto je vľavo od čiary).
    Pri zatacanie 50 a odchýlke 100 sa vnútorné koleso zastaví.
    Žiadne koleso nejde rýchlejšie než zaklad: rozdiel medzi kolesami ostáva,
    ale vonkajšie koleso sa nezrýchli. Inak by auto v zákrute alebo pri brzdení
    pred stenou išlo rýchlejšie, než hráč nastavil.
    """
    korekcia = smer * (odchylka / 100.0) * zaklad * (zatacanie / 50.0)
    lave = zaklad - korekcia
    prave = zaklad + korekcia
    navyse = max(lave, prave) - zaklad
    if navyse > 0:
        lave -= navyse
        prave -= navyse
    return obmedz(lave, -zaklad, zaklad), obmedz(prave, -zaklad, zaklad)


def chyba_merania(d, predtym):
    """True, keď meranie blízko prekážky naraz vyskočí. Auto ide dopredu,
    takže vzdialenosť má klesať; skok znamená chybu senzora alebo prekážku
    tesne pred senzorom, ktorú už nevidí."""
    return predtym is not None and predtym < BLIZKO_CM and d > predtym + SKOK_CM


class Zaseknutie:
    """Zistí, že auto má výkon, ale vzdialenosť k prekážke sa nemení."""

    def __init__(self):
        self.d = None
        self.od = 0.0

    def krok(self, t, d, vykon):
        if vykon <= 0 or d >= ZASEKNUTE_DOSAH_CM:
            self.d = None
            return False
        if self.d is None or abs(d - self.d) >= ZASEKNUTE_CM:
            self.d = d
            self.od = t
            return False
        return t - self.od > ZASEKNUTE_S


def odchylka_zrychlenia(vzorka, zaklad):
    """Veľkosť rozdielu medzi aktuálnym zrýchlením a zrýchlením v pokoji.

    Nezávisí od toho, ako je CyberPi na aute natočený.
    """
    return ((vzorka[0] - zaklad[0]) ** 2 + (vzorka[1] - zaklad[1]) ** 2
            + (vzorka[2] - zaklad[2]) ** 2) ** 0.5


class Otrasy:
    """Priemer a špička odchýlky zrýchlenia počas jazdy."""

    def __init__(self, zaklad):
        self.zaklad = zaklad
        self.sucet = 0.0
        self.pocet = 0
        self.spicka = 0.0

    def pridaj(self, vzorka):
        o = odchylka_zrychlenia(vzorka, self.zaklad)
        self.sucet += o
        self.pocet += 1
        if o > self.spicka:
            self.spicka = o

    def priemer(self):
        return self.sucet / self.pocet if self.pocet else 0.0


def zakoduj(polozky):
    """Správa pre notebook: 'kluc=hodnota;kluc=hodnota'. Desatinné čísla na 2 miesta."""
    casti = []
    for kluc, hodnota in polozky:
        if isinstance(hodnota, bool):
            hodnota = 1 if hodnota else 0
        elif isinstance(hodnota, float):
            hodnota = "{:.2f}".format(hodnota)
        casti.append("{}={}".format(kluc, hodnota))
    return ";".join(casti)


def dekoduj(text):
    """Opak zakoduj: slovník textov. Pokazené časti sa preskočia."""
    vysledok = {}
    for cast in text.split(";"):
        if "=" in cast:
            kluc, hodnota = cast.split("=", 1)
            vysledok[kluc.strip()] = hodnota.strip()
    return vysledok


def polozky_nastaveni(hodnoty):
    return [(p[0], hodnoty[p[0]]) for p in PARAMETRE]


def hodnoty_zo_spravy(text, hodnoty):
    """Nové nastavenia zo správy SET. Neznáme kľúče a nečísla sa ignorujú,
    všetko sa obmedzí na povolený rozsah rovnako ako pri joysticku."""
    prislo = dekoduj(text)
    nove = dict(hodnoty)
    for kluc, _text, _dole, _hore, krok, _predvolene, _jednotka in PARAMETRE:
        if kluc not in prislo:
            continue
        try:
            cislo = float(prislo[kluc])
        except ValueError:
            continue
        if cislo != cislo or abs(cislo) > 1e6:     # NaN, nekonečno a nezmysly
            continue
        nove[kluc] = round(cislo, 1) if isinstance(krok, float) else int(round(cislo))
    return platne_hodnoty(nove)


def text_definicie():
    """Popis nastavení pre notebook, aby GUI vedelo rozsahy bez kopírovania kódu.
    Jedna položka: kluc|text|min|max|krok|jednotka; pri trase sú v jednotke názvy trás."""
    casti = []
    for kluc, text, dole, hore, krok, _predvolene, jednotka in PARAMETRE:
        if kluc == "trasa":
            jednotka = ",".join(TRASA_NAZVY)
        casti.append("|".join(str(x) for x in (kluc, text, dole, hore, krok, jednotka)))
    return ";".join(casti)


def text_vysledku(c, v):
    """Jeden riadok do zoznamu výsledkov, napr. '3 R40 B20 12.3s OK'."""
    stav = "OK" if v["uspech"] else "X"
    return "{} R{} B{} {:.1f}s {}".format(c, v["rychlost"], v["brzdenie"], v["cas"], stav)


def najlepsi_cas(historia):
    casy = [v["cas"] for v in historia if v["uspech"]]
    return min(casy) if casy else None


# ---------------------------------------------------------------------------
# Hardvér
# ---------------------------------------------------------------------------
def cas():
    return cyberpi.timer.get()


def jazdi(lave, prave):
    # Pravý motor je otočený, preto dopredu znamená (+, -).
    # Celé čísla a rozsah -100 až 100, aby motorom nikdy neprišla neplatná hodnota.
    lave = int(round(obmedz(lave, -100, 100)))
    prave = int(round(obmedz(prave, -100, 100)))
    mbot2.drive_power(lave, -prave)


def zastav():
    mbot2.drive_power(0, 0)


def vzdialenost():
    d = mbuild.ultrasonic2.get(1)
    if d is None or d < 0:
        return 0   # neplatné meranie berieme ako prekážku tesne pred autom
    return d


def odchylka_ciary():
    return mbuild.quad_rgb_sensor.get_offset_track(1)


def vidi_ciaru():
    return mbuild.quad_rgb_sensor.get_line_sta("all", 1) != 0


def zrychlenie():
    return (cyberpi.get_acc("x"), cyberpi.get_acc("y"), cyberpi.get_acc("z"))


def zobraz(text):
    cyberpi.display.show_label(text, 12, 0, 0, index=0)


def novy_displej(text):
    cyberpi.display.clear()
    zobraz(text)


def led(r, g, b):
    cyberpi.led.on(r, g, b, id="all")


_TLACIDLA = ("a", "b", "up", "down", "left", "right")
_predtym = {}


def stlacene(meno):
    """True len v okamihu stlačenia, nie počas držania."""
    teraz = cyberpi.controller.is_press(meno)
    bolo = _predtym.get(meno, False)
    _predtym[meno] = teraz
    return teraz and not bolo


def obnov_tlacidla():
    for meno in _TLACIDLA:
        _predtym[meno] = cyberpi.controller.is_press(meno)


class Spojenie:
    """UDP správy s notebookom. Všetky chyby siete sa ticho ignorujú, auto funguje ďalej.

    auto -> PC:  HELLO v=..;stav=..;<nastavenia>  každú HELLO_S, po zmene nastavení
                 a pri zmene stavu (menu, jazda, lopta, vysledok)
                 DEF <popis nastavení>  na požiadanie
                 RES <výsledok jazdy>   opakovane, kým nepríde ACK
    PC -> auto:  PC (som tu), DEF?, SET <nastavenia>, ACK <id výsledku>,
                 START, STOP, LOPTA 1 / LOPTA 0, MENU
    """

    def __init__(self):
        self.s = None
        self.pc = None
        self.hello = -1e9
        self.odpoved = -1e9
        self.cakajuce = []      # [id, text, kedy znova, zostáva pokusov]
        self.n = 0
        self.sety = []          # prijaté SET, použijú sa, keď je auto v menu
        self.prikazy = []       # START, STOP, LOPTA x, MENU
        self.potvrd = False     # po SET poslať HELLO hneď
        self.stav = ""
        self.hodnoty = None     # posledné nastavenia z menu, pre HELLO mimo menu
        try:
            import random
            self.relacia = random.getrandbits(16)
        except Exception:
            self.relacia = 0

    def zapni(self):
        """Pripojí Wi-Fi a otvorí socket. Na displeji ukazuje priebeh, B preskočí."""
        if not WIFI_MENO or not PC_IP:
            return False
        novy_displej("Wi-Fi\n" + WIFI_MENO[:20] + "\n\nPripajam...\n\n" + ZNAK_B + " = bez PC")
        try:
            cyberpi.wifi.connect(WIFI_MENO, WIFI_HESLO)
            koniec = cas() + WIFI_CAKAJ_S
            while not cyberpi.wifi.is_connect():
                if cas() > koniec or cyberpi.controller.is_press("b"):
                    return False
                sleep(0.2)
            try:
                import socket
            except ImportError:
                import usocket as socket
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.setblocking(False)
            self.pc = socket.getaddrinfo(PC_IP, PC_PORT)[0][-1]
            self.s = s
            return True
        except Exception:
            self.s = None
            return False

    def aktivne(self):
        return self.s is not None

    def pc_zive(self, teraz):
        return self.s is not None and teraz - self.odpoved < PC_ZIVE_S

    def _posli(self, text):
        try:
            self.s.sendto(text.encode(), self.pc)
        except Exception:
            pass

    def _prijate(self):
        spravy = []
        for _ in range(5):      # naraz najviac 5, aby menu nečakalo
            try:
                data = self.s.recv(512)
            except Exception:
                break
            if not data:
                break
            try:
                spravy.append(data.decode())
            except Exception:
                pass
        return spravy

    def _efektivne(self, hodnoty):
        """Nastavenia vrátane SET, ktoré ešte čakajú na návrat do menu."""
        for text in self.sety:
            hodnoty = hodnoty_zo_spravy(text, hodnoty)
        return hodnoty

    def posli_hello(self, teraz, stav):
        self.hello = teraz
        self.stav = stav
        if self.hodnoty is None:
            return
        self._posli("HELLO v=" + VERZIA + ";stav=" + stav + ";"
                    + zakoduj(polozky_nastaveni(self._efektivne(self.hodnoty))))

    def _spracuj(self, teraz):
        for sprava in self._prijate():
            self.odpoved = teraz
            sprava = sprava.strip()
            if sprava.startswith("SET "):
                self.sety.append(sprava[4:])
                self.potvrd = True
            elif sprava.startswith("DEF?"):
                self._posli("DEF " + text_definicie())
            elif sprava.startswith("ACK "):
                cislo = sprava[4:].strip()
                self.cakajuce = [c for c in self.cakajuce if c[0] != cislo]
            elif sprava in ("START", "STOP", "MENU", "LOPTA 1", "LOPTA 0"):
                self.prikazy.append(sprava)

    def obsluz(self, teraz, stav, hodnoty=None):
        """Volá sa na každej obrazovke okrem jazdy: prijme správy, pošle HELLO
        a znova pošle nepotvrdené výsledky."""
        if self.s is None:
            return
        if hodnoty is not None:
            self.hodnoty = hodnoty
        self._spracuj(teraz)
        if self.potvrd or stav != self.stav or teraz - self.hello >= HELLO_S:
            self.potvrd = False
            self.posli_hello(teraz, stav)
        for c in self.cakajuce:
            if teraz >= c[2]:
                self._posli(c[1])
                c[2] = teraz + RES_OPAKUJ_S
                c[3] -= 1
        self.cakajuce = [c for c in self.cakajuce if c[3] > 0]

    def vezmi_nastavenia(self, hodnoty):
        """Nové nastavenia z notebooku (len v menu), alebo None."""
        if not self.sety:
            return None
        nove = self._efektivne(hodnoty)
        self.sety = []
        self.hodnoty = nove
        return nove

    def prikaz(self, *mozne):
        """Prvý čakajúci príkaz z `mozne`, alebo None. Ostatné príkazy sa zahodia,
        aby sa napr. starý START nespustil neskôr."""
        for p in self.prikazy:
            if p in mozne:
                self.prikazy = []
                return p
        self.prikazy = []
        return None

    def stop(self, teraz):
        """Počas jazdy: prišiel STOP? Nič neposiela."""
        if self.s is None:
            return False
        self._spracuj(teraz)
        return self.prikaz("STOP") is not None

    def oznam(self, stav):
        """Hneď pošle notebooku nový stav (napr. pred jazdou)."""
        if self.s is not None:
            self.posli_hello(cas(), stav)

    def vysledok(self, teraz, v, hodnoty):
        """Pošle výsledok jazdy. Kým ho notebook nepotvrdí, posiela sa znova z menu."""
        if self.s is None:
            return
        self.n += 1
        cislo = "{}-{}".format(self.relacia, self.n)
        polozky = [("id", cislo), ("cas", v["cas"]), ("otrasy", v["otrasy"]),
                   ("spicka", v["spicka"]), ("dovod", v["dovod"]), ("lopta", v["lopta"]),
                   ("uspech", v["uspech"])] + polozky_nastaveni(hodnoty)
        text = "RES " + zakoduj(polozky)
        self._posli(text)
        self.cakajuce.append([cislo, text, teraz + RES_OPAKUJ_S, RES_POKUSY - 1])


class BezSpojenia:
    """Náhrada Spojenia, keď notebook nie je: nič neposiela ani neprijíma."""

    def obsluz(self, *a, **k):
        pass

    def stop(self, teraz):
        return False

    def prikaz(self, *mozne):
        return None

    def oznam(self, stav):
        pass


BEZ_SPOJENIA = BezSpojenia()

# ---------------------------------------------------------------------------
# Obrazovky
# ---------------------------------------------------------------------------
def text_menu(vyber, hodnoty, historia, pc=False):
    rekord = najlepsi_cas(historia)
    riadky = ["NEROZLEJ " + ("R:{:.1f}s".format(rekord) if rekord is not None else "v" + VERZIA)
              + (" PC" if pc else "")]
    prvy = prvy_viditelny(vyber)
    for i in range(prvy, min(POLOZKY_MENU, prvy + VIDITELNE_POLOZKY)):
        if i < len(PARAMETRE):
            text = text_parametra(i, hodnoty)
        elif i == POLOZKA_TEST:
            text = "Test senzorov"
        else:
            text = "Vysledky"
        riadky.append((">" if i == vyber else " ") + text)
    riadky.append(ZNAK_A + "=start </>=zmen")
    return "\n".join(riadky)


def odpocet(spojenie=BEZ_SPOJENIA):
    """Odpočet 3 s. Auto stojí, preto sa počas neho meria zrýchlenie v pokoji."""
    sucet = [0.0, 0.0, 0.0]
    pocet = 0
    for n in (3, 2, 1):
        novy_displej("NEROZLEJ\n\n   {}\n\n{} = zrusit".format(n, ZNAK_B))
        cyberpi.audio.play_tone(600, 0.1)
        for _ in range(9):
            if cyberpi.controller.is_press("b") or spojenie.stop(cas()):
                return None
            z = zrychlenie()
            for i in range(3):
                sucet[i] += z[i]
            pocet += 1
            sleep(0.1)
    cyberpi.audio.play_tone(900, 0.2)
    return (sucet[0] / pocet, sucet[1] / pocet, sucet[2] / pocet)


def jazda(hodnoty, spojenie=BEZ_SPOJENIA):
    """Jedna jazda. Vráti (čas, otrasy, dôvod konca), alebo None pri zrušení."""
    spojenie.oznam("jazda")
    zaklad = odpocet(spojenie)
    if zaklad is None:
        return None
    otrasy = Otrasy(zaklad)
    novy_displej("JAZDA\n\n" + ZNAK_B + " = stop")
    led(0, 0, 255)
    ciara = int(hodnoty["trasa"]) == 0
    stop = STOP_CM
    zaseknutie = Zaseknutie()
    start = cas()
    bez_ciary_od = None
    blizko = 0
    d_predtym = None
    dovod = "ciel"
    try:
        while True:
            t = cas() - start
            if cyberpi.controller.is_press("b"):
                dovod = "stop " + ZNAK_B
                break
            if spojenie.stop(t):
                dovod = "stop PC"
                break
            if t > MAX_JAZDA_S:
                dovod = "cas"
                break
            d = vzdialenost()
            if chyba_merania(d, d_predtym):
                dovod = "senzor"
                break
            # zastavíme až pri dvoch meraniach za sebou, jedno chybné meranie nestačí
            blizko = blizko + 1 if d <= stop else 0
            if blizko >= 2:
                dovod = "ciel"
                break
            # pri brzdení berieme menšie z dvoch meraní, aby jedno chybné
            # meranie auto pred prekážkou nezrýchlilo
            d_brzda = d if d_predtym is None else min(d, d_predtym)
            d_predtym = d
            f_rozjazd = faktor_rozjazdu(t, hodnoty["rozjazd"])
            f_brzda = faktor_brzdenia(d_brzda, hodnoty["brzdenie"], stop)
            if ciara:
                vidi = vidi_ciaru()
                if vidi:
                    bez_ciary_od = None
                elif bez_ciary_od is None:
                    bez_ciary_od = t
                elif t - bez_ciary_od > CIARA_STRATENA_S:
                    dovod = "bez ciary"
                    break
                odchylka = odchylka_ciary()
                vykon = cielovy_vykon(hodnoty["rychlost"], f_rozjazd, f_brzda,
                                      faktor_zakruty(odchylka, hodnoty["zakruty"]))
                if not vidi and vykon > 0:
                    # bez čiary ide auto len pomaly, kým ju nenájde alebo nezastaví,
                    # aby za CIARA_STRATENA_S neodišlo ďaleko od trate (napr. k hrane stola)
                    vykon = MIN_VYKON
                lave, prave = vykon_kolies(vykon, odchylka, hodnoty["zatacanie"])
            else:
                vykon = cielovy_vykon(hodnoty["rychlost"], f_rozjazd, f_brzda)
                lave, prave = vykon, vykon
            if zaseknutie.krok(t, d, vykon):
                dovod = "zaseknute"
                break
            jazdi(lave, prave)
            otrasy.pridaj(zrychlenie())
            sleep(PERIODA_S)
    finally:
        # zastaví aj vtedy, keď program v slučke spadne na chybe
        zastav()
        led(0, 0, 0)
    return cas() - start, otrasy, dovod


def opytaj_loptu(spojenie=BEZ_SPOJENIA):
    novy_displej("Je loptica\nv nadobe?\n\n" + ZNAK_A + " = ano\n" + ZNAK_B + " = spadla")
    obnov_tlacidla()   # aby sa nerátalo B, ktoré ešte držíš po zastavení jazdy
    spojenie.prikaz()  # zahodí staré príkazy z jazdy
    while True:
        spojenie.obsluz(cas(), "lopta")
        p = spojenie.prikaz("LOPTA 1", "LOPTA 0")
        if stlacene("a") or p == "LOPTA 1":
            return True
        if stlacene("b") or p == "LOPTA 0":
            return False
        sleep(PERIODA_S)


def ukaz_vysledok(v, historia, spojenie=BEZ_SPOJENIA):
    """Ukáže výsledok. Vráti "START", keď notebook hneď spúšťa ďalšiu jazdu."""
    rekord = najlepsi_cas(historia)
    novy_displej("\n".join((
        "VYSLEDOK",
        "Cas: {:.1f} s".format(v["cas"]),
        "Otrasy: {:.1f}".format(v["otrasy"]),
        "Spicka: {:.1f}".format(v["spicka"]),
        "Koniec: " + v["dovod"],
        "Loptica: " + ("OK" if v["lopta"] else "SPADLA"),
        "Rekord: " + ("{:.1f} s".format(rekord) if rekord is not None else "-"),
        ZNAK_B + " = spat",
    )))
    if v["uspech"]:
        led(0, 255, 0)
    else:
        led(255, 0, 0)
    obnov_tlacidla()
    spojenie.prikaz()
    p = None
    while not stlacene("b"):
        spojenie.obsluz(cas(), "vysledok")
        p = spojenie.prikaz("MENU", "START")
        if p:
            break
        sleep(PERIODA_S)
    led(0, 0, 0)
    return p


def ukaz_historiu(historia):
    riadky = ["VYSLEDKY"]
    zaciatok = max(0, len(historia) - MAX_HISTORIA)
    for i in range(zaciatok, len(historia)):
        riadky.append(text_vysledku(i + 1, historia[i]))
    if not historia:
        riadky.append("zatial ziadne")
    riadky.append(ZNAK_B + " = spat")
    novy_displej("\n".join(riadky))
    obnov_tlacidla()
    while not stlacene("b"):
        sleep(PERIODA_S)


def test_senzorov():
    """Ukazuje hodnoty senzorov. A = krátka jazda dopredu, B = späť."""
    obnov_tlacidla()
    cyberpi.display.clear()
    zaklad = zrychlenie()
    stop = STOP_CM
    while True:
        d = vzdialenost()
        zobraz("\n".join((
            "TEST v" + VERZIA,
            "Ciara: {}".format(odchylka_ciary()),
            "Stav: {}".format(mbuild.quad_rgb_sensor.get_line_sta("all", 1)),
            "Vzdial: {} cm".format(d),
            "Otras: {:.1f}".format(odchylka_zrychlenia(zrychlenie(), zaklad)),
            "Bateria: {}%".format(cyberpi.get_extra_battery()),   # batéria v podvozku mBot2
            ZNAK_A + "=1s dopredu",
            ZNAK_B + "=spat",
        )))
        if stlacene("a") and d > stop + 30:   # 1 s jazdy bez brzdenia potrebuje miesto
            try:
                jazdi(TEST_VYKON, TEST_VYKON)
                koniec = cas() + 1
                while cas() < koniec and vzdialenost() > stop:
                    sleep(PERIODA_S)
            finally:
                zastav()
        if stlacene("b"):
            return
        sleep(0.2)


# ---------------------------------------------------------------------------
# Hlavný program
# ---------------------------------------------------------------------------
def obnov_joystick(opakovania):
    for meno in JOYSTICK:
        opakovania[meno].obnov(cyberpi.controller.is_press(meno))


def main():
    zastav()                    # po zapnutí auto vždy stojí
    cyberpi.timer.reset()
    hodnoty = platne_hodnoty(predvolene_hodnoty())
    historia = []
    vyber = 0
    opakovania = {meno: Opakovanie() for meno in JOYSTICK}
    spojenie = Spojenie()
    if not spojenie.zapni():
        spojenie = BEZ_SPOJENIA
    pc = False
    obnov_tlacidla()
    obnov_joystick(opakovania)
    novy_displej(text_menu(vyber, hodnoty, historia, pc))
    while True:
        teraz = cas()
        # stav joysticku sa číta každú periódu, aby opakovanie fungovalo plynulo
        krok = {meno: opakovania[meno].krok(cyberpi.controller.is_press(meno), teraz)
                for meno in JOYSTICK}
        zmena = False
        spustit = False
        if krok["up"]:
            vyber = (vyber - 1) % POLOZKY_MENU
            zmena = True
        elif krok["down"]:
            vyber = (vyber + 1) % POLOZKY_MENU
            zmena = True
        elif vyber < len(PARAMETRE) and krok["left"]:
            zmen_parameter(hodnoty, vyber, -1)
            zmena = True
        elif vyber < len(PARAMETRE) and krok["right"]:
            zmen_parameter(hodnoty, vyber, 1)
            zmena = True
        elif stlacene("a"):     # A a B sa neopakujú, podržanie nespustí jazdu dvakrát
            if vyber == POLOZKA_TEST:
                test_senzorov()
            elif vyber == POLOZKA_VYSLEDKY:
                ukaz_historiu(historia)
            else:
                spustit = True
            obnov_tlacidla()
            obnov_joystick(opakovania)
            zmena = True
        # notebook: nastavenia a príkazy z GUI, hlásenie stavu a výsledky
        spojenie.obsluz(cas(), "menu", hodnoty)
        nove = spojenie.vezmi_nastavenia(hodnoty) if spojenie is not BEZ_SPOJENIA else None
        if nove is not None:
            hodnoty = nove
            zmena = True
        if spojenie.prikaz("START"):
            spustit = True
        while spustit:          # jazda; z obrazovky výsledku môže notebook hneď spustiť ďalšiu
            spustit = False
            pouzite = platne_hodnoty(hodnoty)
            vysledok = jazda(pouzite, spojenie)
            if vysledok is not None:
                trvanie, otrasy, dovod = vysledok
                lopta = opytaj_loptu(spojenie)
                v = {
                    "cas": trvanie, "otrasy": otrasy.priemer(), "spicka": otrasy.spicka,
                    "dovod": dovod, "lopta": lopta, "uspech": lopta and dovod == "ciel",
                    "rychlost": hodnoty["rychlost"], "brzdenie": hodnoty["brzdenie"],
                }
                historia.append(v)
                if spojenie is not BEZ_SPOJENIA:
                    spojenie.vysledok(cas(), v, pouzite)
                spustit = ukaz_vysledok(v, historia, spojenie) == "START"
                if spustit:     # nastavenia poslané spolu so štartom platia už pre túto jazdu
                    nove = spojenie.vezmi_nastavenia(hodnoty)
                    if nove is not None:
                        hodnoty = nove
            obnov_tlacidla()
            obnov_joystick(opakovania)
            zmena = True
        if spojenie is not BEZ_SPOJENIA and spojenie.pc_zive(cas()) != pc:
            pc = not pc
            zmena = True
        if zmena:
            novy_displej(text_menu(vyber, hodnoty, historia, pc))
        sleep(PERIODA_S)


# Na PC v testoch sa namiesto CyberPi načíta náhrada s IS_STUB = True a main() sa nespustí.
if not getattr(cyberpi, "IS_STUB", False):
    try:
        main()
    finally:
        zastav()                # auto stojí, aj keď program skončí chybou