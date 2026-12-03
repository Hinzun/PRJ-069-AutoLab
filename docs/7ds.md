# Nerozlej podľa 7Ds

Predmet okrem SDLC používa aj rámec 7Ds. Nepíšeme nič dvakrát: každá oblasť odkazuje na dokumenty, ktoré už máme.

| Oblasť | Čo tam patrí | Kde to máme |
|---|---|---|
| **D1 Management** | ciele, plán, rozhodnutia, riziká, evidencia práce | [stav projektu](stav-projektu.md) (kroky a rozhodnutia), [cesta projektu](cesta-projektu.md), [riziká](moznost-nerozlej.md#riziká), denníky aktivít v osobných repozitároch |
| **D2 Motivation** | stakeholderi, prečo projekt robíme, vízia | [01 Business](sdlc/01-business.md), [prečo Nerozlej](stav-projektu.md#prečo-nerozlej) |
| **D3 Analysis** | zdroje, požiadavky, obmedzenia | [04 Analysis](sdlc/04-analysis.md), [požiadavky predmetu](poziadavky-predmetu.md), [vzory z minulých rokov](vzory-projektov.md) |
| **D4 Design** | architektúra, súčasti, priebeh, vizuály | [02 Top Level Architecture](sdlc/02-top-level-architecture.md), [03 Solution Architecture](sdlc/03-solution-architecture.md), [05 Design](sdlc/05-design.md) |
| **D5 Implementation** | realizácia | [06 Implementation](sdlc/06-implementation.md), [program](../mbot2/README.md) |
| **D6 Verification & Testing** | testy a ich výsledky | [07 Testing & Verification](sdlc/07-testing.md) |
| **D7 Lessons Learned** | čo sme sa naučili, odporúčania | nižšie, doplníme priebežne |

## D7 Lessons Learned

Zatiaľ z [cesty projektu](cesta-projektu.md):

- **Špecifikáciu od AI treba skontrolovať.** V prvej špecifikácii pre ESP32 sme našli hardvérové aj softvérové chyby a nereálny harmonogram (29. 10. 2026).
- **Netreba hneď kupovať.** Požičané mBot2 nám ušetrili nákup, zapájanie a riziko s batériami (5. 11. 2026).
- **Menší rozsah sa oplatí.** Jedna nádoba namiesto troch a obtiažnosť cez nastavenia nám ušetrili tlač aj pokusy (16. 11. 2026).
- **Testy na PC šetria čas v labe.** Do labu chodíme len občas, preto sme logiku a bezpečnosť overili na PC so simuláciou a krajné prípady našli ešte pred prvou jazdou (3. 12. 2026).

TODO po návštevách labu: čo sa na aute správalo inak než v simulácii.
