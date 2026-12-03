# 07 Testing & Verification

## Testy na PC

59 testov. [test_nerozlej.py](../../mbot2/test/test_nerozlej.py) nahradí CyberPi simuláciou, v ktorej auto ide rovno k stene, a overuje rozsahy parametrov, menu, rozjazd, brzdenie, spomalenie v zákrute a všetky bezpečnostné zastavenia. [test_spojenie.py](../../mbot2/test/test_spojenie.py) overuje správy medzi autom a notebookom bez siete. Či auto reálne drží čiaru a či Wi-Fi funguje, neoveria.

```
python -m unittest discover -s mbot2/test -v
```

| Dátum | Výsledok |
|---|---|
| 16. 11. 2026 | 20 testov prešlo |
| 3. 12. 2026 | 43 testov prešlo (verzia 0.3) |
| 3. 12. 2026 | 59 testov prešlo (verzia 0.4 so spojením s notebookom) |

## Testy na aute

Postup prvej návštevy je v [ťaháku do labu](../../mbot2/tahak-lab.md). Výsledky zapisujeme sem a do [cesty projektu](../cesta-projektu.md).

| Dátum | Čo sme skúšali | Výsledok | Čo sme zmenili |
|---|---|---|---|
| TODO | | | |

## Akceptačné testy

Zadanie testov je v [Nerozlej](../moznost-nerozlej.md#akceptačné-testy).

| # | Test | Splnené, ak | Výsledok | Dátum |
|---|---|---|---|---|
| N1 | zastavenie pred stenou pri predvolenom nastavení | bez dotyku v 5 z 5 pokusov | TODO | |
| N2 | jazda po čiare so zákrutou | auto dôjde do cieľa v 4 z 5 pokusov | TODO | |
| N3 | zmena parametrov | pomalší rozjazd je vidieť a dlhšie brzdenie zastaví plynulejšie | TODO | |
| N4 | kompromis | pri predvolenom nastavení loptička ostane, pri 80 % bez rozjazdu a s najkratšou brzdnou dráhou spadne aspoň raz z 3 | TODO | |
| N5 | bezpečnosť | auto po zapnutí stojí, zastaví tlačidlom B aj po zdvihnutí z čiary | TODO | |
| N6 | návod | človek mimo tímu podľa návodu spustí jazdu bez našej pomoci | TODO | |
| N7 | spojenie s notebookom | nastavenie z notebooku sa prejaví v menu; Štart a STOP fungujú; B zastaví aj jazdu z notebooku; výsledok je v tabuľke a CSV | TODO | |

## Testy spojenia s notebookom

Verzia 0.4 pribudla po napísaní [ťaháku](../../mbot2/tahak-lab.md), ten ju zatiaľ nepokrýva. Postup spojenia je v [mbot2/pc/README.md](../../mbot2/pc/README.md). Pred testami treba mať pred autom voľné miesto, jazda sa môže spustiť z notebooku.

| # | Postup | Splnené, ak | Výsledok |
|---|---|---|---|
| W1 | zapnúť auto bez notebooku alebo so zlým heslom Wi-Fi | po najviac 15 s je auto v menu bez `PC` a ovláda sa joystickom | TODO |
| W2 | spojiť auto s notebookom, v okne zmeniť Rychlost a stlačiť Poslať do auta | v hlavičke menu je `PC`, nová hodnota je v menu auta; hodnota mimo rozsahu sa obmedzí a okno to napíše | TODO |
| W3 | spustiť jazdu z notebooku, počas jazdy stlačiť STOP v okne; potom znova spustiť a zastaviť tlačidlom B na aute | auto zastaví v oboch prípadoch | TODO |
| W4 | spustiť jazdu z notebooku a počas jazdy vypnúť Wi-Fi (hotspot) | auto dokončí jazdu a zastaví pred prekážkou, B ho zastaví aj bez siete | TODO |

## Tabuľka kompromisu

Tri rýchlosti, pri každej tri jazdy, ostatné nastavenia predvolené. Z tabuľky spravíme graf do prezentácie.

| Rýchlosť | Jazda | Čas (s) | Otrasy | Loptička ostala | Dôvod zastavenia |
|---|---|---|---|---|---|
| 30 % | 1 | | | | |
| 30 % | 2 | | | | |
| 30 % | 3 | | | | |
| 55 % | 1 | | | | |
| 55 % | 2 | | | | |
| 55 % | 3 | | | | |
| 80 % | 1 | | | | |
| 80 % | 2 | | | | |
| 80 % | 3 | | | | |
