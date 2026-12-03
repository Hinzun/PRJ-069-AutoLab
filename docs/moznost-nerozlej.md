# Možnosť projektu: Nerozlej

> **Stav:** pracovný výber od 16. 11. 2026. Tím ho formálne nepotvrdil, ale pre posun projektu podľa neho pracujeme a cvičiaci proti tomu nič nemá. Program pre auto je v [mbot2/](../mbot2/), na aute sa zatiaľ nespúšťal. Pre Nerozlej je tento dokument zdroj pravdy. Odložené možnosti sú v [archíve](../archiv/README.md).

## Myšlienka

Robot mBot2 ide po čiare ako čašník a v 3D tlačenej nádobe vezie loptičku. Hráč nastaví, ako auto jazdí: rýchlosť, rozjazd, brzdenie a zatáčanie. Auto s týmto nastavením odjazdí trasu až k „stolu“ (prekážke na konci) a cieľom je dôjsť čo najrýchlejšie bez straty loptičky.

Rýchlejšia jazda skracuje čas, ale zvyšuje riziko pádu. Hráč preto hľadá najlepší kompromis, a práve na tom je vidieť systémové myslenie.

Autá si požičiavame v SmartLabe, kde je ich približne 20. Domov si ich nepožičiame, preto program skúšame pri občasných návštevách laboratória.

## Cieľová skupina a prínos

Toto je pracovná hypotéza, zatiaľ nie je overená so žiadnym učiteľom ani žiakom.

| Kto | Prínos |
|---|---|
| **Učiteľ**, ktorý už má mBoty | hotová aktivita na hodinu bez nákupu nových robotov |
| **Stredoškoláci** | skúšajú si kompromis medzi rýchlosťou a plynulosťou na vlastných pokusoch, nemusia programovať |

## Systémový pohľad

Diagram príčinných väzieb ukazuje, prečo hra nemá jedno „správne“ nastavenie. Znamienko + znamená, že keď rastie príčina, rastie aj následok; znamienko − znamená opak.

```mermaid
flowchart LR
    R[rýchlosť] -- "−" --> C[čas jazdy]
    R -- "+" --> O[otrasy a sila v zákrutách]
    P[plynulý rozjazd a brzdenie] -- "−" --> O
    P -- "+" --> C
    O -- "+" --> L[riziko pádu loptičky]
    H[hĺbka nádoby] -- "−" --> L
    L -- "+" --> S[hráč spomalí alebo zjemní jazdu]
    C -- "+" --> Z[hráč zrýchli]
    S -- "−" --> R
    Z -- "+" --> R
```

Sú tu dve vyrovnávajúce slučky: dlhý čas ťahá hráča k vyššej rýchlosti a pády loptičky ho zas spomaľujú. Skóre z času a otrasov hráčovi ukazuje, kde je medzi nimi rovnováha.

## Rozsah

### Must

| Oblasť | Čo treba |
|---|---|
| Jazda | sledovanie čiary, plynulý rozjazd a brzdenie, zastavenie pri cieli |
| Nastavenia | rýchlosť, rozjazd, brzdná dráha a zatáčanie; nastavujú sa priamo na aute joystickom a displejom |
| Skóre | čas, otrasy z akcelerometra a to, či loptička ostala v nádobe |
| 3D tlač | jedna nádoba s držiakom, ktorá nezakrýva displej, joystick ani senzory |
| Bezpečnosť | po zapnutí auto stojí, zastaví pred prekážkou, pri strate čiary, pri zaseknutí, pri chybe senzora vzdialenosti a tlačidlom B; v nádobe žiadna voda |
| Pre učiteľa | krátky návod a pracovný list |

Obtiažnosť dávajú nastavenia a trasa, nie viac nádob. Ak bude nádoba po prvej tlači zlá, opravíme ju a obe verzie odfotíme.

### Should

- ľahšia a ťažšia trasa (rovná čiara a čiara so zákrutou)
- zoznam posledných jázd a rekord na displeji (už je v programe)
- spomalenie v zákrute ako ďalšie nastavenie (už je v programe, pridané 3. 12. 2026)

### Mimo rozsahu

Aplikácia v mobile, viac hĺbok nádoby a automatické spomalenie podľa otrasov. Môžu prísť na rad, až keď bude hotové všetko vyššie.

### Čo auto nevie

- **Nevidí pohyb loptičky.** Akcelerometer meria otrasy auta, nie loptičky.
- **Pád loptičky zadá hráč** tlačidlom po jazde.
- **Nastavenie platí pre celú jazdu.** Dobré nastavenie hľadá hráč.

## Program na aute

Program je [mbot2/nerozlej.py](../mbot2/nerozlej.py), v MicroPythone pre CyberPi. Ako ho nahrať, je v [mbot2/README.md](../mbot2/README.md).

**Spojenie s notebookom (voliteľné, od verzie 0.4).** Aplikácia [mbot2/pc/nerozlej_pc.py](../mbot2/pc/nerozlej_pc.py) posiela do auta nastavenia cez Wi-Fi, vie jazdu spustiť a zastaviť, zadať, či loptička ostala, a výsledky jázd ukladá do tabuľky a CSV. Notebook auto neriadi: jazdu po čiare a zastavenie pred prekážkou robí auto samo a nastavenia z notebooku auto obmedzí na rovnaké rozsahy ako pri joysticku. Počas jazdy auto zo siete číta len príkaz STOP. Tlačidlá na aute fungujú stále, B jazdu vždy zastaví. Bez Wi-Fi sa auto ovláda len joystickom ako predtým. Postup je v [mbot2/pc/README.md](../mbot2/pc/README.md).

### Nastavenia

Rozsahy sú začiatočné a doladia sa po prvých jazdách. Program každú hodnotu pred jazdou obmedzí na povolený rozsah. Poradie v menu zodpovedá priebehu jazdy. Na displeji je naraz 7 položiek (`VIDITELNE_POLOZKY`), menu sa pri pohybe kurzora posúva. Za nastaveniami nasledujú Vysledky a na konci Test senzorov, ktorý sa používa len v labe.

Kroky sú najjemnejšie, aké majú zmysel. Motory berú výkon v celých percentách, senzor čiary dáva celé čísla od -100 do 100 a ultrazvukový senzor meria zhruba na centimetre. Jemnejší krok by hráč na jazde nepoznal. Aby sa dalo prejsť cez celý rozsah, joystick pri podržaní opakuje krok a po 1,5 s zrýchli.

| Na displeji | Čo znamená | Rozsah | Krok | Predvolené |
|---|---|---|---|---|
| Rychlost | najvyšší výkon motorov | `MIN_VYKON` (15) až 80 % | 1 | 40 % |
| Rozjazd | za koľko sekúnd auto dosiahne nastavenú rýchlosť | 0 až 3 s | 0,1 | 1 s |
| Sila zatacania | ako silno auto opravuje smer, keď sa vzdiali od stredu čiary; pri 50 sa pri najväčšej odchýlke vnútorné koleso zastaví, nad 50 sa točí dozadu | 1 až 100 | 1 | 40 |
| Rychl. v zakr. | rýchlosť v zákrute v percentách nastavenej rýchlosti, keď je auto najviac mimo stredu čiary; 100 % znamená bez spomalenia | 10 až 100 % | 1 | 100 % |
| Brzdna draha | na akej dráhe pred cieľom auto plynulo spomaľuje | najmenej podľa rýchlosti (pozri nižšie) až 60 cm | 1 | 20 cm |
| Trasa | Ciara (sleduje čiaru) alebo Rovno (bez čiary, napr. keď senzor čiary nefunguje); v režime Rovno sa Sila zatacania a Rychl. v zakr. nepoužijú | | | Ciara |

**Najkratšia brzdná dráha závisí od rýchlosti**, aby auto pred cieľom vždy stihlo spomaliť a nenarazilo. Dráha potrebná na zastavenie rastie so štvorcom rýchlosti, preto je najkratšia brzdná dráha `MIN_BRZDA_80_CM` × (Rychlost / 80)², zaokrúhlená nahor: pri 15 % je to 2 cm, pri 40 % 9 cm, pri 60 % 20 cm a pri 80 % 35 cm. Brzdná dráha sa nedá nastaviť pod toto minimum. Keď hráč zvýši rýchlosť, brzdná dráha sa podľa potreby predĺži sama, pri znížení rýchlosti sa neskráti. Hodnota 35 cm je odhad a overí sa v labe (test 9 v ťaháku).

Najnižšia rýchlosť je `MIN_VYKON`, aby hráč nemohol nastaviť výkon, pri ktorom motory stoja pod prúdom. Rýchlosť ostáva najviac 80 %. Motorom by neublížilo ani 100 %, ale auto by potrebovalo ešte väčšiu rezervu na zastavenie.

**Ako sa nastavenia skladajú.** Výkon je `Rychlost × min(rozjazd, brzdenie) × zákruta`. Zastaviť auto môžu len rozjazd na začiatku a brzdenie pred cieľom. Spomalenie v zákrute zníži výkon najviac na `MIN_VYKON`, takže auto v zákrute nezastane. Žiadne koleso nejde rýchlejšie, než je aktuálny výkon. Pri zatáčaní sa spomalí vnútorné koleso a vonkajšie sa nezrýchli. Inak by auto v zákrute alebo pri brzdení pred stenou išlo rýchlejšie, než hráč nastavil.

Spomalenie v zákrute sa riadi odchýlkou od čiary. P regulátor má v oblúku stálu odchýlku, takže čím ostrejší oblúk, tým väčšie spomalenie. Spomalí aj pri kývaní na rovinke.

### Jazda

1. Hráč nastaví parametre v menu a stlačí A.
2. Odpočet 3 s. Auto stojí a meria zrýchlenie v pokoji, voči ktorému sa potom počítajú otrasy.
3. Auto sa rozbieha podľa parametra Rozjazd. Na čiare ho riadi P regulátor podľa odchýlky zo senzora čiary.
4. Keď je prekážka bližšie ako `STOP_CM` + Brzdna draha, výkon klesá úmerne vzdialenosti až na `MIN_VYKON`. Pri `STOP_CM` (8 cm) auto zastaví. Vďaka najkratšej brzdnej dráhe prichádza k tomuto bodu vždy pomaly, pri akejkoľvek nastavenej rýchlosti. To je cieľ aj bezpečnostné zastavenie. Pri brzdení sa berie menšie z dvoch posledných meraní, aby jedno chybné meranie auto pred stenou nezrýchlilo.
5. Keď auto nevidí čiaru, ide hneď len rýchlosťou `MIN_VYKON`, aby neodišlo ďaleko od trate, napríklad k hrane stola. Zastaví aj vtedy, keď 1,5 s nevidí čiaru, keď hráč stlačí B, po 60 s, keď má výkon, ale vzdialenosť k prekážke sa 2 s nemení (`zaseknute`), a keď meranie vzdialenosti blízko prekážky naraz vyskočí o viac ako 30 cm (`senzor`). Senzor tesne pred prekážkou môže ukazovať veľkú vzdialenosť a auto by tlačilo do steny. Ak program v jazde spadne na chybe, motory sa aj tak zastavia.
6. Hráč zadá, či loptička ostala v nádobe. Displej ukáže čas, priemerné otrasy, špičku otrasov, dôvod zastavenia a rekord.

Jazda je úspešná, keď auto zastavilo v cieli a loptička ostala v nádobe. Rekord je najkratší čas úspešnej jazdy.

### Akceptačné testy

| # | Test | Splnené, ak |
|---|---|---|
| N1 | zastavenie pred stenou pri predvolenom nastavení | bez dotyku v 5 z 5 pokusov |
| N2 | jazda po čiare so zákrutou | auto dôjde do cieľa v 4 z 5 pokusov |
| N3 | zmena parametrov | zmena sa prejaví pri ďalšej jazde: pomalší rozjazd je vidieť a dlhšie brzdenie zastaví plynulejšie |
| N4 | kompromis | pri predvolenom nastavení loptička ostane v nádobe, pri rýchlosti 80 % bez rozjazdu a s najkratšou brzdnou dráhou spadne aspoň raz z 3 |
| N5 | bezpečnosť | auto po zapnutí stojí, zastaví tlačidlom B aj po zdvihnutí z čiary |
| N6 | návod | človek mimo tímu podľa návodu spustí jazdu bez našej pomoci |
| N7 | spojenie s notebookom (voliteľné, od verzie 0.4) | nastavenie z notebooku sa prejaví v menu auta; Štart a STOP z notebooku fungujú; tlačidlo B zastaví aj jazdu spustenú z notebooku; výsledok jazdy sa objaví v tabuľke a v CSV |

## Voliteľné doplnky

Pridáme ich, iba ak bude hotové všetko z Must a ostane čas. Sú zoradené od najmenšej práce.

| Doplnok | Práca | Čo prinesie |
|---|---|---|
| živé demo na prezentácii: auto si vyskúša cvičiaci alebo publikum | žiadna | demo sa ukáže samo a zapamätá sa |
| diagram príčinných väzieb (vyššie) prekresliť do EA | asi 30 min | systémový pohľad aj v triednom modeli |
| tabuľka kompromisu: 3 rýchlosti × 3 jazdy, zapísať čas a či loptička spadla | asi 30 min v labe | podklad pre fázu Testing a jeden graf do prezentácie |
| krátke video jazdy | asi 15 min | podklad pre prezentáciu a stránku projektu |
| spojenie s notebookom cez Wi-Fi: nastavenia, štart, stop, výsledky v tabuľke a CSV | hotové vo verzii 0.4 (Samuel) | výsledky meraní sa zapisujú samé, z CSV sa dá spraviť graf kompromisu |

**LemonTree** sa v predmete používa na zlúčenie zmien v triednom EA modeli. Podľa toho, čo si pamätáme z cvičenia, nie je potrebný, a kým nebudeme meniť spoločný model naraz viacerí, nič nám neprinesie. Preto ho nepridávame.

## Riziká

| Riziko | Čo s tým |
|---|---|
| program sa na aute správa inak než v simulácii | test senzorov v programe a [ťahák do labu](../mbot2/tahak-lab.md) |
| do labu chodíme len občas | každú návštevu pripraviť vopred, konštanty na ladenie sú na začiatku programu |
| sledovanie čiary nie je dosť presné | jednoduchá trasa, v najhoršom prípade Trasa Rovno |
| vibrácie motorov prekryjú otrasy z jazdy | skóre len z času a pádu loptičky |
| nádoba zmení ťažisko alebo zakryje ovládanie | najprv kartónový model, potom tlač |

## Porovnanie možností

| | AutoLab s ESP32 | Brzdná výzva | Nerozlej |
|---|---|---|---|
| **Auto** | vlastné, treba kúpiť diely | požičaný mBot2 | požičaný mBot2 |
| **3D tlač** | celý podvozok | nárazník a zadná doska | nádoba a držiak |
| **Ovládanie** | mobil cez stránku v aute | displej a joystick na aute | displej a joystick na aute |
| **Stav softvéru** | napísaný, na hardvéri neoverený | nezačatý | napísaný, na hardvéri neoverený |
| **Hlavné riziko** | nákup, zapojenie a zloženie áut | spoľahlivosť zastavenia | presnosť čiary a dáta z akcelerometra |
| **Stav** | odložené | odložené | pracovný výber |

## Otvorené otázky

1. Súhlasí cvičiaci, že 3D tlač bude len nádoba a držiak?
2. Ako si po dokončení rozdelíme role a témy KNIFE?

Zdroj k režimom Live a Upload: [Makeblock Education](https://education.makeblock.com/?p=78174).
