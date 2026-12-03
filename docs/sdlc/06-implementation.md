# 06 Implementation

## Program

| Súbor | Čo to je |
|---|---|
| [mbot2/nerozlej.py](../../mbot2/nerozlej.py) | program pre CyberPi, verzia 0.4 |
| [mbot2/pc/nerozlej_pc.py](../../mbot2/pc/nerozlej_pc.py) | aplikácia na notebooku: nastavenia, štart, stop, tabuľka výsledkov a CSV ([návod](../../mbot2/pc/README.md)) |
| [mbot2/test/test_nerozlej.py](../../mbot2/test/test_nerozlej.py) | testy na PC so simuláciou auta |
| [mbot2/test/test_spojenie.py](../../mbot2/test/test_spojenie.py) | testy správ medzi autom a notebookom |
| [mbot2/tahak-lab.md](../../mbot2/tahak-lab.md) | postup v labe: nahratie programu a prvé testy |

Program je v MicroPythone, nie v blokoch. Textový súbor sa dá verzovať v Gite a testovať na PC a nahratie neprepíše firmvér CyberPi. Ako ho nahrať, je v [mbot2/README.md](../../mbot2/README.md).

Konštanty na doladenie v labe (smer čiary, vzdialenosť zastavenia, najnižší výkon) sú na začiatku programu, aby sa dali zmeniť priamo v labe.

## Nádoba

TODO: model (OpenSCAD a STL), nastavenia tlače, čas tlače, fotky prvej a druhej verzie.

## Fotky a video

TODO: auto s nádobou, trasa, jazda.
