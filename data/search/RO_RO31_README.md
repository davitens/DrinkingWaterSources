# Romania — Sud-Muntenia (RO31): drinking-water source search

## Region and code correction

The task originally said "RO21". In the NUTS 2021 classification **RO21 is Nord-Est** (Bacău, Botoșani, Iași, Neamț, Suceava, Vaslui). **Sud-Muntenia is RO31** (Argeș, Călărași, Dâmbovița, Giurgiu, Ialomița, Prahova, Teleorman). The files and this work therefore use **RO31**; the branch name `search/ro-ro21` is unchanged and the coordinator is correcting the PR.

The municipality list was built with a spatial join of the GISCO LAU 2021 representative points to the GISCO NUTS 2021 level-2 polygon `RO31` (see `RO_RO31/build_municipalities.py`). Result: **567 LAU units, 3,132,101 inhabitants** (POP_2021). The expected "about 600 communes and about 3 million" matches RO31, not RO21.

## Counts

- Rows: **567** (one per LAU unit)
- `found`: **94**
- `needs check`: **1** (Curtea de Argeș — two intakes named, no source type)
- `no source found`: **472**, all `notes = "not searched (time box)"` except Ploiești (searched; operator PDF blocked)
- Sourced population: **997,306 = 32%** of the file's population (target 80% not reached inside the time box)

| Category | high | medium | low | total |
|---|---|---|---|---|
| Groundwater | 48 | 15 | 24 | 87 |
| Surface water | 1 | 6 | 0 | 7 |
| **Total** | **49** | **21** | **24** | **94** |

27 rows are utility-level (`confidence = low`, "utility-level" in `notes`): 22 Argeș communes/towns in the Apa Canal 2000 service area and 5 Ialomița communes supplied from the Slobozia well field.

## Main datasets used

1. **Dâmbovița — ADI Apa Dâmbovița / Compania de Apă Târgoviște-Dâmbovița, monitoring report** (per-system source descriptions, 64 pp.):
   https://www.adiapadb.ro/public/upload/manager/files/2_Raport%20de%20monitorizare%20%20intretinere%20sisteme%20de%20alimentare%20cu%20apa%20finalizat(1).pdf
   Gives the source of each S.A.A. (mostly deep boreholes; surface water at Moreni, Pucioasa, Brănești, Vulcana Pandele, Vulcana Băi). 58 rows.
2. **Călărași — Strategia de dezvoltare durabilă a județului Călărași 2021-2027** (source by locality, urban table + rural borehole list):
   https://www.calarasi.ro/wp-content/uploads/2024/07/Strategia-de-Dezvoltare-Durabila-a-Judetului-Calarasi-pentru-perioada-2021-2027-aprobata_1.pdf
   14 rows: Danube at Călărași and Oltenița, deep boreholes in 12 communes/towns.
3. **Argeș — Planul de amenajare a teritoriului județean Argeș (2025)** and the environmental impact report for the regional water project:
   https://www.cjarges.ro/documents/10865/3007347/PATJ_Arges_II.1_Analiza_situatiei_existente.pdf/ab1d6525-21f1-4ea1-8469-ecb04ae64230
   https://www.cjarges.ro/documents/10865/2539344/Raport_P1.pdf/bf4fefa5-af4a-4789-a18d-f77dcb528ae2
   27 rows: Pitești (Lake Budeasa, surface), Câmpulung (Târgului >80%), Mioveni, Costești, Topoloveni (boreholes), and the 22 UATs of Apa Canal 2000 (deep groundwater, utility-level). Câmpulung's >80% statement is in HCL 141/2017:
   https://www.primariacampulung.ro/file-zone/registre/HCL/2017/HCL%20nr.%20141%20din%2028.11.2017.pdf
4. **Ialomița — SIDU Slobozia 2021-2027**:
   https://municipiulslobozia.ro/wp-content/uploads/documente/2026/proiecte/01.10.2026-SIDU-Slobozia-2021-2027.pdf
   5 rows: Slobozia and the communes Scânteia, Ciulnița, Cosâmbești, Mărculești, all from the 20-borehole Brâncoveni-Drajna field.
5. **Teleorman — Raport de mediu PUG Alexandria (2023)**:
   https://alexandria.ro/storage/2023/11/RAPORT-DE-MEDIU-11.11.2023-.pdf
   Alexandria: 120 deep wells in four fields (Lăceni, Orbeasca, Plosca, Peretu).
6. **Giurgiu — Strategia de dezvoltare durabilă a municipiului Giurgiu 2021-2027**:
   https://primariagiurgiu.ro/wp-content/uploads/2024/11/SDD_Mun.-Giurgiu_2021-2027-merged.pdf
   Giurgiu town: groundwater from five well fields outside the town plus two inside it.

`RO_RO31/build_csv.py` regenerates the CSV from `municipalities.csv` and a text extract of the Dâmbovița report. No PDFs or crawled pages are committed.

## What was not searched (time box)

- **Prahova**: no commune was typed. The Paltinu/Voila surface system serves "a large part" of the county, and Hidro Prahova is the sole regional operator, but its own page reports both surface intakes and 44 chlorination stations for springs/boreholes and gives no share or per-commune list; the ANAR press release on the Paltinu works names the county system, not the communes. Ploiești is separate (Apa Nova): its regulation lists surface (Doftana, Teleajen) and groundwater sources without shares, and the PDF returned HTTP 403 when opened, so it is left unverified. All Prahova rows are `not searched (time box)`.
- **Rural communes** of Călărași (36 of 50), Giurgiu, Ialomița, Teleorman and the communes of Argeș outside the Apa Canal 2000 area.
- **Dâmbovița**: the communes outside the CATD operating area and a few small systems not described in the monitoring report.
- The 20 largest places were checked only where a county/operator document was available; Câmpina, Fetești, Roșiori de Vede, Turnu Măgurele, Băicoi, Urziceni and Țăndărei remain `not searched (time box)`.

## Merge warnings

- **RO31 vs branch name**: the CSV, README and folder are `RO_RO31`; the branch is `search/ro-ro21`. The PR title/body need the RO31 correction.
- **Utility-level rows (27)**: they rest on an operator statement for its service area, not on a commune-specific source. They are marked `confidence=low` and "utility-level" in `notes`; Argeș and Ialomița are the two blocks.
- **Mioveni**: the 2025 county plan calls the Dacia-Renault 5-borehole field the main source; an older local strategy describes the Târgului surface intake at Clucereasa as ~90%. The row follows the 2025 county plan (`Groundwater`, medium) and says so in `notes`. Treat as contestable.
- **Câmpulung**: the 80% Târgului statement is from 2017; the county plan (2025) still lists both surface and groundwater sources.
- **Dâmbovița**: many rows rely on one operator monitoring report (2021); system boundaries change, and a few communes receive water from more than one system.
- **Population** is GISCO POP_2021 for every row; no population was invented.
- **No averages** were written into the CSV.

## Five found rows rechecked (URL opened, quote and category checked)

| Municipality | Category | Source | Check |
|---|---|---|---|
| Municipiul Târgoviște | Groundwater / high | Dâmbovița monitoring report | Quote "Frontul de captare care alimentează Stația de apă Lazuri cuprinde ... 35 de foraje funcționale" present in the opened PDF; borehole field, correct category. |
| Municipiul Călărași | Surface water / medium | Călărași county strategy | Table row "Sursa de alimentare: Fluviul Dunărea" present; Danube = surface. |
| Oraș Mioveni | Groundwater / medium | PATJ Argeș 2025 | Quote "Sursa principală ... Gospodăria de apă a Uzinei de Autoturisme Dacia-Renault, prin 5 foraje" present; boreholes = groundwater. |
| Municipiul Alexandria | Groundwater / high | Alexandria PUG environmental report | Quote "Sursa de apă subterană – 120 puțuri de medie și mare adâncime" present; groundwater. |
| Municipiul Slobozia | Groundwater / high | SIDU Slobozia 2021-2027 | Quote "Front captare din sursa subterană format din 20 foraje de mare adâncime (100-110 m)" present; groundwater. |
