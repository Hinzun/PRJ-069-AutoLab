# 04 Analysis

## Požiadavky

Požiadavky sú z rozsahu *Must* v [Nerozlej](../moznost-nerozlej.md#rozsah). Ku každej je test, ktorý ju overí.

| # | Požiadavka | Overí ju |
|---|---|---|
| P1 | auto sleduje čiaru a dôjde do cieľa | N2 |
| P2 | hráč nastaví rýchlosť, rozjazd, brzdnú dráhu a zatáčanie priamo na aute | N3 |
| P3 | zmena nastavenia sa prejaví na jazde | N3, N4 |
| P4 | skóre: čas, otrasy a to, či loptička ostala v nádobe | N4 |
| P5 | auto zastaví pred prekážkou v cieli | N1 |
| P6 | po zapnutí auto stojí; zastaví pri strate čiary, tlačidlom B, po 60 s, pri zaseknutí a pri chybe senzora | N5 a testy na PC |
| P7 | nádoba nezakrýva displej, joystick ani senzory | kontrola v labe |
| P8 | učiteľ spustí hru podľa návodu bez pomoci tímu | N6 |
| P9 | voliteľne: nastavenia, štart, stop a výsledky cez notebook; bezpečnosť nezávisí od siete | N7 a testy na PC |

## Obmedzenia

- Na displeji len text bez diakritiky, najviac 20 znakov na riadok.
- Každý parameter sa pred jazdou obmedzí na povolený rozsah.
- Autá sú požičané a domov si ich nepožičiame, program skúšame len pri návštevách labu.
- V nádobe žiadna voda, len loptička.
- Meno a heslo Wi-Fi sa nesmú dostať do repozitára, je verejný.
- Auto nevidí pohyb loptičky. Akcelerometer meria otrasy auta a pád loptičky zadá hráč po jazde.

## Rozhodnutia a riziká

- Rozhodnutia s dôvodmi sú v [stave projektu](../stav-projektu.md#rozhodnutia), napríklad MicroPython namiesto blokov a jedna nádoba namiesto troch.
- Riziká a čo s nimi robíme sú v [Nerozlej, Riziká](../moznost-nerozlej.md#riziká).
- Prečo Nerozlej a nie verzia s ESP32 alebo Brzdná výzva, je v [porovnaní možností](../moznost-nerozlej.md#porovnanie-možností).

## Rozpočet

| Položka | Cena |
|---|---|
| auto mBot2 | 0 €, požičané v SmartLabe |
| nádoba s držiakom | pár centov za filament, tlač v SmartLabe |
| izolačná páska a loptička | z domu alebo z labu |
| softvér | 0 €, mBlock 5 a Python sú zadarmo |

Pôvodná verzia s ESP32 by stála asi 20 až 23 € na auto ([nákupný zoznam](../../archiv/esp32/hardware/nakupny-zoznam.md)).
