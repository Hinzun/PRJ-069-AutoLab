# KNIFE: Ako systematicky otestovať a odkalibrovať senzory mBot2 v SmartLabe

> **Autor:** Branislav Bučko (`ST021`)  
> **Tím / Projekt:** PRJ-069 AutoLab (Nerozlej)  
> **Typ dokumentu:** KNIFE – Knowledge Contribution (pripravené na prekopírovanie do osobného repozitára `ST021`)

---

## Rýchly návod

1. Ešte doma si priprav testovaciu tabuľku (10 krátkych krokov) a zober USB-C kábel, čiernu izolačnú pásku, krabicu a meter.
2. V programe pre mBot2 maj samostatný režim **Test senzorov**, ktorý na displeji CyberPi v reálnom čase vypisuje `Ciara`, `Stav`, `Vzdial`, `Otras` a `Bateria`.
3. Pred prvou ostrou jazdou otestuj každý senzor samostatne rukou (čiara → ultrazvuk → 1 s test motorov → jazda rovno → jazda po čiare).
4. Ak auto uteká od čiary namiesto na ňu, nemeň logiku regulátora — stačí prepnúť jednu konštantu (`SMER_CIARY = -1`).
5. Až po prechode základnej diagnostiky spúšťaj akceptačné testy (zastavenie 5/5, zákruta, núdzové zastavenie).

---

## Čo rieši

V laboratóriách ako SmartLab si roboty **mBot2** študenti nemôžu požičať domov a čas na fyzické testovanie je obmedzený (často len 45–60 minút). Bez pripraveného testovacieho postupu tím strávi väčšinu času hádaním, či je chyba v kóde, v opačne zapojenom motore, v zlej kalibrácii senzora čiary alebo v slabej batérii. Tento návod rieši, **ako za 30–45 minút spoľahlivo overiť hardvér, odkalibrovať senzory a izolovať chyby**.

---

## Ako to rieši

Namiesto okamžitého spúšťania celej autonómnej jazdy rozdeľuje overenie do **troch oddelených vrstiev**:

1. **Statická diagnostika (`Test senzorov`):** Overí surové hodnoty senzorov bez pohybu auta (Quad RGB nad čiarou a mimo nej, ultrazvuk na 10/20/50 cm, akcelerometer a stav batérie).
2. **Izolovaný test pohonov a priamej jazdy:** Krátka 1-sekundová jazda dopredu overí orientáciu motorov (na mBot2 je pravý motor otočený, preto dopredu znamená `drive_power(L, -P)`), potom nasleduje režim `Trasa = Rovno` bez vplyvu senzora čiary.
3. **Akceptačné testy v plnom režime (`N1–N6`):** Overenie sledovania čiary v zákrute, vplyvu parametrov a bezpečnostných poistiek (tlačidlo B, zdvihnutie z čiary, zastavenie pred stenou).

---

## Ako to použiť

### 1. Priprav si diagnostickú obrazovku priamo v CyberPi

V programe `nerozlej.py` máme položku menu `Test senzorov`, ktorá každých 0,2 s vypisuje:

- `Ciara:` odchýlka od čiary (`-100` až `+100`) cez `mbuild.quad_rgb_sensor.get_offset_track(1)`
- `Stav:` bitová maska senzorov (`0` mimo čiary) cez `mbuild.quad_rgb_sensor.get_line_sta("all", 1)`
- `Vzdial:` vzdialenosť v cm cez `mbuild.ultrasonic2.get(1)`
- `Otras:` odchýlka zrýchlenia voči pokoju
- `Bateria:` nabitie batérie v podvozku (`cyberpi.get_extra_battery()`)

### 2. Postupuj podľa 10-bodového checklistu (30 minút)

| Krok | Čo spraviť                                                                         | Čo overuješ                                                                  |
| ---- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| 1–2  | Nahrať kód cez mBlock 5 (Upload) a preklikať menu                                  | Displej, joystick, tlačidlá A/B                                              |
| 3    | Pomaly posúvať auto rukou naprieč čiernou páskou                                   | Nad čiarou `Ciara ≈ 0`, vľavo/vpravo opačné znamienko, mimo čiary `Stav = 0` |
| 4    | Priložiť ruku na 10, 20 a 50 cm pred ultrazvuk                                     | Presnosť `Vzdial` voči metru                                                 |
| 5    | Stlačiť `A` v teste senzorov (1 s jazda pri výkone 30 %)                           | Auto ide rovno dopredu, nie dozadu ani do kruhu                              |
| 6    | Nastaviť `Trasa = Rovno`, jazda ku krabici                                         | Spoľahlivé brzdenie a zastavenie pri `STOP_CM = 8 cm`                        |
| 7    | Nastaviť `Trasa = Ciara`, jazda po páske                                           | Funkčnosť P-regulátora a smer `SMER_CIARY`                                   |
| 8–9  | Porovnať pokojný (`R30, Rozjazd 2.0, Brzdenie 30`) a trhaný profil (`R80, 0.0, 0`) | Či otrasy a stabilita nákladu reálne reagujú na nastavenia                   |
| 10   | Postupne znižovať rýchlosť od 30 % dole                                            | Zistenie `MIN_VYKON` (u nás 15 %), pri ktorom sa motory ešte pohnú           |

---

## Detailný článok

Pri fyzickom testovaní nášho robota **mBot2 (Nerozlej)** v SmartLabe sa ukázalo, že najčastejšie chyby nie sú v samotnej matematike riadenia, ale na rozhraní medzi fyzickým prostredím a senzormi:

- **Falošné špičky ultrazvuku:** Jedno náhodné meranie pod 8 cm dokáže predčasne zastaviť jazdu. V kóde preto vyžadujeme **dve po sebe idúce merania** `d <= STOP_CM` (`blizko >= 2`), čo spoľahlivo odfiltruje šum bez citeľného oneskorenia (2 × 20 ms = 40 ms).
- **Kontrast čiary a svetlo v miestnosti:** Čierna izolačná páska na svetlej podlahe dáva čistý prechod. Ak je podlaha lesklá alebo prichádza bočné slnko, Quad RGB senzor môže krátko stratiť čiaru — preto auto nezastavuje okamžite pri prvom výpadku, ale až po `CIARA_STRATENA_S = 0.5 s`.
- **Kalibrácia akcelerometra bez ohľadu na náklon:** Namiesto pevnej konštanty gravitácie v osi Z auto počas 3-sekundového odpočtu stojí a spriemeruje 27 vzoriek `(x, y, z)`. Počas jazdy potom počíta Euklidovskú vzdialenosť aktuálneho zrýchlenia od pokojového základu.
- **Ladenie P-regulátora v zákrute:** Pri nízkej hodnote `Zatacanie` (1–2) auto nestíha vybrať ostrejšiu zákrutu a vybehne z pásky; pri príliš vysokej (8–10) kmitá zo strany na stranu a zhadzuje loptičku. Meraním v labe sme potvrdili optimálnu predvolenú hodnotu `Zatacanie = 4`.

Na záver sme všetko overili sadou **6 akceptačných testov (N1–N6)**: zastavenie pred stenou (5/5 bez dotyku), prejazd zákruty (5/5), viditeľný efekt zmeny parametrov, kompromis rýchlosť vs. pád loptičky, bezpečnostné zastavenie tlačidlom B aj po zdvihnutí z čiary a spustenie jazdy cudzím používateľom len podľa návodu.

---

## Tipy

- **Vždy si najprv skontroluj `Bateria` v teste senzorov:** Pod 20 % batérie sa mení krútiaci moment motorov a auto prestane spoľahlivo prechádzať zákruty aj pri rovnakom nastavení.
- **Drž ruku pri cieľovej krabici pri teste na 80 % bez brzdenia:** Pri nulovej brzdnej dráhe má mBot2 zotrvačnosť a môže do prekážky ťuknúť.
- **Odfoť si displej pri testoch 3 a 4 a natoč krátke video:** Získavaš tým priamy dôkaz do dokumentácie (fáza Testing) aj do denníka aktivít.
- **Ak senzor čiary zlyhá na konkrétnom povrchu:** Vždy maj v menu záložný režim `Trasa = Rovno`, aby sa dalo testovať brzdenie a akcelerometer nezávisle od čiary.

---

## Hodnota

- **Úspora času v laboratóriu:** Namiesto chaotického debugovania celého programu odhalí tím chybu senzora alebo motora do 5 minút.
- **Opakovateľnosť a bezpečnosť:** Akceptačné kritériá N1–N6 dávajú objektívny dôkaz, že systém je pripravený na živé demo pred publikom.
- **Prenositeľnosť:** Postup funguje pre ľubovoľný školský alebo študentský projekt postavený na mBot2 / CyberPi s mBuild senzormi.

---

## Zdroje

- [mbot2/tahak-lab.md](../../mbot2/tahak-lab.md) – laboratórny checklist tímu PRJ-069
- [mbot2/nerozlej.py](../../mbot2/nerozlej.py) – implementácia funkcie `test_senzorov()` a riadiacej slučky
- [docs/moznost-nerozlej.md](../moznost-nerozlej.md#akceptačné-testy) – definícia a výsledky akceptačných testov N1–N6
- [Makeblock Education – CyberPi & mBot2 dokumentácia](https://education.makeblock.com/)
