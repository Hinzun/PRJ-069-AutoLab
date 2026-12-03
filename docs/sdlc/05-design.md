# 05 Design

## Stavy programu

```mermaid
stateDiagram-v2
    [*] --> Menu: zapnutie, motory stoja
    Menu --> Menu: joystick mení výber a hodnoty
    Menu --> Odpocet: A na nastaveniach alebo Štart z notebooku
    Menu --> Vysledky: A na Vysledky
    Menu --> TestSenzorov: A na Test senzorov
    Vysledky --> Menu
    TestSenzorov --> Menu
    Odpocet --> Menu: B alebo STOP z notebooku
    Odpocet --> Jazda: po 3 s
    Jazda --> OtazkaLopta: cieľ, bezpečnostné zastavenie alebo STOP z notebooku
    OtazkaLopta --> Vysledok: A alebo B na aute, alebo odpoveď z notebooku
    Vysledok --> Menu
```

Počas odpočtu auto stojí a meria zrýchlenie v pokoji, voči ktorému sa potom počítajú otrasy.

Keď je auto spojené s notebookom, v hlavičke menu je `PC`. Nastavenia z notebooku sa použijú, len keď je auto v menu. Tlačidlá na aute fungujú stále a B jazdu zastaví vždy, aj keď Wi-Fi vypadne.

## Ako sa počíta výkon motorov

Výkon = Rychlost × min(rozjazd, brzdenie) × spomalenie v zákrute.

- **Rozjazd:** výkon rastie od nuly k nastavenej rýchlosti za nastavený čas.
- **Brzdenie:** keď je prekážka bližšie ako 8 cm + Brzdna draha, výkon klesá úmerne vzdialenosti. Pri 8 cm auto zastaví.
- **Zákruta:** čím je auto ďalej od stredu čiary, tým viac spomalí podľa nastavenia Rychl. v zakr.
- **Zatáčanie:** spomalí sa vnútorné koleso, vonkajšie sa nezrýchli. Žiadne koleso nejde rýchlejšie, než hráč nastavil.
- **Najkratšia brzdná dráha** rastie so štvorcom rýchlosti, pri 80 % je 35 cm, aby auto vždy stihlo zastaviť.

Nastavenia, rozsahy a kroky sú v [Nerozlej, Nastavenia](../moznost-nerozlej.md#nastavenia), priebeh jazdy v [Nerozlej, Jazda](../moznost-nerozlej.md#jazda).

## Nádoba

TODO po prvej návšteve labu: rozmery auta a loptičky, miesto na aute, kartónový model.

Plán:

- jedna nádoba s držiakom, ktorý nezakryje displej, joystick ani senzory
- model v OpenSCAD s parametrami (priemer, hĺbka, hrúbka steny), aby sa dal po prvej tlači ľahko upraviť
- najprv kartónový model, potom tlač; obe verzie odfotíme
- zvažujeme aj hotový tanierik namiesto vytlačenej nádoby; vytlačili by sme potom len držiak, ktorým sa pripevní na auto
