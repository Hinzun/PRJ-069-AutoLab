# 02 Top Level Architecture

## Hranica systému

Systém tvorí auto s programom, nádoba s loptičkou a trasa. Hráč a učiteľ sú mimo systému, s autom komunikujú cez joystick, tlačidlá a displej.

```mermaid
flowchart LR
    H((Hráč)) -->|"joystick, tlačidlá A a B"| A
    A -->|"displej, LED, zvuk"| H
    subgraph S[Systém Nerozlej]
        A["Auto mBot2<br/>s programom Nerozlej"]
        N[Nádoba s loptičkou]
        T["Trasa z izolačnej pásky<br/>a prekážka v cieli"]
        A -- vezie --> N
        A -- "sleduje čiaru,<br/>meria vzdialenosť" --> T
    end
    U((Učiteľ)) -->|"pripraví trasu,<br/>nahrá program"| S
```

## Príčinné väzby

Diagram ukazuje, prečo hra nemá jedno správne nastavenie. Znamienko + znamená, že keď rastie príčina, rastie aj následok; znamienko − znamená opak.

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

Sú tu dve vyrovnávajúce slučky: dlhý čas ťahá hráča k vyššej rýchlosti a pády loptičky ho zas spomaľujú. Skóre z času a otrasov hráčovi ukazuje, kde je medzi nimi rovnováha. Zdroj je v [Nerozlej, Systémový pohľad](../moznost-nerozlej.md#systémový-pohľad), diagram treba prekresliť aj do triedneho EA modelu.
