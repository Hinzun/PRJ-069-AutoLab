# Požiadavky predmetu

Čo predmet SMVIT (STHDF) od nás chce a ako vyzerali projekty z minulých rokov. Prevzaté z pôvodného [návrhu zadania](../archiv/esp32/navrh-zadania.md), kapitoly 2 a 3, stav z 29. 10. a 5. 11. 2026. Vzory formy dokumentácie sú vo [vzoroch projektov](vzory-projektov.md).

## Čo od nás predmet chce

Zdroje: stránka triedy [sthdf-2026.systemthinking.sk](https://sthdf-2026.systemthinking.sk/), [EA model](https://sthdf-2026.systemthinking.sk/en/sthdf/ea-model/), [K000119](https://knifes.systemthinking.sk/sk/knifes/K000119-klon-triedneho-repozitara/) a šablóny v našich repozitároch.

### Hodnotenie (podľa titulnej stránky triedy)

| Časť | Váha | Čo sa hodnotí |
|---|---|---|
| Priebežná práca | 75 % | príspevky KNIFE, systematická práca (priebežná evidencia aktivít a nápadov), zámer a kvalita projektu naprieč SDLC, zodpovednosť za spoločný výsledok, tímová spolupráca |
| Finálna prezentácia | 25 % | individuálny prínos, tímová spolupráca, dodané KNIFE |

**KNIFE sa hodnotí v oboch častiach. Každý z nás musí mať aspoň jeden vlastný.**

### Výstupy každého člena (vlastný repozitár, 7 sekcií)

1. About Me
2. Knowledge Contribution = **vlastný KNIFE článok**
3. Project Summary (schvaľuje cvičiaci)
4. Project Outcomes
5. Pitch (5–7 min)
6. Finálna prezentácia (10–12 min)
7. Reflexia

Repozitár sa odovzdáva ako odkaz, cvičiaci ho sám prenesie na stránku triedy.

### KNIFE nie je projektová dokumentácia

KNIFE je krátky znalostný článok typu „ako na to“ so štruktúrou:

- Rýchly návod
- Čo rieši
- Ako to rieši
- Ako to použiť
- Detailný článok
- Tipy
- Hodnota
- Zdroje

Projektová dokumentácia patrí inam: do sekcií 7Ds a SDLC v repozitári a do EA modelu. KNIFE môže z projektu čerpať, napr. „ako naprogramovať mBot2 v MicroPythone“.

### Projektová dokumentácia

- **SDLC / V-model:** šablóny Project Outcomes, finálnej prezentácie aj minuloročných slajdov majú rovnaké poradie fáz:
  1. Business
  2. Top Level Architecture
  3. Solution Architecture
  4. Analysis
  5. Design
  6. Implementation
  7. Testing & Verification
  8. Operation
  9. Change Management
- **7Ds:**
  - D1 Management: ciele, plán, rozhodnutia, riziká, **evidencia práce**
  - D2 Motivation: stakeholderi
  - D3 Analysis
  - D4 Design
  - D5 Implementation
  - D6 Testing
  - D7 Lessons Learned
- **EA model:** spoločný model `sthdf_parent.qea` v Gite. Každý študent má vlastný balík `ST0XX`, zmeny posiela cez Pull Request a konflikty sa riešia v LemonTree. Zadanie a termíny ešte oznámi cvičiaci.

### Pre cieľ E/D z toho vyplýva

Funkčné demo nestačí. Body prinesú:

- KNIFE každého člena
- priebežne vyplnený denník aktivít
- rozumne vyplnené kľúčové sekcie SDLC
- pár diagramov v EA

### Kontrola 3. 12. 2026

- **Notebook predmetu (PDF, 153 strán, do 6. týždňa)** neobsahuje zadanie, kritériá ani termíny prezentácií. Stránka „Projects Presentations“ má ešte minuloročné dátumy (8., 10. a 15. 12. 2025, sloty po 30 min).
- **Stránka triedy 2026/27** má len rozdelenie 75 % / 25 % (vyššie) a pokyn, že hotový výstup v 7 sekciách sa odovzdá ako odkaz na osobný repozitár. Stránka s podmienkami je nevyplnená šablóna („Rubriky v Private/assignments“), termíny chýbajú.
- **KNIFE s pokynmi pre triedu 2026/27 neexistuje** (katalóg KNIFE, stav 27. 11. 2026, asi 150 článkov). Jediný KNIFE pre triedu je K000119 o klonovaní repozitára. V notebooku je „KNIFES – 2026“ len bod programu prednášky z 28. 9. Pri písaní vlastného KNIFE sa hodí K000092 KNIFE User Guide v2; K000071 (7Ds) a K000074 (SDLC) vysvetľujú rámce predmetu.
- **Stránka študenta ST001** na webe triedy je vzor 7 sekcií, rovnaký ako šablóny v osobných repozitároch. Checklist: About Me vyplnené, KNIFE publikovaný, Project Summary schválené vyučujúcim, Project Outcomes s odkazmi na repozitár, video a demo („ak máš“), pitch 5–7 min, finálna prezentácia 10–12 min, reflexia. Ďalší KNIFE sa pridáva ako KC002, KC003. Project Summary hovorí „Do januára dodáme: prototyp, prezentáciu, dokumentáciu“. Termíny ani hodnotenie tam nie sú.
- **Šablóna finálnej prezentácie:** stav (čo funguje, čo nie), výstupy podľa SDLC, finálny produkt (screenshoty, demo, odkaz na repozitár), plán vs. dodané, 10–12 min + Q&A. Project Outcomes má rovnakú osnovu.
- **Šablóna pitchu:** problém, riešenie, hodnota, biznis model, tím, výzva; 5–7 min + 2–3 min Q&A, 3–5 slajdov a jedna ukážka.
- **Stupnica F až A z ročníka 2023/24** je na stránke ročníka 2025/26, na stránke 2026/27 už nie je, preto ju berieme len ako orientáciu. Zhruba: E = 3D objekt s technológiou SmartLabu a dokumentácia na GitHube (GitHub Pages); D = priebežná práca zapísaná podľa 7Ds, diagramy v EA alebo Draw.io, základy aspoň dvoch technológií SmartLabu; C = model v EA so 7Ds, generatívny alebo parametrický dizajn; B = práca s modelom cez git, tím aspoň 2, podrobný návod krok za krokom; A = vlastný model, taxonómia a ontológia, AI a digitálne dvojča.

## Čo robili tímy v minulých rokoch

**Showcase 2025/26** ([odkaz](https://sthdf-2025.systemthinking.sk/sk/class_sthdf_dashboard/class_sthdf_dashboard_2025-2026/class-sthdf/showcase/)) má 6 projektov, dva z nich sú prázdne šablóny. Dôvod výberu nie je uvedený. Vyplnené projekty mali prezentáciu ako dlhú stránku dokumentácie na webe triedy (`projects/PRJxxx/presentation/slides`), nie PowerPoint:

- **LED Piano Trainer (PRJ007):** fázy SDLC, diagramy v Mermaid, 3D tlačené diely, verzie MVP/Beta/Gold, video na YouTube, krátka reflexia
- **SmartClock (PRJ016):** hardvér, 3D tlačená krabička, diagramy z EA, postup inštalácie, fotky, možné vylepšenia
- **PixelPet (PRJ020):** sekcie 01 Business až 09 Change Management, tabuľka dielov s cenou, požiadavky FR, testy TC, návod na použitie
- **Nodyne (PRJ025):** stránka po slajdoch, testy s ladením parametrov, tabuľka výsledkov, zmeny v LemonTree, dve videá vrátane návodu

7Ds a reflexia sa v showcase objavujú zriedka.

### Staršie ročníky

Archív ([sthdf-archiv](https://agnicoli.org/_sub/prod/images/STHDF-Dashboarh/sthdf-archiv.html)) ukazuje, že typický projekt býval **jedno malé zariadenie s Arduinom a 3D tlačou** pre 2–3 ľudí, s EA modelom, 7Ds, prezentáciou a videom. Príklady:

- **Meteostanica:** 2019
- **Detektor pádu:** 2019
- **Robotická korytnačka so senzormi:** 2020. Najbližšie k nám: robot so senzormi, EA model 7Ds a video na YouTube.
- **Lampa reagujúca na pohyb:** 2020
- **Arduino mini konzola:** 2020
- **Motorizácia montáže teleskopu:** 2021
- **Miešač kariet:** 2022
- **Model volejbalového trenažéra:** 2022
- **Dávkovač nápojov:** 2022

Zo stránok projektov ročníka 2025/26 je približne 19 z 30 vyplnených a 11 sú prázdne šablóny (stav 5. 11. 2026). Inšpiráciou môžu byť napríklad LED Piano Trainer, SmartClock alebo PixelPet.
