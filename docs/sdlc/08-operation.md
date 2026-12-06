# 08 Operation

## Hra na hodine

1. Učiteľ nalepí trasu z izolačnej pásky (rovnú alebo so zákrutou) a na koniec postaví prekážku ako „stôl“.
2. Nahrá do auta program podľa [mbot2/README.md](../../mbot2/README.md) a nasadí nádobu s loptičkou.
3. Hráč joystickom nastaví jazdu a stlačí A. Po odpočte auto ide samo.
4. Po jazde hráč zadá, či loptička ostala v nádobe, a zapíše čas a otrasy do pracovného listu.
5. Hráči porovnajú nastavenia a hľadajú najrýchlejšiu jazdu bez pádu loptičky.

Namiesto joysticku sa dá jazda nastaviť a spustiť aj z notebooku cez Wi-Fi (od verzie 0.4). Výsledky všetkých jázd sa vtedy ukladajú do tabuľky a CSV, takže ich hráči nemusia prepisovať. Postup je v [mbot2/pc/README.md](../../mbot2/pc/README.md). CyberPi vie len Wi-Fi na 2,4 GHz, poslúži hotspot z mobilu. Meno a heslo Wi-Fi sa vpisujú len do kópie programu v mBlocku, nikdy do repozitára.

Pracovné verzie návodu a pracovného listu (Adrián, 6. 12. 2026, vygenerované s AI, do odovzdania sa budú meniť):

- [Príručka pre žiakov](../materialy/nerozlej-prirucka.pdf): ovládanie, nastavenia, priebeh jazdy, výsledky, riešenie problémov, bezpečnosť a strana pre učiteľa
- [Misie a súboje](../materialy/nerozlej-misie-a-suboje.pdf): zošit úloh, 8 sólo misií, 6 súbojov medzi tímami a jedna misia pre celú triedu

Údaje v nich treba pred odovzdaním overiť na aute, hlavne rozsahy nastavení a najkratšie brzdné dráhy.

## Bezpečnosť

- Po zapnutí auto stojí, kým hráč nespustí jazdu.
- Tlačidlo B zastaví jazdu vždy, aj keď ju spustil notebook a aj keď vypadne Wi-Fi.
- Auto zastaví pred prekážkou, pri strate čiary (po 1,5 s), tlačidlom B, po 60 s, pri zaseknutí a pri chybe senzora vzdialenosti. Motory stoja aj vtedy, keď program spadne na chybe.
- V nádobe je len loptička, nikdy voda.
- Trasa nemá viesť k hrane stola.

## Údržba

- Konštanty na doladenie pre konkrétne auto a podlahu sú opísané v [mbot2/README.md](../../mbot2/README.md#nahratie-a-prvý-test-v-labe).
- Test senzorov v menu ukáže hodnoty senzorov a batériu bez jazdy.
