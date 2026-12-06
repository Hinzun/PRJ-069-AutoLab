# Dokumentácia projektu Nerozlej podľa SDLC

Poradie fáz zodpovedá štruktúre finálnej prezentácie a sekcie Project Outcomes. Každá fáza má vlastnú stránku v [sdlc/](sdlc/README.md), mapovanie na 7Ds je v [7ds.md](7ds.md). Z týchto stránok bude tímová stránka projektu na GitHub Pages.

| Fáza | Čo tam patrí | Stav |
|---|---|---|
| [01 Business](sdlc/01-business.md) | problém, používateľ, hodnota, stakeholderi, biznisový obrázok | hypotéza, neoverená s učiteľom |
| [02 Top Level Architecture](sdlc/02-top-level-architecture.md) | hranica systému, príčinné väzby | hotové |
| [03 Solution Architecture](sdlc/03-solution-architecture.md) | CyberPi, senzory, motory, časti programu, nástroje | hotové, overí sa v labe |
| [04 Analysis](sdlc/04-analysis.md) | požiadavky, obmedzenia, rozhodnutia, riziká, rozpočet | hotové |
| [05 Design](sdlc/05-design.md) | stavy programu, výpočet výkonu, nádoba | program hotový; nádoba ☐ |
| [06 Implementation](sdlc/06-implementation.md) | program, model nádoby, fotky | program napísaný, na aute sa skúša; nádoba ☐ |
| [07 Testing & Verification](sdlc/07-testing.md) | testy na PC, akceptačné testy N1–N6, tabuľka kompromisu | testy na PC prechádzajú; N1–N6 ☐ |
| [08 Operation](sdlc/08-operation.md) | hra na hodine, bezpečnosť, návod a pracovný list | ťahák do labu hotový; návod a pracovný list v pracovnej verzii ([materialy/](materialy/)) |
| [09 Change Management](sdlc/09-change-management.md) | čo sme zmenili oproti plánu a prečo | zoznam nižšie |

Diagramy kreslíme v Enterprise Architect, každý vo svojom balíku `ST0XX` v triednom EA modeli. Sem dávame ich exporty (PNG).

## Možnosti projektu

- [Nerozlej](moznost-nerozlej.md): robot-čašník na mBot2 vezie loptičku po čiare; **pracovný výber od 16. 11. 2026**, program je v [mbot2/](../mbot2/)
- odložené možnosti (verzia s ESP32 a Brzdná výzva) sú v [archíve](../archiv/README.md)

## Cesta projektu a prezentácia

- [Stav projektu](stav-projektu.md): čo platí, aké sú možnosti a čo sa robí ďalej
- [Plán úloh](plan-uloh.md): čo spraví tím, čo Claude a návrhy rozšírení
- [Cesta projektu](cesta-projektu.md): čo sme skúšali, čo nevyšlo a prečo sme to zmenili
- [Čo zachytávať počas práce](zachytavanie-prace.md): pomôcka pre tím a prepis do denníka aktivít
- [Podklady k finálnej prezentácii](prezentacia.md): biznisový obrázok, aktuálny stav, plán vs. dodané
- [Vzory z minulých rokov](vzory-projektov.md): CarCharm, Dog-Fit a čo nám oproti nim chýba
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
| 3. 12. 2026 | nastavenia s najjemnejším krokom, opakovanie joysticku a posúvané menu; Brzdenie premenované na Brzdna draha, Zatacanie na Sila zatacania (rozsah 1 až 100); Vysledky pred Testom senzorov | hráč môže hľadať kompromis jemnejšie; nové názvy hovoria, čo nastavenie robí |
| 3. 12. 2026 | nové nastavenie Rychl. v zakr.: spomalenie podľa odchýlky od čiary | v zákrute loptičku vyhadzuje bočné zrýchlenie, doteraz išlo auto v zákrute rovnako rýchlo ako na rovinke |
| 3. 12. 2026 | bezpečnosť: najkratšia brzdná dráha rastie so štvorcom rýchlosti (pri 80 % je 35 cm), kolesá nikdy rýchlejšie než nastavená rýchlosť, zastavenie pri zaseknutí a pri chybe senzora vzdialenosti, motory stoja aj pri chybe programu, najnižšia rýchlosť je `MIN_VYKON`, bez čiary ide auto len pomaly | s jemnejšími nastaveniami sme prešli aj krajné prípady, v ktorých by auto mohlo naraziť alebo tlačiť do steny |
| 3. 12. 2026 | verzia 0.4: voliteľné spojenie s notebookom cez Wi-Fi (Samuel), aplikácia [mbot2/pc/](../mbot2/pc/README.md) | výsledky jázd sa zapisujú samé do tabuľky a CSV; pôvodne bola aplikácia v mobile mimo rozsahu, notebook auto neriadi, len posiela nastavenia a príkazy |
| 3. 12. 2026 | auto pri strate čiary zastaví po 1,5 s namiesto 0,5 s; na displeji A a B namiesto symbolov | zmena po prvých jazdách na aute; dôvod doplniť z labu |
