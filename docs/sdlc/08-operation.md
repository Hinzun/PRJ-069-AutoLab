# 08 Operation

## Hra na hodine

1. Učiteľ nalepí trasu z izolačnej pásky (rovnú alebo so zákrutou) a na koniec postaví prekážku ako „stôl“.
2. Nahrá do auta program podľa [mbot2/README.md](../../mbot2/README.md) a nasadí nádobu s loptičkou.
3. Hráč joystickom nastaví jazdu a stlačí A. Po odpočte auto ide samo.
4. Po jazde hráč zadá, či loptička ostala v nádobe, a zapíše čas a otrasy do pracovného listu.
5. Hráči porovnajú nastavenia a hľadajú najrýchlejšiu jazdu bez pádu loptičky.

Podrobný návod a pracovný list pre učiteľa sú TODO.

## Bezpečnosť

- Po zapnutí auto stojí, kým hráč nespustí jazdu.
- Auto zastaví pred prekážkou, pri strate čiary, tlačidlom B, po 60 s, pri zaseknutí a pri chybe senzora vzdialenosti. Motory stoja aj vtedy, keď program spadne na chybe.
- V nádobe je len loptička, nikdy voda.
- Trasa nemá viesť k hrane stola.

## Údržba

- Konštanty na doladenie pre konkrétne auto a podlahu sú opísané v [mbot2/README.md](../../mbot2/README.md#nahratie-a-prvý-test-v-labe).
- Test senzorov v menu ukáže hodnoty senzorov a batériu bez jazdy.
