# 01 Business

## Problém

Školy často majú robotov mBot2, ale hodiny s nimi bývajú o programovaní. Žiaci, ktorí neprogramujú, sa k nim nedostanú. Pritom sa na robotovi dá ukázať aj niečo všeobecnejšie: že rýchlejšie nie je vždy lepšie a že dobré riešenie je kompromis.

## Riešenie

Hra Nerozlej: mBot2 ako čašník vezie loptičku v 3D tlačenej nádobe po čiare k „stolu“. Hráč na aute nastaví rýchlosť, rozjazd, brzdnú dráhu a zatáčanie. Cieľom je dôjsť čo najrýchlejšie bez straty loptičky. Netreba programovať, všetko sa nastavuje joystickom na aute.

## Používatelia a hodnota

Toto je pracovná hypotéza, zatiaľ ju nikto mimo tímu neoveril.

| Kto | Čo z toho má |
|---|---|
| **Učiteľ**, ktorý už má mBoty | hotová aktivita na hodinu bez nákupu robotov: program, model nádoby, návod a pracovný list |
| **Stredoškoláci** | skúšajú kompromis medzi rýchlosťou a plynulosťou na vlastných pokusoch, výsledok vidia hneď |

## Stakeholderi

| Stakeholder | Záujem |
|---|---|
| učiteľ | aktivita sa dá pripraviť rýchlo a bezpečne |
| žiaci | hra je zrozumiteľná a dá sa vyhrať |
| SmartLab CVTI | požičiava autá a 3D tlač, autá sa nesmú poškodiť |
| cvičiaci predmetu | projekt ukazuje systémové myslenie a prácu naprieč SDLC |
| tím | projekt sa dá dokončiť s požičanými autami a občasnými návštevami labu |

## Biznisový obrázok

```mermaid
flowchart LR
    SL["SmartLab / škola<br/>mBoty a 3D tlačiareň"] -->|auto| U[Učiteľ]
    T["Tím Nerozlej<br/>GitHub"] -->|"program, model nádoby,<br/>návod, pracovný list"| U
    U -->|"hodina: trasa z pásky,<br/>loptička, auto"| Z[Žiaci]
    Z -->|"nastavia jazdu,<br/>zapíšu výsledky"| H{"kompromis:<br/>čas vs. pád loptičky"}
    H -->|"diskusia o systémovom<br/>myslení"| U
```

## Biznis model (hypotéza)

- **Otvorené materiály:** program, model nádoby, návod a pracovný list sú zadarmo na GitHube. Školy už autá majú, nádoba stojí pár centov za filament.
- **Možné pokračovanie:** workshop pre učiteľov alebo súčasť krúžku robotiky v SmartLabe.
- **Čo by to overilo:** učiteľ alebo žiak mimo tímu spustí hru podľa návodu bez našej pomoci (test N6).

Podrobnosti sú v [Nerozlej, Cieľová skupina a prínos](../moznost-nerozlej.md#cieľová-skupina-a-prínos).
