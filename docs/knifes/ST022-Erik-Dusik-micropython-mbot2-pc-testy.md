# KNIFE: Ako naprogramovať mBot2 (CyberPi) v MicroPythone a otestovať ho na PC bez robota

> **Autor:** Erik Dusík (`ST022`)  
> **Tím / Projekt:** PRJ-069 AutoLab (Nerozlej)  
> **Typ dokumentu:** KNIFE – Knowledge Contribution (pripravené na prekopírovanie do osobného repozitára `ST022`)

---

## Rýchly návod

1. Program píš v čistom **MicroPythone** (`.py` súbor v Gite), nie v grafických blokoch mBlocku.
2. Rozdeľ súbor na **čistú logiku** (výpočty, obmedzenie rozsahov, regulátor, štatistiky) a **tenkú hardvérovú vrstvu** (volania `cyberpi`, `mbot2`, `mbuild`).
3. Na koniec súboru daj ochranu `if not getattr(cyberpi, "IS_STUB", False): main()`, aby sa pri importe na PC nespustila nekonečná slučka.
4. V priečinku `test/` vytvor jednoduchý stub modulov `cyberpi`, `mbot2`, `mbuild` s `IS_STUB = True` a napíš unit testy v `unittest` / `pytest`.
5. Keď všetky testy na PC prejdú, otvor **mBlock 5** (režim **Upload → Python**), vlož `.py` súbor a nahraj ho do CyberPi cez USB-C.

---

## Čo rieši

Programovanie robotov **Makeblock mBot2** sa na školách najčastejšie učí v blokovom editore mBlock. Pri tímovom IT projekte to však prináša tri veľké problémy:

1. Bloky sa nedajú rozumne verzovať v Gite (žiadne čitateľné diffy ani code review).
2. Bez fyzického robota doma sa nedá overiť logika programu.
3. Chyba v rozsahoch parametrov, delení nulou alebo stavovom automate sa odhalí až v laboratóriu, kde je málo času.

Tento KNIFE rieši, **ako vyvíjať softvér pre mBot2 profesionálnym spôsobom: v textovom MicroPythone s automatizovanými unit testami na PC**.

---

## Ako to rieši

Architektúra programu [mbot2/nerozlej.py](../../mbot2/nerozlej.py) striktne oddeľuje dve vrstvy v jednom samonosnom súbore (aby sa dal ľahko vložiť do mBlocku 5 bez riešenia viacerých modulov):

- **Vrstva čistej logiky (bez závislosti na hardvéri):** funkcie `obmedz()`, `platne_hodnoty()`, `faktor_rozjazdu()`, `faktor_brzdenia()`, `cielovy_vykon()`, `vykon_kolies()`, `odchylka_zrychlenia()` a trieda `Otrasy`.
- **Hardvérová vrstva a UI:** tenké wrappery okolo `cyberpi`, `mbot2` a `mbuild` + stavové obrazovky (`main()`, `jazda()`, `test_senzorov()`).

Pri spustení testov na PC testovací skript vloží do `sys.modules` falošné moduly (`cyberpi` s atribútom `IS_STUB = True`), importuje `nerozlej.py` a otestuje všetky hraničné prípady bez toho, aby mal pripojený robot.

---

## Ako to použiť

### 1. Štruktúra hlavného súboru (`nerozlej.py`)

```python
import cyberpi
import mbot2
import mbuild

# Čistá logika (žiadne volania cyberpi/mbot2/mbuild)
def faktor_brzdenia(vzdialenost_cm, brzdenie_cm):
    if vzdialenost_cm <= 8:
        return 0.0
    if brzdenie_cm <= 0:
        return 1.0
    return max(0.0, min(1.0, (vzdialenost_cm - 8) / brzdenie_cm))

# Ochrana proti spusteniu main() počas importu v PC testoch
if not getattr(cyberpi, "IS_STUB", False):
    main()
```

### 2. Mockovanie hardvéru v PC testoch (`test_nerozlej.py`)

```python
import sys, types

stub_cyberpi = types.SimpleNamespace(IS_STUB=True)
sys.modules["cyberpi"] = stub_cyberpi
sys.modules["mbot2"] = types.SimpleNamespace()
sys.modules["mbuild"] = types.SimpleNamespace()

import nerozlej  # importuje sa čisto na PC bez chyby ModuleNotFoundError
```

### 3. Spustenie testov na PC a nahratie na mBot2

```powershell
python -m unittest discover -s mbot2/test -v
```

Po prejdení testov:

1. Otvor **mBlock 5** (alebo webový `python.mblock.cc`), pripoj CyberPi cez USB-C.
2. Prepni režim z **Live** na **Upload** a prepni editor z **Bloky** na **Python**.
3. Skopíruj celý obsah `nerozlej.py`, vlož do editora a klikni **Nahrať (Upload)**.

---

## Detailný článok

V projekte **AutoLab (Nerozlej)** sme si autá zo SmartLabu nemohli brať domov, preto sme celý riadiaci softvér vyvinuli a otestovali na PC ešte pred prvou návštevou laboratória.

Vďaka **20 automatizovaným unit testom** v [mbot2/test/test_nerozlej.py](../../mbot2/test/test_nerozlej.py) sme ešte pred nasadením na hardvér vychytali niekoľko kritických detailov:

- **Rozsahy parametrov (`platne_hodnoty`):** Každý vstup z menu sa pred jazdou oreže do bezpečného intervalu (`Rychlost` 20–80 %, `Rozjazd` 0–3 s, `Brzdenie` 0–40 cm, `Zatacanie` 1–10).
- **Minimálny výkon (`MIN_VYKON = 15 %`):** Ak je kombinovaný faktor rozjazdu a brzdenia väčší než 0, výkon neklesne pod 15 %, inak by motory len bzučali a auto by sa pri dobrzďovaní zastavilo priskoro.
- **P-regulátor čiary (`vykon_kolies`):** Pri `Zatacanie = 5` a maximálnej odchýlke `100` sa vnútorné koleso presne zastaví a vonkajšie ide na dvojnásobok (orezané na 100 %). Testy overili symetriu pre kladnú aj zápornú odchýlku aj prepínač `SMER_CIARY = -1`.
- **Hrana stlačenia tlačidla (`stlacene` + `obnov_tlacidla`):** Zabraňuje tomu, aby podržanie tlačidla `B` pri núdzovom zastavení hneď odkliklo aj nasledujúcu obrazovku vyhodnotenia loptičky.
- **Bezpečnosť pri zapnutí:** Prvý príkaz v `main()` je `zastav()`, takže auto sa po zapnutí nikdy samo nerozbehne.

Keď sme potom prišli do SmartLabu, program po nahratí fungoval hneď na prvýkrát a v labe sme už len overili senzory a doladili parametre jázd.

---

## Tipy

- **Na displeji CyberPi píš text bez diakritiky:** Predídeš problémom s chýbajúcimi znakmi vo fonte MicroPythonu na CyberPi.
- **Nehádž všetko do `main()`:** Aj jednoduchý 10-riadkový výpočet v samostatnej funkcii sa dá ľahko otestovať na PC.
- **Režim Upload neprepíše firmvér CyberPi natrvalo:** Po odpojení kábla program beží samostatne z batérie a ďalší študent si ho v mBlocku kedykoľvek prepíše svojím programom.
- **Konštanty na ladenie daj na samý vrch súboru:** V labe tak zmeníš `SMER_CIARY`, `STOP_CM` alebo `MIN_VYKON` za 5 sekúnd bez hľadania v kóde.

---

## Hodnota

- **Vývoj nezávislý od laboratória:** Celý tím môže písať, recenzovať a testovať kód doma cez Git.
- **Rýchlejšie a istejšie testovanie na hardvéri:** 20 unit testov eliminuje logické chyby a delenia nulou ešte pred prvým zapnutím robota.
- **Čistá inžinierska prax:** Ukazuje prenos princípov softvérového inžinierstva (oddelenie vrstiev, mocking, unit testing) do embedded / robotického projektu.

---

## Zdroje

- [mbot2/nerozlej.py](../../mbot2/nerozlej.py) – kompletný MicroPython zdrojový kód
- [mbot2/test/test_nerozlej.py](../../mbot2/test/test_nerozlej.py) – sada 20 PC unit testov so stubom CyberPi
- [mbot2/README.md](../../mbot2/README.md) – postup nahrávania cez mBlock 5
- [Makeblock Education – Live vs. Upload mode](https://education.makeblock.com/?p=78174)
