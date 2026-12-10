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

Fifth pass (2026-12-11, follow-up branch `search/ro-ro21f`): the 374 `found` rows of the fourth pass are
unchanged. **28 Suceava communes** were typed from the county water master plan (26 `found`, 1 upgraded from
`needs check`, 1 left `needs check`) and **26 Suceava + 2 Neamț** communes got a documented negative from the
same two plans. The file now has 402 `found`.

| Status | Rows |
|---|---|
| found | 402 |
| needs check | 29 |
| no source found | 121 (26 of them Suceava communes with a documented negative in their `notes`; the rest still say `not searched (time box)`) |

Sourced population: **85.5%** of the file's population (3,408,860 of 3,987,727). Passes 1 → 2 → 3 → 4 → 5:
56% → 73% → 79% → 83% → 85.5%. The 29 `needs check` rows hold 4.2% of the population (168,779) and the
121 `no source found` rows 10.3% (410,088).

| Category | Rows |
|---|---|
| Groundwater | 308 |
| Surface water | 92 |
| Mixed | 2 |

| Confidence | Rows |
|---|---|
| medium | 286 |
| low | 116 |

| County | found (pass 1 → 2 → 3 → 4 → 5) | needs check | no source found |
|---|---|---|---|
| Bacău | 48 → 55 → 63 → 86 → 86 | 4 | 3 |
| Botoșani | 5 → 68 → 71 → 75 → 75 | 3 | 0 |
| Iași | 39 → 58 → 60 → 60 → 60 | 15 | 23 |
| Neamț | 17 → 29 → 49 → 50 → 52 | 4 | 27 |
| Suceava | 18 → 46 → 55 → 59 → 85 | 2 | 27 |
| Vaslui | 5 → 30 → 37 → 44 → 44 | 1 | 41 |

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

| ACET Suceava, „Studiu de specialitate”, update 2025 | UAT of the 53-UAT service area | One section per commune/town with „Surse de apă”, the network's capture and the projects under way; 16 communes have no network | https://campulungmoldovenesc.ro/files/infoPHCL/Anexa_2025-11-17-091156_qvts.pdf |
| DSP Iași, water-safety plan summaries (PSA) per zone | supply zone (ZAP) | The capture of each zone step by step with intake type and flow (Tătăruși: 8 boreholes 180–230 m; Ciortești: two springs; Timișești: drains + bank-infiltration wells + the Moldova intake) | https://dspiasi.ro/informatii-utile/apa-potabila/ |
| Feasibility study, Vaslui regional water project, annex 10 | supply zone (ZAA) → UAT | 16 systems / 47 UATs / 159 localities, each zone with its capture („captare subterana: n foraje”, „captare de suprafata”, „dren + 1 foraj”, „nu există”) | https://anmap.gov.ro/documents/29689/71289772/AQUAVAS%20SA%20-%20Anexa%2010_Descrierea%20detaliata%20a%20proiectului.pdf |
| AQUAVAS / ADI-APC Vaslui, fișa infrastructurii, annex to HCL 213/2023 | UAT (the 8 run by the operator) | Per-UAT „Surse de apă”: Vaslui and Bârlad with their reservoirs, river intakes and well fields | https://cjvs.eu/wp-content/downloads/Hotarari/2023/HotarareaNr213_2023.pdf |
| Actualizare Master Plan, județul Bacău, cap. 2, §2.10.1 (fourth pass) | commune | One sheet per system (55 systems) with „Captare/sursă de apă brută”, plus the plan's own list of the 21 communes without any public system („În prezent 21 comune nu deţin sisteme de alimentare cu apă potabilă, acestea fiind …”) and the 2012 list of localities connected to the CRAB Bacău network | https://adibacau.ro/wp-content/uploads/bsk-pdf-manager/2022/03/Cap_2_Rev1.pdf |
| DSP Bacău, „Raport privind aprovizionarea cu apă a locuitorilor jud. Bacău” 2011 (fourth pass) | county | The rural-supply statement used for the two-step rows: „Alimentarea cu apa potabila pentru localitatile din mediul rural … este realizata prin microinstalatii de tip central, (ce au drept sursa de apa, surse de profunzime), fantani individuale, fantani publice si izvoare captate” | https://aspjbacau.ro/images/stories/file/aprovizionarea%20cu%20apa%20in%20jud%20bacau%202011.pdf |
| Actualizare Master Plan, județul Botoșani, cap. 2, §2.10.1.7 (fourth pass) | town | Bucecea town: „Lacul Bucecea furnizeaza apa bruta statiei de tratare Bucecea”, i.e. the reservoir on the Siret | https://www.apabotosani.ro/documente/masterplan/Cap%202%20-%20Analiza%20situatiei%20existente_febr%202016.pdf |
| Studiu de fezabilitate, Vaslui regional project, annex 10, tables 1–16 (fourth pass) | supply zone (ZAA) | The same tables read zone by zone for the 25 ZAAs of the Vaslui, Huși, Bârlad and Negrești systems; 7 zones still empty in the file record „captare subterana: n foraje” or „dren si 1 foraj” | https://anmap.gov.ro/documents/29689/71289772/AQUAVAS%20SA%20-%20Anexa%2010_Descrierea%20detaliata%20a%20proiectului.pdf |
| Compania Județeană APA SERV S.A. (Neamț), „Sistemele publice de alimentare cu apă și de canalizare”, §II.1.1 (fourth pass) | system → commune | „Captarea Ruginoasa (sistem local-captare proprie) – are în componență 3 puțuri forate … de unde sunt alimentaţi consumatorii din localitățile Ruginoasa şi Bozieni” | https://www.apaserv.eu/sistemele-publice-de-alimentare-cu-apa-si-de-canalizare/ |
| Studiu de specialitate ACET Suceava, update 2025, §2.2.17–2.2.49 (fourth pass) | commune | The commune sheets the earlier passes did not read: Adâncata (not connected; future supply from Suceava), Crucea (uranium-company system, no intake named), Drăgoiești (no system), Gălănești (1987 system, non-potable; new 4-well capture), Marginea (no system; 11-borehole project), Râșca (no system; planned phreatic well field), Sucevița (system under execution, horizontal drain) | https://campulungmoldovenesc.ro/files/infoPHCL/Anexa_2025-11-17-091156_qvts.pdf |
| **Consiliul Județean Suceava, Actualizare Master Plan județul Suceava, cap. 2 „Analiza situației existente", vol. II (fifth pass)** | UAT → intake | 635 pages, §2.10.1.3–2.10.1.116, one water-system sheet per UAT of the county. Gives the capture of the commune ("Apa bruta este captata din Campul de puturi Dumbraveni … (sursa subterana)"; "dren si 3 puturi forate situate in lunca raului Suceava"; "Sursa de apa o constituie captarea a 4 izvoare de coasta"; "2 puturi de mica adancime … in zona raului Suceava"), the borehole counts and capacities, the systems whose wells were not yet drilled, and — for 26 communes — the sentence that the commune had no centralised system at all. Typed 26 Suceava communes and made 26 documented negatives from it | http://www.cjsuceava.ro/documente-nou/MP%20Jud.%20Suceava/Parte%20scrisa/Capitolul%202/Capitolul%202-Analiza%20situatiei%20existente.pdf |
| Master Plan județul Neamț, cap. 2, per-commune „Surse de apa" sheets §2.10.N.1.1 (fifth pass) | commune | Read for the 33 communes still empty: only Bârgăuani names an intake („un put de adancime, in localitaea Breaza … 165 m si un debit de 4,1 l/s"), Ghindăoani is fed from Bălătești (the Târgu Neamț system) and Doljești from the Iași Timișești front; the other 30 sheets are works recommendations, and Negrești says „Nu exista date" | https://www.adiaquaneamt.ro/wp-content/uploads/2014/07/REV.-Cap-2-Analiza-situatiei-existente.pdf |
| APAVITAL S.A. sources booklet, „Surse de apă" page (fifth pass) | intake → capacity | „Priza Moldova Timișești - asigură un debit de 2.400 litri/secundă și deservește municipiul Iași”, Dren Vechi 185–300 l/s, Dren Nou 450–1,200 l/s, Zvorănești 260 l/s, Verșeni 130 l/s, Moțca 180 l/s, Cristești 10 l/s, plus the served communes of every intake (Prut Țuțora 5,000 l/s, Lac Chirița 1,150 l/s, Hălceni 30 l/s, Tansa 30 l/s, Pârcovaci 30 l/s, Tungujei 30 l/s). Gives the Moldova intake's capacity but not the split with the drains, so the 16 Iași/Doljești blends stay `needs check` | https://www.apavital.ro/uploads/pages/438089/BROSURA%20APAVITAL.pdf |
| Direcția de Sănătate Publică Iași, water-safety-plan summaries (fifth pass) | supply zone | 20 four-page summaries with each zone's intake and its type (Tătăruși: 8 boreholes 180–230 m in the Volhynian aquifer; Mircești: two boreholes in the Siret meadow; Timișești: the two drains + Zvorănești and Miroslovești wells + the Moldova intake). They describe only the published zones, all already typed; the Ruginoasa and Miroslovești-Ciohorăni links are 404 | https://dspiasi.ro/informatii-utile/apa-potabila/ |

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
- No `Mixed` rows came from a stated 50/50 split in the first four passes. The two `Mixed` rows added in the
  fifth pass (Ostra, Ilișești) rest on two captures of comparable capacity and on the operator's own word „mixt";
  both are `confidence=low` and say so in `notes`.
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
- Third pass: the Neamț master plan has one sub-chapter per commune (2.10.1–2.10.83), and 19 of the communes
  still empty say in that sub-chapter that they have **no** centralised system („Comuna X nu detine un sistem
  de alimentare cu apa in satele …”). Those rows combine that sentence with the same chapter's county statement
  („Apele subterane reprezinta principala sursa de alimentare cu apa pentru populatia judetului; apa subterana
  este folosita … ca sursa locala – fantani, fronturi de captare – pentru zonele rurale”) into `Groundwater`,
  `confidence=low` — the same two-step reading used for the 15 Botoșani communes (and 3 more Botoșani rows in
  this pass). It is not a per-commune intake; reverse them to `no source found` if only supply evidence is
  wanted. The 2014 date matters: several of these communes may have been connected since.
- Third pass: Bacău's master plan names the localities each zonal system serves; the Dărmănești system (Lake
  Poiana Uzului) and the Comănești system (Ciobănuș stream) are surface-water systems, so Ardeoani, Măgirești,
  Buciumi, Cașin and Poduri were typed `Surface water`, `confidence=low` (system-level) and Asău `medium`.
  Ghimeș-Făget, Livezi and Măgura come from their own capture-sections (groundwater).
- Third pass: Suceava's 2025 update of the ACET study gives the capture of the UATs outside the 2023 copy's use:
  Frasin, Milișăuți, Vadu Moldovei, Pârteștii de Jos and Arbore are groundwater systems, Mănăstirea Humorului
  lives on captured springs, Volovăț and Bunești buy from Rădăuți/Fălticeni (utility-level), and Cajvana has no
  network yet but the system 90% built is groundwater.
- Third pass: the 15 Iași `needs check` rows stay unresolved. The PSA summaries now give the Timișești flows
  (old drain 300 l/s, new drain 1200 l/s, Zvoronești 250 l/s, Miroslovești 200 l/s) but not the flow of the
  Moldova river intake that is treated at the same plant, so no share can be read without comparing a treatment
  capacity with operating flows. The 2025 county report repeats the same „amestec” wording.
- Third pass: `dspneamt.ro` and `dspvaslui.ro` no longer resolve at all (directly and through r.jina.ai), so the
  two missing county reports cannot be recovered from the live web under those names.
- Fifth pass: the Suceava county master plan is the source of the 26 new Suceava rows. Its inventory year is 2012
  (PDF of May 2022), so it states what was in service then; the sheets distinguish an operating system ("sistemul
  a fost pus in functiune in anul 2011/2012/2013") from a project whose capture is designed but not built ("Puturile
  nu sunt executate", "lucrarile nu sunt finalizate din lipsa de fonduri"). Rows built on a project's capture are
  `confidence=low` and their `notes` say "Not a per-commune operating intake"; rows built on a system in service
  are `confidence=medium`.
- Fifth pass: five Suceava rows follow the plan's own wording where it conflicts with the project's category rules:
  Iacobeni's three hillside spring captures are called „surse de suprafață" in the plan but are springs, so the row
  is `Groundwater` and the `notes` quote both; Stulpicani's well lies under the direct influence of a stream but the
  plan calls the abstracted water groundwater, so it stays `Groundwater`, not `Bank filtration`.
- Fifth pass: Ostra is `Mixed` because the plan gives a 13.9 l/s stream intake and a 15 l/s well field whose current
  maximum daily flow is also 13.9 l/s; no volume share is published, so neither kind is above 50%. Ilișești is
  `Mixed` because the operator calls the capture „mixt (subteran si de suprafata)" on the Ilișasca.
- Fifth pass: Bălăceana is the one Suceava commune without a system whose water source the plan states („Pentru
  moment, apa este furnizata din fantani individuale"), so it is `Groundwater` on a direct statement, not on the
  two-step reading used elsewhere.
- Fifth pass: the 26 Suceava `no source found` rows carry the plan's own sentence that the commune had no
  centralised system (e.g. „Nici una din localitatile comunei nu este in prezent conectata la un sistem de
  alimentare cu apa existent") in `evidence`, and their `notes` say "documented negative". Several of those
  communes have almost certainly been connected since 2012 (PNDL/Anghel Saligny); the 2025 AJAC strategy does not
  cover them, so this file cannot see it.
- Fifth pass: the Neamț plan's per-commune „Surse de apa" sheets were read for all 33 communes still empty; only
  Bârgăuani (a 165 m well at Breaza), Ghindăoani (fed from Bălătești, i.e. the Târgu Neamț Lunca/Preutești wells —
  utility-level) and Doljești (the Iași Timișești front, so the same unresolved blend) gave anything.
- Fifth pass: the Moldova intake's capacity (2,400 l/s) was found in the Apavital booklet, but it is a design
  capacity and not the split with the Timișești drains (635–1,500 l/s), so the 15 Iași blends and Doljești stay
  `needs check`; their `notes` now record both figures.

## What was not searched

121 municipalities are `no source found`: Vaslui 41, Neamț 27, Suceava 27, Iași 23, Bacău 3. Twenty-six of the
Suceava ones and three of the Neamț ones are documented negatives (their `notes` quote the sentence that finds no
system or no intake); the rest still say `not searched (time box)`. The 29 `needs check` rows (168,779 people) are
described above; the 15 Iași blends are still the largest unresolved population (about 133,000 people).

Fourth pass: Bacău, Botoșani, Vaslui and Neamț were finished as far as their own documents go, and seven Suceava
communes were read in the 2025 ACET study. Fifth pass: Suceava was finished as far as its own documents go — the
county master plan is now read for all 114 UATs, so the 27 Suceava rows left are communes the plan itself records
without a system.

Where the next pass should look:

- **Vaslui (41):** the regional project's annex 10 covers 47 UATs and is now read zone by zone; the 41 communes
  outside it (Banca, Dragomirești, Puiești, Drânceni, Vinderei, Tutova, Vulturești, Roșiești, Gârceni, Șuletea,
  the small ones around Bârlad) have their own systems described only in their PUGs or the county PATJ. The county
  development strategy 2021-2027 gives no per-commune source (checked in this pass).
- **Neamț (27):** `dspneamt.ro` no longer resolves; the county utilities strategy names sources only for the 26
  ApaServ communes and the master plan's per-commune sheets are works recommendations, so the rest need their own
  commune pages or the DSP report under another host.
- **Iași (23 + 15):** the 15 `needs check` rows need the operating share between the Timișești drains, the Moldova
  intake and the Prut (the PSA gives the component flows and the booklet the intake capacities, but no share); the
  23 empty communes are outside the 28 supply zones and appear in the county reports only as sample counts.
- **Suceava (27):** only a post-2012 statement per commune (PNDL/POIM project lists, commune sites) would resolve
  them; the 2012 master plan and the 2025 AJAC strategy both record no system.

## Reuse terms

`data/search/RO/reuse.csv` records 62 source names (for all Romanian regions). Of the 402 `found` rows of this
file:

| Reuse | Rows |
|---|---|
| not stated | 293 |
| not allowed | 109 |

`not allowed` sources: the AQUAVAS regional-project report and the annex-10 study hosted on `anmap.gov.ro` (the
site footer says "Toate drepturile rezervate") — 36 Vaslui/Botoșani rows — the APAVITAL booklet (site terms:
materials "protected by copyright law", rights belonging to APAVITAL S.A.) — 39 Iași rows, and the operator's
infrastructure sheet on `cjvs.eu` („© 2025 Consiliul Județean Vaslui. Toate drepturile rezervate.”) — 1 Vaslui
row, and the **Suceava county water master plan** (`cjsuceava.ro` footer: „Copyright © Consiliul Județean
Suceava - Toate drepturile rezervate”) — 27 Suceava rows. Nothing was dropped for its terms; the county
public-health reports (the bulk of the new rows) state no terms at all, only the site footer carries a copyright
line. The other source added in this pass, the Neamț master plan, was already recorded as `not stated`.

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
- Quotes from the Botoșani master plan have the diacritics restored: the PDF mixes ASCII and Romanian
  characters (`Comuna Suharau nu dispune în prezent, de sistem centralizat…`), and the `evidence` column gives
  the same words with normal spelling. Rechecked in this pass; the wording, not the spelling, is the quote.
- The Botoșani 2025 report URL answers 200 but the PDF has no text layer (scan), as the 2024 one; its quotes
  were read by OCR in the second pass and could not be re-verified by text extraction.
- The 28 `needs check` rows carry no category and no confidence, so they stay grey on the map until someone
  resolves the blend.
- 60 rows are marked `Groundwater` on a two-step reading of a county document rather than on a per-commune
  intake (19 Neamț communes with no centralised system, 18 Botoșani ones, 21 Bacău, 4 Suceava and 3 Botoșani
  added in this pass); their `notes` say so and their confidence is `low`. They are the rows to review first if
  the maintainer wants supply-only evidence. The 21 Bacău ones rest on the master plan's own list of the 21
  communes without a public system plus the 2011 county statement that rural supply is from deep wells and
  individual wells/springs.
- 23 further rows are utility-level or system-level (a commune named as served by a system whose own source is
  documented elsewhere in the same document): 6 Bacău, 2 Suceava, 4 Neamț, 11 Vaslui. Their `notes` start with
  "utility-level" or "system-level".
- Fourth pass: the 7 Vaslui rows added from annex 10 describe the source as it stood in the feasibility study
  (data year 2014) and the same tables plan to abandon those small well fields in favour of the zonal Vaslui
  system; their `notes` say so. If the connections have been built, the category becomes surface water.
- Fourth pass: quotes from the Vaslui annex-10 tables are reassembled from a PDF whose columns split the
  sentence („- captare subterana: dren si 1” / „foraj, debitul total disponibil este de Q=1,8 l/s”); the
  `evidence` gives the cell's words in reading order, and no figure was taken from a doubtful token.
- Fourth pass: `Oraș Bucecea` is typed `Surface water` on the Botoșani master plan's sentence that the Bucecea
  reservoir feeds the Bucecea treatment plant; the `water_body` is that reservoir.
- Fourth pass: the seven Suceava rows come from the 2025 ACET study's commune sheets; three of them (Marginea,
  Râșca, Sucevița) describe a system that is not operating yet, so their `notes` say "not a per-commune
  operating intake". Adâncata stays `needs check`: its future supply is the Suceava system, whose main source is
  the Berchișești wells but which also has the Mihoveni surface intake.
- The three new Vaslui/Botoșani source names and the Suceava 2025 study are `not allowed` or `not stated` in
  `RO/reuse.csv`; nothing was dropped for its terms.
- Fifth pass: the 26 Suceava rows added from the county master plan rest on a document whose inventory year is
  2012 (the PDF is from May 2022). The category is the intake type the sheet gives; no figure was converted into a
  share. `Adâncata` was upgraded from `needs check` to `found`/`Groundwater`/`low` on the plan's own new well field
  plus 220 m of drains, with a note that the works were unfinished in 2012.
- Fifth pass: the Suceava rows that rest on a **project's** capture rather than on an operating system (Comănești,
  Todirești, Panaci, Dolhești, Hânțești, Iaslovăț, Pojorâta, Ciocănești, Ilișești, Cosna) are `confidence=low` and
  their `notes` start "the works were under construction in 2012" or "Not a per-commune operating intake". Review
  them first if only operating evidence is wanted.
- Fifth pass: 26 Suceava rows are `no source found` **with the plan's sentence** that the commune had no
  centralised system in 2012; they must not be read as "no water source", only as "no public system in that year".
- Fifth pass: the Suceava master plan's own §2.10.1.63 is mislabelled (it is headed „Horodnic de Jos" but describes
  Horodnic de Sus); both communes are recorded without a system, so the two rows are unaffected.
- Fifth pass: `Bălăceana` is `Groundwater` on the plan's sentence that households use individual wells; it is the
  only Suceava row of that kind.
- Fifth pass: `Ostra` (`Mixed`) names the water body „Pârâul Suha" and `Ciocănești`/`Pojorâta`/`Ilișești` name
  theirs; the 26 Suceava groundwater rows leave `water_body` blank as they should.
- Fifth pass: the 16 `needs check` rows that depend on the Timișești blend now carry the Moldova intake's capacity
  (2,400 l/s) and the drains' (635–1,500 l/s) in `notes`; they still have no published share.
- Fifth pass, recheck finding (left unfixed on purpose, because the brief was not to touch `found` rows): eight
  Botoșani two-step rows (Vlădeni 39738, Vorniceni 39836, Suharău 38982, Roma 38811, Hilișeu-Horia 37672,
  Vlăsinești 39792, Văculești 39612, Adășeni 40035) quote the sentence „Localităţile componente ale comunei … nu
  dispun în prezent de sisteme centralizate de alimentare cu apă potabilă”, which is in the master plan but belongs
  to another commune's section; each of these communes has its own equivalent sentence (e.g. Adășeni: „Nici una
  din aceste localitati nu au finalizat un sistem centralizat de alimentare cu apa și canalizare”). The category,
  confidence and status are unaffected; only the quoted wording should be swapped for the commune's own sentence.
