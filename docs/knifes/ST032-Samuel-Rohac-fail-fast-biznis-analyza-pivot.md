# KNIFE: Fail Fast v študentskom projekte — ako biznisovou analýzou včas zastaviť slepú uličku a spraviť pivot

> **Autor:** Samuel Roháč (`ST032`)  
> **Tím / Projekt:** PRJ-069 AutoLab (Nerozlej)  
> **Typ dokumentu:** KNIFE – Knowledge Contribution (pripravené na prekopírovanie do osobného repozitára `ST032`)

---

## Rýchly návod

1. Ešte pred nákupom materiálu alebo dlhým modelovaním si polož 4 kontrolné otázky: **Kto to kúpi/použije? Koľko variantov treba? Ako rýchlo to vieme dodať? Sedí to k silným stránkam nášho tímu?**
2. Ak narazíš na štrukturálny problém (malý trh, neškálovateľná výroba, záporná ekonomika), **okamžite nápad zastav** — nepokračuj len preto, že si mu už venoval 2–3 týždne (_sunk cost fallacy_).
3. Zachovaj to, čo tím motivuje (napr. spoločnú doménu – autá), ale zmeň spôsob realizácie tak, aby stál na vašej najsilnejšej kompetencii (u nás softvér a algoritmy).
4. Zníž hardvérové a finančné riziko na minimum (napr. požičaný hardvér v labe namiesto vlastného nákupu).
5. Celé zlyhanie aj dôvody pivotu dôkladne zdokumentuj — v systémovom myslení má poctivá analýza slepej uličky rovnakú hodnotu ako finálny produkt.

---

## Čo rieši

Študentské (aj startupové) tímy sa často zamilujú do svojho prvého nápadu a držia sa ho až do konca semestra, hoci v praxi nedáva biznisový ani technický zmysel. Výsledkom býva nedokončený polotovar, vyhodené peniaze a frustrácia pred obhajobou. Tento KNIFE ukazuje na reálnom príklade tímu **PRJ-069**, **ako pomocou jednoduchej biznisovej a systémovej analýzy včas rozpoznať slepú uličku a otočiť projekt k funkčnému výsledku**.

---

## Ako to rieši

Používa **dvojstupňový filter životaschopnosti** v kombinácii s **Ishikawa (príčinnou) analýzou**:

1. **Biznisovo-logistický test (T5):** Overí veľkosť trhu, variabilitu portfólia, dĺžku dodania a návratnosť práce.
2. **Test kompetencií a rizík tímu (T6–T8):** Porovná požiadavky projektu so skutočnými zručnosťami tímu a dostupným časom do konca semestra.

Vďaka tomuto filtru sme včas zastavili dva rizikové smery (zákazkovú 3D tlač dielov do reálnych áut v T5 aj nákup/stavbu vlastného ESP32 auta v T8) a skončili s plne funkčným a overeným projektom za 0 €.

---

## Ako to použiť

Pri každom novom nápade si s tímom vyplňte túto 15-minútovú tabuľku rozhodovania:

| Kritérium                      | Červená vlajka (STOP / Pivot)                                | Zelená (Pokračovať)                                           |
| ------------------------------ | ------------------------------------------------------------ | ------------------------------------------------------------- |
| **Trh / Používateľ**           | Príliš úzka skupina alebo nejasná potreba                    | Jasný používateľ (napr. učiteľ + študenti v labe)             |
| **Škálovateľnosť / Logistika** | Každý kus vyžaduje unikátny CAD a dlhú výrobu                | Jedno riešenie použiteľné opakovane na existujúcom HW         |
| **Ekonomika / Náklady**        | Vysoké náklady alebo čas práce vs. nulový prínos             | Rozpočet blízky 0 €, vysoký pomer prínos / námaha             |
| **Kompetencie tímu**           | Vyžaduje odbor, ktorý nikto z tímu nerobí (napr. strojarina) | Stavia na jadre tímu (u nás IT, kód, testy, systémová logika) |
| **Časové riziko**              | Závislosť od dodania dielov a neznámeho hardvéru             | Okamžitý štart vývoja a testovania                            |

Ak máte **2 a viac červených vlajok**, spravte riadený pivot: **ponechajte doménu, zmeňte produkt**.

---

## Detailný článok

### Prípadová štúdia: Cesta tímu PRJ-069 od krachu k „Nerozlej“

1. **Pôvodný nápad (T3–T4): Zákazková 3D tlač dielov na reálne autá**  
   Všetkých štyroch členov tímu spájala vášeň pre autá. Chceli sme tlačiť chýbajúce plastové úchyty a doplnky do interiéru áut. Technický prieskum ukázal, že bežné PLA v lete v aute zmäkne (70–80 °C), takže treba náročné ASA/ABS a presné tolerancie.

2. **Bod zlyhania (T5): Prečo sme dali STOP**  
   Biznisová analýza odhalila neriešiteľnú dilemu:
   - Pri zameraní na **1 model auta** je počet zákazníkov miniatúrny.
   - Pri pokrytí **viacerých modelov** rastie počet unikátnych dielov do tisícov (neúnosný čas na skenovanie, CAD a ladenie).
   - **Tlač na sklad** viaže kapitál v ležiakoch; **on-demand tlač** trvá dni až týždeň, čo zákazník pri drobnom plaste neakceptuje.
   - **Výsledok:** Nulová rentabilita (_„neboli by z toho love“_) a právne riziko pri zlyhaní dielu v aute.

3. **Pivot 1 (T6): „Veď my sme informatici!“**  
   Namiesto mechanickej výroby plastov sme sa vrátili k tomu, v čom sme doma: softvérové riadenie, algoritmy a spätná väzba. Vznikol koncept malého autonómneho vozidla (**AutoLab**), kde 3D tlač hrá podpornú rolu.

4. **Pivot 2 (T8): Eliminácia hardvérového rizika (ESP32 → mBot2)**  
   Hoci sme navrhli vlastné auto s ESP32 a napísali prototyp firmvéru, v 8. týždni hrozilo, že nákup dielov a spájkovanie pohltia zvyšok semestra. Po odporúčaní cvičiaceho sme prešli na požičané **mBot2 v SmartLabe** (0 € rozpočet). Vďaka tomu sme mali čas navrhnúť koncept **Nerozlej**, napísať 20 PC unit testov, vytlačiť 3D nádobu a splniť všetky akceptačné testy N1–N6.

---

## Tipy

- **Zapisuj si zlyhania v ten istý deň, keď sa stanú:** Na konci semestra je ľahké zabudnúť presné argumenty, prečo ste niečo zahodili.
- **Nikdy nevymazávaj archív starých pokusov:** Presuň odložené koncepty (u nás ESP32 a Brzdná výzva) do priečinka `archiv/` — slúžia ako dôkaz vašej cesty (_Change Management_).
- **Použi Ishikawa diagram:** Pomáha rýchlo a objektívne oddeliť pocity („nechce sa nám to robiť“) od faktov (trh, logistika, technika, financie).
- **Využi príbeh pivotu na prezentácii:** Porota a cvičiaci si oveľa viac zapamätajú poctivý príbeh o tom, ako ste odhalili chybu a napravili kurz, než prikrášlenú prezentáciu bez jedinej prekážky.

---

## Hodnota

- **Záchrana projektu v polovici semestra:** Včasný pivot v T5 a T8 umožnil dodať 100 % funkčný, otestovaný a bezpečný systém namiesto nedokončeného prototypu.
- **Úspora peňazí:** Z plánovaných desiatok eur za filamenty/ESP32 komponenty klesli náklady tímu na takmer 0 €.
- **Priame naplnenie filozofie predmetu:** Potvrdzuje princíp _„The goal is the journey“_ a dodáva silný obsah pre fázy `01 Business` a `09 Change Management`.

---

## Zdroje

- [docs/cesta-a-roadmapa-12-tyzdnov.md](../cesta-a-roadmapa-12-tyzdnov.md) – kompletná 12-týždňová cesta vrátane Ishikawa diagramu zlyhania
- [docs/cesta-projektu.md](../cesta-projektu.md) – chronologický záznam pokusov, pivotov a iterácií
- [docs/prezentacia.md](../prezentacia.md) – biznisový obrázok a porovnanie Plán vs. Realita
- [docs/ea-diagramy.md](../ea-diagramy.md#1-business--motivation-stakeholderi-a-hodnota) – Business & Motivation pohľad projektu
