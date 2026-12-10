# Romania — Sud-Muntenia (RO31): drinking-water source search

## Region and code correction

The task originally said "RO21". In the NUTS 2021 classification **RO21 is Nord-Est** (Bacău, Botoșani, Iași, Neamț, Suceava, Vaslui). **Sud-Muntenia is RO31** (Argeș, Călărași, Dâmbovița, Giurgiu, Ialomița, Prahova, Teleorman). The files and this work therefore use **RO31**; the branches were `search/ro-ro21`, `search/ro-ro31b`, `search/ro-ro31c`, `search/ro-ro31d` and this follow-up `search/ro-ro31e`.

The municipality list was built with a spatial join of the GISCO LAU 2021 representative points to the GISCO NUTS 2021 level-2 polygon `RO31` (see `RO_RO31/build_municipalities.py`). Result: **567 LAU units, 3,132,101 inhabitants** (POP_2021). The expected "about 600 communes and about 3 million" matches RO31, not RO21.

`RO_RO31/counties.csv` maps every `lau_id` to its NUTS-3 county (RO311 Argeș … RO317 Teleorman), built with the same spatial join against the NUTS 2021 level-3 polygons.

## Counts (after the sixth pass, branch `search/ro-ro31f`)

- Rows: **567** (one per LAU unit)
- `found`: **420** (398 before this pass; **22 added here**, carrying **121,830** people)
- `needs check`: **10** (Nucșoara resolved here to `found`; Băbana moved from `no source found` to `needs check`; Măneciu, Rucăr, Moroeni, Buciumeni, Șotrile, Pietroșița, Domnești, Adunați and Moțăieni unchanged)
- `no source found`: **137** (all marked "not searched (time box)" unless stated otherwise in `notes`)
- Sourced population: **2,657,663 = 84.9%** of the file's population (fifth pass: 2,585,833 = 82.6%; fourth pass: 2,412,827 = 77.0%).

| Category | high | medium | low | total |
|---|---|---|---|---|
| Groundwater | 98 | 232 | 31 | 361 |
| Surface water | 3 | 41 | 10 | 54 |
| Mixed | 0 | 4 | 1 | 5 |
| **Total** | **101** | **277** | **42** | **420** |

By county (found / units, % of the county's population): Argeș 92/102 (93.5%), Călărași 29/55 (66.8%), Dâmbovița 66/89 (82.8%), Giurgiu 23/54 (63.2%), Ialomița 54/66 (88.7%), Prahova 95/104 (95.7%), Teleorman 61/97 (77.5%).

**42 rows are utility-, system- or zone-level** (`confidence = low` and "utility-level" in `notes`). **131 rows are marked `region-wide: …`** (the Ialomița master-plan system sheets and the county documents read for a whole county); the map hatches them. The 22 rows of this pass are commune-by-commune and carry no `region-wide` mark.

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
11. **The ANMAP county environment agencies (DJM Teleorman, Giurgiu, Călărași, Dâmbovița, Argeș) — their per-commune media libraries** (22 rows, the whole gain of this pass):
   https://djmtr.anmap.gov.ro/ , https://djmgr.anmap.gov.ro/ , https://djmcl.anmap.gov.ro/ , https://djmdb.anmap.gov.ro/ , https://djmag.anmap.gov.ro/
   Each agency posts, per commune, the documents filed under Law 292/2018. Two kinds carry the source statement: the **environmental permit** (`…-AM-…`, whose «Dotări» block reads «A. Sursa de apă: 3 puțuri forate cu H = 70 m»), and the **memoriu de prezentare / DEI / PUG environmental report**, whose «Descrierea situației actuale» inventories the built system («Sursa de apă – apă subterană din stratele de Frătești captată prin două puțuri forate, cu H = 80 m»; «Alimentarea cu apa a comunei Năsturelu se face in exclusivitate din panza freatica»). Queried commune by commune through each site's WordPress media search (`/wp-json/wp/v2/media?search=<commune>`, which lists the uploaded files directly) for all 159 empty communes; about a fifth have such a file, skewed to the larger communes. Rows: Teleorman 11 (Scrioaștea, Cervenia, Conțești, Troianul, Uda-Clocociov, Putineiu, Crângu, Năsturelu, Siliștea-Gumești, Nenciulești, Drăcșenei), Giurgiu 4 (Ulmi, Bolintin-Deal, Băneasa, Mihai Bravu), Călărași 5 (Roșeți, Vâlcelele, Valea Argovei, Ulmeni, Mitreni), Dâmbovița 1 (Cornești), Argeș 1 (Nucșoara, which resolves a `needs check`) and 1 `needs check` (Băbana). No file is committed.

Helper scripts: `RO_RO31/build_municipalities.py`, `build_csv.py`, `apply_prahova.py` (passes 1–2), `apply_ro31c.py` (third pass), `apply_ro31d.py` (fourth pass) and `apply_ro31f.py` (this pass; a `ROWS` list of dicts keyed by `lau_id`, re-runnable — it never overwrites a `found` row and accepts `needs_check=True` for a documented unclear case). `RO_RO31/counties.csv` is the lau_id → NUTS-3 map. No PDFs or crawled pages are committed.

## What was not searched (time box)

- **Argeș (10 units left)**: Țițești, Schitu Golești, Lerești, Valea Mare Pravăț, Budeasa, Bughea de Jos and Bughea de Sus do not appear in annex 2.10.1 (the annex covers 76 rural systems), and their supply is not described in cap. 2 either; Rucăr and Domnești stay `needs check`, and Băbana is now `needs check` (it is fed by three own boreholes plus water bought from APA CANAL 2000, whose kind for this delivery is not stated). Nucșoara was resolved to `found` from its own project file (all four village systems take the phreatic aquifer). DSP Argeș publishes no county drinking-water report and its new site hides the document index behind a JS API (see `RO/leads.md`), so the rest need a commune-by-commune search.
- **Teleorman (47 of 97 units)**: the 2010 master plan covers 50 agglomerations; the communes without a section (Botoroaga, Buzescu, Cervenia, Conțești, Izvoarele, Mereni, Nanov, Olteni, Scrioaștea, Smârdioasa, Trivalea-Moșteni, Vârtoape, Vitănești …) have neither a section in the plan nor a source in the DSP workbooks, whose small-zone annexes carry no source column. The 2023 DSP «Raport mediu PN V» ties ZAP names to villages but gives no kind. County averages were not used: the plan states «Resursele de apa subterana … reprezinta aproximativ 70% din volumul total de apa captata», which is a county figure for the README only.
- **Prahova (9 units)**: Vărbilău, Râfov, Lapoș, Salcia, Provița de Jos and Provița de Sus are the six of the report's 12 units «aprovizionate exclusiv din surse locale» (documented negatives); Măneciu, Adunați and Șotrile stay `needs check` (the 2019 table and the 2025 report or the report's own summary disagree — see the warnings).
- **Dâmbovița communes** whose zone is only "foraje in derulare" in the 2017 plan (Corbii Mari, Runcu, Costeștii din Vale, Bărbulețu, Uliești, Pucheni, Mogoșani, Nucet, Odobești, Cojasca, Bilciurești) — a borehole under construction is a project, not a source (Cornești was resolved in this pass from the RAJA project file for its existing 150 m well field) — and those outside the ADI (Iedera, Bezdead, Vârfuri, Brezoaele, Finta, Dobra, Malu cu Flori, Valea Lungă, Vișinești, Bucșani, Răscăeți, Tătărani, Lucieni, Niculesti). The 2025 DSP report has no non-conformity and therefore no zone source.
- **Rural Călărași and Giurgiu** outside the operators' documented area (26 and 31 units; five Călărași and four Giurgiu communes were typed in this pass from their DJM files). The ECOAQUA study covers only the systems of the operator's own branches; the other communes' systems were built by PNDL/AFIR and no county document lists their intakes. DSP Călărași and DSP Giurgiu publish no water report, and the county strategies carry project lists only (the 2024–2034 Giurgiu strategy is a 552-page scan with no text layer).
- **Ialomița (12 units)**: Bărbulești, Bărcănești, Jilavele, Sinești, Movilița, Adâncata, Axintele, Andrășești, Armășești, Platonești, Drăgoești and Ciocârlia. The 2023 master plan names their operators («S.C. EUROAPAVOL SA Voluntari opereaza 6 UAT-uri: Armășești, Bărcănești, Jilavele, Movilița, Roșiori și Sinești»; the UATs «in curs de aderare» to Urban S.A. Slobozia include Adâncata, Ciocârlia, Drăgoești and Platonești; «Operatori locali UAT-urile: Axintele, Bărbulești …») but its system sheets give no built source for them, and the DJM Ialomița files found for them are photovoltaic or other private projects that say nothing about the commune's supply. **Next lead for these twelve: S.C. Euro Apavol's environmental assessment of the Ilfov–Giurgiu–Ialomița project** (already in `RO/leads.md`), which describes the existing system of each UAT of that project.

### Sixth-pass rechecks (2026-12-10)

Five `found` rows re-opened (URL, quote and category checked again; two written in this pass, three from earlier passes):

| Municipality | Category | Source | Check |
|---|---|---|---|
| Comuna Scrioaștea (Teleorman, new) | Groundwater / high | DJM Teleorman, «DEI – Comuna Scrioaștea» (2026) | Re-downloaded the PDF and re-read §3.1.2: «Sistemul de alimentare cu apă existent este compus din: Sursa de apă – apă subterană din stratele de Frătești captată prin două puțuri forate, cu H = 80 m, fiecare». Boreholes = Groundwater. |
| Comuna Vâlcelele (Călărași, new) | Groundwater / high | DJM Călărași, «Memoriu 5E – extindere sistem de canalizare» (2026) | Re-opened: «Conform Autorizatiei de gospodarire a apelor nr. 26/17.03.2026 … Captarea – compusa din 2 foraje cu adancimi de 80 m adancime (forajul F1 … forajul F2 … in padurea Floroaica)». Two boreholes = Groundwater. |
| Comuna Buturugeni (Giurgiu, earlier pass) | Groundwater / high | APA SERVICE Giurgiu master plan, cap. 2 | Re-opened the 148-page chapter, §2.10.8.1.1: «Captarea este formată din două foraje (W 1 şi W 2), debitul necesar a fi preluat din sursă este de 8,76 l/s» and «2 foraje de 234 m adâncime». Boreholes = Groundwater. |
| Comuna Lunca (Teleorman, earlier pass) | Groundwater / medium | Teleorman county master plan 2010, cap. 2 | Re-opened §2.10.1.28.1: «Sursa: Subteran, 6 puturi forate de medie adancime, paraul Siu, mal stang, amplasate in partea de est a satului Lunca». Six boreholes = Groundwater. |
| Comuna Izvoarele (Prahova, earlier pass) | Surface water / medium | DSP Prahova, «Raport județean apa potabilă 2019», tabelul 1 | Re-opened the table: «Izvoarele-Schiulesti / ZAA-IZV-SCHI / 3800 / S / 188», «Cernesti / CERN / 300 / S / 29», «Homoraciu / ZAA-HOM / 1915 / P / 455», «Malul Vanat / ZAA-MAVA / 820 / M / 191» — 4,100 of 6,835 residents on surface zones = 60%, majority Surface water. |

## Merge warnings

- **RO31 vs branch name**: the CSV, README and folder are `RO_RO31`; the branches were `search/ro-ro21`, `search/ro-ro31b`, `search/ro-ro31c`, `search/ro-ro31d`, `search/ro-ro31e` and this follow-up `search/ro-ro31f`. The PR title/body need the RO31 correction.
- **Utility-/system-/zone-level rows (42)**: they rest on an operator, system or zone statement, not on a commune-specific source (`confidence=low`, "utility-level" in `notes`).
- **Argeș `needs check` (3)**: Rucăr's annex row lists «3 captări drenuri, 2 captări izvoare de suprafață, 2 captări de mal» with no main one; Domnești and Nucșoara list a spring capture but record no served population in 2012, so it is unclear whether the system works.
- **The 22 rows of this pass rest on environmental files, not on a water register.** An environmental permit or a project memoriu describes the system at the date it was filed (2025–2026); it is the commune's own system and names the capture, but it does not give the served share, so a commune whose network covers part of its villages is still typed from the intake that feeds the network. Where the document describes a *project* (Ulmeni, Mitreni) the row says so in `notes` and is `medium`.
- **Băbana** moved from `no source found` to `needs check`: its project memoriu says the commune is fed by «trei foraje» **and** by water bought from APA CANAL 2000, whose kind for that delivery is not stated, so no kind reaches a known majority.
- **Cobia (Dâmbovița) stays `no source found`** although its PUG names a front of three 200 m boreholes plus an adduction from Hulubești of unstated kind; listing both without a share is not a majority (the rule would allow `needs check`, but the PUG's own sentence is ambiguous about which dominates — worth a decision before publication).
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
| `not stated` (DSP Prahova reports 2019–2025 and the 2019 workbook; Curtea de Argeș SIDU; APA SERV Teleorman RIM; CJ Ialomița master plan; ADI Apa Dâmbovița master plan; APA Canal 2000 Argeș master plan 2017; the five ANMAP county environment agencies) | 253 |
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
