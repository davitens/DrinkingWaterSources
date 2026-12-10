# Romania — Sud-Muntenia (RO31): drinking-water source search

## Region and code correction

The task originally said "RO21". In the NUTS 2021 classification **RO21 is Nord-Est** (Bacău, Botoșani, Iași, Neamț, Suceava, Vaslui). **Sud-Muntenia is RO31** (Argeș, Călărași, Dâmbovița, Giurgiu, Ialomița, Prahova, Teleorman). The files and this work therefore use **RO31**; the branches were `search/ro-ro21`, `search/ro-ro31b` and this follow-up `search/ro-ro31c`.

The municipality list was built with a spatial join of the GISCO LAU 2021 representative points to the GISCO NUTS 2021 level-2 polygon `RO31` (see `RO_RO31/build_municipalities.py`). Result: **567 LAU units, 3,132,101 inhabitants** (POP_2021). The expected "about 600 communes and about 3 million" matches RO31, not RO21.

`RO_RO31/counties.csv` maps every `lau_id` to its NUTS-3 county (RO311 Argeș … RO317 Teleorman), built with the same spatial join against the NUTS 2021 level-3 polygons.

## Counts (after the third pass)

- Rows: **567** (one per LAU unit)
- `found`: **271** (161 before this pass; **110 added here**, carrying **573,498** people)
- `needs check`: **8** (Băicoi resolved in this pass; Moroeni, Buciumeni, Pietroșița and Moțăieni added)
- `no source found`: **288** (9 of them now carry a documented negative instead of "not searched")
- Sourced population: **2,183,822 = 69.7%** of the file's population (second pass: 1,610,324 = 51%).

| Category | high | medium | low | total |
|---|---|---|---|---|
| Groundwater | 83 | 113 | 29 | 225 |
| Surface water | 3 | 31 | 10 | 44 |
| Mixed | 0 | 1 | 1 | 2 |
| **Total** | **86** | **145** | **40** | **271** |

By county (found / units): Argeș 31/102 (65.6% of its population), Călărași 22/55 (58.1%), Dâmbovița 65/89 (81.6%), Giurgiu 19/54 (55.5%), Ialomița 54/66 (88.7%), Prahova 69/104 (80.8%), Teleorman 11/97 (41.4%).

**40 rows are utility-, system- or zone-level** (`confidence = low` and "utility-level" in `notes`): 22 Argeș communes in the Apa Canal 2000 area, the 5 Ialomița communes supplied from the Slobozia well field, Mizil and Urlați (2008 master plan), the four communes of the Curtea de Argeș zone, Orbeasca and the four communes of the Turnu Măgurele system in Teleorman, Manasia and Alexeni (Urziceni system), and Vulcana-Pandele and Vulcana-Băi (Pucioasa system).

## Main datasets used

1. **Prahova — DSP Prahova, «Macheta raportare ZAP mari 2019»** (this pass, 6 rows):
   https://www.dspph.ro/wp-content/uploads/2015/12/PRAHOVA-MACHETA-2019-ZAP-Mari.xlsx
   The 27 large supply zones of the county with their localities/villages, operator, served population and **the raw-water source of the zone** ("priza rau Doftana", "forajele 7+8+9", "priza parau Azuga", "priza lac Maneciu"). This is the only Prahova table that ties an intake to a zone; the yearly PDF reports describe only zones that failed a parameter. It resolves Azuga, Sinaia, Breaza, Cornu, Filipeștii de Târg and Băicoi. The 2018 edition (`…/Macheta-2018-ZAP-mari.xls`) is the same table.
   The three county drinking-water reports (2023, 2024, 2025) remain the main Prahova source of the earlier passes (61 rows): 2025 https://www.dspph.ro/wp-content/uploads/2026/06/Raport-jude_ean-calitate-apa-2025.docx, 2024 https://www.dspph.ro/wp-content/uploads/2025/04/Raport-judetean-calitate-apa-2024.pdf, 2023 https://www.dspph.ro/wp-content/uploads/2015/12/Raport-judetean-calitate-apa-2023-.pdf.
2. **Ialomița — Consiliul Județean Ialomița, «Actualizarea Master Planului apă-canal 2023-2052»** (45 rows, the largest gain of this pass):
   https://cjialomita.ro/wp-content/uploads/2023/06/pr.-hot-aprobare-master-plan-apa-canal-2023-2052.pdf
   One sheet per water system: the localities and UAT served, the operator and a "Surse" paragraph. Every existing rural/town system is a well field ("Sursa subterana, constituita dintr-un front de captare compus din N foraje de adancime"); Fetești has two fronts of 12 boreholes each in the Frătești aquifer, Țăndărei three fronts, Urziceni 30 boreholes in four zones (it also supplies Manasia and Alexeni). Systems still only proposed (Bărcănești, Armășești, Sinești, Axintele, Bărbulești, Adâncata, Andrășești, Platonești) or absent (Ciocârlia, Drăgoești, Jilavele) say so explicitly and were left `no source found`.
3. **Dâmbovița — A.D.I. Apa Dâmbovița, «Master Plan», capitolul 0 „Sumar executiv” (2017)** (22 rows, 18 found + 4 `needs check`):
   https://www.adiapadb.ro/public/upload/manager/files/Proiecte/Master-plan1.pdf
   Lists the county's **70 supply zones and 14 subsystems with the source of each** ("Zone de alimentare cu apa Dragomirești – 109 foraje", "Fieni – 1 foraj … si captarea cu drenul orizontal Valea Casei", "Pucioasa – priza de suprafata din Acumularea Pucioasa", "Moreni – 1 sursa de suprafata (Acumularea Paltinu) si 2 foraje"), plus the 11 UATs without a centralised system (Băleni, Cornățelu, Văcărești, Tărtășești, Ciocănești, Butimanu, Pietrari, Sălcioara, Vlădeni …; the others are outside RO31). The four communes fed from the "Sursa de apa Galma" stay `needs check` because the plan does not say whether Galma is a stream or a spring.
4. **Teleorman — S.C. APA SERV S.A., «Raport privind impactul asupra mediului» for the county regional water project (2024)** (10 rows):
   https://anmap.gov.ro/documents/27905/82765218/RIM+Apa+serv++30.09.2024.pdf
   Chapter 2.3.5.1 splits the 6 county systems into «Apa subterana» (Alexandria, Segarcea, Roșiorii de Vede, Zimnicea, Videle) and «Apa de suprafata» (Turnu Măgurele, from the Danube), with the well fields and the localities each system serves (Orbeasca de Sus/Jos, Lăceni, Lita, Ciuperceni, Traian, Seaca, Năvodari, Zimnicele).
   The DSP Teleorman reporting workbooks (`https://dsptr.ro/rapoarte-apa/`) were also read: the 2019 large-zone workbook has a source column for the 6 large zones and the 2023/2025 `10_ZAP` sheets map the zone codes to localities; the small-zone annexes have no source column.
5. **Călărași (+ 7 Ialomița UATs) — Primăria Oltenița, feasibility study of the regional water project for the ECOAQUA area (2022)** (13 rows):
   https://primariaoltenita.ro/storage/2022/03/4Proiect-de-hotarare-privind-aprobarea-Studiului-de-Fezabilitate-pentru-Proiectul-regional-de-dezvoltare-a-infrastructurii-de-apa-si-apa-uzata-pentru-aria-de-operare-a-Operatorului-Reg.pdf
   A "Captarea apei" section per locality: Călărași from the Danube at km 371+500 (already found), every other locality from local boreholes with depths and counts (Chiselet 9 wells, Chirnogi 2 wells + 1 spring, Lehliu-Gară 3 × 135 m, Oltenița 4 × 425 m, Fundulea 2 × 150 m). Vasilați had **no** system at the time of the study.
6. **Giurgiu — S.C. APA SERVICE S.A. Giurgiu, «Master Plan revizuit», cap. 2** (16 rows):
   https://apagiurgiu.ro/wp-content/uploads/2022/05/03102016-Cap.2-Analiza-situatiei-existente1.pdf (index: https://apagiurgiu.ro/master-plan/)
   Sections 2.10.1–2.10.19, one per locality of the operator's area, each with a "Captarea" paragraph: all are local well fields (Giurgiu itself from five well fields — Slobozia II, Bălănoaia, Bălanu, Vieru …; Bolintin-Vale 6 wells; Mihăilești 7; Gogoșari one 420 m borehole).
7. **Prahova, earlier passes** (unchanged): DSP Prahova county reports, Apa Nova Ploiești (Wayback 2025-07-13, 85% groundwater / 15% surface), Primăria Băicoi strategy, the 2008 ISPA master plan (Mizil, Urlați, utility-level), the 2025 county strategy (Măneciu dam on the Teleajen, 45.3167 N 25.9833 E).
8. **Argeș, Călărași, Slobozia, Alexandria (first/second passes, unchanged)**: the ADI Apa Dâmbovița monitoring report, the Călărași county strategy, the Argeș PATJ 2025 and its environmental report, the Slobozia SIDU, the Alexandria PUG environmental report, the Giurgiu town strategy, Apa Canal 2000's board profile and the Curtea de Argeș SIDU 2023.

Helper scripts: `RO_RO31/build_municipalities.py`, `build_csv.py`, `apply_prahova.py` (passes 1–2) and `apply_ro31c.py` (this pass; edit `ROWS` and re-run — it never overwrites a `found` row). `RO_RO31/counties.csv` is the lau_id → NUTS-3 map. No PDFs or crawled pages are committed.

## What was not searched (time box)

- **Teleorman (86 of 97 units, 59% of the county's people)**: the DSP report identifies its 71 zones only by code (ROTR_L_01 …) with no code → locality table, and the county operator publishes no per-commune source page; only the six urban systems of the 2024 project could be typed, plus the communes those systems name as served. Islaz, Peretu and Plosca are named as *capture fronts* of the Alexandria system but not as served localities, so they were not inferred.
- **Prahova towns still without a source**: Comarnic (11,790), Bărcănești (9,435), Bușteni (9,353), Brebu (6,946), Păulești (6,918), Vărbilău (6,574), Bănești (5,507), Râfov (5,379), Lipănești (5,248), Iordăcheanu (5,206), Poiana Câmpina (4,921), Măgurele (4,566), Tomșani (4,261) and the small communes. They have no large zone in the 2019 workbook (their zones are "small", and the small-zone table has no source column). The 2008 county plan's Valea Azugii / Valea lui Conci statements were **not** reused: the DSP reports show Bușteni on groundwater, so the 2008 town list is contradicted. Hidro Prahova's site has no source per centre.
- **Dâmbovița communes** whose zone is only "foraje in derulare" in the 2017 plan (Corbii Mari, Cornești, Runcu, Costeștii din Vale, Bărbulețu, Uliești, Pucheni, Mogoșani, Nucet, Odobești, Cojasca, Bilciurești) and those outside the ADI (Iedera, Bezdead, Vârfuri, Brezoaele, Finta, Dobra, Malu cu Flori, Valea Lungă, Vișinești, Bucșani, Răscăeți, Tătărani, Lucieni, Niculesti). The 2025 DSP report has no non-conformity and therefore no zone source; the DSP document repository is not listable (see `RO/leads.md`).
- **Argeș (71 communes)** outside the Apa Canal 2000 area and the Curtea de Argeș zone: only the small PATJ statements apply to a few; the rest were not reached.
- **Rural Călărași and Giurgiu** outside the operator's documented area: Modelu, Dragalina, Borcea, Curcani, Mânăstirea, Perișoru, Jegălia, Grădiștea, Fundeni, Cuza Vodă, Mitreni, Ciocănești, Radovanu, Gălbinași, Ștefan cel Mare, Sărulești, Dragoș Vodă, Unirea, Alexandru Odobescu, Sohatu, Tămădău Mare, Valea Argovei, Ștefan Vodă, Vlad Țepeș, Dichiseni, Căscioarele, Vâlcelele, Frăsinet, Gurbănesti (Călărași); Florești-Stoenești, Ulmi, Bolintin-Deal, Vărăști, Călugăreni, Găiseni, Crevedia Mare, Ogrezeni, Vânătorii Mici, Joița, Clejani, Letca Nouă, Hotarele, Colibași, Singureni, Cosoba, Valea Dragului, Săbăreni, Stănești, Daia, Gostinari, Mihai Bravu, Găujani, Putineiu, Răsuceni, Greaca, Herăști, Stoenești, Iepurești, Toporu, Gostinu, Schitu, Isvoarele (Giurgiu).

## Merge warnings

- **RO31 vs branch name**: the CSV, README and folder are `RO_RO31`; the branches were `search/ro-ro21`, `search/ro-ro31b`, `search/ro-ro31c`. The PR title/body need the RO31 correction.
- **Utility-/system-/zone-level rows (40)**: they rest on an operator, system or zone statement, not on a commune-specific source (`confidence=low`, "utility-level" in `notes`).
- **Ialomița rows rest on the county plan's system sheets.** A system's statement is applied to the UAT the plan's own table lists under that system. Where a commune has several systems (Perieți, Miloșești, Albești, Sălcioara, Movila, Bordușani) every named system is a well field, so the category is unaffected.
- **Dâmbovița rows rest on the 2017 ADI master plan**, whose zone populations are projections; the source types are explicit ("N foraje", "priza de suprafata"). `Vulcana-Pandele` and `Vulcana-Băi` are subsystems of the Pucioasa surface system (utility-level).
- **Prahova zone coverage**: a large zone's served population is not the whole town (Sinaia 6,103 of 10,824; Breaza 9,314 of 15,847; Băicoi 16,802 of 18,589), so a commune's other (small) zones may be of another kind. The rows say the covered share in `notes`.
- **Băicoi**: the 2019 zone table gives both large zones as surface intakes (Doftana, Teleajen), which settles the previous `needs check`; a 2015 town strategy also mentions «captările subterane PETROSERV», which the zone table does not list — the row says so and is contestable.
- **Măneciu, Blejoi, Izvoarele, Secăria, Moroeni, Buciumeni, Pietroșița, Moțăieni** remain `needs check`: the 2019 sheet gives Măneciu's large zone as «priza lac Maneciu», but the 2025 DSP report calls four of the commune's zones «mixtă (stația Măneciu amestec cu izvor captat)»; the four Dâmbovița communes draw from a source the plan calls only «Galma».
- **Oltenița (found in an earlier pass as Surface water)**: the 2022 feasibility study describes the existing raw-water source as «un front cu 4 foraje» (4 × 425 m boreholes), while an older sentence in the same section describes the historic Danube intake. The row was **not** changed (it was already `found`); this is a contradiction to resolve before publication.
- **Drajna** is `Mixed` because the DSP report itself calls four of its five zones «mixtă»; no share is given.
- **Ploiești**: the operator's 2026 page (85% groundwater / 15% surface) contradicts the 2008 county plan; the operator's figure is used (Wayback capture).
- **Mioveni**: the 2025 county plan calls the Dacia-Renault borehole field the main source; an older local strategy gives ~90% surface. The row follows the county plan.
- **Water bodies**: 25 of the 46 surface/mixed found rows name one. Câmpina and Florești name the Doftana; the Măneciu/Vălenii de Munte plants take "Teleajen (Măneciu reservoir)" from the county strategy, with the dam's coordinates from the same document. The new Prahova rows name Doftana, Teleajen, Azuga, Valea Rea, Valea Dorului and Mara; the Pucioasa system takes the Pucioasa reservoir but the plan does not give its coordinates.
- **Population** is GISCO POP_2021 for every row; no population was invented.
- **No averages** were written into the CSV.

## Reuse terms

`RO/reuse.csv` records every source behind a `found` or `needs check` row.

| reuse | `found` rows |
|---|---|
| `not checked` (first-pass sources) | 94 |
| `not stated` (DSP Prahova reports and 2019 workbook; Curtea de Argeș SIDU; APA SERV Teleorman RIM; CJ Ialomița master plan; ADI Apa Dâmbovița master plan) | 145 |
| `not allowed` (Apa Nova Ploiești, Primăria Băicoi, Primăria Oltenița, APA SERVICE Giurgiu) | 32 |

`not allowed` sources: **Apa Nova Ploiești** ("Toate drepturile rezervate"), **Primăria Orașului Băicoi** ("© 2026. Toate drepturile rezervate."), **Primăria Municipiului Oltenița** ("© 2026. Toate drepturile rezervate.") and **APA SERVICE S.A. Giurgiu** ("© 2026 … Toate drepturile rezervate.").

## Five found rows rechecked (URL opened, quote and category checked)

| Municipality | Category | Source | Check |
|---|---|---|---|
| Oraș Azuga (new) | Surface water / medium | DSP Prahova 2019 zone workbook | The xlsx row "Azuga (ZAA-AZUGA)" carries «priza parau Azuga» in the "Sursa de apa supusa potabilizarii" column and 4,384 served of 4,569; surface intake = Surface water. |
| Municipiul Fetești (new) | Groundwater / medium | CJ Ialomița master plan 2023 | Page 2-132 of the PDF: «sursa de apa subterana care capteaza orizontul acvifer cantonat in Stratele de Fratesti, compusa din doua fronturi de captare, din foraje cu adancimi cuprinse intre 80-100m»; boreholes = Groundwater. |
| Oraș Lehliu Gară (new) | Groundwater / high | Primăria Oltenița feasibility study 2022 | Section 4.2.21: «deservit de 3 foraje de exploatare cu adâncimi H = 135 m, care captează acviferul de medie adâncime cantonat în Stratele de Frătești»; boreholes = Groundwater. |
| Comuna Ghimpați (new) | Groundwater / high | APA SERVICE Giurgiu master plan cap. 2 | Section 2.10.11.1.1: «Alimentarea cu apă a localităţii Ghimpaţi se face din sursă subterană prin 2 foraje … 3 foraje»; boreholes = Groundwater. |
| Municipiul Turnu Măgurele (new) | Surface water / high | APA SERV Teleorman RIM 2024 | Chapter 2.3.5.1: «Apa de suprafata … SAA Turnu Magurele … Statie noua de pompare plutitoare din fluviul Dunarea»; Danube = Surface water. |
| Municipiul Ploiești (earlier pass) | Groundwater / high | Apa Nova Ploiești (Wayback 2025-07-13) | Wayback capture opened: «trei fronturi de captare cu un total de 40 de foraje … aproximativ 85% din populația orașului» and «aproximativ 15% din populația municipiului»; 85% groundwater. |
