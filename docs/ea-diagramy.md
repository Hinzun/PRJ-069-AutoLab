# EA diagramy projektu AutoLab (Nerozlej)

> **Účel:** Kompletný architektonický a návrhový model projektu **Nerozlej** spracovaný podľa metodiky **SDLC** a **7Ds** pre predmet SMVIT / STHDF (FIIT STU).  
> **Prepojenie na Enterprise Architect:** Každý diagram zodpovedá pohľadu v triednom EA modeli `sthdf_parent.qea` a je priradený balíku konkrétneho člena tímu (`ST021`, `ST022`, `ST023`, `ST032`).

## Mapa diagramov na SDLC, 7Ds a EA balíky

| # | Diagram | Fáza SDLC | 7Ds | EA balík / vlastník |
|---|---|---|---|---|
| 1 | Stakeholderi, ciele a hodnota | 01 Business | D2 Motivation | `ST032` (Samuel Roháč) |
| 2 | Systémová hranica a spätné väzby | 02 Top Level Architecture | D2 / D3 | `ST023` (Adrián Fáber) |
| 3 | Komponenty a nasadenie na mBot2 | 03 Solution Architecture | D4 Design | `ST022` (Erik Dusík) |
| 4 | Prípady použitia (Use Case) a požiadavky | 04 Analysis | D3 Analysis | `ST021` (Branislav Bučko) |
| 5 | Stavový automat a sekvencia jazdy | 05 Design | D4 Design | `ST022` (Erik Dusík) |
| 6 | Štruktúra modulov a tried (`nerozlej.py`) | 06 Implementation | D5 Implementation | `ST022` (Erik Dusík) |
| 7 | Overenie a sledovateľnosť testov (V-model) | 07 Testing & Verification | D6 Testing | `ST021` (Branislav Bučko) |

---

## 1. Business & Motivation: Stakeholderi a hodnota

Pohľad zodpovedá ArchiMate Motivation Viewpoint (D2 Motivation / 01 Business): kto má zo systému úžitok, aký problém riešime a aké ciele projekt napĺňa.

```mermaid
flowchart TB
    subgraph Stakeholderi["Stakeholderi"]
        S1["Študent / Hráč"]
        S2["Učiteľ / Cvičiaci"]
        S3["SmartLab FIIT STU"]
        S4["Tím PRJ-069"]
    end

    subgraph Ciele["Ciele (Goals)"]
        G1["Pochopiť kompromis rýchlosť vs. stabilita"]
        G2["Hotová interaktívna aktivita bez programovania"]
        G3["Nulové náklady na hardvér (0 €)"]
        G4["Funkčný, bezpečný a otestovaný systém"]
    end

    subgraph Hodnota["Dodaná hodnota (Outcomes)"]
        V1["Hra Nerozlej na požičanom mBot2"]
        V2["Okamžitá spätná väzba: čas, otrasy, pád loptičky"]
        V3["3D tlačená nádoba bez zásahu do robota"]
        V4["Reprodukovateľný postup (ťahák + 20 PC testov)"]
    end

    S1 --> G1
    S2 --> G2
    S3 --> G3
    S4 --> G4

    G1 --> V1
    G1 --> V2
    G2 --> V1
    G2 --> V4
    G3 --> V1
    G3 --> V3
    G4 --> V2
    G4 --> V4
```

---

## 2. Top Level Architecture: Systémová hranica a spätné väzby

Pohľad definuje hranicu systému **Nerozlej** (čo je súčasťou systému a čo je jeho okolie) spolu so systémovou dynamikou (vyrovnávajúce slučky B1 a B2).

```mermaid
flowchart LR
    subgraph Okolie["Okolie systému (Externé prvky)"]
        Hrac["Hráč / Operátor"]
        Draha["Dráha z čiernej pásky"]
        Prekazka["Cieľová prekážka (Stôl / Stena)"]
        Gravitacia["Fyzika: zotrvačnosť a odstredivá sila"]
    end

    subgraph System["Hranica systému: AutoLab Nerozlej"]
        UI["CyberPi UI<br/>(Menu, Joystick, A/B, Displej, LED)"]
        Riadenie["Riadiaca logika<br/>(nerozlej.py, 50 Hz slučka)"]
        Senzory["Senzory<br/>(Quad RGB, Ultrasonic2, IMU)"]
        Pohon["Podvozok mBot2<br/>(Enkóderové motory L/P)"]
        Nadoba["3D tlačená nádoba + držiak<br/>(s loptičkou)"]
    end

    Hrac -->|"Parametre jazdy + štart A / stop B"| UI
    UI -->|"Skóre: čas, otrasy, rekord"| Hrac
    UI <--> Riadenie
    Draha -->|"Odchýlka od čiary"| Senzory
    Prekazka -->|"Vzdialenosť v cm"| Senzory
    Senzory -->|"Odchýlka, vzdialenosť, zrýchlenie"| Riadenie
    Riadenie -->|"Výkon ľavého a pravého kolesa"| Pohon
    Pohon -->|"Pohyb a zrýchlenie vozidla"| Nadoba
    Gravitacia -->|"Otrasy a zotrvačné sily"| Nadoba
    Nadoba -.->|"Loptička ostala / spadla (zadá hráč)"| Hrac
```

---

## 3. Solution Architecture: Komponenty a nasadenie (mBot2)

Pohľad zodpovedá UML Component & Deployment Diagramu (03 Solution Architecture). Zobrazuje fyzické rozloženie komponentov na platforme **Makeblock mBot2** a prepojenie s vývojovým PC.

```mermaid
flowchart TB
    subgraph PC["Vývojové a testovacie PC"]
        Git["Git repozitár<br/>PRJ-069-AutoLab"]
        UnitTests["PC simulátor a testy<br/>mbot2/test/test_nerozlej.py (20 testov)"]
        mBlock["mBlock 5 / Python Editor<br/>(Režim Upload)"]
        Git --> UnitTests
        Git --> mBlock
    end

    subgraph mBot2["Robot Makeblock mBot2 (SmartLab FIIT STU)"]
        subgraph CyberPi["Riadiaca jednotka CyberPi (ESP32)"]
            App["nerozlej.py (MicroPython)"]
            Disp["Displej + LED + Audio"]
            Ctrl["Joystick + Tlačidlá A / B"]
            IMU["Akcelerometer (X, Y, Z)"]
            App --> Disp
            Ctrl --> App
            IMU --> App
        end

        subgraph Shield["mBot2 Shield"]
            Bat["Batéria podvozku"]
            MotL["Ľavý enkóderový motor (+)"]
            MotP["Pravý enkóderový motor (-)"]
            Bat --> CyberPi
        end

        subgraph mBuild["Zbernica mBuild (Port 1)"]
            QuadRGB["Quad RGB senzor<br/>(odchýlka -100..100, stav čiary)"]
            Ultra["Ultrazvukový senzor 2<br/>(vzdialenosť v cm)"]
        end

        Nadoba3D["3D tlačená nádoba s držiakom<br/>(PLA, bez zásahu do podvozku)"]
    end

    mBlock -->|"USB-C Upload"| App
    App -->|"mbot2.drive_power(L, -P)"| MotL
    App -->|"mbot2.drive_power(L, -P)"| MotP
    QuadRGB -->|"mbuild.quad_rgb_sensor"| App
    Ultra -->|"mbuild.ultrasonic2"| App
    Shield --- Nadoba3D
```

---

## 4. Analysis: Prípady použitia (Use Case) a požiadavky

Pohľad zachytáva funkčné a bezpečnostné prípady použitia (D3 Analysis / 04 Analysis) pre oboch aktérov.

```mermaid
flowchart LR
    Hrac(["Hráč / Študent"])
    Ucitel(["Učiteľ / Tester v labe"])

    subgraph UC["Systém Nerozlej (Use Cases)"]
        UC1["UC1: Nastaviť parametre jazdy<br/>(Rýchlosť, Rozjazd, Brzdenie, Zatáčanie, Trasa)"]
        UC2["UC2: Spustiť jazdu a kalibráciu (A)"]
        UC3["UC3: Núdzovo zastaviť jazdu (B)"]
        UC4["UC4: Zadať výsledok loptičky a zobraziť skóre"]
        UC5["UC5: Prezrieť históriu jázd a rekord"]
        UC6["UC6: Spustiť diagnostiku senzorov (Test senzorov)"]
        UC7["UC7: Nahrať program cez mBlock 5 (Upload)"]
        UC8["UC8: Automatické bezpečnostné zastavenie<br/>(prekážka ≤ 8 cm, strata čiary > 0,5 s, limit 60 s)"]
    end

    Hrac --> UC1
    Hrac --> UC2
    Hrac --> UC3
    Hrac --> UC4
    Hrac --> UC5

    Ucitel --> UC6
    Ucitel --> UC7
    Ucitel --> UC1
    Ucitel --> UC2

    UC2 -.->|include| UC8
    UC2 -.->|include| UC4
```

---

## 5. Design: Stavový automat a sekvencia jazdy

### 5.1 Stavový automat (`nerozlej.py`)

Presne odráža riadenie stavov vo funkcii `main()` a pomocných obrazovkách v [mbot2/nerozlej.py](../mbot2/nerozlej.py).

```mermaid
stateDiagram-v2
    [*] --> INIT: Zapnutie auta
    INIT --> MENU: zastav(), reset časovača, predvolené parametre

    MENU --> MENU: Joystick hore/dole (výber)<br/>doľava/doprava (zmena parametra)
    MENU --> TEST_SENZOROV: A na "Test senzorov"
    MENU --> HISTORIA: A na "Vysledky"
    MENU --> ODPOCET: A na parametroch jazdy

    TEST_SENZOROV --> TEST_SENZOROV: A = 1 s skúšobná jazda (ak d > 18 cm)
    TEST_SENZOROV --> MENU: B = späť

    HISTORIA --> MENU: B = späť

    ODPOCET --> MENU: B = zrušiť počas 3 s
    ODPOCET --> JAZDA: 3 s hotové (vypočítaný základ zrýchlenia)

    JAZDA --> VYHODNOTENIE: cieľ (2x d ≤ 8 cm)<br/>alebo stop B<br/>alebo bez čiary > 0,5 s<br/>alebo čas > 60 s

    VYHODNOTENIE --> VYSLEDOK: A (loptička OK) / B (spadla)<br/>zápis do histórie
    VYSLEDOK --> MENU: B = späť (LED vypnutá)
```

### 5.2 Sekvenčný diagram jednej jazdy

Zobrazuje komunikáciu medzi hráčom, hlavnou 50 Hz slučkou (`PERIODA_S = 0.02`), senzormi a motormi počas jednej jazdy.

```mermaid
sequenceDiagram
    actor Hrac as Hráč
    participant UI as CyberPi UI / Menu
    participant Loop as Riadiaca slučka (jazda)
    participant Sens as Senzory (Ultra, QuadRGB, IMU)
    participant Mot as Motory mBot2

    Hrac->>UI: Stlačí A (štart jazdy)
    UI->>Loop: odpocet() (3 s)
    loop 27 vzoriek počas 3 s (auto stojí)
        Loop->>Sens: zrychlenie()
        Sens-->>Loop: (ax, ay, az)
    end
    Note over Loop: Vypočíta pokojový základ zrýchlenia

    loop Každých 20 ms (PERIODA_S)
        Loop->>Sens: vzdialenost()
        Sens-->>Loop: d (cm)
        alt 2 merania za sebou d <= STOP_CM (8 cm)
            Loop->>Mot: zastav() -> drive_power(0, 0)
            Note over Loop: dovod = "ciel", koniec slučky
        else Pokračuje jazda
            Loop->>Loop: cielovy_vykon(rychlost, faktor_rozjazdu, faktor_brzdenia)
            opt Trasa == Ciara
                Loop->>Sens: vidi_ciaru(), odchylka_ciary()
                Sens-->>Loop: stav, odchylka (-100..100)
                Loop->>Loop: vykon_kolies(vykon, odchylka, zatacanie)
            end
            Loop->>Mot: jazdi(lave, prave)
            Loop->>Sens: zrychlenie()
            Sens-->>Loop: vzorka -> otrasy.pridaj()
        end
    end

    Loop-->>UI: (cas, otrasy, dovod)
    UI->>Hrac: "Je lopticka v nadobe? A=ano, B=spadla"
    Hrac->>UI: Stlačí A alebo B
    UI->>Hrac: Zobrazí čas, otrasy, špičku, rekord (LED zelená/červená)
```

---

## 6. Implementation: Štruktúra modulov a tried (`nerozlej.py`)

Diagram zachytáva oddelenie čistej logiky (testovateľnej na PC bez hardvéru) od hardvérovej vrstvy CyberPi/mBot2.

```mermaid
classDiagram
    class Konfiguracia {
        +VERZIA = "0.1"
        +SMER_CIARY = 1
        +STOP_CM = 8
        +MIN_VYKON = 15
        +CIARA_STRATENA_S = 0.5
        +MAX_JAZDA_S = 60
        +PERIODA_S = 0.02
        +PARAMETRE
    }

    class CistaLogika {
        +obmedz(hodnota, dole, hore)
        +predvolene_hodnoty()
        +platne_hodnoty(hodnoty)
        +zmen_parameter(hodnoty, index, smer)
        +faktor_rozjazdu(t, rozjazd_s)
        +faktor_brzdenia(vzdialenost_cm, brzdenie_cm)
        +cielovy_vykon(rychlost, f_rozjazd, f_brzda)
        +vykon_kolies(zaklad, odchylka, zatacanie, smer)
        +odchylka_zrychlenia(vzorka, zaklad)
        +najlepsi_cas(historia)
    }

    class Otrasy {
        +zaklad: tuple
        +sucet: float
        +pocet: int
        +spicka: float
        +pridaj(vzorka)
        +priemer() float
    }

    class HardverovaVrstva {
        +cas() float
        +jazdi(lave, prave)
        +zastav()
        +vzdialenost() float
        +odchylka_ciary() int
        +vidi_ciaru() bool
        +zrychlenie() tuple
        +stlacene(meno) bool
        +novy_displej(text)
        +led(r, g, b)
    }

    class ObrazovkyAplikacie {
        +main()
        +text_menu(vyber, hodnoty, historia)
        +odpocet()
        +jazda(hodnoty)
        +opytaj_loptu()
        +ukaz_vysledok(v, historia)
        +ukaz_historiu(historia)
        +test_senzorov()
    }

    class PCTesty {
        +CyberPiStub (IS_STUB = True)
        +20 unit testov
    }

    ObrazovkyAplikacie --> CistaLogika : používa výpočty
    ObrazovkyAplikacie --> Otrasy : meria otrasy jazdy
    ObrazovkyAplikacie --> HardverovaVrstva : ovláda mBot2
    CistaLogika --> Konfiguracia : číta limity
    Otrasy --> CistaLogika : odchylka_zrychlenia()
    PCTesty ..> CistaLogika : overuje bez HW
    PCTesty ..> Otrasy : overuje výpočty
```

---

## 7. Testing & Verification: Sledovateľnosť požiadaviek (V-model)

Prepojenie požiadaviek z fázy Analysis s automatizovanými PC testami a fyzickými akceptačnými testami N1–N6 v SmartLabe.

```mermaid
flowchart LR
    subgraph Poziadavky["Požiadavky (Must)"]
        R1["Bezpečnosť: stop pri prekážke, B, strate čiary"]
        R2["Sledovanie čiary so zákrutou"]
        R3["Nastaviteľné parametre jazdy"]
        R4["Meranie času a otrasov (kompromis)"]
        R5["3D nádoba bez zakrytia ovládania"]
        R6["Použiteľnosť pre učiteľa a študenta"]
    end

    subgraph Overenie["Verifikácia a validácia (SPLNENÉ)"]
        T_PC["PC Unit testy (20/20)<br/>mbot2/test/test_nerozlej.py"]
        N1["N1: Stop pred stenou (5/5)"]
        N2["N2: Čiara so zákrutou (5/5)"]
        N3["N3: Viditeľný vplyv parametrov"]
        N4["N4: Kompromis rýchlosť vs. loptička"]
        N5["N5: Stop po štarte, B, zdvihnutí"]
        N6["N6: Spustenie bez našej pomoci"]
    end

    R1 --> T_PC
    R1 --> N1
    R1 --> N5
    R2 --> T_PC
    R2 --> N2
    R3 --> T_PC
    R3 --> N3
    R4 --> T_PC
    R4 --> N4
    R5 --> N4
    R6 --> N6
```

