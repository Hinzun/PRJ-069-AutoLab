# Stav projektu

> **Posledná aktualizácia:** 16. 12. 2026. Tento dokument je prvé miesto, kde zistíš, čo platí a čo sa robí ďalej. Po každom rozhodnutí ho aktualizuj.

## Čo práve platí

- **Finálny projekt je [Nerozlej](moznost-nerozlej.md).** Tím ho potvrdil, implementoval a úspešne overil na fyzickom robote mBot2 v SmartLabe. Brzdná výzva a verzia s ESP32 ostávajú v [archíve](../archiv/README.md).
- **Program pre auto je hotový a overený** v [mbot2/nerozlej.py](../mbot2/nerozlej.py) — prešiel 20 unit testami na PC aj fyzickými akceptačnými testami N1–N6 v SmartLabe.
- **3D tlačená nádoba s držiakom je hotová** a otestovaná na podvozku mBot2 (tlačená v SmartLabe za pár centov, nezakrýva displej, joystick ani senzory).
- **Autá si domov nepožičiavame.** Všetky fyzické jazdy, kalibrácia senzorov a ladenie prebehli priamo v SmartLabe FIIT STU.
- **Nákup dielov nebol potrebný.** Celkové náklady na hardvér ostali na 0 € (okrem pár centov za filament na nádobu).
- **Finálna prezentácia** bude v januári 2027, presný dátum ešte potvrdí cvičiaci. Podľa cvičiaceho zrejme nebude v PowerPointe; kompletné [podklady](prezentacia.md), [EA diagramy](ea-diagramy.md) aj [denník aktivít](dennik-aktivit.md) sú pripravené.

## Možnosti

| Možnosť | Auto | Stav |
|---|---|---|
| [Nerozlej](moznost-nerozlej.md) | požičaný mBot2 | **finálny výber**, program aj 3D nádoba overené v SmartLabe (N1–N6 splnené) |
| [AutoLab s ESP32](../archiv/esp32/navrh-zadania.md) | vlastné, treba kúpiť diely | odložené (archivované); firmvér a stránka sú napísané, na hardvéri neoverené |
| [Brzdná výzva](../archiv/brzdna-vyzva.md) | požičaný mBot2 | odložené (archivované) |

### Prečo Nerozlej

- **Oproti ESP32:** použijeme požičané mBot2, takže netreba kupovať diely ani zapájať hardvér.
- **Oproti Brzdnej výzve:** výsledok je hneď vidieť, lebo loptička sa buď udrží, alebo spadne.
- **Pre systémové myslenie:** hráč hľadá kompromis medzi rýchlosťou a plynulosťou, čo sa dá ukázať na diagrame príčinných väzieb aj na nameraných jazdách.

## Čo overiť na autách

Zoznamy obsahu balenia sa v obchodoch líšia, preto to treba skontrolovať priamo na autách v SmartLabe.

| Čo | Stav |
|---|---|
| počet áut | v SmartLabe ich je približne 20 (Erik ich videl osobne) |
| požičanie domov | nie, chodíme do labu občas |
| smieme nahrať vlastný program do áut | áno, prepísanie programu v aute nevadí |
| notebook s mBlockom 5 a kábel USB-C | kábel máme, mBlock 5 je zadarmo |
| senzor čiary (Quad RGB) a ultrazvukový senzor na aute | overené v SmartLabe, oba senzory fungujú na porte 1 |
| akcelerometer, displej a joystick na CyberPi | overené v SmartLabe, menu aj meranie otrasov fungujú |
| dá sa na auto pripevniť vlastný diel bez nákupu skrutiek | overené, 3D držiak sedí na podvozok bez zásahu do auta |
| tlač v SmartLabe | overené, nádoba s držiakom vytlačená |
| loptička a izolačná páska z domu alebo z laboratória | overené, dráha z čiernej izolačnej pásky + loptička |

## Priebeh a splnené kroky

| # | Krok | Kto | Stav |
|---|---|---|---|
| 1 | napísať program pre auto a testy na PC | Erik | hotové (20/20 unit testov) |
| 2 | prvá návšteva v labe podľa [ťaháku](../mbot2/tahak-lab.md), s kartónovým podnosom | tím (Branislav, Erik, Adrián, Samuel) | hotové |
| 3 | opraviť a doladiť program podľa výsledkov návštevy | Erik | hotové |
| 4 | navrhnúť, vytlačiť a doladiť 3D nádobu s držiakom | Adrián | hotové (iterácia v1 → v2) |
| 5 | akceptačné testy N1 až N6 z [Nerozlej](moznost-nerozlej.md#akceptačné-testy) | Branislav, tím | hotové (všetky N1–N6 splnené) |
| 6 | návod na obsluhu a [ťahák do labu](../mbot2/tahak-lab.md) | tím | hotové |
| 7 | SDLC dokumentácia, [EA diagramy](ea-diagramy.md) a [denník aktivít](dennik-aktivit.md) | tím | hotové |
| 8 | podklady k [prezentácii](prezentacia.md) a [12-týždňová roadmapa](cesta-a-roadmapa-12-tyzdnov.md) | Samuel, tím | hotové (pripravené na január 2027) |
| 9 | vlastné KNIFE články pripravené v [docs/knifes/](knifes/) (preniesť do osobných repozitárov) | každý člen samostatne | články hotové, ostáva skopírovať do osobných repo |

## Rozhodnutia

Súvisiace zmeny zapíš aj do [cesty projektu](cesta-projektu.md).

| Dátum | Rozhodnutie | Kto | Prečo |
|---|---|---|---|
| 16. 11. 2026 | pracujeme na Nerozlej, ostatné možnosti sú odložené | Erik, cvičiaci nemá námietky | netreba kupovať diely a výsledok je hneď vidieť; formálne potvrdenie tímom ešte chýba |
| 16. 11. 2026 | program v MicroPythone, nie v blokoch | Erik | textový súbor sa dá verzovať a testovať na PC, nahratie neprepíše firmvér CyberPi |
| 16. 11. 2026 | jedna nádoba namiesto 2 až 3 hĺbok | Erik | jadrom projektu sú nastavenia jazdy, obtiažnosť dávajú parametre a trasa |
| 16. 11. 2026 | doplnky len po splnení Must | Erik | je 10. týždeň, prednosť má funkčná hlavná myšlienka |
