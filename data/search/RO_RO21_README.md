# Romania — Nord-Est (NUTS 2): drinking-water source search

Search file: `data/search/RO_RO21.csv` — one row per GISCO LAU 2021 unit of the six counties
Bacău, Botoșani, Iași, Neamț, Suceava and Vaslui.

## Code warning for the merge (read first)

**The region in this file is Nord-Est, which GISCO NUTS 2021 codes as `RO21`. `RO11` is Nord-Vest**
(Bihor, Bistrița-Năsăud, Cluj, Maramureș, Satu Mare, Sălaj). The task named "RO11" together with the six
Nord-Est counties; the county list was followed and the file is named `RO_RO21.csv` as instructed, but the
NUTS code in the file name does not match the NUTS layer. Rename to `RO_RO21.*` (and to `data/search/RO_RO21/`)
if the region code matters for the build.

## Municipality list

Built with `data/search/RO_RO21/build_municipalities.py`:

- LAU 2021 polygons (`LAU_RG_01M_2021_4326.shp`, GISCO) filtered to `CNTR_CODE = RO`;
- representative point of each LAU joined to the NUTS 2021 level-2 polygon (`NUTS_ID = RO21`);
- the county of each unit comes from the same method with NUTS level 3.

Result: **552 LAU units**, population 3,987,727 (GISCO `POP_2021`; the national statistics give about
3.0–3.2 million for the region, so the LAU population field is on the high side — it is the GISCO value,
unchanged). By county: Suceava 114, Iași 98, Bacău 93, Vaslui 86, Neamț 83, Botoșani 78.
Romanian LAU_ID values are SIRUTA-based; their leading digits do not encode the county, hence the spatial join.

## Counts

Second pass (2026-12-10, follow-up branch `search/ro-ro21b`): the 132 rows of the first pass are unchanged; 307 of
the 420 empty rows were filled — 286 `found` and 21 `needs check`. The file now has 286 `found`.

| Status | Rows |
|---|---|
| found | 286 |
| needs check | 21 |
| no source found | 245 (all `not searched (time box)`) |

Sourced population: **73%** of the file's population (2,920,865 of 3,987,727). The first pass reached 56%.

| Category | Rows |
|---|---|
| Groundwater | 206 |
| Surface water | 80 |
| Mixed | 0 |

| Confidence | Rows |
|---|---|
| medium | 244 |
| low | 42 |

| County | found (pass 1 → 2) | needs check | no source found |
|---|---|---|---|
| Bacău | 48 → 55 | 0 | 38 |
| Botoșani | 5 → 68 | 3 | 7 |
| Iași | 39 → 58 | 15 | 25 |
| Neamț | 17 → 29 | 3 | 51 |
| Suceava | 18 → 46 | 0 | 68 |
| Vaslui | 5 → 30 | 0 | 56 |

## Datasets and documents used

No national per-commune register was found. The evidence comes from county master plans (which name the
capture front and the UAT it supplies), county public-health drinking-water reports (which name the source of
each supply zone) and the regional operators' own source lists:

| Document | Unit | What it gives | URL |
|---|---|---|---|
| Actualizare Master Plan, județul Bacău, cap. 2 | capture front → UAT | Table 2.7-8 lists every groundwater front with type (boreholes/drains), capacity and supply zone; §2.7 names the main surface sources (Poiana Uzului, Ciobănuș) | https://adibacau.ro/wp-content/uploads/bsk-pdf-manager/2022/03/Cap_2_Rev1.pdf |
| DSP Bacău, county water-supply report 2013 | town, county | Source of each town's plant; "surface water is 80%, deep groundwater 20% of the supply of the central plants of the main localities" | https://www.aspjbacau.ro/index.php?option=com_content&view=article&id=418 |
| APAVITAL S.A. (Iași) sources booklet | source → communes | Each intake (Prut Țuțora, Chirița, Hălceni, Tansa, Pârcovaci, Tungujei, Timișești drains, Zvorănești/Verșeni/Moțca/Cristești well fields) with capacity and the communes it supplies | https://www.apavital.ro/uploads/pages/438089/BROSURA%20APAVITAL.pdf |
| Master Plan județul Neamț, cap. 2 | system → commune | Main sources with capacities and supply zones (Vaduri 678 l/s, Bâtca Doamnei 185 l/s, Simionești 540 l/s, Lunca 58 l/s) and, per commune, the system that supplies it | https://www.adiaquaneamt.ro/wp-content/uploads/2014/07/REV.-Cap-2-Analiza-situatiei-existente.pdf |
| RIM — proiect regional apă, AQUAVAS Vaslui | town | Sources of Vaslui (Solești, 80% of the volume), Bârlad (Cuibul Vulturilor), Huși (Prut, Pogănești), Negrești (Cazănești); Muntenii de Jos connected to the Vaslui network | https://anmap.gov.ro/documents/29689/71289772/RIM%20AQUAVAS%20SA%20-%20modificar%20rev.%201.pdf |
| Actualizare Master Plan, județul Botoșani, cap. 2, §2.10.1 | commune, town | One sub-chapter per commune with "Sursa de apă și aducțiunea" (boreholes, drains, springs, or the Bucecea/Stânca-Costești surface supply), and the list of communes that had no centralised system in 2016 | https://www.apabotosani.ro/documente/masterplan/Cap%202%20-%20Analiza%20situatiei%20existente_febr%202016.pdf |
| Actualizare Master Plan, județul Botoșani, cap. 2 (first pass) | town | Botoșani and Dorohoi from the Bucecea reservoir; Darabani bank intake in the Prut; Săveni and Ștefănești boreholes in the Bășeu floodplain | https://www.apabotosani.ro/documente/masterplan/Cap%202%20-%20Analiza%20situatiei%20existente_febr%202016.pdf |
| DSP Suceava, county drinking-water report 2024 | supply zone (ZAP) | Source type of each zone that had a non-compliance (Solca surface; Dolhasca, Bogdănești, Forăști, Siminicea, Cacica, Verești, Salcea deep groundwater) | https://www.dspsv.ro/uploads/Rapoarte%20apa%202024/Raport%20judetean%20calitatea%20apei%20potabile%202024.pdf |
| Studiu de specialitate ACET Suceava (all 53 service-area communes and towns) | commune, town | Sources of every ACET town and, in §2.10.1, of each commune: its own boreholes, drains or springs, or the connection to the Suceava (Berchișești), Fălticeni (Baia wells), Rădăuți (Măneuți) or Câmpulung system. Also names the communes with no centralised system. Sources of every ACET town: Câmpulung Moldovenesc (Sadova/Aeroport wells), Fălticeni (Baia 1–2 wells, Baia 3 surface in conservation), Rădăuți (Măneuți wells), Vatra Dornei (Dorna river), Gura Humorului (Voroneț wells), Liteni (wells), Broșteni (drain), Siret (Austriac well), Salcea (Salcea-Prelipca wells) | https://campulungmoldovenesc.ro/files/infoHCL/anexa-3_2023-12-07-110644_mvfy.pdf |
| Strategia integrată de dezvoltare urbană, zona urbană Suceava | city | Suceava: Berchișești groundwater (75 wells) is the main source, Mihoveni (Suceava river) the second | https://www.comunamoara.ro/wp-content/uploads/2021/07/2.6.-Echiparea-Tehnico-Edilitara_SIDU-Suceava.pdf |
| Primăria Vicovu de Sus | town | "the main source of water is groundwater ... four boreholes" | https://primaria-vicovudesus.ro/comunitate/prezentare-generala/ |
| DSP Iași, county drinking-water report 2020 | supply zone (ZAP) → commune | All 24 zones of the county with their source and the component systems (communes) of each: ZAP Prut (Prut + Chirița), ZAP Vlădeni (Hălceni), ZAP Gorban (Prut), ZAP Țibănești (Tungujei), ZAP Belcești (Tansa), ZAP Andrieșeni-Bivolari (Stânca-Costești + Hălceni), ZAP Victoria (Prut), ZAP Pașcani and the small zones (Moțca-Pașcani, Cristești, Lespezi-Velnița, Deleni, Boldești) on groundwater, and the blended zones (Timișești + Moldova, the Prut/Timișești blend) | https://dspiasi.ro/wp-content/uploads/documents/raportapa//2020/Raport%20Judetean%20apa%202020.docx |
| DSP Botoșani, county drinking-water reports 2024 and 2025 (scanned, read by OCR) | supply zone → localities | Source and served localities of the two large zones (Bucecea reservoir on the Siret; Stânca-Costești reservoir on the Prut) and ~15 small zones with "Sursa de apă: adâncime / profunzime" | https://dspbotosani.ro/raport-anual-privind-calitatea-apei-potabile/ |
| DSP Bacău, county drinking-water report 2025 | supply zone (ZAP) | The 21 zones with a non-compliance, each with "Sursa de apă: apa de profunzime – puțuri forate / drenuri" | https://www.aspjbacau.ro/images/stories/file/2026/RAPORTUL%20JUDETEAN%20APA%20%202025_final_%2009%20Martie.pdf |
| APASERV S.A. (Neamț), "Sistemele publice de alimentare cu apă și de canalizare" | system → commune | The operator's systems one by one with their intake and the communes supplied: Bicaz and Tașca (Ticoș wells), Bodești-Dobreni and Ștefan cel Mare (deep source), Horia (5 boreholes), Ruginoasa (3), Brusturi (2), Pipirig (surface capture on the Dolia), the Roman zone (Pildești-Simionești boreholes and caissons) | https://www.apaserv.eu/sistemele-publice-de-alimentare-cu-apa-si-de-canalizare/ |
| RIM AQUAVAS, §2.2.2 "Descrierea situației actuale" (the same Vaslui document) | commune, village | One paragraph per commune with its existing supply: borehole counts for ~25 communes (Zorleni, Perieni, Fălciu, Stănilești, Miclești, Dodești, Bogdana, Laza, Tanacu, Ivăști, Pădureni, Rebricea, Băcani, Fruntișeni, Rafaila, Băcești, Vetrișoaia, Costești, Berezeni, Codăești, Iana, Dimitrie Cantemir, Alexandru Vlahuță, Bogdănești, Murgeni), all groundwater | https://anmap.gov.ro/documents/29689/71289772/RIM%20AQUAVAS%20SA%20-%20modificar%20rev.%201.pdf |
| DSP Suceava, county drinking-water report 2025 | supply zone (ZAP) | Source type of the 17 zones with a non-compliance (Vatra Dornei and Solca surface; Pătrăuți, Dorna Candrenilor, Voitinel, Șaru Dornei, Mălini, Poiana Stampei, Brodina deep groundwater) | https://www.dspsv.ro/uploads/Rapoarte%20apa%202025/Raport%20calitatea%20apei%20potabile%202025.pdf |

Checked and not usable: data.gov.ro *Captări de apă destinate potabilizării* (a polygon layer of drinking-water
protection areas with no volumes and no served locality — a proxy, not supply); INS TEMPO (county volumes by
source, no commune); the national synthesis of the 2024 county reports (insp.gov.ro) gives county totals only.

## Method and caveats

- Rows sourced from a capture front that a master plan assigns to a UAT, or from a source that an operator
  lists as supplying the commune, are `confidence=medium`. Rows where a commune is fed by a system whose own
  sources are documented elsewhere in the same plan (Neamț: Piatra Neamț and Târgu Neamț systems) are
  `confidence=low` and say "utility-level" in `notes`.
- Iași city and Piatra Neamț have both surface and groundwater sources, so the kind comes from the capacities
  published in the same table (Iași: Prut 5,000 l/s + Chirița 1,150 l/s against 635–1,500 l/s from Timișești;
  Piatra Neamț: Vaduri wells 678 l/s against the Bâtca Doamnei lake 185 l/s). Both notes say so; they are not
  stated percentages.
- Suceava: the 2021 urban strategy calls the Berchișești well field the main source with Mihoveni as second;
  the 2023 study of the same system says the Mihoveni surface intake is in conservation.
- No `Mixed` rows were written: no document gave a 50/50 split.
- Counts by utility (not usable as rows, for information): Bacău county's central plants 80% surface / 20%
  groundwater; Suceava county's capture 70% groundwater / 30% surface (master plan, 2012 data).
- Second pass: the county reports are read as supply evidence only where they name the commune (a ZAP's
  "subzonele (sistemele) componente" list, a zone named after the commune, or the localities a system serves).
  Rows filled from a zone list are `confidence=medium` and say "zone-level" or "utility-level" in `notes`.
- Second pass: zones that blend two kinds with no share were **not** forced into a category. The 21
  `needs check` rows are exactly those conflicts, each with the quotes that create them: 15 Iași communes of ZAP
  Timișești (Timișești drains + Moldova river) and of the Prut/Timișești blend; 3 Neamț communes fed from the
  Apavital Iași adduction (Păstrăveni, Bira, Rediu); and 3 Botoșani communes where the county report and the
  master plan give different sources (Răchiți: Bucecea surface zone + its own Costești wells; Hlipiceni: a borehole
  in the plan, the Ștefănești surface zone in the 2024 report; Prăjeni: local drains in the plan, the Hălceni/Prut
  surface mix in the 2025 report).
- Botoșani's 2024 and 2025 reports are scans without a text layer. They were read by OCR (Tesseract); the
  quotes in `evidence` are the reports' wording with the diacritics restored, and no figure was taken from a
  doubtful OCR token.
- Botoșani: for 15 communes the master plan states only that the commune had no centralised supply in 2016 (the
  DSP 2024/2025 reports name none of them either), and one paragraph of the same chapter says "Mare parte din
  populația rurală folosesc apa din fântâni … exploatează acviferul freatic". Those 15 rows are `Groundwater`,
  `confidence=low`, with both quotes and a note saying it is a two-step reading, not a per-commune intake. They are
  the only rows in the file built this way; reverse them to `no source found` if supply evidence only is wanted.
- `water_body` was added to the file in this pass and filled for the 39 new surface-water rows; the 41 surface
  rows of the first pass are still without a water body (they are in the water-body queue).

## What was not searched

245 municipalities, all marked `no source found` / `not searched (time box)`: Suceava 68, Vaslui 56, Neamț 51,
Bacău 38, Iași 25, Botoșani 7. The 21 `needs check` rows are described above.

Where the next pass should look:

- **Suceava (68):** the ACET study now covers its whole service area; the communes left are outside it and run
  their own small systems, which only their own sites or the county master plan describe.
- **Vaslui (56) and Botoșani (7):** both county DSP sites are unreachable (`dspvaslui.ro` does not answer;
  `dspbotosani.ro` publishes only the zone reports used here) and the operators publish no served-locality or
  source list (Aquavas: none; Nova ApaServ: a JavaScript document index). The Vaslui regional-project report used
  here describes 25 communes; its remaining communes are outside the project area.
- **Neamț (51):** the operator page covers the systems it runs. The other communes have local systems that no
  fetched document describes; `dspneamt.ro` was unreachable.
- **Bacău (38):** the master plan assigns no capture front to these communes, and the county report describes
  only the zones with a non-compliance.
- **Iași (25):** the 15 `needs check` rows are the largest gap in population (Miroslava, Ciurea, Popricani…) and
  need the share between the Timișești drains, the Moldova river and the Prut, which no fetched document gives.

## Reuse terms

`data/search/RO/reuse.csv` records 17 source names. Of the 227 `found` rows:

| Reuse | Rows |
|---|---|
| not stated | 217 |
| not allowed | 69 |

`not allowed` sources: the AQUAVAS regional-project report hosted on `anmap.gov.ro` (the site footer says "Toate
drepturile rezervate") — 30 Vaslui/Botoșani rows — and the APAVITAL booklet (site terms: materials "protected by
copyright law", rights belonging to APAVITAL S.A.) — 39 Iași rows. Nothing was dropped for its terms; the county
public-health reports (the bulk of the new rows) state no terms at all, only the site footer carries a copyright
line.

## Merge warnings

- `population` is the GISCO `POP_2021` value, which is higher than the recent census figures for the region.
- Municipality names carry the GISCO prefix (`Municipiul …`, `Oraş …`), as in `lau_2021_list.csv`.
- Place-name collisions across counties (Deleni, Vlădeni, Dumești, Cristești, Dărmănești, Comănești,
  Pâncești, Ștefan cel Mare, Valea Seacă, Negrești, Bogdănești) were resolved by county from the NUTS-3 join;
  the build script matches on name plus county and refuses ambiguous matches.
- Every URL in the file was opened; `apabotosani.ro` answers 404 to HEAD but serves the PDF on GET.
- `data/search/RO_RO21.csv` gained the three `water_body` columns in this pass (empty for rows that name no water
  body, as for all groundwater rows and for the 41 surface rows of the first pass).
- Botoșani's 2024 report is served as a PDF at a page URL
  (`…/dsp-bt-raportul-judetean-al-calitatii-apei-potabile-pentru-anul-2024-dsp-botosani/`); that URL is the
  citation in those rows.
- The 21 `needs check` rows carry no category and no confidence, so they stay grey on the map until someone
  resolves the blend.
