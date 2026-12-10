# Italy (IT): dataset leads

Discovery question: "Which datasets or registers identify the drinking-water source per comune, operator or supply
zone, covering a whole region or the whole country?" Compiled by the maintainer on 2026-12-10 from the leads the
regional searches opened and used (see each `IT_<REGION>_README.md`); add your own rows, never delete others.

| Lead | URL | Checked | Verdict | What it gives |
|---|---|---|---|---|
| ISTAT, Censimento delle acque per uso civile 2020 | https://www.istat.it/tavole-di-dati/censimento-delle-acque-per-uso-civile-anno-2020/ | 2026-12-10 | partial | Abstraction for drinking water by source (wells, springs, surface) per region; no comune-level split. Already the labelled regional average on the map. |
| ATERSIR, Piani d'Ambito SII (Emilia-Romagna sub-ambiti) | https://atersir.it/sites/default/files/2024-04/PDA_REGGIO%20EMILIA.pdf | 2026-12-10 | usable | Volumes by source per sub-ambito and per operator (e.g. Reggio Emilia 81% wells, 8% springs, 11% surface), with the intakes. Every region's ATO / EGA has a Piano d'Ambito: look for its chapter on "fonti di approvvigionamento". |
| ATO Genovese, Piano d'Ambito 2009–2032 | https://dati.cittametropolitana.genova.it/sites/default/files/PianificazioneTerritorio/PianoAmbito-2009-2032.pdf | 2026-12-10 | usable | Supply systems of the Genova ATO with their reservoirs, river intakes and well fields, and the comuni each system serves. |
| Regione Siciliana, PRGA 2006 (PTA allegato 17) | https://www.regione.sicilia.it/system/files/2021-07/all.17%20-%20prga.pdf | 2026-12-10 | usable | Resources per comune for each Sicilian ATO, with volumes: a region-wide table. |
| Siciliacque, Infrastrutture | https://www.siciliacque.it/chi-siamo/infrastrutture/ | 2026-12-10 | usable | Bulk supplier: raw water of each treatment plant (reservoir, river), well fields and spring groups. |
| Acquedotto Lucano, Infrastrutture gestite | https://www.acquedottolucano.it/infrastrutture-gestite | 2026-12-10 | partial | Regional operator of Basilicata: 130 comuni, wells, spring groups and treatment plants by scheme; shares by scheme, not by comune. |
| ARPA Marche, Libro bianco (per province) | https://www.arpa.marche.it/images/pdf/libro_bianco/Libro-bianco-Ancona.pdf | 2026-12-10 | usable | Per-comune intakes and supply for each province of Marche (also Macerata and Ascoli Piceno editions). |
| AUBAC, Osservatorio permanente sugli utilizzi idrici (May 2025) | https://cms.aubac.it/sites/default/files/2025-06/Presentazione%20Osservatorio%20AUBAC%20Maggio%202025.pdf | 2026-12-10 | partial | District authority of the central Apennines: operator statements and works per comune (Lazio, Abruzzo, Umbria, Marche); names intakes, rarely shares. |
| Acqualatina, Qualità dell'acqua per Comune | https://www.acqualatina.it/qualita-dellacqua-per-comune/ | 2026-12-10 | usable | Per-comune (some split into zones) page with the sources supplying it, for ATO4 Lazio Meridionale. |
| ISPRA, Annuario dei dati ambientali | https://annuario.isprambiente.it/ | earlier | wrong level | Abstraction and water bodies by region; cross-check only. |
| ARERA | https://www.arera.it/ | earlier | no source type | Operator performance and tariffs; no source type. |

## What this means for the search

- No national table gives the source per comune. The region-wide sources are the **Piani d'Ambito** of each ATO / EGA
  (Ente di Governo d'Ambito) and the regional water plans (PRGA, Piano di Tutela delle Acque annexes): check them first
  for every region, before any comune.
- Then the large operators and bulk suppliers (Acea ATO2, SMAT, MM, Hera, Iren, Acquedotto Pugliese, Siciliacque,
  Sorical, Abbanoa, Acquedotto Lucano), with the comuni they list as served.
- Rows filled from one of these start `notes` with `region-wide: <dataset name>` (CONTRIBUTING.md, "Region-wide pass").
