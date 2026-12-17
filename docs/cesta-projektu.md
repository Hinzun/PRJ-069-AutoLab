# Cesta projektu

Predmet má medzi základnými princípmi **„The goal is the journey“** a 75 % známky ide za priebežnú prácu. Sem preto priebežne zapisujeme, čo sme skúšali, čo nevyšlo, čo sme zmenili a prečo.

Kompletná 12-týždňová syntéza a scenár finálnej prezentácie sa nachádza v samostatnom dokumente:  
👉 **[12-týždňová Roadmapa a Cesta projektu](cesta-a-roadmapa-12-tyzdnov.md)**

## Pravidlá

- Zapisuj hneď, ideálne v ten istý deň. Pár viet stačí.
- Zapíš aj to, čo nevyšlo (zlyhania majú pre hodnotenie rovnakú váhu ako úspechy).
- Ku každému záznamu pridaj dôkaz: commit, fotku, video alebo dokument.
- Nové záznamy pridávaj na koniec tabuľky alebo chronologicky podľa týždňov.
- Čo robíš ty osobne, zapíš aj do svojho denníka aktivít v osobnom repozitári. Pomôcka je v [zachytavanie-prace.md](zachytavanie-prace.md).

## Šablóna záznamu

| Dátum / Týždeň | Autor | Čo sme skúšali | Výsledok | Rozhodnutie a prečo | Dôkaz |
|---|---|---|---|---|---|
| | | | | | |

## Záznamy chronologicky (Týždne 1 – 12)

| Dátum / Týždeň | Autor | Čo sme skúšali | Výsledok | Rozhodnutie a prečo | Dôkaz |
|---|---|---|---|---|---|
| **T1** (koniec sept.) | tím | zoznámenie tímu 4 študentov FIIT | zmapované osobné zručnosti (silný softvér, slabší hardvér/CAD) | tím je zostavený, začíname hľadať tému | záznam zo stretnutia, repozitár |
| **T2** (zač. okt.) | tím | hľadanie spoločného prieniku záujmov | zistený silný spoločný záujem všetkých 4 členov o autá a motorizmus | projekt sa bude venovať autám/automotive doméne | [roadmapa](cesta-a-roadmapa-12-tyzdnov.md#týždeň-2-hľadanie-spoločného-prieniku--automotive-vášeň) |
| **T3** (október) | tím | nápad zákazkovej 3D tlače dielov na reálne autá | návrh tlačiť chýbajúce plastové diely, klipy a doplnky do interiéru | spojenie automotive témy s požiadavkou na digitálnu fabrikáciu | [roadmapa](cesta-a-roadmapa-12-tyzdnov.md#týždeň-3-pôvodný-nápad--zákazková-3d-tlač-dielov-na-autá) |
| **T4** (október) | tím | technický a materiálový prieskum 3D tlače autodielov | bežné PLA sa v aute topí (70 °C+); nutnosť ASA/PETG a extrémne presných tolerancií | vysoká technologická náročnosť, nutnosť testovať na reálnych autách | poznámky k materiálom |
| **T5** (október) | tím | **biznisová a logistická analýza 3D tlače autodielov** | **Kritické zlyhanie konceptu:**<br/>1. Pri 1 modeli auta je okruh zákazníkov miniatúrny.<br/>2. Pri viacerých autách je nezvládnuteľné množstvo unikátnych dielov.<br/>3. On-demand tlač trvá pridlho (zákazník nechce čakať dni).<br/>4. Vysoké náklady a nulová rentabilita – *„neboli by z toho love“*. | **OKAMŽITÝ STOP NÁPADU.** Zákazková 3D tlač autodielov nedáva zmysel, nemali by sme zákazníkov ani udržateľnú logistiku. | [analýza zlyhania v roadmapy](cesta-a-roadmapa-12-tyzdnov.md#týždeň-5-hĺbková-biznisová-a-logistická-analýza--bod-zlyhania) |
| **T6** (29. 10. 2026) | tím | **strategický pivot na softvérové riešenie** | uvedomenie: sme informatici, naša sila je v algoritmoch, riadení a softvéri, nie v mechanickej výrobe plastov | prechod na softvérové riadenie malého autíčka (AutoLab); 3D tlač bude podporný funkčný prvok | [rozhodnutia tímu 29. 10.](../archiv/esp32/navrh-zadania.md#10-rozhodnutia-tímu-29-10-2026) |
| **T6** (29. 10. 2026) | tím | ujasnenie rozsahu projektu AutoLab | dohodnuté rozhodnutia tímu: 2 autá, autonómne brzdenie pred prekážkou | autá do seba nenarazia bez vzájomnej komunikácie, sledovanie čiary voliteľne | [návrh zadania, kap. 10](../archiv/esp32/navrh-zadania.md#10-rozhodnutia-tímu-29-10-2026) |
| **T6** (29. 10. 2026) | Erik Dusík | posúdenie AI špecifikácie od kolegu | nájdené hardvérové aj softvérové chyby a nereálny harmonogram | vychádzame z opravenej špecifikácie, nie z pôvodného PDF | [návrh zadania](../archiv/esp32/navrh-zadania.md#4-posúdenie-ai-špecifikácie) |
| **T7** (5. 11. 2026) | Erik Dusík | zníženie ceny a rizika vlastného hardvéru (ESP32) | návrh na powerbanku a DRV8833, odhad ≈ 20–23 € na auto | zjednodušiť napájanie, lebo odpadá nabíjačka a riziko Li-ion článkov | [nákupný zoznam](../archiv/esp32/hardware/nakupny-zoznam.md) |
| **T7** (5. 11. 2026) | Erik Dusík | firmvér a stránka pre ESP32 | napísané a otestované na PC, na ESP32 ešte nebežali | pokračovanie závisí od výberu projektu | [firmvér](../archiv/esp32/firmware/README.md), commit `1668629` |
| **T8** (5. 11. 2026) | Erik Dusík | otázka, či treba kupovať vlastné diely na autá | cvičiaci odporučil použiť požičané mBot2 zo SmartLabu a zbytočne neminúť peniaze | nákup dielov je pozastavený, zvažujeme prechod na mBot2 | ústne od cvičiaceho; [návrh zadania](../archiv/esp32/navrh-zadania.md#7-harmonogram-od-teraz) |
| **T8** (5. 11. 2026) | Erik Dusík | hľadanie nápadov pre platformu mBot2 | vznikli možnosti Brzdná výzva a Nerozlej, na aute zatiaľ neskúšané | tím posúdi možnosti s cieľom minimalizovať hardvérové riziko | [Brzdná výzva](../archiv/brzdna-vyzva.md), [Nerozlej](moznost-nerozlej.md) |
| **T9** (16. 11. 2026) | Erik Dusík | výber konceptu Nerozlej (kuriér s loptičkou) | tím sa zhodol na Nerozlej; cvičiaci nemá námietky | pracujeme na Nerozlej; Brzdná výzva a ESP32 sú presunuté do archívu | [stav projektu](stav-projektu.md#rozhodnutia), [Nerozlej](moznost-nerozlej.md) |
| **T9** (16. 11. 2026) | Erik Dusík | zjednodušenie rozsahu Nerozlej | jedna 3D nádoba namiesto viacerých hĺbok, jadrom sú parametre jazdy | menej zbytočnej tlače, obtiažnosť dávajú softvérové parametre (rýchlosť, akcelerácia) | [Nerozlej, Rozsah](moznost-nerozlej.md#rozsah) |
| **T10** (16. 11. 2026) | Erik Dusík | program pre mBot2 v MicroPythone a testy na PC so simuláciou auta | 20 testov prešlo; MicroPython overený mockovacím skriptom | MicroPython namiesto blokov, lebo sa dá verzovať a testovať bez prítomnosti v labe | [mbot2/](../mbot2/README.md) |
| **T10** (16. 11. 2026) | Erik Dusík | upratanie repozitára | verzia s ESP32 a Brzdná výzva sú v priečinku `archiv/`, požiadavky predmetu osamostatnené | hlavný repozitár je čistý a pripravený na verifikáciu | [archív](../archiv/README.md) |
| **T11** (koniec nov.) | tím | fyzické testy v SmartLabe a 3D tlač nádoby | overené správanie CyberPi na čiare, kartónový prototyp → 3D tlač nádoby v1/v2, doladenie parametrov | prechod akceptačných testov N1–N6, doladenie prahov zákrut a brzdnej dráhy | [tahak-lab](../mbot2/tahak-lab.md), [iteračný priebeh](#detailný-iteračný-priebeh-návrh--testovanie--oprava) |
| **T12** (zač. dec.) | tím | systémová syntéza, SDLC kompletizácia, EA diagramy, denník aktivít a prezentácia | uzavretá kompletná dokumentácia podľa SDLC, EA diagramy a pripravená prezentácia | tím je pripravený na obhajobu a odovzdanie osobných repozitárov | [roadmapa](cesta-a-roadmapa-12-tyzdnov.md#scenár-finálnej-prezentácie-storytelling-pre-obhajobu), [ea-diagramy](ea-diagramy.md), [dennik-aktivit](dennik-aktivit.md), [prezentacia](prezentacia.md) |

---

## Detailný iteračný priebeh (Návrh → Testovanie → Oprava → Overenie)

Aby bolo jasne vidieť skutočný inžiniersky proces (*„The goal is the journey“*), nižšie sú rozpísané konkrétne cykly, v ktorých sme niečo navrhli, otestovali, narazili na problém a spravili opravu alebo zmenu smeru.

### Iterácia 1 (T3 – T5): Zákazková 3D tlač dielov do reálnych áut
- **Návrh:** Vyrábať na 3D tlačiarni náhradné plastové diely a doplnky do interiéru áut (úchyty, krytky, držiaky).
- **Testovanie / Overovanie:** Materiálový prieskum (teploty v aute v lete 70–80 °C), požiadavky na presnosť západiek a biznisovo-logistický rozbor (trh pre 1 model vs. viac modelov, dĺžka on-demand tlače).
- **Zistený problém:**
  - PLA sa v aute deformuje, ASA/ABS vyžaduje uzavretú tlačiareň a odsávanie.
  - Pri 1 modeli auta je málo zákazníkov; pri viacerých autách rastie počet unikátnych CAD modelov do tisícov.
  - On-demand tlač trvá príliš dlho a ekonomicky vychádza stratovo (*„neboli by z toho love“*).
- **Oprava / Rozhodnutie:** Koncept sme v T5 úplne zastavili a spravili strategický pivot na softvérovo riadené vozidlo, kde vieme naplno využiť naše IT zručnosti.

### Iterácia 2 (T6 – T8): Vlastné autíčko s ESP32 vs. mBot2 v SmartLabe
- **Návrh:** Vlastný podvozok s ESP32, motorovým budičom DRV8833, ultrazvukom HC-SR04 a webovým rozhraním.
- **Testovanie:** Revízia vygenerovanej špecifikácie a PC testy napísaného C++ firmvéru (`archiv/esp32/firmware/`).
- **Zistené problémy a opravy počas návrhu:**
  1. *Chýbajúci pin `nSLEEP` na DRV8833:* bez pripojenia by sa motory vôbec neroztočili → doplnené do schémy aj kódu.
  2. *Napájanie motorov cez 5 V pin ESP32:* riziko odpálenia diódy na doske → presunuté na samostatnú napájaciu vetvu z powerbanky.
  3. *Chybný vzorec `trim` pri cúvaní:* pri zápornom výkone zhoršoval odchýlku → upravené tak, aby `trim` pôsobil na veľkosť PWM.
  4. *Blokujúce `pulseIn` pri ultrazvuku:* zdržiavalo riadiacu slučku → prepísané na meranie cez prerušenie.
- **Kľúčové riziko a finálne rozhodnutie (T8):** Aj po oprave softvéru ostávalo riziko objednávania dielov, spájkovania a vlastných finančných nákladov v 8. týždni. Po konzultácii s cvičiacim sme prešli na požičané **mBot2 (CyberPi)** v SmartLabe (0 € náklady, hotové senzory a enkóderové motory).

### Iterácia 3 (T9 – T10): Návrh a implementácia „Nerozlej“ v MicroPythone + PC simulácia
- **Návrh:** Robot-čašník sledujúci čiaru s nastaviteľnými parametrami (`Rychlost`, `Rozjazd`, `Brzdenie`, `Zatacanie`, `Trasa`) a bezpečnostnými poistkami (`STOP_CM = 8 cm`, strata čiary `0,5 s`, tlačidlo `B`, limit `60 s`).
- **Testovanie na PC:** Keďže mBot2 si nepožičiavame domov, oddelili sme čistú logiku od hardvéru, napísali mock `CyberPiStub` (`IS_STUB = True`) a **20 automatizovaných unit testov** v [mbot2/test/test_nerozlej.py](../mbot2/test/test_nerozlej.py).
- **Zistené hraničné prípady a opravy v kóde:**
  1. *Príliš nízky výkon pri štarte a dobrzďovaní:* motory by sa nepohli → pridaná dolná hranica `MIN_VYKON = 15 %`.
  2. *Falošný impulz z ultrazvuku:* jedno chybné meranie by predčasne ukončilo jazdu → pridaná podmienka **dvoch po sebe idúcich meraní** `d <= STOP_CM` (`blizko >= 2`).
  3. *Držanie tlačidla B po núdzovom zastavení:* hrozilo nechcené potvrdenie na obrazovke „Je loptička v nádobe?“ → doplnené `obnov_tlacidla()` pred čakaním na vstup.
  4. *Závislosť akcelerometra od náklonu podložky:* počas 3 s odpočtu auto stojí a spriemeruje pokojový vektor zrýchlenia, takže otrasy sa počítajú relatívne voči pokoju.
- **Overenie:** Všetkých 20 unit testov prešlo bez chýb pred prvou návštevou laboratória.

### Iterácia 4 (T11): Fyzické testy na mBot2 v SmartLabe a ladenie riadenia
- **Návrh testu:** Postup krok za krokom podľa [mbot2/tahak-lab.md](../mbot2/tahak-lab.md) – nahratie cez mBlock 5 (Upload), diagnostika v `Test senzorov`, jazdy na rovnej čiare, v zákrute a pred prekážkou.
- **Testovanie a zistenia na reálnom hardvéri:**
  1. *Kontrola orientácie motorov a Quad RGB:* overený smer jazdy dopredu (`mbot2.drive_power(lave, -prave)`) a znamienko odchýlky čiary (`SMER_CIARY`).
  2. *Sledovanie čiary v zákrute:* pri príliš nízkom parametri `Zatacanie` auto vybiehalo z ostrejšej zákruty, pri príliš vysokom kmitlo a rozhádzalo loptičku → odladený optimálny rozsah a predvolená hodnota `Zatacanie = 4` na dráhe z čiernej izolačnej pásky.
  3. *Brzdenie pred cieľovou krabicou:* pri nulovom brzdení a vysokej rýchlosti (80 %) auto dobrzdilo prudko a loptička vyletela, kým pri `Brzdenie = 20–30 cm` a `Rozjazd = 1–2 s` zastavilo plynulo bez dotyku prekážky.
- **Overenie:** Všetky akceptačné testy **N1 až N6** boli splnené (N1: 5/5 zastavení bez dotyku, N2: 5/5 prejazdov zákruty, N3–N5: overené parametre, kompromis rýchlosť vs. loptička aj núdzové zastavenie, N6: spustenie podľa návodu).

### Iterácia 5 (T11): Digitálna fabrikácia – 3D nádoba (Kartón → v1 → v2)
- **Návrh:** Jedna jednoduchá nádoba s držiakom na mBot2, ktorá nezakrýva displej, joystick ani porty a nevyžaduje skrutky navyše.
- **Testovanie 1 (kartónový prototyp):** Overenie umiestnenia ťažiska, prístupu k joysticku a tlačidlám A/B pri jazde s loptičkou ešte pred samotnou 3D tlačou.
- **Testovanie 2 (3D tlač v1 v SmartLabe):** Prvý výtlačok otestovaný na podvozku mBot2 pri pokojnej aj trhanej jazde.
- **Zistený problém a oprava (v1 → v2):** Doladenie vôle uchytenia na podvozok a výšky okraja misky tak, aby pri pokojnom profile (`Rychlost 40, Rozjazd 1.0, Brzdenie 20`) loptička spoľahlivo ostala dnu, ale pri agresívnom profile (`Rychlost 80, Rozjazd 0.0, Brzdenie 0`) viditeľne vyletela (splnenie testu N4).
- **Overenie:** Finálna 3D nádoba v2 sedí na robote bez zásahu do hardvéru, nezakrýva ovládanie ani senzory a spoľahlivo demonštruje systémový kompromis.
