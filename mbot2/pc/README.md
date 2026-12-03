# Nerozlej na notebooku

Aplikácia [nerozlej_pc.py](nerozlej_pc.py) posiela do auta nastavenia jazdy cez Wi-Fi, vie jazdu spustiť a zastaviť a výsledky jázd ukazuje v tabuľke. Každý výsledok sa hneď pridá do `vysledky.csv` vedľa programu. Súbor je v `.gitignore`, do repozitára sa nedáva sám.

Spojenie je voliteľné. Bez neho sa auto ovláda joystickom ako doteraz.

## Čo treba

- Python 3 na notebooku (tkinter je jeho súčasťou, nič sa neinštaluje)
- auto aj notebook na **tej istej Wi-Fi** (napr. hotspot z mobilu)

## Postup

1. Na notebooku spusti `python nerozlej_pc.py`. Hore v okne je **IP notebooku**.
2. V mBlocku vlož do editora `mbot2/nerozlej.py` a na začiatku vyplň `WIFI_MENO`, `WIFI_HESLO` a `PC_IP` (IP z kroku 1). Nahraj do auta.
3. Auto po zapnutí ukáže „Pripajam...“. Keď sa pripojí, v hlavičke menu je `PC` a v okne „Auto: v menu“.
4. Nastavenia posuň v okne a stlač **Poslať do auta** alebo rovno **▶ Štart**.

**Meno a heslo Wi-Fi nikdy necommituj.** Repozitár je verejný. Vpisuj ich len do kópie v mBlocku. Ak sa zmenia, uprav ich tam znova.

## Ako to funguje

Správy idú cez UDP na port 5005 ako text `kluc=hodnota;kluc=hodnota`.

| Smer | Správa | Kedy |
|---|---|---|
| auto → PC | `HELLO` s verziou, stavom a nastaveniami | každú sekundu mimo jazdy a po každej zmene |
| auto → PC | `DEF` s rozsahmi nastavení | keď si ich PC vypýta, okno sa podľa nich postaví samo |
| auto → PC | `RES` s výsledkom jazdy | opakovane, kým PC nepotvrdí (`ACK`), najviac 20-krát |
| PC → auto | `SET`, `START`, `STOP`, `LOPTA 1` / `LOPTA 0`, `MENU` | po kliknutí v okne |

- Auto nastavenia z notebooku obmedzí na rovnaké rozsahy ako pri joysticku, vrátane najkratšej brzdnej dráhy. Ak niečo upraví, okno to napíše.
- Počas jazdy auto zo siete číta len `STOP` a nič neposiela. Okno vtedy ukazuje „Auto: jazdí“.
- Tlačidlo B na aute jazdu zastaví vždy, aj keď Wi-Fi vypadne.
- Na obrazovke Test senzorov a Vysledky auto sieť neobsluhuje. Okno vtedy píše, že sa auto neozýva, to je v poriadku.

## Keď to nejde

| Problém | Čo skúsiť |
|---|---|
| auto ukazuje „Pripajam...“ a po 15 s ide do menu bez `PC` | iné meno alebo heslo Wi-Fi, alebo sieť na 5 GHz (CyberPi vie len 2,4 GHz) |
| auto má `PC`, ale okno stále „čakám…“ | zlá `PC_IP`, alebo firewall vo Windows blokuje Python; povoľ ho pre súkromné siete |
| okno hlási, že port 5005 je obsadený | beží ešte jedna kópia programu, zavri ju |

## Testy

Logika správ na oboch stranách sa testuje bez siete: `python -m unittest discover -s mbot2/test -v` z koreňa repozitára. Okno samotné testy nespúšťajú.
