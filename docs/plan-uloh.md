# Plán úloh do odovzdania

> **Stav:** 3. 12. 2026. Návrh rozdelenia práce medzi tím a Claude. Rozšírenia sú len návrhy, pridávame ich až po splnení *Must* z [Nerozlej](moznost-nerozlej.md#rozsah) a po súhlase tímu.

Čo predmet chce, je v [požiadavkách predmetu](poziadavky-predmetu.md). Povinné je 7 sekcií v osobnom repozitári každého člena a aspoň jeden KNIFE na osobu. Ostatné body prinesie kvalita a úplnosť projektu.

## Ako čítať rozšírenia

| Značka | Význam |
|---|---|
| **A** | prínosné a jednoduché |
| **B** | prínosné a zložité |
| **C** | málo prínosné, ale jednoduché |
| **D** | málo prínosné a zložité |

## Čo spraví Claude (tím dodá podklady)

| # | Úloha | Stav | Rozšírenia |
|---|---|---|---|
| C1 | oprava programu podľa výsledkov z labu, testy na PC | čaká na lab | **A** v Teste senzorov ukázať čísla, ktoré treba v labe odčítať · **B** výpis jázd do PC (hotové vo verzii 0.4: aplikácia na notebooku ukladá CSV) · **C** krajšie texty na displeji · **D** automatické spomalenie podľa otrasov (mimo rozsahu) |
| C2 | 3D model nádoby s držiakom v OpenSCAD; ak použijeme hotový tanierik, len držiak | čaká na rozmery auta, loptičky a tanierika | **A** parametrický model (hĺbka a priemer ako čísla) · **A** obrázky modelu do dokumentácie · **D** viac nádob s rôznou hĺbkou |
| C3 | dokumentácia podľa [SDLC](sdlc/README.md) | kostra hotová 3. 12. 2026 | **A** diagramy v Mermaid (hotové) · **A** plán vs. dodané a zoznam zmien · **B** tímová stránka projektu na GitHub Pages · **C** anglická verzia |
| C4 | mapovanie na [7Ds](7ds.md) | hotové 3. 12. 2026 | **A** D7 Lessons Learned po labe · **C** samostatná stránka pre každú oblasť |
| C5 | návod na použitie a pracovný list pre učiteľa (*Must*) | TODO | **A** verzia na tlač (PDF), použije sa aj v teste N6 · **C** kartička s ovládaním na stôl |
| C6 | spracovanie meraní: protokol N1–N7, tabuľka kompromisu, graf z CSV | čaká na merania | **A** graf rýchlosť × čas × pád loptičky · **B** porovnanie nameraných jázd s diagramom príčinných väzieb |
| C7 | kostry osobných výstupov: Project Outcomes, finálna prezentácia, pitch, otázky na reflexiu | TODO | **A** prezentácia ako webová stránka · **C** export do PDF |
| C8 | koncepty KNIFE pre 4 ľudí | témy si tím vyberie neskôr | **A** ku každému príklad alebo obrázok z projektu · **C** anglické verzie |
| C9 | prehľad pre denník aktivít z git logu a cesty projektu | TODO | **C** súhrn za každý týždeň |
| C10 | podklady pre diagramy v EA: ktoré prvky a väzby nakresliť | TODO | **B** import modelu do EA cez XMI (riskantné pre triedny model) |
| C11 | priebežne [stav projektu](stav-projektu.md) a [cesta projektu](cesta-projektu.md) | priebežne | |

## Čo spraví tím

| # | Úloha | Kto | Rozšírenia |
|---|---|---|---|
| T1 | návštevy labu podľa [ťaháku](../mbot2/tahak-lab.md), výsledky a fotky poslať Claudovi | TODO | **A** každé zlyhanie natočiť na mobil |
| T2 | merania: akceptačné testy N1–N7, testy spojenia W1–W4 a 3 rýchlosti × 3 jazdy ([07 Testing](sdlc/07-testing.md)) | TODO | **B** viac jázd a viac hráčov, porovnanie stratégií |
| T3 | 3D tlač v SmartLabe: rozmery auta, kartónový model, tlač, fotky, nastavenia tlače; prípadne hotový tanierik a jeho rozmery | TODO | **A** dve verzie nádoby s fotkami · **A** druhá technológia SmartLabu, napr. laserom vyrezaná tabuľka štartu a cieľa (laser smieme použiť) · **D** zložitý držiak s pružením |
| T4 | trasa z izolačnej pásky: rovná a so zákrutou (*Should*) | TODO | **C** viac trás s rôznou obtiažnosťou |
| T5 | diagramy v triednom EA modeli, každý vo svojom balíku ST0XX | TODO | **A** diagram príčinných väzieb v EA (asi 30 min) · **B** viac diagramov podľa 7Ds · **D** LemonTree a digitálne dvojča |
| T6 | vlastný KNIFE: vybrať tému, upraviť koncept, zverejniť v osobnom repozitári, vedieť ho vysvetliť | každý | **A** uviesť, že sme použili AI |
| T7 | osobné repozitáre: About Me, Project Summary (schvaľuje cvičiaci), denník aktivít, reflexia | každý | |
| T8 | video a fotky | TODO | **A** krátke video jazdy · **A** video návod · **C** nahrať na YouTube · **D** zostrihané promo video |
| T9 | test N6 s človekom mimo tímu, ideálne s učiteľom alebo stredoškolákom | TODO | **B** krátka spätná väzba od skutočného učiteľa |
| T10 | tímové rozhodnutia: formálne potvrdiť Nerozlej, rozdeliť úlohy a témy KNIFE, otázky pre cvičiaceho | tím | |
| T11 | prezentácia a Q&A, auto si požičiame | tím | **A** živé demo, auto vyskúša cvičiaci |

## Ak stihneme len päť rozšírení

1. živé demo na prezentácii
2. graf kompromisu z meraní
3. video jazdy a videá zlyhaní
4. diagramy v Mermaid a diagram príčinných väzieb v EA
5. dve verzie nádoby s fotkami a parametrický model

## Otázky pre cvičiaceho

1. Kedy sú finálne prezentácie a pitch? Je pitch samostatný termín?
2. Kde sú rubriky („Private/assignments“) a platí ešte stupnica F až A?
3. Má mať tím spoločnú stránku projektu na webe triedy, alebo stačia osobné repozitáre a tímový repozitár?
4. Vyžaduje sa tento rok EA model so 7Ds a digitálne dvojča?
