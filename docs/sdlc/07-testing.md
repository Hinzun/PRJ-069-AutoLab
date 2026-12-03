# 07 Testing & Verification

## Testy na PC

43 testov v [test_nerozlej.py](../../mbot2/test/test_nerozlej.py) nahradí CyberPi simuláciou, v ktorej auto ide rovno k stene. Overujú rozsahy parametrov, menu, rozjazd, brzdenie, spomalenie v zákrute a všetky bezpečnostné zastavenia. Či auto reálne drží čiaru, neoveria.

```
python -m unittest discover -s mbot2/test -v
```

| Dátum | Výsledok |
|---|---|
| 16. 11. 2026 | 20 testov prešlo |
| 3. 12. 2026 | 43 testov prešlo |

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
