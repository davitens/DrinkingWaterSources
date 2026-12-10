# Romania — Sud-Muntenia (RO31): drinking-water source search

## Region and code correction

The task originally said "RO21". In the NUTS 2021 classification **RO21 is Nord-Est** (Bacău, Botoșani, Iași, Neamț, Suceava, Vaslui). **Sud-Muntenia is RO31** (Argeș, Călărași, Dâmbovița, Giurgiu, Ialomița, Prahova, Teleorman). The files and this work therefore use **RO31**; the first branch was named `search/ro-ro21`; this follow-up branch is `search/ro-ro31b`.

The municipality list was built with a spatial join of the GISCO LAU 2021 representative points to the GISCO NUTS 2021 level-2 polygon `RO31` (see `RO_RO31/build_municipalities.py`). Result: **567 LAU units, 3,132,101 inhabitants** (POP_2021). The expected "about 600 communes and about 3 million" matches RO31, not RO21.

## Counts (after the second pass)

- Rows: **567** (one per LAU unit)
- `found`: **161** (94 in the first pass, **67 added in this pass**)
- `needs check`: **5** (Curtea de Argeș resolved in this pass; Băicoi, Măneciu, Blejoi, Izvoarele and Secăria added as `needs check`)
- `no source found`: **401**, all `notes = "not searched (time box)"`
- Sourced population: **1,610,324 = 51%** of the file's population (first pass: 997,306 = 32%). The 67 rows added here carry **613,018** people.

| Category | high | medium | low | total |
|---|---|---|---|---|
| Groundwater | 50 | 51 | 26 | 127 |
| Surface water | 2 | 26 | 4 | 32 |
| Mixed | 0 | 1 | 1 | 2 |
| **Total** | **52** | **78** | **31** | **161** |

**33 rows are utility- or zone-level** (`confidence = low` and "utility-level" in `notes`): 22 Argeș communes/towns in the Apa Canal 2000 service area, 5 Ialomița communes supplied from the Slobozia well field, Mizil and Urlați (one 2008 master-plan statement for the Băltești well field) and the four communes of the Curtea de Argeș water zone (Băiculești, Albeștii de Argeș, Valea Iașului, Valea Danului).

## Main datasets used

1. **Prahova — DSP Prahova, county drinking-water reports** (2023, 2024 and 2025 editions), the main source of this pass (61 rows: 57 `found` and 4 `needs check`):
   - 2025: https://www.dspph.ro/wp-content/uploads/2026/06/Raport-jude_ean-calitate-apa-2025.docx
   - 2024: https://www.dspph.ro/wp-content/uploads/2025/04/Raport-judetean-calitate-apa-2024.pdf
   - 2023: https://www.dspph.ro/wp-content/uploads/2015/12/Raport-judetean-calitate-apa-2023-.pdf
   - index page: https://www.dspph.ro/supraveghere-in-sanatate-publica/

   One block per supply zone (ZAA/ZAP) that had a non-conformity, with `Sursa de apă: profunzime/suprafață (nume)` — in 2025 also `mixtă (stația Măneciu amestec cu izvor captat)` — the consumers affected and the intake or plant. The county has 236 zones (23 large, 213 small); the reports describe about 60 of them, so a commune appears only if one of its zones failed a parameter in that year. The three years were read together to widen the coverage.
2. **Prahova — Ploiești, Apa Nova Ploiești «Producem apă potabilă»** (1 row, 221,689 people):
   http://web.archive.org/web/20250713212057/https://www.apanova-ploiesti.ro/despre-noi/cu-ce-ne-ocupam/producem-apa-potabila
   Three well fields with 40 boreholes supply about 85% of the city, the Movila Vulpii surface intake about 15%. The live page is behind a Cloudflare challenge; the Wayback capture of 2025-07-13 was read.
3. **Prahova — Primăria Băicoi, Strategia de dezvoltare durabilă 2015-2020**, which quotes the county plan town by town (2 rows: Boldești-Scăeni groundwater, Plopeni surface):
   https://primariabaicoi.ro/wp-content/uploads/2026/08/strategia-orasului-Baicoi-1.pdf
4. **Prahova — Master Plan județul Prahova (ISPA), 2008** (2 rows, utility-level: Mizil and Urlați from the Băltești well field):
   https://cjph.ro/wp-content/uploads/2021/05/MASTER-PLAN-Descriere-generala.pdf
5. **Prahova — Consiliul Județean Prahova, Strategia de dezvoltare durabilă 2021-2027 (2025 edition)**, used only to name the water body (the Măneciu dam on the Teleajen, 45.3167 N 25.9833 E) behind the Măneciu and Vălenii de Munte plants:
   https://cjph.ro/wp-content/uploads/2025/12/SDD-Prahova-noi_2025.pdf
6. **Argeș — Primăria Curtea de Argeș, SIDU 2023** (5 rows): the Oești intake in the tailrace canal of the Căpățâneni hydro plant, the silted Cerbureni reservoir intake, and the three communes of the town's water zone:
   https://www.primariacurteadearges.ro/dm_ag_curteadearges/portalcda.nsf/AllByUNID/B03D55DC47BB7D5BC2258A310028B728/%24FILE/SIDU%20Curtea%20de%20Arges_actualizata%20-august%202023.pdf

Sources of the first pass (unchanged rows): the ADI Apa Dâmbovița monitoring report, the Călărași county strategy, the Argeș county plan (PATJ 2025) and its environmental report, the Slobozia SIDU, the Alexandria PUG environmental report, the Giurgiu town strategy and Apa Canal 2000's board profile. Their URLs are in the rows and in `RO/leads.md`.

`RO_RO31/build_csv.py` regenerates the first-pass rows from `municipalities.csv` and a text extract of the Dâmbovița report; `RO_RO31/apply_prahova.py` writes every row added in this pass (edit `ROWS` and re-run; it never overwrites a `found` row). No PDFs or crawled pages are committed.

## What was not searched (time box)

- **Prahova towns still without a source**: Breaza (15,847), Comarnic (11,790), Sinaia (10,824), Azuga (4,569) and the smaller urban communes (Poiana Câmpina, Bănești, Brebu, Cornu, Bărcănești, Păulești). The county plan of 2008 says the Valea Azugii system supplies Azuga, Bușteni and Sinaia and the Valea lui Conci plant supplies Comarnic, but the 2024/2025 reports show Bușteni on groundwater, so that 2008 statement was not reused for the others.
- **Rural communes** of Călărași (36 of 50), Giurgiu, Ialomița, Teleorman and the communes of Argeș outside the Apa Canal 2000 area and the Curtea de Argeș zone.
- **Dâmbovița**: the communes outside the CATD operating area. The 2025 county report (https://dspdambovita.ro/documente/3323/RAPORT_JUDETEAN_CALITATEA_APEI_POTABILE_-_2025.pdf) lists 73 zones but no non-conformity, so it gives no source type.
- **Teleorman**: the 2024 county report (https://dsptr.ro/doc/rapoarte-apa/2025/raport-judetean-calitatea-apei-potabile-teleorman-2024.pdf) identifies its 71 zones only by code (ROTR_L_01 …) with no locality name and no code → locality table; unusable per commune.
- **Ialomița**: the DSP page (https://www.dspialomita.ro/calitatea_apei.html) builds its report links with a script and no PDF URL could be read.

## Merge warnings

- **RO31 vs branch name**: the CSV, README and folder are `RO_RO31`; the first branch was `search/ro-ro21`, this one is `search/ro-ro31b`. The PR title/body need the RO31 correction.
- **Utility-level rows (33)**: they rest on an operator or zone statement, not on a commune-specific source (`confidence=low`, "utility-level" in `notes`).
- **Prahova rows rest on zones, not on whole communes.** Each `found` row quotes the supply zone the report names for that commune (or for a village of it). A commune with several zones is typed only when every zone named for it is of one kind; where the zones differ, the row is `needs check` (Băicoi, Măneciu, Blejoi, Izvoarele, Secăria). The reports describe only zones that had a non-conformity, so a commune's other zones may be of another kind.
- **Secăria**: the 2025 report gives `suprafață (priză pârâu Valea Mierlelor)`, the 2024 report the same zone as `profunzime`. Left `needs check`.
- **Drajna** is `Mixed` because the report itself calls four of its five zones `mixtă (stația Măneciu amestec cu izvor captat)`; no share is given.
- **Bătrâni**: only the `Bătrâni` zone (surface, Măneciu plant) is typed; the report's `Catunu` zone (mixed) belongs to Drajna, not to Bătrâni (the commune has only Bătrâni and Poiana Mare).
- **Mizil and Urlați** rest on a 2008 master-plan sentence about the Băltești well field; the 2025 report still shows the neighbouring Gornet zone on `stația Bălțești - foraje`, but the towns' supply may have changed.
- **Ploiești**: the operator's 2026 page (85% groundwater / 15% surface) contradicts the 2008 county plan, which called Paltinu and Măneciu the city's most important sources. The operator's current figure is used; the live page needed the Wayback capture.
- **Mioveni**: the 2025 county plan calls the Dacia-Renault 5-borehole field the main source; an older local strategy describes the Târgului surface intake at Clucereasa as ~90%. The row follows the 2025 county plan (`Groundwater`, medium) and says so in `notes`. Treat as contestable.
- **Câmpulung**: the 80% Târgului statement is from 2017; the county plan (2025) still lists both surface and groundwater sources.
- **Târgoviște (first pass, corrected here)**: the evidence quoted "35 de foaje funcționale", which is not in the monitoring report — the Lazuri front is "9 foraje funcționale și 1 foraj nefuncțional", plus 5 at Ulmi and 20 at Văcărești. The quote was replaced with the report's own wording; the category (groundwater) and `high` confidence are unchanged.
- **Water bodies**: 15 of the 34 surface/mixed rows name one. Only Câmpina and Florești name the Doftana intake explicitly; the rows served by the Măneciu and Vălenii de Munte plants take "Teleajen (Măneciu reservoir)" from the county strategy, with the dam's coordinates from the same document (noted in each row).
- **Population** is GISCO POP_2021 for every row; no population was invented.
- **No averages** were written into the CSV.

## Reuse terms

`RO/reuse.csv` now records every source behind a `found` or `needs check` row (it did not exist after the first pass; the nine first-pass sources are entered as `not checked` with a note).

| reuse | `found` rows |
|---|---|
| `not checked` (first-pass sources) | 94 |
| `not stated` (DSP Prahova reports; Curtea de Argeș SIDU) | 64 |
| `not allowed` (Apa Nova Ploiești, Primăria Băicoi — "toate drepturile rezervate") | 3 |

`not allowed` sources: **Apa Nova Ploiești** (site footer: "© 2025 APA NOVA Ploiești SRL - Toate drepturile rezervate") and **Primăria Orașului Băicoi** ("© 2026. Toate drepturile rezervate.").

## Five found rows rechecked (URL opened, quote and category checked)

| Municipality | Category | Source | Check |
|---|---|---|---|
| Municipiul Ploiești | Groundwater / high | Apa Nova Ploiești, «Producem apă potabilă» | Wayback capture opened: "Sursele subterane au trei fronturi de captare cu un total de 40 de foraje … aproximativ 85% din populația orașului" and "aproximativ 15% din populația municipiului" both present; operator-level split, groundwater majority. |
| Municipiul Câmpina | Surface water / medium | DSP Prahova report 2024 | "Sursa de apă: profunzime/suprafață (nume): suprafata (priza rau Doftana)" present in the opened PDF; Doftana intake = surface water. |
| Drajna | Mixed / medium | DSP Prahova report 2025 | Four occurrences of "mixta (statia de apa Maneciu amestec cu izvor captat)" in the opened docx (Ogretin, Drajna de Sus, Poiana Mierlei, Cătunu) and one "suprafata (statie Maneciu)" for Drajna de Jos; the report's own category is used. |
| Municipiul Târgoviște | Groundwater / high | ADI Apa Dâmbovița monitoring report | PDF opened: "Frontul de captare care alimentează Stația de apă Lazuri cuprinde … 9 foraje funcționale și 1 foraj nefuncțional … 5 foraje … 20 de foraje"; borehole fields = groundwater. The row's quote was corrected (see merge warnings). |
| Municipiul Câmpulung | Surface water / medium | Primăria Câmpulung, HCL 141/2017 | PDF opened: "peste 80% din volumul de apă captat de stația de tratare a municipiului Câmpulung este asigurat din Râul Târgului"; above 50% = surface water. |
