# Romania — Sud-Muntenia (RO31): drinking-water source search

## Region and code correction

The task originally said "RO21". In the NUTS 2021 classification **RO21 is Nord-Est** (Bacău, Botoșani, Iași, Neamț, Suceava, Vaslui). **Sud-Muntenia is RO31** (Argeș, Călărași, Dâmbovița, Giurgiu, Ialomița, Prahova, Teleorman). The files and this work therefore use **RO31**; the branches were `search/ro-ro21`, `search/ro-ro31b`, `search/ro-ro31c`, `search/ro-ro31d` and this follow-up `search/ro-ro31e`.

The municipality list was built with a spatial join of the GISCO LAU 2021 representative points to the GISCO NUTS 2021 level-2 polygon `RO31` (see `RO_RO31/build_municipalities.py`). Result: **567 LAU units, 3,132,101 inhabitants** (POP_2021). The expected "about 600 communes and about 3 million" matches RO31, not RO21.

`RO_RO31/counties.csv` maps every `lau_id` to its NUTS-3 county (RO311 Argeș … RO317 Teleorman), built with the same spatial join against the NUTS 2021 level-3 polygons.

## Counts (after the fourth pass)

- Rows: **567** (one per LAU unit)
- `found`: **338** (271 before this pass; **67 added here**, carrying **229,005** people)
- `needs check`: **7** (Blejoi, Izvoarele and Secăria resolved here; Adunați and Șotrile added; Măneciu, Moroeni, Buciumeni, Pietroșița and Moțăieni unchanged)
- `no source found`: **222** (18 of them carry a documented negative instead of "not searched", 9 of the 18 written in this pass)
- Sourced population: **2,412,827 = 77.0%** of the file's population (third pass: 2,183,822 = 69.7%).

| Category | high | medium | low | total |
|---|---|---|---|---|
| Groundwater | 83 | 165 | 31 | 279 |
| Surface water | 3 | 41 | 10 | 54 |
| Mixed | 0 | 4 | 1 | 5 |
| **Total** | **86** | **210** | **42** | **338** |

By county (found / units, % of the county's population): Argeș 31/102 (65.6%), Călărași 24/55 (60.6%), Dâmbovița 65/89 (81.6%), Giurgiu 19/54 (55.5%), Ialomița 54/66 (88.7%), Prahova 95/104 (95.7%), Teleorman 50/97 (70.6%).

**42 rows are utility-, system- or zone-level** (`confidence = low` and "utility-level" in `notes`). **71 rows are marked `region-wide: …`** (the Ialomița master-plan system sheets and the two documents read for a whole county in this pass, below); the map hatches them.

## Main datasets used

1. **Argeș — S.C. APA CANAL 2000 S.A. Pitești, «Master Plan apă și apă uzată, județul Argeș», varianta revizuită 2017, cap. 2 and anexa 2.10.1 «Situația actuală rural — apă»** (60 rows, the whole gain of this pass, 173,006 people):
   https://www.apacanal2000.ro/companie/masterplan (the plan is published as one archive: https://www.apacanal2000.ro/attach/mp_arges/Master%20Plan%20apa%20si%20apa%20uzata%20revizuit%202017.jj5mbg7e80.rar, 401 MB, RAR)
   Annex 2.10.1 is a ruled table of the county's 76 rural water systems: one row per locality/zone with «Populația 2012», «Populația deservită 2012», the «Captare — Foraj» columns (H in m, Q in l/s, number of boreholes) and, where the intake is not a borehole, the words «captări izvoare de suprafață», «puțuri săpate» or «drenuri». Cap. 2 states «alimentarea cu apă a populației din zonele rurale este asigurată din surse subterane (prin sisteme centralizate pentru un număr de 76 comune și prin fântâni individuale 2 comune) și din izvoare de suprafață în sistem centralizat (32 localități)». Read with `RO_RO31/apply_ro31e.py`, which types each commune from its own annex row and never overwrites a `found` row. Rucăr (drains + springs + two bank intakes, no main one) and the two communes whose annex row records no served population (Domnești, Nucșoara) are `needs check`.
2. **Teleorman — Consiliul Județean Teleorman, «Master Plan actualizat. Reabilitarea și extinderea sistemelor de alimentare cu apă și canalizare în județul Teleorman» (2010), cap. 2** (39 rows, the largest gain of this pass):
   http://www.alexandria.ro/wp-content/uploads/MP_TR_Final_Capitolul_2.pdf (chapter 1: `…/MP_TR_Final_Capitolul_1.pdf`)
   Section 2.10.1 runs through the county's **50 agglomerations** and each one has a «Surse de apa» subsection that names the intake: borehole counts and depths («2 foraje … H=149,5m» at Balaci, «6 puturi forate de medie adancime» at Lunca), horizontal drains (Furculești, Suhaia), captured crest springs (Lisa, Piatra, Viișoara, Segarcea-Vale), and the one surface system (Turnu Măgurele, the Danube — already typed by the 2024 RIM). Every new row quotes the commune's own subsection; the two communes supplied from a neighbour's system (Beciu ← Plopii-Slăvitești, Săelele ← Lunca) are `low`/utility-level. Crângu, Pietroșani and Poeni are documented negatives: the plan says the commune gave no data or that the project was "în faza de aprobare". The plan is a 2010 document (project 01.06.2009–30.11.2010, consumption data of 2007–2010); the 2024 operator RIM still describes the same five well-field systems and the Danube plant, but a rural system may have been rebuilt since.
3. **Prahova — DSP Prahova, «Raport județean privind calitatea apei potabile 2019», tabelul 1** (26 rows, plus three `needs check` resolved):
   https://www.dspph.ro/wp-content/uploads/2015/12/RAPORT-JUDETEAN-APA-2019.pdf
   The only Prahova edition that lists **every one of the county's 232 supply zones** with «Pop. ZAA», «tip sursa» and «volum apa (mc/zi)», under the legend «p=profunzime; s=suprafata; m=mixta». Read with a script for the whole county (`RO_RO31/apply_ro31d.py`, `RO_RO31/zones` extraction), applying the majority rule to the zone population: Brebu 6,279 of 6,946 on surface zones, Păulești 6,818 of 6,918, Lipănești 3,665 of 5,248 on deep groundwater, Comarnic 8,558 of 10,521 on mixed zones. The same report's summary sentences («22 au surse de suprafata (…), 55 au surse subterane …, iar 15 au surse mixte …») were used where a commune's zones cover little of its population (Tomșani, Gornet-Cricov). The 2023–2025 editions contain no such table — only the zones that failed a parameter — which is why the earlier passes could not use them for the small towns.
4. **Prahova, earlier passes** (unchanged, 69 rows before this one): the 2023, 2024 and 2025 county reports (https://www.dspph.ro/supraveghere-in-sanatate-publica/, 2025 edition `…/2026/06/Raport-jude_ean-calitate-apa-2025.docx`), the «Macheta raportare ZAP mari 2019» workbook (27 large zones with the raw-water source; https://www.dspph.ro/wp-content/uploads/2015/12/PRAHOVA-MACHETA-2019-ZAP-Mari.xlsx), Apa Nova Ploiești (Wayback 2025-07-13, 85% groundwater / 15% surface), Primăria Băicoi, the 2008 ISPA master plan (Mizil, Urlați, utility-level) and the 2025 county strategy (Măneciu dam, 45.3167 N 25.9833 E).
5. **Ialomița — Consiliul Județean Ialomița, «Actualizarea Master Planului apă-canal 2023-2052»** (45 rows, third pass):
   https://cjialomita.ro/wp-content/uploads/2023/06/pr.-hot-aprobare-master-plan-apa-canal-2023-2052.pdf
   One sheet per water system: the localities and UAT served, the operator and a "Surse" paragraph; almost every system is a well field («front de captare compus din N foraje»).
6. **Dâmbovița — A.D.I. Apa Dâmbovița, «Master Plan», capitolul 0 „Sumar executiv” (2017)** (22 rows, third pass):
   https://www.adiapadb.ro/public/upload/manager/files/Proiecte/Master-plan1.pdf
   The county's 70 supply zones and 14 subsystems with the source of each («Dragomirești – 109 foraje», «Fieni – 1 foraj … si captarea cu drenul orizontal Valea Casei», «Pucioasa – priza de suprafata din Acumularea Pucioasa»).
7. **Teleorman — S.C. APA SERV S.A., «Raport privind impactul asupra mediului» for the county regional water project (2024)** (10 rows, third pass):
   https://anmap.gov.ro/documents/27905/82765218/RIM+Apa+serv++30.09.2024.pdf
   Chapter 2.4.1 splits the 6 county systems (5 well fields, 1 Danube plant) with the well fields and the localities each serves.
8. **Călărași (+ 7 Ialomița UATs) — Primăria Oltenița, ECOAQUA feasibility study (2022)** (15 rows; 13 in the third pass, Vasilați and Plătărești here):
   https://primariaoltenita.ro/storage/2022/03/4Proiect-de-hotarare-privind-aprobarea-Studiului-de-Fezabilitate-pentru-Proiectul-regional-de-dezvoltare-a-infrastructurii-de-apa-si-apa-uzata-pentru-aria-de-operare-a-Operatorului-Reg.pdf
   A "Captarea apei" section per locality with borehole counts and depths; re-read here for the systems the earlier passes had skipped — Vasilați (§4.2.13, «captare 3 foraje», the commune had no system when the study was written) and Plătărești (§4.2.15, «captare 2 foraje», PNDL project operational).
9. **Giurgiu — S.C. APA SERVICE S.A. Giurgiu, «Master Plan revizuit», cap. 2** (16 rows, third pass):
   https://apagiurgiu.ro/wp-content/uploads/2022/05/03102016-Cap.2-Analiza-situatiei-existente1.pdf (index: https://apagiurgiu.ro/master-plan/)
   Sections 2.10.1–2.10.19, one per locality of the operator's area, each with a "Captarea" paragraph.
10. **Argeș, Călărași, Slobozia, Alexandria (first/second passes, unchanged)**: the ADI Apa Dâmbovița monitoring report, the Călărași county strategy, the Argeș PATJ (urban systems and the county count of 145 boreholes, 32 spring intakes, 31 dug wells, 9 drains and 2 bank intakes), the Slobozia SIDU, the Alexandria PUG environmental report, the Giurgiu town strategy, Apa Canal 2000's board profile, the Curtea de Argeș SIDU 2023 and the Argeș regional-project environmental impact report.

Helper scripts: `RO_RO31/build_municipalities.py`, `build_csv.py`, `apply_prahova.py` (passes 1–2), `apply_ro31c.py` (third pass) and `apply_ro31d.py` (this pass; edit `ROWS`/the `tr()`/`ph()` calls and re-run — it never overwrites a `found` row). `RO_RO31/counties.csv` is the lau_id → NUTS-3 map. No PDFs or crawled pages are committed.

## What was not searched (time box)

- **Argeș (11 units left)**: Țițești, Schitu Golești, Lerești, Valea Mare Pravăț, Budeasa, Bughea de Jos, Bughea de Sus and Băbana do not appear in annex 2.10.1 (the annex covers 76 rural systems), and their supply is not described in cap. 2 either; Rucăr, Domnești and Nucșoara are `needs check` (see the warnings). DSP Argeș publishes no county drinking-water report and its new site hides the document index behind a JS API (see `RO/leads.md`), so these eight need a commune-by-commune search.
- **Teleorman (47 of 97 units)**: the 2010 master plan covers 50 agglomerations; the communes without a section (Botoroaga, Buzescu, Cervenia, Conțești, Izvoarele, Mereni, Nanov, Olteni, Scrioaștea, Smârdioasa, Trivalea-Moșteni, Vârtoape, Vitănești …) have neither a section in the plan nor a source in the DSP workbooks, whose small-zone annexes carry no source column. The 2023 DSP «Raport mediu PN V» ties ZAP names to villages but gives no kind. County averages were not used: the plan states «Resursele de apa subterana … reprezinta aproximativ 70% din volumul total de apa captata», which is a county figure for the README only.
- **Prahova (9 units)**: Vărbilău, Râfov, Lapoș, Salcia, Provița de Jos and Provița de Sus are the six of the report's 12 units «aprovizionate exclusiv din surse locale» (documented negatives); Măneciu, Adunați and Șotrile stay `needs check` (the 2019 table and the 2025 report or the report's own summary disagree — see the warnings).
- **Dâmbovița communes** whose zone is only "foraje in derulare" in the 2017 plan (Corbii Mari, Cornești, Runcu, Costeștii din Vale, Bărbulețu, Uliești, Pucheni, Mogoșani, Nucet, Odobești, Cojasca, Bilciurești) — a borehole under construction is a project, not a source — and those outside the ADI (Iedera, Bezdead, Vârfuri, Brezoaele, Finta, Dobra, Malu cu Flori, Valea Lungă, Vișinești, Bucșani, Răscăeți, Tătărani, Lucieni, Niculesti). The 2025 DSP report has no non-conformity and therefore no zone source.
- **Rural Călărași and Giurgiu** outside the operators' documented area (31 and 35 units). The ECOAQUA study covers only the systems of the operator's own branches; the other communes' systems were built by PNDL/AFIR and no county document lists their intakes. DSP Călărași and DSP Giurgiu publish no water report.

### Fifth-pass rechecks (2026-12-10)

| Municipality | Category | Source | Check |
|---|---|---|---|
| Comuna Călinești (Argeș, new) | Groundwater / medium | APA Canal 2000 Argeș master plan, annex 2.10.1 | Re-extracted the annex from the archive: the row reads «Călinești 10.511 4.400 … 130÷150 8 3» (H=130÷150 m, Q=8 l/s, three boreholes) and cap. 2 says rural supply is «din surse subterane». Boreholes = Groundwater. |
| Comuna Pietroșani (Argeș, new) | Groundwater / medium | APA Canal 2000 Argeș master plan, annex 2.10.1 | Re-extracted: «Pietroșani 5.699 5.633 … 9 foraje, H=10-32 m, Q=42,34 l/s». Nine boreholes = Groundwater. |
| Oraș Bolintin-Vale (Giurgiu, earlier pass) | Groundwater / high | APA SERVICE Giurgiu master plan, cap. 2 | Re-opened the PDF (4.5 MB): «Sursa de apă a localităţii Bolintin Vale este formată din 6 puţuri de medie adâncime – 2 vechi (forajele P1 şi P2)» and «6 puţuri … 4 foraje noi». Wells = Groundwater. |
| Municipiul Pitești (Argeș, earlier pass) | Surface water / medium | Apa Canal 2000 board profile 2023 | Re-opened the PDF: «Pentru municipiul Piteşti cerinţa de apă se asigură din surse de suprafaţă şi subterane … Sursa principală de apă … este lacul Budeasa». Lake = Surface water. |
| Municipiul Ploiești (Prahova, earlier pass) | Groundwater / high | Apa Nova Ploiești, Wayback capture 2025-07-13 | Re-opened the capture: «Sursele subterane au trei fronturi de captare cu un total de 40 de foraje … aproximativ 85% din populația orașului» and «nodul hidrotehnic Movila Vulpii … aproximativ 15%». 85% = Groundwater. |

## Merge warnings

- **RO31 vs branch name**: the CSV, README and folder are `RO_RO31`; the branches were `search/ro-ro21`, `search/ro-ro31b`, `search/ro-ro31c` and `search/ro-ro31d`. The PR title/body need the RO31 correction.
- **Utility-/system-/zone-level rows (42)**: they rest on an operator, system or zone statement, not on a commune-specific source (`confidence=low`, "utility-level" in `notes`).
- **Argeș `needs check` (3)**: Rucăr's annex row lists «3 captări drenuri, 2 captări izvoare de suprafață, 2 captări de mal» with no main one; Domnești and Nucșoara list a spring capture but record no served population in 2012, so it is unclear whether the system works.
- **The Argeș master plan inventory is from 2012.** Annex 2.10.1 is «situația actuală 2012», carried over unchanged into the 2017 revision of the plan; a rural system rebuilt under PNDL or POIM since then may differ. The rows say so in `notes`.
- **The Argeș master plan is a 401 MB RAR archive.** The `source_url` of the 58 new rows points at the archive, and `notes` name the file inside it («Anexa 2.10.1 - Situatia actuala rural - apa.pdf»). Anyone re-checking must download and unpack it.
- **The Teleorman master plan is from 2010.** Its per-agglomeration sections describe the systems as they were then; the 2024 operator RIM confirms the six large systems but a rural system may have been rebuilt since. The rows say so only where the plan itself hedges.
- **Teleorman contradiction — Lita**: the 2024 RIM lists Lita among the localities of the SAA Turnu Măgurele (Danube), and the third pass typed it `Surface water`/utility-level from that. The 2010 master plan (§2.10.1.27) gives Lita its own **three 70 m boreholes**. The row was **not** changed (it was already `found`); this is a contradiction to resolve before publication.
- **Prahova contradictions inside the 2019 report**: its zone table and its summary sentences disagree for **Adunați** (table: «550 P» at «ZAA-ADU»; summary: among the 22 units «au surse de suprafata») and for **Secăria** (table: «1200 S»; summary: among the units with «surse subterane»). Adunați is `needs check`; Secăria follows the zone table and says so in `notes`.
- **Măneciu** stays `needs check`: the 2019 table puts 92% of its zone population on the Măneciu lake zone («9800 S»), but the 2025 report calls those stations «mixtă (stația Măneciu amestec cu izvor captat)».
- **Bușteni** is `Mixed` on a knife edge: 4,441 of 8,894 residents in zones are on deep-groundwater zones (49.9%) and 4,453 on zones the report types mixed or leaves untyped. A 2008 county plan still called the town's supply the Valea Azugii surface system.
- **Prahova zone coverage**: a large zone's served population is not the whole town (Sinaia 6,103 of 10,824; Breaza 9,314 of 15,847), and for a few communes the listed zones cover little of the population (Bărcănești 43%, Tomșani 11%, Gornet-Cricov 83% with five of six zones untyped). The rows say the covered share in `notes`.
- **Oltenița (found in an earlier pass as Surface water)**: the 2022 feasibility study describes the existing raw-water source as «un front cu 4 foraje», while an older sentence in the same section describes the historic Danube intake. The row was **not** changed.
- **Drajna** is `Mixed` because the DSP report itself calls four of its five zones «mixtă»; no share is given.
- **Ploiești**: the operator's 2026 page (85% groundwater / 15% surface) contradicts the 2008 county plan; the operator's figure is used (Wayback capture). The 2019 zone table agrees with it (three deep-well zones + Movila Vulpii on surface water).
- **Mioveni**: the 2025 county plan calls the Dacia-Renault borehole field the main source; an older local strategy gives ~90% surface. The row follows the county plan.
- **Water bodies**: 25 of the 59 surface/mixed `found` rows name one; 8 have coordinates. The new Prahova rows add no water body (the 2019 table names the source kind only), so the Doftana/Teleajen rows of the earlier passes are unchanged.
- **Population** is GISCO POP_2021 for every row; no population was invented. The Prahova 2019 zone populations and the 2010 Teleorman figures are older and are quoted only inside `evidence`.
- **No averages** were written into the CSV.

## Reuse terms

`RO/reuse.csv` records every source behind a `found` or `needs check` row.

| reuse | `found` rows |
|---|---|
| `not stated` (DSP Prahova reports 2019–2025 and the 2019 workbook; Curtea de Argeș SIDU; APA SERV Teleorman RIM; CJ Ialomița master plan; ADI Apa Dâmbovița master plan; APA Canal 2000 Argeș master plan 2017) | 229 |
| `not checked` (first-pass sources, and the Teleorman master plan, whose host site would not load) | 133 |
| `not allowed` (Apa Nova Ploiești, Primăria Băicoi, Primăria Oltenița, APA SERVICE Giurgiu) | 34 |

`not allowed` sources: **Apa Nova Ploiești** ("Toate drepturile rezervate"), **Primăria Orașului Băicoi** ("© 2026. Toate drepturile rezervate."), **Primăria Municipiului Oltenița** ("© 2026. Toate drepturile rezervate.") and **APA SERVICE S.A. Giurgiu** ("© 2026 … Toate drepturile rezervate.").

## Five found rows rechecked (URL opened, quote and category checked)

| Municipality | Category | Source | Check |
|---|---|---|---|
| Comuna Scânteia (Ialomița, earlier pass) | Groundwater / low | SIDU Slobozia 2021-2027 | Re-opened the PDF: «alimentarea cu apă a municipiului Slobozia … precum și furnizarea de apă potabilă către comunele Scânteia, Ciulnița, Cosâmbești și Mărculești, este asigurată prin: Front captare din sursa subterană format din 20 foraje de mare adâncime (100-110 m)». Boreholes = Groundwater. |
| Comuna Aninoasa (Dâmbovița, earlier pass) | Groundwater / medium | ADI Apa Dâmbovița master plan 2017 | Re-opened: §5.4.1 lists «1. Zone de alimentare cu apa Targoviste inclusiv Dragomiresti – 109 foraje» and then «Subsisteme ce se alimentaeaza de la sistemul de alimentare cu apa Targoviste sunt urmatoarele: Subsistemul Aninoasa …». 109 boreholes = Groundwater. |
| Comuna Fulga (Prahova, earlier pass) | Groundwater / medium | DSP Prahova 2025 county report | Re-opened the docx: «ZAP afectat … ZAA-FULG( comuna Fulga) - Sursa de apă: profunzime/suprafață (nume)… profunzime / foraje in sat Fulga de Sus». Boreholes = Groundwater. |
| Comuna Raca (Argeș, earlier pass) | Groundwater / low | CJ Argeș, RIM of the regional water project | Re-opened: «Captarea apei se realizează din surse: de suprafață, în cazul SZA Pitești … din lacul Budeasa …; subterane, de adâncime, pentru cele 3 orașe și localitățile rurale», after naming Râca among the operator's UATs. Utility-level, deep groundwater. |
| Oraș Zimnicea (Teleorman, new) | Groundwater / high | APA SERV Teleorman RIM 2024 | Re-opened: «SAA Zimnicea … 2(două) fronturi de captare din surse de apă subterană … Frontul de captare „Lunca”, cu adâncimi de 35 m, si Frontul de captare ”Caravanta” cu adâncimi de 27-31 m». Two well fields = Groundwater. |
