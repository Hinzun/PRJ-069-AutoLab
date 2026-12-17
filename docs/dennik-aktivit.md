# Denník aktivít tímu PRJ-069 (AutoLab – Nerozlej)

> **Účel:** Priebežná evidencia aktivít (D1 Management) podľa šablóny z [zachytavanie-prace.md](zachytavanie-prace.md).  
> Každý člen tímu si svoju časť prenesie priamo do **denníka aktivít vo svojom osobnom repozitári** (`ST021`, `ST022`, `ST023`, `ST032`).

---

## 1. Spoločný tímový prehľad (Týždne 1 – 12)

| Týždeň / Obdobie | Aktivita tímu | Výsledok / Výstup |
|---|---|---|
| **T1** (koniec sept. 2026) | Zostavenie tímu, predstavenie zručností a očakávaní | Zmapované IT kompetencie (silný softvér, slabší mechanický CAD) |
| **T2** (zač. okt. 2026) | Tímový brainstorming, hľadanie spoločnej témy | Zjednotenie na automobilovej doméne (autá, pohon, technika) |
| **T3** (október 2026) | Návrh pôvodného konceptu: zákazková 3D tlač dielov do áut | Prvotný zámer digitálnej fabrikácie pre automotive |
| **T4** (október 2026) | Technický a materiálový prieskum (PLA vs. PETG/ASA, teploty v aute, tolerancie) | Zistená nevhodnosť PLA a vysoká náročnosť presných západiek |
| **T5** (október 2026) | Biznisová a logistická analýza 3D tlače autodielov | **STOP pôvodnému nápadu:** úzky trh pri 1 modeli, tisíce dielov pri viacerých, pomalá on-demand tlač, nulový zisk |
| **T6** (29. 10. 2026) | **Strategický pivot:** prechod na softvérové riadenie malého autíčka (AutoLab) | [Rozhodnutia tímu 29. 10.](../archiv/esp32/navrh-zadania.md#10-rozhodnutia-tímu-29-10-2026) |
| **T7** (5. 11. 2026) | Návrh vlastného auta s ESP32 + DRV8833, napísanie firmvéru a PC testov | [ESP32 firmvér](../archiv/esp32/firmware/README.md), [nákupný zoznam](../archiv/esp32/hardware/nakupny-zoznam.md) |
| **T8** (5. 11. 2026) | Konzultácia s cvičiacim, rozhodnutie o využití požičaných mBot2 v SmartLabe | Rozpočet 0 €, pozastavenie nákupu dielov, návrh možností Brzdná výzva a Nerozlej |
| **T9** (16. 11. 2026) | Výber finálneho konceptu **Nerozlej**, zjednodušenie rozsahu na 1 nádobu | [moznost-nerozlej.md](moznost-nerozlej.md), archív starých možností v [archiv/](../archiv/README.md) |
| **T10** (16. 11. 2026) | Implementácia `nerozlej.py` v MicroPythone, PC simulátor a 20 unit testov | [mbot2/nerozlej.py](../mbot2/nerozlej.py), [mbot2/test/test_nerozlej.py](../mbot2/test/test_nerozlej.py) |
| **T11** (koniec nov. 2026) | Fyzické testy v SmartLabe (kartónový prototyp → 3D nádoba v1/v2 → ladenie kódu → N1–N6) | Funkčné auto, vytlačená nádoba, splnené testy N1–N6 |
| **T12** (dec. 2026) | Kompletizácia SDLC, EA diagramy, denníky aktivít, podklady k prezentácii | [ea-diagramy.md](ea-diagramy.md), [prezentacia.md](prezentacia.md), [cesta-a-roadmapa-12-tyzdnov.md](cesta-a-roadmapa-12-tyzdnov.md) |

---

## 2. Individuálne denníky aktivít (na prepis do osobných repozitárov)

### Branislav Bučko (`ST021`) – Analýza, testovanie v labe a akceptačné testy

| Dátum | Čo si spravil | Výstup |
|---|---|---|
| T1–T2 (sept.–okt. 2026) | Účasť na formovaní tímu a výbere automotive témy projektu | [cesta-projektu.md](cesta-projektu.md) |
| T3–T5 (október 2026) | Prieskum požiadaviek a rizík zákazkovej 3D tlače autodielov, podiel na rozhodnutí zastaviť nerentabilný koncept | [roadmapa T5](cesta-a-roadmapa-12-tyzdnov.md#týždeň-5-hĺbková-biznisová-a-logistická-analýza--bod-zlyhania) |
| 29. 10. 2026 | Účasť na pivote na softvérovo riadené autíčko a zadefinovaní rozsahu AutoLab | [rozhodnutia 29. 10.](../archiv/esp32/navrh-zadania.md#10-rozhodnutia-tímu-29-10-2026) |
| T9 (16. 11. 2026) | Spolupráca na definícii požiadaviek Must/Should a akceptačných kritérií N1–N6 pre Nerozlej | [moznost-nerozlej.md](moznost-nerozlej.md#akceptačné-testy) |
| T11 (koniec nov. 2026) | Príprava testovacej dráhy v SmartLabe (čierna páska, prekážka), vykonanie diagnostiky senzorov a testov 1–10 podľa ťaháku | [mbot2/tahak-lab.md](../mbot2/tahak-lab.md) |
| T11 (koniec nov. 2026) | Verifikácia opráv po prvom teste (zastavenie pred prekážkou, strata čiary, tlačidlo B) a kompletné overenie N1–N6 | [akceptačné testy N1–N6](moznost-nerozlej.md#akceptačné-testy) |
| T12 (dec. 2026) | Spracovanie Use Case pohľadu a sledovateľnosti testov (D3 Analysis / D6 Testing) pre EA balík `ST021` | [ea-diagramy.md](ea-diagramy.md#4-analysis-prípady-použitia-use-case-a-požiadavky) |

### Erik Dusík (`ST022`) – Softvérová architektúra, MicroPython, PC testy a SDLC

| Dátum | Čo si spravil | Výstup |
|---|---|---|
| T1–T5 (sept.–okt. 2026) | Formovanie tímu, analýza prvotného konceptu 3D tlače autodielov a technické vyhodnotenie slepej uličky | [cesta-projektu.md](cesta-projektu.md) |
| 29. 10. 2026 | Revízia AI špecifikácie ESP32, odhalenie hardvérových chýb (`nSLEEP`, napájanie motorov) a prepis zadania | [archiv/esp32/navrh-zadania.md](../archiv/esp32/navrh-zadania.md) |
| 5. 11. 2026 | Implementácia a PC testovanie ESP32 firmvéru a webového rozhrania, oprava `trim` pri cúvaní a merania cez prerušenie | [archiv/esp32/firmware/](../archiv/esp32/firmware/README.md) |
| 5. 11. 2026 | Konzultácia s cvičiacim o požičaných mBot2 v SmartLabe, návrh alternatív Brzdná výzva a Nerozlej | [cesta-projektu.md](cesta-projektu.md) |
| 16. 11. 2026 | Implementácia programu `nerozlej.py` v MicroPythone, tvorba CyberPi mocku, 20 unit testov na PC a upratanie repozitára | [mbot2/nerozlej.py](../mbot2/nerozlej.py), [mbot2/test/test_nerozlej.py](../mbot2/test/test_nerozlej.py) |
| T11 (koniec nov. 2026) | Nahratie kódu na mBot2 v SmartLabe, doladenie konštánt po prvých jazdách (smer korekcie čiary, brzdná zóna, plynulosť rozjazdu) | [mbot2/nerozlej.py](../mbot2/nerozlej.py), [stav-projektu.md](stav-projektu.md) |
| T12 (dec. 2026) | Kompletizácia SDLC dokumentácie a EA diagramov (Solution Architecture, stavový automat, sekvencia, triedy) pre balík `ST022` | [ea-diagramy.md](ea-diagramy.md#3-solution-architecture-komponenty-a-nasadenie-mbot2), [docs/README.md](README.md) |

### Adrián Fáber (`ST023`) – Digitálna fabrikácia, 3D nádoba a systémové väzby

| Dátum | Čo si spravil | Výstup |
|---|---|---|
| T1–T2 (sept.–okt. 2026) | Účasť na zostavení tímu a výbere automobilovej témy | [cesta-projektu.md](cesta-projektu.md) |
| T3–T4 (október 2026) | Materiálový a technologický prieskum 3D tlače do auta (PLA mäkne pri 70 °C, nutnosť ASA/PETG, tolerancie západiek) | [roadmapa T4](cesta-a-roadmapa-12-tyzdnov.md#týždeň-4-technický-prieskum-a-počiatočné-modelovanie) |
| T5–T6 (okt. 2026) | Spolurozhodnutie o ukončení 3D tlače autodielov a presune 3D tlače do roly funkčnej nadstavby pre robota | [cesta-projektu.md](cesta-projektu.md) |
| T9 (nov. 2026) | Návrh konceptu jednej optimalizovanej nádoby na loptičku (bez zakrytia displeja, joysticku a senzorov mBot2) | [moznost-nerozlej.md](moznost-nerozlej.md#must) |
| T11 (koniec nov. 2026) | Meranie rozmerov podvozku mBot2 v SmartLabe, test kartónového podnosu, CAD návrh a tlač 3D nádoby v1 → úprava výšky okraja a uchytenia → finálna 3D nádoba v2 | [cesta-projektu.md](cesta-projektu.md#detailný-iteračný-priebeh-návrh--testovanie--oprava) |
| T12 (dec. 2026) | Dopracovanie systémových väzieb a hranice systému (02 Top Level Architecture / Causal Loop) pre EA balík `ST023` | [ea-diagramy.md](ea-diagramy.md#2-top-level-architecture-systémová-hranica-a-spätné-väzby) |

### Samuel Roháč (`ST032`) – Biznisová analýza, telemetria, roadmapa a prezentácia

| Dátum | Čo si spravil | Výstup |
|---|---|---|
| T1–T2 (sept.–okt. 2026) | Účasť na zoznámení tímu a zjednotení na automotive smere | [cesta-projektu.md](cesta-projektu.md) |
| T5 (október 2026) | Biznisová a ekonomická analýza 3D tlače autodielov (veľkosť trhu, logistika on-demand vs. sklad, nulová návratnosť) | [roadmapa T5](cesta-a-roadmapa-12-tyzdnov.md#týždeň-5-hĺbková-biznisová-a-logistická-analýza--bod-zlyhania) |
| T6–T9 (okt.–nov. 2026) | Predefinovanie cieľovej skupiny a hodnoty projektu Nerozlej (učitelia, študenti, intralogistický trade-off) | [prezentacia.md](prezentacia.md#1-biznisový-obrázok-a-príbeh-projektu) |
| T11 (koniec nov. 2026) | Meranie a vyhodnocovanie jázd v SmartLabe (porovnanie pokojného vs. trhaného profilu: čas, priemerné otrasy, špička, pád loptičky) | [cesta-projektu.md](cesta-projektu.md#detailný-iteračný-priebeh-návrh--testovanie--oprava) |
| T12 (dec. 2026) | Spracovanie 12-týždňovej roadmapy, storytellingu pre 10–12 min prezentáciu, pitchu a EA Business/Motivation pohľadu pre balík `ST032` | [cesta-a-roadmapa-12-tyzdnov.md](cesta-a-roadmapa-12-tyzdnov.md), [prezentacia.md](prezentacia.md), [ea-diagramy.md](ea-diagramy.md#1-business--motivation-stakeholderi-a-hodnota) |

