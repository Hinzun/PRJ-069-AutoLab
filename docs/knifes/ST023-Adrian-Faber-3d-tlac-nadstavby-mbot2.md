# KNIFE: Ako navrhnúť a vytlačiť funkčnú 3D nadstavbu na mBot2 bez skrutiek a bez zakrytia senzorov

> **Autor:** Adrián Fáber (`ST023`)  
> **Tím / Projekt:** PRJ-069 AutoLab (Nerozlej)  
> **Typ dokumentu:** KNIFE – Knowledge Contribution (pripravené na prekopírovanie do osobného repozitára `ST023`)

---

## Rýchly návod

1. Zmeraj voľnú plochu na podvozku mBot2 a poznač si „zakázané zóny“: displej CyberPi, joystick, tlačidlá A/B, vypínač, USB-C port, predný ultrazvuk a spodný Quad RGB senzor.
2. Pred prvou 3D tlačou vyrob **kartónový prototyp** za 5 minút — overíš na ňom ťažisko, dosah prstov na joystick aj viditeľnosť displeja.
3. Navrhni **jeden kompaktný diel** (nádoba + nasúvací držiak bez skrutiek), ktorý sa dá z požičaného robota kedykoľvek sňať bez stopy.
4. Vytlač verziu **v1 z PLA** v SmartLabe (nízke náklady, krátky čas tlače) a hneď ju otestuj pri pomalej aj agresívnej jazde.
5. Uprav vôľu uchytenia a výšku okraja misky do verzie **v2**, aby nádoba presne spĺňala požadovaný fyzikálny kompromis.

---

## Čo rieši

Pri práci s požičanými laboratórnymi robotmi (**Makeblock mBot2** v SmartLabe) nemožno do podvozku vŕtať, lepiť naň napevno diely ani rozoberať elektroniku. Zároveň pri projektoch ako **Nerozlej** potrebujeme na robota upevniť vlastnú mechanickú nadstavbu (nádobu na loptičku), ktorá:

- drží stabilne aj v zákrutách a pri brzdení,
- nezakrýva ovládacie prvky ani senzory,
- nestojí takmer nič a dá sa rýchlo iterovať.

Tento KNIFE popisuje overený postup rýchleho prototypovania a 3D tlače nadstavby pre požičaný mBot2.

---

## Ako to rieši

Kombinuje **rýchle papierové/kartónové prototypovanie** s **iteratívnou 3D tlačou (v1 → v2)** a princípom zjednodušenia hardvéru:

- Namiesto komplikovanej stavebnice viacerých nádob s rôznou hĺbkou (pôvodný nápad) navrhuje **jednu optimalizovanú nádobu**, pričom náročnosť hry riadia softvérové parametre jazdy (`Rychlost`, `Rozjazd`, `Brzdenie`, `Zatacanie`).
- Uchytenie rieši tvarovým nasunutím na existujúcu geometriu podvozku bez nákupu skrutiek M4 či zásahu do robota.
- Používa bežný materiál **PLA** (na rozdiel od nášho skoršieho neúspešného nápadu s dielmi do reálnych áut, kde PLA zlyháva pre teplotu 70–80 °C, v interiéri SmartLabu je PLA ideálne: lacné, presné a bez zápachu).

---

## Ako to použiť

### 1. Kontrola zakázaných zón na mBot2

Pred modelovaním v CAD si skontroluj:

- **Horná strana (CyberPi):** musí ostať plne viditeľný displej a voľný priestor pre palec na joysticku a tlačidlách `A` a `B`.
- **Predná strana:** ultrazvukový senzor (`Ultrasonic2`) nesmie mať v kuželi výhľadu žiadny presahujúci okraj nádoby (inak bude merať falošnú prekážku ≤ 8 cm).
- **Spodná predná strana:** Quad RGB senzor čiary musí mať voľný výhľad na podlahu a neporušený kábel do portu mBuild.
- **Boky:** prístup k vypínaču podvozku a USB-C portu na nahrávanie kódu.

### 2. Postup iterácií (Kartón → v1 → v2)

1. **Kartónový test:** Z kúska kartónu vystrihni podnos, polož ho na mBot2 a vyskúšaj testovaciu jazdu s loptičkou. Hneď zistíš, kde má byť ťažisko, aby sa auto pri prudkom rozjazde nedvíhalo na zadné kolesá.
2. **3D tlač v1 (PLA):** Vytlač prvý jednoduchý model s malou spotrebou filamentu (pár centov, krátka tlač v SmartLabe). Skontroluj, či nasunutie drží bez vôle a či loptička pri 40 % rýchlosti ostáva v miske.
3. **Doladenie na v2:**
   - Ak sa držiak kýve, zmenši toleranciu o 0,2–0,3 mm.
   - Ak loptička nevyletí ani pri agresívnom profile (`Rychlost 80 %, Rozjazd 0 s, Brzdenie 0 cm`), zníž okraj misky o pár milimetrov.
   - Ak loptička padá už pri pokojnej jazde (`Rychlost 40 %, Rozjazd 1 s, Brzdenie 20 cm`), okraj jemne zvýš alebo pridaj mierne vybranie v strede dna.

---

## Detailný článok

V projekte **PRJ-069 AutoLab** zmenila 3D tlač v polovici semestra svoju rolu. Pôvodne sme chceli tlačiť náhradné diely do skutočných áut (T3–T5), kde sme narazili na nutnosť drahých materiálov (ASA/ABS), presných montážnych tolerancií a neudržateľnej logistiky. Po pivote na projekt **Nerozlej** sa z 3D tlače stal presne cielený nástroj digitálnej fabrikácie v službách softvérového a systémového riešenia.

Pri návrhu nádoby na loptičku sme cielene aplikovali systémové myslenie:

- **Výška okraja nádoby** je priamym parametrom v našom _Causal Loop Diagrame_ — priamo ovplyvňuje pravdepodobnosť pádu loptičky pri danom zrýchlení a odstredivej sile.
- Ak by bola nádoba príliš hlboká, zabila by podstatu hry (hráč by mohol ísť vždy na 80 % bez rozjazdu a brzdenia). Ak by bola príliš plytká, hra by bola frustrujúca.
- Práve preto bola kľúčová iterácia **kartón → 3D tlač v1 → ladenie na v2** priamo v SmartLabe na reálnom robote a čiernej páske. Výsledkom je nadstavba, ktorá za cenu pár centov plne podporuje akceptačný test **N4** (kompromis medzi rýchlosťou a stabilitou).

---

## Tipy

- **Vždy si urob najprv kartónový model:** Ušetríš minimálne jeden nepodarený 3D výtlačok a 2 hodiny čakania na tlačiarni.
- **Nenechávaj v nádobe vodu:** Na požičanej elektronike v SmartLabe používaj výhradne suchý náklad (loptičku) — riziko skratu je nulové a vizuálny efekt pádu je okamžitý.
- **Zapisuj si nastavenia tlače a foť každú verziu (kartón, v1, v2):** Porovnanie prototypov je jeden z najcennejších dôkazov iteratívnej práce do dokumentácie aj na prezentáciu.
- **Radšej 1 dobrý diel ako 3 polotovary:** Zložitosť patrí do softvéru (nastaviteľné profily jazdy), nie do komplikovanej mechaniky.

---

## Hodnota

- **Nulové riziko pre školský hardvér:** Nadstavba sa nasúva bez skrutiek a lepidla, dá sa zložiť za 2 sekundy.
- **Minimálne náklady:** Pár gramov PLA filamentu v SmartLabe (náklady v centoch).
- **Prepojenie digitálnej fabrikácie so systémovým myslením:** Geometria 3D dielu nie je len estetický doplnok, ale aktívny fyzikálny parameter spätnej väzby.

---

## Zdroje

- [docs/moznost-nerozlej.md](../moznost-nerozlej.md) – požiadavky na 3D nádobu, systémový pohľad a test N4
- [docs/cesta-projektu.md](../cesta-projektu.md#iterácia-5-t11-digitálna-fabrikácia--3d-nádoba-kartón--v1--v2) – záznam iterácií nádoby
- [docs/ea-diagramy.md](../ea-diagramy.md#2-top-level-architecture-systémová-hranica-a-spätné-väzby) – systémová hranica a spätné väzby
