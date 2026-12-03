# Testy spojenia auta s notebookom (správy, Spojenie v aute, Protokol na notebooku).
# Spustenie z koreňa repozitára:  python -m unittest discover -s mbot2/test -v

import importlib.util
import os
import unittest

from test_nerozlej import Simulacia, nacitaj_program

CESTA_PC = os.path.join(os.path.dirname(__file__), "..", "pc", "nerozlej_pc.py")


def nacitaj_pc():
    spec = importlib.util.spec_from_file_location("nerozlej_pc", CESTA_PC)
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


class FalosnySocket:
    """Socket bez siete: odoslané správy sa zbierajú, prijaté sa vopred nachystajú."""

    def __init__(self):
        self.odoslane = []
        self.prijme = []

    def sendto(self, data, kam):
        self.odoslane.append(data.decode())

    def recv(self, n):
        if not self.prijme:
            raise OSError("nic neprislo")
        return self.prijme.pop(0).encode()


class TestSpravy(unittest.TestCase):
    def setUp(self):
        self.p = nacitaj_program(Simulacia())

    def test_zakoduj_a_dekoduj(self):
        text = self.p.zakoduj([("cas", 12.345), ("lopta", True), ("dovod", "bez ciary")])
        self.assertEqual(text, "cas=12.35;lopta=1;dovod=bez ciary")
        self.assertEqual(self.p.dekoduj(text + ";pokazene;"),
                         {"cas": "12.35", "lopta": "1", "dovod": "bez ciary"})

    def test_set_sa_obmedzi_ako_pri_joysticku(self):
        h = self.p.predvolene_hodnoty()
        nove = self.p.hodnoty_zo_spravy("rychlost=500;brzdenie=0;rozjazd=0.27", h)
        self.assertEqual(nove["rychlost"], 80)
        self.assertEqual(nove["brzdenie"], self.p.min_brzdna_draha(80))
        self.assertEqual(nove["rozjazd"], 0.3)
        self.assertEqual(h, self.p.predvolene_hodnoty())   # pôvodné hodnoty sa nezmenia

    def test_set_ignoruje_nezmysly(self):
        h = self.p.predvolene_hodnoty()
        for text in ("rychlost=abc", "rychlost=nan", "rychlost=inf", "rychlost=-inf",
                     "rozjazd=inf", "neznamy=5", "", ";;;", "rychlost"):
            self.assertEqual(self.p.hodnoty_zo_spravy(text, h), self.p.platne_hodnoty(h), text)

    def test_definicia_sedi_s_notebookom(self):
        pc = nacitaj_pc()
        nastavenia = pc.citaj_definiciu(self.p.text_definicie())
        self.assertEqual([n.kluc for n in nastavenia], [x[0] for x in self.p.PARAMETRE])
        trasa = [n for n in nastavenia if n.kluc == "trasa"][0]
        self.assertEqual(trasa.moznosti, list(self.p.TRASA_NAZVY))
        rozjazd = [n for n in nastavenia if n.kluc == "rozjazd"][0]
        self.assertTrue(rozjazd.desatinne)


class TestSpojenieVAute(unittest.TestCase):
    def setUp(self):
        self.p = nacitaj_program(Simulacia())
        self.sp = self.p.Spojenie()
        self.sock = FalosnySocket()
        self.sp.s = self.sock
        self.sp.pc = ("pc", 5005)
        self.h = self.p.predvolene_hodnoty()

    def test_hello_s_nastaveniami(self):
        self.sp.obsluz(0.0, "menu", self.h)
        self.assertTrue(self.sock.odoslane[0].startswith("HELLO v=" + self.p.VERZIA + ";stav=menu;"))
        self.assertIn("rychlost=40", self.sock.odoslane[0])

    def test_set_pocas_jazdy_caka_na_menu(self):
        self.sock.prijme.append("SET rychlost=60")
        self.assertFalse(self.sp.stop(1.0))           # jazda: SET sa len odloží
        nove = self.sp.vezmi_nastavenia(self.h)
        self.assertEqual(nove["rychlost"], 60)
        self.assertIsNone(self.sp.vezmi_nastavenia(nove))

    def test_stop_pocas_jazdy(self):
        self.sock.prijme.append("STOP")
        self.assertTrue(self.sp.stop(1.0))
        self.assertEqual(self.sock.odoslane, [])        # počas jazdy auto nič neposiela

    def test_stary_start_sa_nespusti_neskor(self):
        self.sock.prijme.append("START")
        self.sp.obsluz(0.0, "lopta")
        self.assertIsNone(self.sp.prikaz("LOPTA 1", "LOPTA 0"))
        self.assertIsNone(self.sp.prikaz("START"))

    def test_vysledok_sa_posiela_kym_nepride_ack(self):
        v = {"cas": 5.0, "otrasy": 1.0, "spicka": 2.0, "dovod": "ciel", "lopta": True, "uspech": True}
        self.sp.vysledok(0.0, v, self.h)
        cislo = self.sp.cakajuce[0][0]
        self.sp.obsluz(1.0, "menu", self.h)
        self.assertEqual(sum(s.startswith("RES ") for s in self.sock.odoslane), 2)
        self.sock.prijme.append("ACK " + cislo)
        self.sp.obsluz(2.0, "menu", self.h)
        self.assertEqual(self.sp.cakajuce, [])

    def test_vysledok_sa_neposiela_donekonecna(self):
        v = {"cas": 5.0, "otrasy": 1.0, "spicka": 2.0, "dovod": "ciel", "lopta": False, "uspech": False}
        self.sp.vysledok(0.0, v, self.h)
        for i in range(100):
            self.sp.obsluz(1.0 + i, "menu", self.h)
        self.assertEqual(sum(s.startswith("RES ") for s in self.sock.odoslane), self.p.RES_POKUSY)

    def test_bez_wifi_sa_nepripaja(self):
        self.assertFalse(self.p.Spojenie().zapni())   # WIFI_MENO je v repozitári prázdne


class TestProtokolNaNotebooku(unittest.TestCase):
    def setUp(self):
        self.pc = nacitaj_pc()
        self.pr = self.pc.Protokol()

    def test_hello_vyziada_definiciu(self):
        odpovede, udalost = self.pr.prijate("HELLO v=0.4;stav=menu;rychlost=40", ("auto", 1), 0.0)
        self.assertEqual(odpovede, ["PC", "DEF?"])
        self.assertEqual(udalost[0], "hello")
        self.assertEqual(self.pr.v_aute, {"rychlost": "40"})

    def test_vysledok_sa_potvrdi_a_zapise_raz(self):
        o1, u1 = self.pr.prijate("RES id=7-1;cas=5.00", ("auto", 1), 0.0)
        o2, u2 = self.pr.prijate("RES id=7-1;cas=5.00", ("auto", 1), 0.5)
        self.assertEqual(o1, ["ACK 7-1"])
        self.assertEqual(o2, ["ACK 7-1"])
        self.assertEqual(u1[0], "vysledok")
        self.assertIsNone(u2)

    def test_stav_spojenia(self):
        self.assertEqual(self.pr.stav(0.0), "caka")
        self.pr.prijate("HELLO v=0.4;stav=menu", ("auto", 1), 0.0)
        self.assertEqual(self.pr.stav(1.0), "zive")
        self.assertEqual(self.pr.stav(10.0), "ticho")
        self.pr.prijate("HELLO v=0.4;stav=jazda", ("auto", 1), 10.0)
        self.assertEqual(self.pr.stav(20.0), "jazda")

    def test_nepotvrdene_nastavenia(self):
        self.pr.prijate("HELLO v=0.4;stav=menu", ("auto", 1), 0.0)
        self.pr.nastav({"rychlost": 50}, 1.0)
        self.assertEqual(self.pr.stav(5.0), "nepotvrdilo")

    def test_cislo_csv(self):
        self.assertEqual(self.pc.cislo_csv("12.35"), "12,35")
        self.assertEqual(self.pc.cislo_csv("bez ciary"), "bez ciary")


if __name__ == "__main__":
    unittest.main()
