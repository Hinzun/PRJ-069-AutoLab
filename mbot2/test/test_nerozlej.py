# Testy logiky programu Nerozlej na PC, bez auta.
# Spustenie z koreňa repozitára:  python -m unittest discover -s mbot2/test -v
#
# Moduly cyberpi, mbot2 a mbuild existujú len na CyberPi, preto ich tu nahradíme
# jednoduchou simuláciou: auto ide rovno k stene a pohyb závisí od výkonu motorov.

import importlib.util
import os
import sys
import types
import unittest

CESTA = os.path.join(os.path.dirname(__file__), "..", "nerozlej.py")


class Simulacia:
    def __init__(self, stena_cm=100.0, ciara=True):
        self.cas = 0.0
        self.poloha = 0.0
        self.stena = stena_cm
        self.ciara = ciara
        self.vykony = []
        self.stlacene = set()

    def drive_power(self, lave, prave):
        self.vykony.append((lave, prave))

    def krok(self, dt):
        self.cas += dt
        if self.vykony:
            lave, prave = self.vykony[-1]
            # pri výkone 100 % ide auto 50 cm/s; prave má otočené znamienko
            self.poloha += (lave - prave) / 2 / 100 * 50 * dt


def nacitaj_program(sim):
    cyberpi = types.ModuleType("cyberpi")
    cyberpi.IS_STUB = True
    cyberpi.timer = types.SimpleNamespace(get=lambda: sim.cas, reset=lambda: None)
    cyberpi.controller = types.SimpleNamespace(is_press=lambda m: m in sim.stlacene)
    cyberpi.display = types.SimpleNamespace(show_label=lambda *a, **k: None, clear=lambda: None)
    cyberpi.led = types.SimpleNamespace(on=lambda *a, **k: None)
    cyberpi.audio = types.SimpleNamespace(play_tone=lambda *a: None)
    cyberpi.get_acc = lambda os_: {"x": 0.1, "y": 0.0, "z": 9.8}[os_]
    cyberpi.get_extra_battery = lambda: 100

    mbot2 = types.ModuleType("mbot2")
    mbot2.drive_power = sim.drive_power

    mbuild = types.ModuleType("mbuild")
    mbuild.ultrasonic2 = types.SimpleNamespace(get=lambda i: max(0.0, sim.stena - sim.poloha))
    mbuild.quad_rgb_sensor = types.SimpleNamespace(
        get_offset_track=lambda i: 0,
        get_line_sta=lambda s, i: 6 if sim.ciara else 0,
    )
    sys.modules.update({"cyberpi": cyberpi, "mbot2": mbot2, "mbuild": mbuild})

    spec = importlib.util.spec_from_file_location("nerozlej", CESTA)
    program = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(program)
    program.sleep = sim.krok
    return program


class TestParametre(unittest.TestCase):
    def setUp(self):
        self.p = nacitaj_program(Simulacia())

    def test_predvolene_su_v_rozsahu(self):
        h = self.p.predvolene_hodnoty()
        self.assertEqual(h, self.p.platne_hodnoty(h))

    def test_mimo_rozsahu_sa_obmedzi(self):
        h = self.p.platne_hodnoty({"rychlost": 500, "rozjazd": -3, "brzdenie": 99})
        self.assertEqual(h["rychlost"], 80)
        self.assertEqual(h["rozjazd"], 0.0)
        self.assertEqual(h["brzdenie"], 60)
        self.assertEqual(h["zatacanie"], 40)
        self.assertEqual(h["zakruty"], 100)

    def test_min_brzdna_draha_rastie_s_rychlostou(self):
        m = self.p.min_brzdna_draha
        self.assertEqual(m(80), self.p.MIN_BRZDA_80_CM)
        self.assertEqual(m(40), 9)
        self.assertEqual(m(15), 2)
        for r in range(self.p.MIN_VYKON, 80):
            self.assertLessEqual(m(r), m(r + 1))
        # aj pri najvyššej rýchlosti ostáva hráčovi výber
        hore = [p[3] for p in self.p.PARAMETRE if p[0] == "brzdenie"][0]
        self.assertLess(m(80), hore)

    def test_brzdna_draha_nejde_pod_minimum(self):
        h = self.p.platne_hodnoty({"rychlost": 80, "brzdenie": 0})
        self.assertEqual(h["brzdenie"], self.p.MIN_BRZDA_80_CM)
        i = [p[0] for p in self.p.PARAMETRE].index("brzdenie")
        for _ in range(100):
            self.p.zmen_parameter(h, i, -1)
        self.assertEqual(h["brzdenie"], self.p.MIN_BRZDA_80_CM)

    def test_vyssia_rychlost_predlzi_brzdnu_drahu(self):
        h = self.p.predvolene_hodnoty()
        h["brzdenie"] = 9
        for _ in range(100):
            self.p.zmen_parameter(h, 0, 1)
            self.assertGreaterEqual(h["brzdenie"], self.p.min_brzdna_draha(h["rychlost"]))
        self.assertEqual(h["brzdenie"], self.p.MIN_BRZDA_80_CM)
        # pri znížení rýchlosti sa brzdná dráha sama neskráti
        for _ in range(100):
            self.p.zmen_parameter(h, 0, -1)
        self.assertEqual(h["brzdenie"], self.p.MIN_BRZDA_80_CM)

    def test_najnizsia_rychlost_pohne_autom(self):
        h = self.p.platne_hodnoty({"rychlost": 0})
        self.assertEqual(h["rychlost"], self.p.MIN_VYKON)

    def test_zmena_nejde_za_hranicu(self):
        h = self.p.predvolene_hodnoty()
        for _ in range(200):
            self.p.zmen_parameter(h, 0, 1)
        self.assertEqual(h["rychlost"], 80)
        for _ in range(200):
            self.p.zmen_parameter(h, 1, -1)
        self.assertEqual(h["rozjazd"], 0.0)

    def test_desatinny_krok_sa_nerozbije(self):
        h = self.p.predvolene_hodnoty()
        for _ in range(20):
            self.p.zmen_parameter(h, 1, 1)
        self.assertEqual(h["rozjazd"], 3.0)
        self.assertEqual(self.p.text_parametra(1, h), "Rozjazd 3.0s")
        # 30 krokov po 0.1 tam a späť sa nesmie odchýliť od presnej hodnoty
        for _ in range(30):
            self.p.zmen_parameter(h, 1, -1)
        self.assertEqual(h["rozjazd"], 0.0)
        for _ in range(7):
            self.p.zmen_parameter(h, 1, 1)
        self.assertEqual(h["rozjazd"], 0.7)

    def test_najjemnejsie_kroky(self):
        kroky = {p[0]: p[4] for p in self.p.PARAMETRE}
        self.assertEqual(kroky["rychlost"], 1)
        self.assertEqual(kroky["rozjazd"], 0.1)
        self.assertEqual(kroky["zatacanie"], 1)
        self.assertEqual(kroky["zakruty"], 1)
        self.assertEqual(kroky["brzdenie"], 1)

    def test_trasa_sa_zobrazi_menom(self):
        h = self.p.predvolene_hodnoty()
        i = [p[0] for p in self.p.PARAMETRE].index("trasa")
        self.assertEqual(self.p.text_parametra(i, h), "Trasa Ciara")
        self.p.zmen_parameter(h, i, 1)
        self.assertEqual(self.p.text_parametra(i, h), "Trasa Rovno")

    def test_menu_sa_zmesti_na_displej(self):
        # najdlhšie texty: najväčšie hodnoty všetkých parametrov
        h = {p[0]: p[3] for p in self.p.PARAMETRE}
        h["rozjazd"] = 3.0
        for vyber in range(self.p.POLOZKY_MENU):
            riadky = self.p.text_menu(vyber, h, [{"cas": 123.4, "uspech": True}]).split("\n")
            self.assertLessEqual(len(riadky), self.p.VIDITELNE_POLOZKY + 2)
            self.assertTrue(all(len(r) <= 20 for r in riadky), riadky)
            # vybraná položka je vždy na displeji
            self.assertEqual(sum(r.startswith(">") for r in riadky), 1, riadky)

    def test_posuvanie_menu(self):
        n, v = self.p.POLOZKY_MENU, self.p.VIDITELNE_POLOZKY
        self.assertEqual(self.p.prvy_viditelny(0), 0)
        self.assertEqual(self.p.prvy_viditelny(n - 1), max(0, n - v))
        for vyber in range(n):
            prvy = self.p.prvy_viditelny(vyber)
            self.assertTrue(prvy <= vyber < prvy + v)


class TestOpakovanie(unittest.TestCase):
    def setUp(self):
        self.p = nacitaj_program(Simulacia())

    def pocet_krokov(self, o, trvanie, dt=0.02, start=0.0):
        n = 0
        t = start
        while t < start + trvanie:
            n += o.krok(True, t)
            t += dt
        return n

    def test_kratke_stlacenie_je_jeden_krok(self):
        o = self.p.Opakovanie()
        self.assertEqual(self.pocet_krokov(o, 0.3), 1)
        self.assertFalse(o.krok(False, 0.3))
        self.assertTrue(o.krok(True, 0.4))

    def test_podrzanie_opakuje_a_zrychli(self):
        o = self.p.Opakovanie()
        pomaly = self.pocet_krokov(o, 1.5)
        rychlo = self.pocet_krokov(o, 1.0, start=1.5)
        self.assertGreater(pomaly, 5)
        self.assertGreater(rychlo, pomaly)

    def test_po_navrate_sa_drzany_smer_ignoruje(self):
        o = self.p.Opakovanie()
        o.obnov(True)
        self.assertEqual(self.pocet_krokov(o, 2.0), 0)
        o.krok(False, 2.0)
        self.assertTrue(o.krok(True, 2.1))


class TestRiadenie(unittest.TestCase):
    def setUp(self):
        self.p = nacitaj_program(Simulacia())

    def test_rozjazd(self):
        self.assertEqual(self.p.faktor_rozjazdu(0.5, 1.0), 0.5)
        self.assertEqual(self.p.faktor_rozjazdu(5, 1.0), 1.0)
        self.assertEqual(self.p.faktor_rozjazdu(0, 0), 1.0)

    def test_brzdenie(self):
        stop = self.p.STOP_CM
        self.assertEqual(self.p.faktor_brzdenia(stop, 20, stop), 0.0)
        self.assertEqual(self.p.faktor_brzdenia(stop + 10, 20, stop), 0.5)
        self.assertEqual(self.p.faktor_brzdenia(200, 20, stop), 1.0)
        self.assertEqual(self.p.faktor_brzdenia(stop + 1, 0, stop), 1.0)

    def test_vykon_pri_pohybe_neklesne_pod_minimum(self):
        self.assertEqual(self.p.cielovy_vykon(40, 0.01, 1), self.p.MIN_VYKON)
        self.assertEqual(self.p.cielovy_vykon(40, 1, 0), 0)
        self.assertEqual(self.p.cielovy_vykon(40, 1, 1), 40)

    def test_vykon_neprekroci_rychlost(self):
        mn = self.p.MIN_VYKON
        self.assertEqual(self.p.cielovy_vykon(mn, 0.01, 1), mn)
        self.assertLessEqual(self.p.cielovy_vykon(mn, 1, 1, 0.1), mn)

    def test_spomalenie_v_zakrute(self):
        f = self.p.faktor_zakruty
        self.assertEqual(f(0, 50), 1.0)
        self.assertAlmostEqual(f(100, 50), 0.5)
        self.assertAlmostEqual(f(-100, 50), 0.5)
        self.assertAlmostEqual(f(50, 50), 0.75)
        self.assertEqual(f(100, 100), 1.0)
        self.assertAlmostEqual(f(500, 10), 0.1)   # nezmyselná odchýlka sa obmedzí

    def test_zakruta_auto_nezastavi(self):
        # ani najsilnejšie spomalenie nesmie auto zastaviť na čiare
        f = self.p.faktor_zakruty(100, 10)
        self.assertEqual(self.p.cielovy_vykon(20, 1, 1, f), self.p.MIN_VYKON)

    def test_na_ciare_ide_rovno(self):
        self.assertEqual(self.p.vykon_kolies(40, 0, 40), (40, 40))

    def test_vlavo_od_ciary_zatoci_doprava(self):
        lave, prave = self.p.vykon_kolies(40, -50, 40, smer=1)
        self.assertGreater(lave, prave)

    def test_ziadne_koleso_nejde_rychlejsie_nez_zaklad(self):
        for zaklad in (15, 40, 80):
            for odchylka in (-100, -37, 0, 64, 100):
                for zatacanie in (1, 40, 50, 100):
                    lave, prave = self.p.vykon_kolies(zaklad, odchylka, zatacanie)
                    self.assertLessEqual(max(abs(lave), abs(prave)), zaklad)

    def test_zatacanie_zachova_rozdiel_kolies(self):
        # vonkajšie koleso sa nezrýchli, rozdiel kolies (sila zatáčania) ostane
        lave, prave = self.p.vykon_kolies(40, 50, 40, smer=1)
        self.assertEqual(prave, 40)
        self.assertAlmostEqual(prave - lave, 32)

    def test_chyba_merania(self):
        ch = self.p.chyba_merania
        self.assertFalse(ch(300, None))
        self.assertFalse(ch(300, 100))     # ďaleko od prekážky sa skok toleruje
        self.assertTrue(ch(300, 20))       # tesne pred prekážkou je to chyba
        self.assertFalse(ch(21, 20))

    def test_zaseknutie(self):
        z = self.p.Zaseknutie()
        t = 0.0
        while t < 3:
            if z.krok(t, 50, 30):
                break
            t += 0.05
        self.assertGreater(t, self.p.ZASEKNUTE_S)
        self.assertLess(t, self.p.ZASEKNUTE_S + 0.2)

    def test_pohyb_ani_stat_nie_je_zaseknutie(self):
        z = self.p.Zaseknutie()
        for i in range(100):
            self.assertFalse(z.krok(i * 0.05, 90 - i * 0.5, 30))   # ide 10 cm/s
        z = self.p.Zaseknutie()
        for i in range(100):
            self.assertFalse(z.krok(i * 0.05, 50, 0))   # stojí bez výkonu
        z = self.p.Zaseknutie()
        for i in range(100):
            self.assertFalse(z.krok(i * 0.05, 300, 30))   # ďaleko senzor nemeria

    def test_otrasy(self):
        o = self.p.Otrasy((0.0, 0.0, 9.8))
        o.pridaj((3.0, 4.0, 9.8))
        o.pridaj((0.0, 0.0, 9.8))
        self.assertAlmostEqual(o.spicka, 5.0)
        self.assertAlmostEqual(o.priemer(), 2.5)

    def test_najlepsi_cas_len_z_uspesnych(self):
        h = [{"cas": 5.0, "uspech": False}, {"cas": 9.0, "uspech": True}]
        self.assertEqual(self.p.najlepsi_cas(h), 9.0)
        self.assertIsNone(self.p.najlepsi_cas([]))


class TestJazda(unittest.TestCase):
    def test_dojde_k_stene_a_zastavi(self):
        sim = Simulacia(stena_cm=100)
        p = nacitaj_program(sim)
        trvanie, otrasy, dovod = p.jazda(p.predvolene_hodnoty())
        self.assertEqual(dovod, "ciel")
        self.assertEqual(sim.vykony[-1], (0, 0))
        self.assertGreater(trvanie, 0)
        self.assertLess(sim.stena - sim.poloha, p.STOP_CM + 1)
        self.assertGreater(sim.stena - sim.poloha, p.STOP_CM - 1)   # druhé meranie pod STOP_CM pridá kúsok

    def test_najrychlejsie_s_najkratsou_brzdnou_drahou(self):
        sim = Simulacia(stena_cm=150)
        p = nacitaj_program(sim)
        h = p.platne_hodnoty({"rychlost": 80, "rozjazd": 0.0, "brzdenie": 0})
        _, _, dovod = p.jazda(h)
        self.assertEqual(dovod, "ciel")
        self.assertGreater(sim.stena - sim.poloha, p.STOP_CM - 1)
        # do cieľa dorazí pomaly: posledný výkon pred zastavením je najnižší
        jazdne = [l for l, _ in sim.vykony if l > 0]
        self.assertEqual(jazdne[-1], p.MIN_VYKON)

    def test_motory_dostanu_cele_cisla(self):
        sim = Simulacia()
        p = nacitaj_program(sim)
        p.jazda(p.predvolene_hodnoty())
        self.assertTrue(all(isinstance(l, int) and isinstance(r, int) for l, r in sim.vykony))

    def test_chyba_v_slucke_zastavi_motory(self):
        sim = Simulacia()
        p = nacitaj_program(sim)
        povodny_krok = sim.krok

        def krok(dt):
            povodny_krok(dt)
            if sim.cas > 5:
                raise RuntimeError("simulovaná chyba")
        p.sleep = krok
        with self.assertRaises(RuntimeError):
            p.jazda(p.predvolene_hodnoty())
        self.assertEqual(sim.vykony[-1], (0, 0))

    def test_skok_merania_pri_stene_zastavi(self):
        sim = Simulacia(stena_cm=100)
        p = nacitaj_program(sim)
        povodne = sys.modules["mbuild"].ultrasonic2.get
        # keď je auto blízko steny, senzor zrazu ukáže 300 cm
        p.mbuild.ultrasonic2 = types.SimpleNamespace(
            get=lambda i: 300.0 if povodne(i) < 25 else povodne(i))
        _, _, dovod = p.jazda(p.predvolene_hodnoty())
        self.assertEqual(dovod, "senzor")
        self.assertEqual(sim.vykony[-1], (0, 0))

    def test_zaseknute_auto_zastavi(self):
        sim = Simulacia(stena_cm=60)
        p = nacitaj_program(sim)
        sim.krok = lambda dt: setattr(sim, "cas", sim.cas + dt)   # kolesá sa netočia
        p.sleep = sim.krok
        trvanie, _, dovod = p.jazda(p.predvolene_hodnoty())
        self.assertEqual(dovod, "zaseknute")
        self.assertLess(trvanie, p.ZASEKNUTE_S + 1)
        self.assertEqual(sim.vykony[-1], (0, 0))

    def test_vykon_nikdy_neprekroci_nastavenu_rychlost(self):
        sim = Simulacia()
        p = nacitaj_program(sim)
        h = p.predvolene_hodnoty()
        p.jazda(h)
        self.assertTrue(all(abs(l) <= h["rychlost"] and abs(r) <= h["rychlost"]
                            for l, r in sim.vykony))

    def test_plynuly_rozjazd(self):
        sim = Simulacia(stena_cm=300)
        p = nacitaj_program(sim)
        h = p.predvolene_hodnoty()
        h["rozjazd"] = 2.0
        p.jazda(h)
        jazdne = [l for l, _ in sim.vykony if l > 0]
        # prvá polovica rozjazdu ešte nesmie byť na plnom výkone
        self.assertLess(jazdne[10], h["rychlost"])

    def test_stratena_ciara_zastavi(self):
        sim = Simulacia(ciara=False)
        p = nacitaj_program(sim)
        _, _, dovod = p.jazda(p.predvolene_hodnoty())
        self.assertEqual(dovod, "bez ciary")
        self.assertEqual(sim.vykony[-1], (0, 0))

    def test_bez_ciary_ide_pomaly(self):
        sim = Simulacia(ciara=False)
        p = nacitaj_program(sim)
        h = p.predvolene_hodnoty()
        h.update(rychlost=80, rozjazd=0.0)
        p.jazda(h)
        self.assertTrue(all(abs(l) <= p.MIN_VYKON and abs(r) <= p.MIN_VYKON
                            for l, r in sim.vykony))
        # za CIARA_STRATENA_S prejde len kúsok (pri 100 % ide simulácia 50 cm/s)
        rychlost_cm_s = p.MIN_VYKON / 100 * 50
        self.assertLess(sim.poloha, rychlost_cm_s * (p.CIARA_STRATENA_S + 0.2))

    def test_rezim_rovno_ignoruje_ciaru(self):
        sim = Simulacia(ciara=False)
        p = nacitaj_program(sim)
        h = p.predvolene_hodnoty()
        h["trasa"] = 1
        _, _, dovod = p.jazda(h)
        self.assertEqual(dovod, "ciel")

    def test_tlacidlo_b_zastavi(self):
        sim = Simulacia(stena_cm=10000)
        p = nacitaj_program(sim)
        povodny_krok = sim.krok

        def krok(dt):
            povodny_krok(dt)
            if sim.cas > 5:
                sim.stlacene.add("b")
        p.sleep = krok
        vysledok = p.jazda(p.predvolene_hodnoty())
        self.assertIsNotNone(vysledok)   # odpočet prebehol pred 5. sekundou
        self.assertEqual(vysledok[2], "stop " + p.ZNAK_B)
        self.assertEqual(sim.vykony[-1], (0, 0))

    def test_prekazka_hned_na_starte(self):
        sim = Simulacia(stena_cm=5)
        p = nacitaj_program(sim)
        _, _, dovod = p.jazda(p.predvolene_hodnoty())
        self.assertEqual(dovod, "ciel")
        self.assertTrue(all(v == (0, 0) for v in sim.vykony))


if __name__ == "__main__":
    unittest.main()
