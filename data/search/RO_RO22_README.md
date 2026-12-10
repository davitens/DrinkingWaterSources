# Romania — Sud-Est (NUTS 2 RO22): drinking-water source search

Search file: `data/search/RO_RO22.csv` — one row per GISCO LAU 2021 unit of the six counties
Brăila, Buzău, Constanța, Galați, Tulcea and Vrancea.

**This file is deliberately partial: 53 of 390 units are typed, 22% of the file's population.**
The two largest counties (Constanța, Galați — 1.39 million people, 50% of the region) are not
typed at all. What blocked them is set out under "What was not searched".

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
| found | 53 |
| needs check | 0 |
| no source found | 337 (all `not searched (time box)`) |

Sourced population: **22%** of the file's population (623,545 of 2,790,544).

| Category | Rows |
|---|---|
| Groundwater | 48 |
| Surface water | 5 |
| Mixed | 0 |

| Confidence | Rows |
|---|---|
| medium | 44 |
| low | 9 |

| County | units | found | found population | share of county |
|---|---|---|---|---|
| Vrancea | 73 | 46 | 278,850 | 73% |
| Brăila | 44 | 3 | 207,103 | 62% |
| Buzău | 87 | 4 | 137,592 | 30% |
| Constanța | 70 | 0 | 0 | 0% |
| Galați | 65 | 0 | 0 | 0% |
| Tulcea | 51 | 0 | 0 | 0% |

Three counties are effectively covered (Vrancea, Brăila, Buzău); the other three are not.

## Datasets and documents used

No national per-commune register was found. What worked was the **county public-health
drinking-water report** (a Ministry of Health template: "RAPORT JUDEȚEAN CALITATEA APEI
POTABILE"), which names each supply zone (ZAP) and, for the zones with a non-compliance, its
water source; plus one operator page.

| Document | Unit | What it gives | URL |
|---|---|---|---|
| DSP Vrancea, Raport județean calitatea apei potabile 2025 | supply zone (ZAP) | §4: "Sursa de apă ZAP Mari: apă de adâncime (foraje) 100%" and the six large zones; then 262 non-compliance entries, each with "ZAP afectat: …" and "Sursa de apă: profunzime" / "de suprafață pârâul …" | https://www.dspvn.ro/wp-content/uploads/2026/03/Raport-judetean-apa-2025.pdf |
| DSP Brăila, Raport județean calitatea apei potabile 2024 | supply zone (ZAP) | The source of the three large zones: "ZAP Braila - Apa de suprafata din fluviul Dunarea", "ZAP Gropeni – Apa de suprafata din fluviul Dunarea", "ZAP Insuratei – Apa de profunzime (puturi forate)"; 2 small zones give no source | https://dspbr.ro/wp-content/uploads/2020/07/Raport-al-calitatii-apei-potabile-2024.pdf |
| Compania de Apă S.A. Buzău, "Stațiile de tratare apă potabilă din Buzău…" | plant / city | Buzău city: "Apa distribuită prin această Stație de Tratare – Sursa Zahăr este captată prin 18 foraje de până la 140 de metri adâncime (din totalul de 64 din Municipiul Buzău)" | https://www.cabuzau.ro/statiile-de-tratare-apa-potabila-din-buzau-in-centrul-activitatilor-din-saptamana-altfel/ |
| Compania de Apă S.A. Buzău, "Apeductul sau Drumul Apei…" | UAT | The Apeduct investment builds "frontul de captare Lipia (cu 4 foraje de adâncime noi)" for UAT Ulmeni, UAT Săhăteni and UAT Amaru | https://www.cabuzau.ro/apeductul-sau-drumul-apei-in-zona-de-sud-vest-a-judetului-buzau/ |

The Vrancea report was read with a script, `data/search/RO_RO22/parse_vrancea_zap.py`, which
writes `vrancea_zap.csv` (one row per ZAP with its source string); `build_csv.py` maps each ZAP
to its commune and writes the country file. Rows filled that way start with
`region-wide: DSP Vrancea ZAP register 2025` or `region-wide: DSP Brăila ZAP report 2024`.

### Region-wide figures (README only, never in rows)

From the Apele Române river-basin plans 2022–2027 (downloaded from
https://rowater.ro/activitatea-institutiei/departamente/managementul-european-integrat-resurse-de-apa/planurile-de-management-ale-bazinelor-hidrografice/):

- **Dobrogea-Litoral** (Constanța + Tulcea): in 2019, 263 drinking-water intakes — 16 from
  surface water, 247 from groundwater (222 of them for population supply). The volume
  abstracted was 21,971 (million m³) from surface and 102,403 from groundwater, i.e. groundwater
  dominates by volume. The confined Barremian-Jurassic body RODL06 ("Platforma Valahă") is
  described as having "importanță economică semnificativă" and supplies the southern Dobrogea.
- The plans are **water-body level** and were not used for rows.

## Method and caveats

- **Vrancea**: rows come from the county report's non-compliance entries. A ZAP named like the
  commune (Gugești, Panciu, Homocea, Vidra …) is `confidence=medium`; a ZAP named after one
  village inside a commune (e.g. "satul Coza (comuna Tulnici)", "Dragosloveni (comuna
  Dumbrăveni)") is `confidence=low` and its notes say "village-level ZAPs only". A commune fed by
  several documented village zones (Vidra: 4 zones; Răcoasa: 6; Jitia: 3) keeps the kind shared
  by all of them.
- **Vrancea surface-water rows**: Dumitrești (pârâul Motnău), Chiojdeni (pârâul Tulburea),
  Negrilești (pârâul Roșchila), Nistorești ("de suprafață"). Everything else documented in the
  county is deep groundwater ("profunzime"), which matches the county statement that 100% of the
  large zones are deep groundwater.
- **Brăila**: 3 of the county's 5 supply zones are typed; the two small zones are not. The
  county's 247,448 consumers are 241,971 in the large zones, so the 3 rows cover almost the
  whole county population.
- **Buzău**: the two operator pages give Buzău city (groundwater) and three communes of the
  Apeduct scheme. The Apeduct rows are `confidence=low` and say "utility-level": the page
  describes an investment that supplies those UATs, not an operating report.
- No `Mixed` rows were written: no document gave a split with no kind above 50%.

## What was not searched

337 units, all `no source found` / `not searched (time box)`.

**Why the two big counties are empty.** The usual tools were unavailable in this session:

1. **No web search.** The harness search returned "No search results found" for every query;
   Bing served results for unrelated queries (a cached/mangled response); DuckDuckGo, Brave,
   Mojeek, Google, Startpage and Yandex answered with bot checks or JavaScript-only pages. Only
   direct fetches of known hosts worked, so no municipality could be *discovered* by search —
   only hosts guessed from existing knowledge could be tried.
2. **RAJA Constanța has no working website.** `https://www.raja.ro/` answers with a 54-byte
   placeholder ("It works here too!"); the Wayback snapshot of 19 Feb 2025 captured the same
   placeholder, so the operator's own pages (sources, served localities) could not be read. The
   Constanța municipality site (`primaria-constanta.ro`) has no page on the water source, and
   DSP Constanța (`dspct.ro`) publishes activity and integrity reports but no county
   drinking-water report.
3. **DSP Galați**: no host found (`dspgalati.ro`, `dspgl.ro`, `aspgl.ro`, `dspgal.ro` do not
   resolve); the Galați operator ("Apă Canal S.A. Galați") likewise has no reachable site, and
   the local news site (`monitoruldegalati.ro`) returned the same non-article page for every
   URL tried.
4. **DSP Buzău** (`dspbz.ro`) publishes no county drinking-water report on its public documents
   page (only a 2023 press release about one village).
5. **DSP Tulcea** (`dsptulcea.ro`) did not answer (connection timeout).

Other municipalities, including the communes of Constanța county with more than 10,000 people
(Valu lui Traian, Cumpăna, Lumina, Ovidiu, Murfatlar, Eforie, Hârșova) and Tulcea county's
towns, were not reached. Their own sites, where they resolve, carry no statement on the water
source (checked: valuluitraian.ro, cumpana.ro, lumina.ro, primariaovidiu.ro,
primariaeforie.ro, harsova.ro, ramnicusarat.ro, mangalia.ro, primariatecuci.ro,
primariatulcea.ro, primariagalati.ro).

## Five found rows re-checked after writing

Each was opened again and the quote compared with the page/PDF text:

1. Gugești (176301) — report entry "ZAP afectat: Gugeș" + "Sursa de apă: profunzime" → Groundwater ✔
2. Dumitrești (175983) — "Sursa de apă: de suprafață pârâul Motnău" → Surface water ✔
3. Chiojdeni (175509) — "Sursa de apă: suprafață -pârâul Tulburea" → Surface water ✔
4. Municipiul Brăila (42682) — "ZAP Braila - Apa de suprafata din fluviul Dunarea" → Surface water ✔
5. Municipiul Buzău (44818) — "18 foraje de până la 140 de metri adâncime (din totalul de 64 din
   Municipiul Buzău)" → Groundwater ✔ (and the Apeduct page: "frontul de captare Lipia (cu 4
   foraje de adâncime noi)", "UAT Ulmeni – Clondiru, Băltăreți și Sărata, UAT Săhăteni –
   Vintileanca și Săhăteni, UAT Amaru – Amaru și Dulbanu")

## Merge warnings

- `population` is the GISCO `POP_2021` value, higher than the 2021 census for the region.
- Municipality names carry the GISCO prefix (`Municipiul …`, `Oraş …`), as in `lau_2021_list.csv`.
- 44 rows are `confidence=medium` (a supply zone named after the commune), 9 are
  `confidence=low`: 6 Vrancea communes documented only through village-level ZAPs (Țifești,
  Dumbrăveni, Tătăranu, Vizantea-Livezi, Vintileasca, Jitia) and the 3 Buzău Apeduct rows,
  which are utility-level.
- 46 rows start with `region-wide: DSP …`; the map will hatch them.
- Place-name collisions inside the region (e.g. Mărășești town vs. the village Mărășești in
  Tătăranu commune) were resolved by the ZAP text itself and the county report's UAT field.
- The file adds nothing outside `data/search/`.
