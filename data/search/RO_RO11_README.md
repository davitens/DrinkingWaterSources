# Romania — Nord-Est (NUTS 2): drinking-water source search

Search file: `data/search/RO_RO11.csv` — one row per GISCO LAU 2021 unit of the six counties
Bacău, Botoșani, Iași, Neamț, Suceava and Vaslui.

## Code warning for the merge (read first)

**The region in this file is Nord-Est, which GISCO NUTS 2021 codes as `RO21`. `RO11` is Nord-Vest**
(Bihor, Bistrița-Năsăud, Cluj, Maramureș, Satu Mare, Sălaj). The task named "RO11" together with the six
Nord-Est counties; the county list was followed and the file is named `RO_RO11.csv` as instructed, but the
NUTS code in the file name does not match the NUTS layer. Rename to `RO_RO21.*` (and to `data/search/RO_RO21/`)
if the region code matters for the build.

## Municipality list

Built with `data/search/RO_RO11/build_municipalities.py`:

- LAU 2021 polygons (`LAU_RG_01M_2021_4326.shp`, GISCO) filtered to `CNTR_CODE = RO`;
- representative point of each LAU joined to the NUTS 2021 level-2 polygon (`NUTS_ID = RO21`);
- the county of each unit comes from the same method with NUTS level 3.

Result: **552 LAU units**, population 3,987,727 (GISCO `POP_2021`; the national statistics give about
3.0–3.2 million for the region, so the LAU population field is on the high side — it is the GISCO value,
unchanged). By county: Suceava 114, Iași 98, Bacău 93, Vaslui 86, Neamț 83, Botoșani 78.
Romanian LAU_ID values are SIRUTA-based; their leading digits do not encode the county, hence the spatial join.

## Counts

| Status | Rows |
|---|---|
| found | 132 |
| needs check | 0 |
| no source found | 420 (all `not searched (time box)`) |

Sourced population: **56%** of the file's population (2,234,621 of 3,987,727).

| Category | Rows |
|---|---|
| Groundwater | 91 |
| Surface water | 41 |
| Mixed | 0 |

| Confidence | Rows |
|---|---|
| medium | 108 |
| low | 24 |

| County | found | no source found |
|---|---|---|
| Bacău | 48 | 45 |
| Iași | 39 | 59 |
| Suceava | 18 | 96 |
| Neamț | 17 | 66 |
| Botoșani | 5 | 73 |
| Vaslui | 5 | 81 |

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
| Actualizare Master Plan, județul Botoșani, cap. 2 | town | Botoșani and Dorohoi from the Bucecea reservoir; Darabani bank intake in the Prut; Săveni and Ștefănești boreholes in the Bășeu floodplain | https://www.apabotosani.ro/documente/masterplan/Cap%202%20-%20Analiza%20situatiei%20existente_febr%202016.pdf |
| DSP Suceava, county drinking-water report 2024 | supply zone (ZAP) | Source type of each zone that had a non-compliance (Solca surface; Dolhasca, Bogdănești, Forăști, Siminicea, Cacica, Verești, Salcea deep groundwater) | https://www.dspsv.ro/uploads/Rapoarte%20apa%202024/Raport%20judetean%20calitatea%20apei%20potabile%202024.pdf |
| Studiu de specialitate ACET Suceava (municipalities and towns) | town | Sources of every ACET town: Câmpulung Moldovenesc (Sadova/Aeroport wells), Fălticeni (Baia 1–2 wells, Baia 3 surface in conservation), Rădăuți (Măneuți wells), Vatra Dornei (Dorna river), Gura Humorului (Voroneț wells), Liteni (wells), Broșteni (drain), Siret (Austriac well), Salcea (Salcea-Prelipca wells) | https://campulungmoldovenesc.ro/files/infoHCL/anexa-3_2023-12-07-110644_mvfy.pdf |
| Strategia integrată de dezvoltare urbană, zona urbană Suceava | city | Suceava: Berchișești groundwater (75 wells) is the main source, Mihoveni (Suceava river) the second | https://www.comunamoara.ro/wp-content/uploads/2021/07/2.6.-Echiparea-Tehnico-Edilitara_SIDU-Suceava.pdf |
| Primăria Vicovu de Sus | town | "the main source of water is groundwater ... four boreholes" | https://primaria-vicovudesus.ro/comunitate/prezentare-generala/ |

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

## What was not searched

420 municipalities, all marked `no source found` / `not searched (time box)`: most rural communes of
Botoșani (73), Vaslui (81), Suceava (96), Neamț (66), Iași (59) and the 45 Bacău communes that the master
plan does not assign a capture front. Botoșani and Vaslui are the weakest counties: only the towns are typed.
A per-commune source for those two needs the county water operator's own list of localities and sources
(Nova Apaserv Botoșani; Aquavas Vaslui), which was not found in the time box.

## Merge warnings

- Region code mismatch: the file is `RO_RO11` but the region is NUTS `RO21` (see the warning above).
- `population` is the GISCO `POP_2021` value, which is higher than the recent census figures for the region.
- Municipality names carry the GISCO prefix (`Municipiul …`, `Oraş …`), as in `lau_2021_list.csv`.
- Place-name collisions across counties (Deleni, Vlădeni, Dumești, Cristești, Dărmănești, Comănești,
  Pâncești, Ștefan cel Mare, Valea Seacă, Negrești, Bogdănești) were resolved by county from the NUTS-3 join;
  the build script matches on name plus county and refuses ambiguous matches.
- Every URL in the file was opened; `apabotosani.ro` answers 404 to HEAD but serves the PDF on GET.
