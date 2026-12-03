# 03 Solution Architecture

## Hardvér

Auto je hotový mBot2 požičaný v SmartLabe, nič sa nezapája ani nekupuje. Pribudne len 3D tlačená nádoba.

| Súčasť | Na čo ju používame |
|---|---|
| CyberPi | beží na ňom program; displej, joystick, tlačidlá A a B, akcelerometer (otrasy), LED a bzučiak |
| podvozok mBot2 s dvoma motormi | jazda; batéria v podvozku |
| senzor čiary Quad RGB | odchýlka od stredu čiary a to, či auto čiaru vidí |
| ultrazvukový senzor | vzdialenosť k prekážke v cieli: brzdenie a zastavenie |
| nádoba s držiakom (3D tlač) | vezie loptičku; nesmie zakryť displej, joystick ani senzory |

## Softvér

Celý program je jeden súbor [nerozlej.py](../../mbot2/nerozlej.py) v MicroPythone. Logika je oddelená od funkcií, ktoré čítajú senzory a ovládajú motory, preto sa dá testovať na PC so simuláciou auta.

```mermaid
flowchart TB
    subgraph CP[CyberPi: nerozlej.py]
        M["Menu<br/>nastavenia, výsledky, test senzorov"]
        J["Jazda<br/>rozjazd, sledovanie čiary, brzdenie"]
        B["Bezpečnosť<br/>prekážka, strata čiary, tlačidlo B,<br/>60 s, zaseknutie, chyba senzora"]
        V["Výsledky<br/>čas, otrasy, rekord, história"]
        M --> J --> V --> M
        B -. zastaví .-> J
    end
    JOY[joystick a tlačidlá] --> M
    QRGB[senzor čiary] --> J
    US[ultrazvukový senzor] --> J
    US --> B
    ACC[akcelerometer] --> V
    J --> MOT[motory]
    M --> DISP[displej]
    V --> DISP
```

## Nástroje

| Nástroj | Na čo |
|---|---|
| mBlock 5, režim Upload | nahratie programu do CyberPi cez USB-C |
| Python 3 a `unittest` | testy logiky na PC so simuláciou CyberPi |
| Git a GitHub | verzie programu a dokumentácie, tímová práca |
| 3D tlačiareň v SmartLabe | nádoba s držiakom |
| Enterprise Architect | diagramy v triednom modeli |
