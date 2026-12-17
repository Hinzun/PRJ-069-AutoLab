# Dokumentácia projektu Nerozlej podľa SDLC

Poradie fáz zodpovedá štruktúre finálnej prezentácie a sekcie Project Outcomes. Kto má ktorú fázu na starosti, rozdelíme, keď bude program na aute odladený.

| Fáza | Čo tam patrí | Stav |
|---|---|---|
| 01 Business | problém, používateľ, hodnota, stakeholderi | hotové: [Nerozlej](moznost-nerozlej.md#cieľová-skupina-a-prínos), [Roadmapa T5](cesta-a-roadmapa-12-tyzdnov.md#týždeň-5-hĺbková-biznisová-a-logistická-analýza--bod-zlyhania), [EA diagramy](ea-diagramy.md#1-business--motivation-stakeholderi-a-hodnota) |
| 02 Top Level Architecture | systémový pohľad: príčinné väzby, spätné väzby, hranica systému | hotové: [diagram príčinných väzieb](moznost-nerozlej.md#systémový-pohľad), [EA diagramy](ea-diagramy.md#2-top-level-architecture-systémová-hranica-a-spätné-väzby) |
| 03 Solution Architecture | CyberPi, senzory, motory a ich prepojenie, menu a jazda | hotové: [EA diagramy](ea-diagramy.md#3-solution-architecture-komponenty-a-nasadenie-mbot2) |
| 04 Analysis | požiadavky, rozhodnutia, riziká, rozpočet | hotové: [rozsah a riziká](moznost-nerozlej.md#rozsah), [rozhodnutia](stav-projektu.md#rozhodnutia), [EA Use Case](ea-diagramy.md#4-analysis-prípady-použitia-use-case-a-požiadavky) |
| 05 Design | nastavenia a ich rozsahy, priebeh jazdy, nádoba | hotové: [program na aute](moznost-nerozlej.md#program-na-aute), [EA stavový a sekvenčný diagram](ea-diagramy.md#5-design-stavový-automat-a-sekvencia-jazdy) |
| 06 Implementation | program, 3D nádoba, moduly a triedy | hotové: [mbot2/nerozlej.py](../mbot2/nerozlej.py) overené na mBot2, 3D nádoba vytlačená v SmartLabe, [EA diagram tried](ea-diagramy.md#6-implementation-štruktúra-modulov-a-tried-nerozlejpy) |
| 07 Testing & Verification | testy na PC, akceptačné testy N1–N6 | hotové: 20/20 PC unit testov + [N1–N6](moznost-nerozlej.md#akceptačné-testy) splnené v SmartLabe |
| 08 Operation | návod na obsluhu, bezpečnosť, ťahák do labu | hotové: [ťahák do labu](../mbot2/tahak-lab.md), [bezpečnosť](moznost-nerozlej.md#must) |
| 09 Change Management | čo sme zmenili oproti plánu a prečo | hotové: zoznam nižšie + [cesta projektu](cesta-projektu.md) |

Diagramy sú spracované podľa metodiky Enterprise Architect v [EA diagramoch](ea-diagramy.md) (vrátane rozdelenia na balíky `ST021`, `ST022`, `ST023`, `ST032` pre triedny EA model `sthdf_parent.qea`).

## Možnosti projektu

- [Nerozlej](moznost-nerozlej.md): robot-čašník na mBot2 vezie loptičku po čiare; **finálny výber (overené v SmartLabe)**, program je v [mbot2/](../mbot2/)
- odložené možnosti (verzia s ESP32 a Brzdná výzva) sú v [archíve](../archiv/README.md)

## Cesta projektu, EA diagramy, denník a prezentácia

- [12-týždňová Roadmapa a Cesta projektu](cesta-a-roadmapa-12-tyzdnov.md): detailná 12-týždňová cesta, dôvody zlyhania 3D tlače autodielov, pivot a scenár prezentácie
- [Stav projektu](stav-projektu.md): čo platí, aké sú možnosti a splnené kroky
- [Cesta projektu](cesta-projektu.md): chronologický záznam pokusov, zlyhaní, opráv a rozhodnutí
- [EA diagramy](ea-diagramy.md): architektonické, stavové, sekvenčné a doménové diagramy podľa SDLC a 7Ds
- [Denník aktivít](dennik-aktivit.md): tímový a individuálny priebeh práce pre všetkých 4 členov (pripravené do osobných repozitárov)
- **KNIFE články členov tímu:**
  - [ST021 – Branislav Bučko](knifes/ST021-Branislav-Bucko-testovanie-senzorov-mbot2.md): Testovanie a kalibrácia senzorov mBot2 v SmartLabe
  - [ST022 – Erik Dusík](knifes/ST022-Erik-Dusik-micropython-mbot2-pc-testy.md): MicroPython pre mBot2 a PC unit testy cez mocky
  - [ST023 – Adrián Fáber](knifes/ST023-Adrian-Faber-3d-tlac-nadstavby-mbot2.md): 3D tlač funkčnej nadstavby na mBot2 bez skrutiek
  - [ST032 – Samuel Roháč](knifes/ST032-Samuel-Rohac-fail-fast-biznis-analyza-pivot.md): Fail Fast, biznisová analýza a pivot projektu
- [Čo zachytávať počas práce](zachytavanie-prace.md): pomôcka pre tím a prepis do denníka aktivít
- [Podklady k finálnej prezentácii](prezentacia.md): biznisový obrázok, aktuálny stav, plán vs. dodané, štruktúra slajdov
- [Vzory z minulých rokov](vzory-projektov.md): CarCharm, Dog-Fit a porovnanie s naším stavom
- [Požiadavky predmetu](poziadavky-predmetu.md): hodnotenie, výstupy, SDLC, 7Ds a EA model

## Zmeny oproti plánu

| Dátum | Zmena | Prečo |
|---|---|---|
| 5. 11. 2026 | `trim` pôsobí na veľkosť PWM, nie priamo na hodnotu so znamienkom | pôvodný vzorec by pri cúvaní zhoršoval odchýlku a mohol otočiť smer pomalého kolesa |
| 5. 11. 2026 | senzor sa meria cez prerušenie, nie cez `pulseIn` | slučka nečaká ani tie 4 ms |
| 5. 11. 2026 | motory sa napájajú z lišty poľa, nie cez pin 5 V na ESP32 | dióda na doske nemusí zvládnuť prúd motorov |
| 5. 11. 2026 | doplnené pripojenie `nSLEEP` na DRV8833 | pôvodný návrh mylne uvádzal, že driver takýto pin nemá; bez neho by sa motory netočili |
| 5. 11. 2026 | bežný HC-SR04 na 5 V s deličom namiesto HC-SR04P | HC-SR04P sme v overených obchodoch nenašli |
| 5. 11. 2026 | harmonogram posunutý, prezentácia v januári 2027 | termín prezentácie, diely ešte neboli objednané |
| 5. 11. 2026 | cvičiaci odporučil použiť požičané mBot2 namiesto kúpy dielov | netreba zbytočne míňať vlastné peniaze; výber projektu je zatiaľ otvorený |
| 5. 11. 2026 | nákup dielov pozastavený | kým sa tím nerozhodne, či ostane pri ESP32, alebo prejde na mBot2 |
| 16. 11. 2026 | pracujeme na Nerozlej s požičaným mBot2 namiesto vlastného auta s ESP32 | netreba kupovať diely; cvičiaci nemá námietky, formálne potvrdenie tímom chýba |
| 16. 11. 2026 | Nerozlej má jednu nádobu namiesto 2 až 3 hĺbok | jadrom sú nastavenia jazdy, obtiažnosť dávajú parametre a trasa |
| 16. 11. 2026 | verzia s ESP32 a Brzdná výzva presunuté do [archívu](../archiv/README.md) | v hlavných priečinkoch ostáva len to, čo patrí k Nerozlej |
