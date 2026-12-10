# Romania — Sud-Est (NUTS 2 RO22): drinking-water source search

Search file: `data/search/RO_RO22.csv` — one row per GISCO LAU 2021 unit of the six counties
Brăila, Buzău, Constanța, Galați, Tulcea and Vrancea.

**198 of 390 units are typed, 78.5% of the file's population** (after the follow-up pass
that added Constanța, Galați, Tulcea and part of Buzău). The first pass had 53 found rows
and 22% of the population; every one of those rows is unchanged (see
"Rows from the first pass").

## Municipality list

Built with `data/search/RO_RO22/build_municipalities.py`:

- LAU 2021 polygons (`LAU_RG_01M_2021_4326.shp`, GISCO) filtered to `CNTR_CODE = RO`;
- representative point of each LAU joined to the NUTS 2021 level-2 polygon (`NUTS_ID = RO22`);
- the county of each unit comes from the same method with NUTS level 3.

Result: **390 LAU units**, population **2,790,544** (GISCO `POP_2021`; the 2021 census gives
about 2.4 million for the region, so the LAU population field is on the high side — it is the
GISCO value, unchanged). By county: Constanța 70, Buzău 87, Galați 65, Vrancea 73, Tulcea 51,
Brăila 44. The mission expected "about 500 communes"; the GISCO LAU 2021 layer has 390 LAU
units for these six counties, which is the number used.

Romanian `LAU_ID` values are bare SIRUTA numbers (not county-prefixed), and the same number
also exists for other countries in `lau_2021_list.csv`, so the build script joins on
`LAU_ID` **within `CNTR_CODE = RO` only**.

## Counts

| Status | Rows |
|---|---|
| found | 198 |
| needs check | 3 |
| no source found | 189 |

Sourced population: **78.5%** of the file's population (2,190,732 of 2,790,544).

| Category | Rows |
|---|---|
| Groundwater | 189 |
| Surface water | 18 |
| Mixed | 9 |

| Confidence | Rows |
|---|---|
| medium | 138 |
| low | 78 |

| County | units | found | needs check | no source found | found population | share of county |
|---|---|---|---|---|---|---|
| Constanța | 70 | 65 | 2 | 3 | 729,072 | 96% |
| Galați | 65 | 41 | 1 | 23 | 525,347 | 84% |
| Tulcea | 51 | 39 | 0 | 12 | 200,079 | 86% |
| Vrancea | 73 | 46 | 0 | 27 | 278,850 | 73% |
| Brăila | 44 | 3 | 0 | 41 | 207,103 | 62% |
| Buzău | 87 | 22 | 0 | 65 | 250,281 | 55% |

## Main datasets and documents (follow-up pass)

The regional pass that made the difference was the **county public-health drinking-water
report** ("RAPORT JUDEȚEAN CALITATEA APEI POTABILE", a Ministry of Health template), read for
two more counties, plus the operators' own pages. Every county gets a file where the large
supply zones (ZAP Mari) are listed with the localities they cover and their source, and where
each zone with a non-compliance repeats its source.

| Document | Unit | What it gives | URL |
|---|---|---|---|
| DSP Constanța, Raport județean calitatea apei potabile 2025 (40 pp.) | supply zone (ZAP) | §4 table of the 24 large zones: name, coordinates, **"Localități și comune din cadrul ZAP"**, population, volume and **"Sursa"** ("Sursa Galeșu - apă suprafață + Sursa Cișmea I - apă subteran", "Sursele Vârtop și Albești - apă subteran" …). Then 75 small zones, each with "Sursa de apă: adâncime - sursa și înmagazinare rezervor X". Annex: 24 large + 144 small zones with COMUNA, SAT and distributor | https://dspct.ro/storage/uploads/articles/69faffed6e4ed.pdf |
| DSP Constanța, county report 2024 | supply zone | Same template; names "Sursa de apă: profunzime" for the Nicolae Bălcescu, Cerna, Agighiol-type small zones | https://dspct.ro/storage/uploads/articles/67f4e1c8ae0f3.doc |
| DSP Constanța, county report 2020 | locality | The supply-mode note that separates the county into (A) one surface locality (Cernavodă), (B) eight mixed supply zones and (C) "celelalte localități urbane … precum și marea majoritate a localităților rurale" on deep boreholes | https://vechi.dspct.ro/wp-content/uploads/2021/08/RAPORT-JUDETEAN-APA-POTABILA-2020.pdf |
| RAJA S.A. Constanța, "Activități" | operator | "93% din apa furnizată beneficiarilor este extrasă din subteran"; "129 surse de adâncime cu un număr de 501 puţuri"; four surface sources in the whole company (Galeșu, Dealu Vifor, Valea Azugii, Trotuș) | https://rajac.ro/activitati/ |
| DJM Constanța, starea mediului 2024, cap. II.1–II.2 | operator | "365 foraje și 2 surse de apă de suprafaţă, respectiv sursa Galeşu … şi Dealul Vifor"; abstraction by source type 2012–2024 | https://djmct.anmap.gov.ro/wp-content/uploads/sites/27/2025/08/2024-Capitolul-II.1-si-II.2-Apa.pdf |
| DSP Tulcea, Raport județean 2025 and 2024 | supply zone | Large zones ("2 ZAP MARI – apă de profunzime, 1 ZAP MARE – apă de suprafață"; 2024 names them: "TULCEA-apa de suprafata (fluviul Dunarea); MĂCIN- apa de profunzime; BABADAG-apa de profunzime") and ~65 small zones with "Sursa de apă: profunzime – foraje captate", "profunzime – drenuri – izvoare captate" or "suprafață – uzină de apă – Dunăre" | https://dspjtulcea.ro/wp-content/uploads/2026/02/RAPORT-JUDETEAN-APA-POTABILA-2025_compressed.pdf and https://dspjtulcea.ro/wp-content/uploads/2025/03/RAPORT-JUDETEAN-CALITATEA-APEI-POTABILE-2024-24.03.2025.pdf |
| DSP Tulcea, water-safety plan Măcin | system | "apa de suprafata: Fl. Dunarea, brat Macin … priza … aflata in conservare" + "apa subterana: 7 foraje functionale" — explains why Măcin is groundwater although it has a surface intake | https://dspjtulcea.ro/wp-content/uploads/2024/11/PLAN-DE-SIGURANTA-A-APEI-PENTRU-SISTEMUL-DE-APROVIZIONARE-CU-APA-MACIN.pdf |
| DSP Galați, Raport județean 2025 | supply zone | "Sursa de apă ZAP Mari: Amestec (apă de suprafață- Dunăre + apă de profunzime- Vadu Roșca-Salcia)"; the five zones with a non-compliance are all "profunzime" | https://dsp-galati.ro/wp-content/uploads/2026/01/Raport-judetean-calitate-apa-potabila-Galati-2025-1.pdf |
| APA CANAL S.A. Galați, "Rețeaua de apă" | UAT | "În restul judeţului … alimentarea cu apă este furnizată exclusiv din surse de adâncime (foraje și drenuri)" followed by the list of the 40 towns and communes concerned | https://www.apa-canal.ro/uat-galati/reteaua-de-apa |
| Primăria Galați, PUG, memoriu general rev. 05 (2025) | city | "Principala sursă de apa pentru municipiul Galaţi este fluviul Dunărea, furnizând aproximativ 73% din necesarul de apă"; "70% din sursă de apă de suprafață și 30% din sursă de apă subterană"; well counts of the Salcia-Liești and Vadu Roșca fronts | https://djmgl.anmap.gov.ro/wp-content/uploads/sites/35/2026/01/251207_Memoriu-PUG-Galati_AN-_REV05-semnat.pdf |
| CJ Buzău, Strategia județeană a serviciilor de utilități publice 2021-2027 (date 31.12.2024) | water system | One paragraph per system with its intakes and the UATs it supplies (Râmnicu Sărat's six borehole fronts; Nehoiu and Siriu from the Siriu reservoir; Pătârlagele surface + springs; Beceni from the Mânzălești reservoir; Cozieni, Pogoanele, Cislău, Viperești, Pietroasele, Săpoca, Puiești, Padina, Merei) | http://cjbuzau.ro/wp-content/uploads/2025/07/STRATEGIE-UTILITATI-PARTE-SCRISA-08.07.2025.pdf |

The first pass used the DSP Vrancea and DSP Brăila reports (unchanged, see
`data/search/RO/leads.md`). Everything used is listed there with its verdict.

### Rows filled from a whole-county register

Rows whose `notes` start with `region-wide:` (161 of them) come from a register read at
county level, not from a single municipality page:

- `region-wide: DSP Constanța ZAP register 2025` — 65 rows;
- `region-wide: DSP Tulcea ZAP register 2025/2024` — 39 rows;
- `region-wide: CJ Buzău utilities strategy` — 18 rows;
- `region-wide: DSP Vrancea/Brăila …` — 49 rows from the first pass.

### Utility-level rows

52 rows carry `utility-level` in `notes` and `confidence=low`:

- **Constanța, 9 rows** (Castelu, Cuza Vodă, Chirnogeni, Ciocârlia, Independența, Aliman,
  Saligny, Cerchezu, Dumbrăveni): no zone-level statement exists, so the row rests on RAJA's
  own inventory ("93% … extrasă din subteran", 129 deep sources, four surface sources of which
  two are in the county) and on the county report's list of the surface/mixed zones.
- **Galați, 38 communes and towns** (Tecuci, Târgu Bujor, Berești and 35 communes): the
  operator's single sentence covers the whole area outside Galați city and names this unit.
- **Galați, 1 row** (Galați city) is a share from the PUG (73% Danube) and is `medium`.
- **Constanța, 1 row** (Lumina) is utility-level inside the Năvodari I zone.

### Countries with a share above half

Only two rows use a majority share:

- **Galați city** — "aproximativ 73% din necesarul de apă" from the Danube → `Surface water`
  (the county health report calls the four large zones "Amestec", which the notes say).
- **Constanța city** — five zones, two mixed (Galeșu + Cișmea I) and three borehole-only; no
  kind reaches half → `Mixed`.

## Method and caveats

- **Constanța.** Large zones take the source the report's own table gives. Small zones take the
  "Sursa de apă: adâncime …" line of the non-compliance entry. A zone named after the commune
  is `confidence=medium`; a zone named after a village is also `medium` when the report's annex
  puts that village in the commune (the annex names COMUNA and SAT side by side).
- **Ovidiu, Eforie, Smârdan** are `needs check`, with the reason in `notes`: two zones of
  different kinds and no volume split (Ovidiu, Eforie), or two official documents that
  contradict each other (Smârdan: the operator lists it among the deep-only communes, the
  Galați PUG says it is fed from the city network).
- **Tulcea.** 2024 and 2025 reports are merged; where they disagree the 2025 entry is used and
  the difference is noted (Sfântu Gheorghe: "suprafata" in 2024, "profunzime – foraje captate"
  in 2025).
- **Village → commune key.** For the ZAPs named after a village, the village was tied to its
  commune with the county's locality list (ro.wikipedia "Listă de localități din județul …",
  a Wikidata-fed administrative list). It is only the administrative key — every water
  statement is quoted from the DSP report, and the report's own annex was used wherever it
  covers the village.
- **Buzău.** Only the systems the county strategy describes are typed; the remaining 65 units
  have no source statement in any document opened here.
- No `Mixed` value was written from a mere "we use both kinds"; the nine `Mixed` rows either
  have a zone explicitly called "amestec" by the report (Constanța city, Cumpăna, Agigea,
  Năvodari, Lumina, Techirghiol, Corbu, Pătârlagele) or, for Constanța city, a volume split
  with no kind above half.

## What was not searched

189 units are `no source found`:

| County | units | why |
|---|---|---|
| Buzău | 65 | the county strategy describes only 17 systems; no per-commune source document was found for the rest (the DSP Buzău site publishes no county drinking-water report) |
| Brăila | 41 | the DSP Brăila report describes only the five large zones; no per-commune document reached |
| Vrancea | 27 | the DSP Vrancea 2025 report lists only zones with a non-compliance |
| Galați | 23 | outside the operator's area or not named in its list (Matca, Munteni, Corod, Brăhășești, Tulucești, Ghidigeni, Smârdan*, Costache Negri, Negrilești, Cerțești, Priponești, Corni, Nămoloasa, Rediu, Poiana, Oancea, Schela, Suhurului, Smulți, Foltești, Fârțănești, Drăgușeni, Țepu) |
| Tulcea | 12 | Danube-delta communes and Isaccea/Niculițel/Luncavița/Carcaliu, whose zones are not described (Isaccea, Niculițel, Luncavița, Sulina, Carcaliu, Mahmudia, Ceamurlia de Jos, Chilia Veche, Grindu, Crișan, Maliuc, C.A. Rosetti) |
| Constanța | 3 | Bărăganu, Saraiu and Vulturu run their own water service and publish no source |

\* Smârdan is `needs check`, not `no source found`.

Searched and rejected in this pass: `raja.ro` and `raja-canal.ro` (still the 54-byte
placeholder "It works here too!"), `apagalati.ro`, `raja-canal.ro` and `apaconstanta.ro` (do
not resolve), `apatumcea.ro` (does not resolve), `dspgalati.ro`/`dspgl.ro`/`aspgl.ro` (do not
resolve — the real host is `dsp-galati.ro`), `dsp-tulcea.ro` (does not resolve — the real host
is `dspjtulcea.ro`), `dsptulcea.ro` (timeout), the DSP Constanța and DSP Buzău document pages
(no county drinking-water report with zone sources for 2022 and 2023 respectively).

## Reuse terms

`data/search/RO/reuse.csv` (new in this pass; the file did not exist before) records 12
sources. Of the 198 found rows:

| Reuse | found rows |
|---|---|
| `not stated` | 162 |
| `not allowed` | 54 |

`not allowed` sources: **RAJA S.A. Constanța** ("Copyright © 2026, Raja Constanta. All Rights
Reserved"), **APA CANAL S.A. Galați** (retains all rights over the site's information),
**Primăria Galați PUG** (published on the ANPM county site, "Toate drepturile rezervate") and
**Compania de Apă S.A. Buzău** ("© 2026 Toate drepturile rezervate"). Every row stays in the
file; the maintainer decides what goes into the public release.

## Rows from the first pass (unchanged)

The 53 rows that were already `found` were not touched. Their `water_body` columns are empty
because the columns did not exist when they were written; four of them are surface-water rows
whose report entry names the stream (Dumitrești "pârâul Motnău", Chiojdeni "pârâul Tulburea",
Negrilești "pârâul Roșchila", Nistorești "de suprafață" — no name). They are in the
water-body queue and can be picked up there rather than in this file.

## Found rows re-checked after writing

Each URL was opened again and the quote compared with the page/PDF text — five new rows and
two from the first pass:

1. **Municipiul Constanța (60419)** — dspct.ro 2025 report, §4 table: "ZAA NR.1 - ZONA 1
   CONSTANȚA … Sursa Galeșu - apă suprafață + Sursa Cișmea I - apă subteran" and "ZAA NR.3 -
   ZONA 3 CONSTANȚA … Sursa Cișmea II + Sursa Caragea Dermen - apă subteran" → Mixed ✔
2. **Municipiul Galați (75098)** — PUG memoriu, p. 34: "Principala sursă de apa pentru
   municipiul Galaţi este fluviul Dunărea, furnizând aproximativ 73% din necesarul de apă" →
   Surface water ✔ (the operator page also says "alimentat din două surse de apă")
3. **Oraş Măcin (159730)** — DSP Tulcea 2024, §4: "MĂCIN- apa de profunzime"; PSA Măcin:
   "priza … aflata in conservare", "7 foraje functionale", "Atat captarea cat si statia de
   tratare a apei de suprafata sunt pastrate in conservare" → Groundwater ✔
4. **Dăeni (160305)** — DSP Tulcea 2025: "ZAP afectat: DĂENI / Sursa de apă: suprafață -
   uzină de apă - Dunăre" → Surface water ✔
5. **Municipiul Râmnicu Sărat (44845)** — CJ Buzău strategy: "SISTEMUL ZONAL DE ALIMENTARE CU
   APĂ RÂMNICU SĂRAT este alimentat din sase fronturi de captare: Voetin (…21 de foraje…),
   Topliceni (2 foraje P1 și P2), Plevna (3 foraje), Valea Râmnicului (5 foraje) …" →
   Groundwater ✔
6. **Gugeşti (176301, first pass)** — DSP Vrancea 2025: "ZAP afectat: Gugeș / Sursa de apă:
   profunzime" → Groundwater ✔
7. **Municipiul Brăila (42682, first pass)** — DSP Brăila 2024: "Sursa de apa ZAP Mari: -
   ZAP Braila - Apa de suprafata din fluviul Dunarea" → Surface water ✔

## Merge warnings

- `population` is the GISCO `POP_2021` value, higher than the 2021 census for the region.
- Municipality names carry the GISCO prefix (`Municipiul …`, `Oraş …`), as in
  `lau_2021_list.csv`.
- The three `water_body*` columns were added in this pass; 20 of the new rows name a water
  body (Canalul Galeșu ×7, Fluviul Dunărea ×4, Dunărea ×2, Lacul Mănzălești ×4, Lacul Siriu
  ×2, Râul Buzău ×1). No coordinates were written — no source gave an intake point in
  machine-readable form.
- 53 found rows are `confidence=low`: 52 utility-level ones (9 in Constanța, 41 in Galați,
  Lumina, Pătârlagele, Ceatalchioi, Cernătești, Chiojdu) and the rest village-level ZAPs or a
  county-level statement; `notes` say which in each case.
- 161 rows start with `region-wide:`, so the map will hatch them.
- Place-name collisions inside the region (`Mihail Kogălniceanu` in Constanța and in Tulcea,
  `Băneasa` in Constanța and in Galați, `Independența` in both, `Cuza Vodă` in both,
  `Râmnicelu` twice in Brăila/Buzău, `Siliștea` in Constanța and Brăila, `Vulturu` in
  Constanța) were resolved on `lau_id`, never on the name.
- The file adds nothing outside `data/search/`.
