# HU_HU12 — Pest county (NUTS HU12), drinking-water source search

Hungary is split by county/NUTS region because it has 3,155 LAU units. This file covers **Pest county**, the
NUTS 2021 region `HU12` (level-3 code `HU120`). Budapest (`HU110`) is a separate region and is not in this file.

## Counts

| | |
|---|---|
| Municipalities (GISCO LAU 2021) | **187** |
| Population 2021 (LAU list) | 1,309,802 |
| `found` | **117** (1,018,746 people, 77.8% of the file) |
| `needs check` | **6** |
| `no source found` | **64** (61 of them `not searched (time box)`) |

By category (found rows): **Groundwater 84**, **Bank filtration 33**, `Surface water` 0, `Mixed` 0.

Confidence: `medium` 100, `low` 17 (all utility-level). No `high`: the register is a base register, and the
utility statements are for a service area, not for one town's meter.

### How the region list was built

Hungarian `LAU_ID`s are 5 digits and their leading digits do **not** encode the NUTS region, so the list is a
spatial join (`data/search/HU_HU12/build_municipalities.py`):

1. GISCO **NUTS 2021 level 3** boundaries,
   <https://gisco-services.ec.europa.eu/distribution/v2/nuts/download/ref-nuts-2021-01m.shp.zip>
   (`NUTS_RG_01M_2021_4326_LEVL_3.shp`, `NUTS_ID = HU120` = Pest).
2. GISCO **LAU 2021** polygons with `CNTR_CODE = HU`
   (`data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp`).
3. A LAU unit belongs to Pest when its representative point falls inside the Pest polygon. Cross-check with an
   area overlay: no LAU unit is split between Pest and a neighbouring county (0 units in the 5–95% band), so the
   point join and the area join give the same 187 units.

## Datasets used

| Dataset | URL | What it gave |
|---|---|---|
| **VGT3 (3rd river basin management plan), Annex 2-1 "Ivóvízbázisok"**, OVF | <https://vizeink.hu/wp-content/uploads/2022/10/VGT3/mellekletek/2_1_melleklet_ivovizbazisok.xlsx> | The register of drinking-water bases: settlement, base name, status (`üzemelő`, `üzemen kívül`, `tartalék`, `távlati`), water-type code (`P` parti szűrés = bank filtration, `R` rétegvíz, `T` talajvíz, `K` karszt, `E` egyéb hasadékos), protected production. **99 rows** filled as `region-wide: VGT3 2-1/b ivóvízbázisok`. |
| **DMRV Duna Menti Regionális Vízmű Zrt.** — Vízbázisvédelem, Pap-sziget and Leányfalu base pages | <https://www.dmrvzrt.hu/hu/vizbazis-vedelem> , <https://www.dmrvzrt.hu/hu/pap-szigeti-vizbazis> | "Víztermelésünk jelentősebb hányada a Duna jobb- és bal partján található partiszűrésű vízbázisokról … történik"; the Pap-sziget page names 16 settlements the right-bank network serves. **11 rows**. |
| **Fővárosi Vízművek Zrt.** — Szolgáltatási terület (+ Üzletszabályzat, Annex 18) | <https://www.vizmuvek.hu/hu/tarsasagunk/tarsasagunk/szolgaltatasaink/szolgaltatasi-teruletunk> | Service area in Pest county and "Vízátadás esetében társaságunk mindig parti szűrésű vizet ad át"; wells on the Szentendre island, Csepel island, the left bank of the Danube, Ercsi, Dunabogdány. **6 rows**. |
| **ÉDV Zrt. (Északdunántúli Vízmű)** — Vízellátás | <https://edv.hu/szolgaltatasaink/vizellatas> | "Dunaharaszti: A település vízellátása a Fővárosi Vízművektől átvett partiszűrésű vízzel történik." **1 row**. |
| Érd és Térsége Víziközmű Kft. (ÉTV) — Ivóvíz-szolgáltatás | <https://www.erdivizmuvek.hu/ivoviz-szolgaltatas> | Service area only (Érd, Diósd, Herceghalom, Pusztazámor, Sóskút, Tárnok, Törökbálint); no kind of water → used to document the negative for Törökbálint. |

`data/search/HU/leads.md` lists all 13 leads checked (including the unreachable ones: MEKH licensee list,
data.gov.hu, KSH) and `data/search/HU/reuse.csv` their terms.

## Rows that are not per-municipality measurements

* **99 `region-wide:` rows** come from the VGT3 base register. The register lists the wells of the *public
  supply base at that settlement* and their water type; it is a base register (abstraction side), not a metered
  delivery split. A settlement whose operating bases are all of one type takes that type.
* **17 utility-level rows** (`confidence=low`): 11 DMRV (the Pap-sziget base "részt vesz" — takes part — in the
  supply of the 16 named settlements, and DMRV's own majority statement), 6 Fővárosi Vízművek (its service area
  and its bank-filtered water). Category from the operator's own statement, applied only to municipalities the
  operator names as served.
* **3 `needs check` rows where two kinds are documented and neither share is known** — Budakalász,
  Pilisborosjenő and Pilisvörösvár each have their own operating **karst** base in the VGT3 register *and* are
  named by DMRV as settlements the **bank-filtered** right-bank network serves. Budakalász's karst well
  (605 m³/day) is small for an 11,000-person town, but the share is not published, so the row is left unresolved
  instead of guessed.
* **3 more `needs check` rows**: Ráckeve and Szigetújfalu (operating bases of two kinds; the large base at each
  is a regional well field on Csepel island that also supplies Budapest, and the register gives capacity, not
  delivered volume) and Pilis (the register row has no water-type code, only a capacity code).

## What was not searched, and what is left

61 municipalities carry `notes = not searched (time box)`. They are the smaller places; the largest gaps are
**Fót (20,568)**, **Veresegyház (20,236)**, **Kerepes (10,386)**, **Tárnok (10,267)**, **Csömör (10,200)**,
**Erdőkertes (8,771)**, **Nagykovácsi (8,536)**, **Páty (8,076)**, **Őrbottyán (7,812)**, **Mogyoród (7,551)**,
**Szada (6,140)**, **Kartal (5,823)**, **Zsámbék (5,675)**.

Three of the 20 largest places were searched and left as `no source found` with the check recorded in
`notes`: **Fót** and **Veresegyház** (DMRV service area; the DMRV base pages describe protection zones, not the
settlements served; the town sites give the supplier only) and **Törökbálint** (ÉTV serves it and publishes
volumes, not the kind of water). The rest of the DMRV Gödöllő-area group (Csömör, Mogyoród, Szada, Őrbottyán,
Erdőkertes, Vácszentlászló, Vácrátót, Csomád, Domony, Galgamácsa…) is the obvious next step: the Gödöllő bases
are `rétegvíz` in the register, but no page yet shows which of these towns the Gödöllő system feeds and which
draw their own water.

Not usable for this task, recorded so nobody repeats it: the **NNGYK** annual report and its per-settlement
quality map (`https://nngyk.gov.hu/ivovizminosege`) give quality classes, not origin; **OVF data.vizugy.hu** and
**VIZIR** are hydrological series and a non-public utility register; the **MEKH** licensee list is script-rendered
and could not be read; **data.gov.hu** and **KSH** were unreachable (timeout / WAF) on 2026-12-10.

## Merge warnings

* **Water bodies are empty everywhere.** 33 rows are `Bank filtration` and none names a river, because none of
  the sources used names the water body for the row (the register gives only the base name and a water-body
  code, and the OVF does not publish base coordinates). These rows will appear in `data/water_body_gaps.csv`.
  The Danube is the obvious candidate for the 33, but it must come from a source that says so — the DMRV
  Dunakeszi page does ("Duna bal part … partiszűrésű"), the settlement rows used here do not.
* **Hatching.** 99 rows carry `region-wide: VGT3 2-1/b ivóvízbázisok` in `notes`, so the map will hatch them and
  they can be told apart from place-by-place searches.
* **Utility-level.** 17 rows are `confidence=low` and say "utility-level" in `notes`; several of them
  (Pomáz, Solymár, Biatorbágy, Budakeszi, Budaörs, Szigetszentmiklós, Százhalombatta, Tököl) are among the
  largest towns in the file, so a large share of the file's population rests on an operator's area statement,
  not on a municipal measurement.
* **Population** is `POP_2021` from the GISCO LAU list, the same source as the other country files.
* **IDs** are the 5-digit GISCO `LAU_ID` (leading zeros kept, e.g. `01508`, `06372`); 187 unique, none missing,
  none extra.

## Reuse terms

`data/search/HU/reuse.csv` (shared with the other HU regions).

| `reuse` | `found` rows |
|---|---|
| `not allowed` | 110 (VGT3 register and DMRV pages: "Minden jog fenntartva", OVF reserves the rights of use) |
| `not stated` | 7 (Fővárosi Vízművek, ÉDV) |

Sources marked `not allowed`: **VGT3, Annex 2-1** (Országos Vízügyi Főigazgatóság: "A honlapon megjelenő
tartalommal és információval kapcsolatos felhasználási, megjelenítési jogokat az Országos Vízügyi Főigazgatóság
fenntartja.") and **DMRV Zrt.** ("© Minden jog fenntartva!"). For the VGT3 annex the data owner's conditions are
reported by mennyivizvan.hu (use granted under OVF 32881-0291/2026: no coordinates, unmodified, source cited);
the maintainer decides. No row was dropped because of its terms.

## Files

| File | Contents |
|---|---|
| `data/search/HU_HU12.csv` | 187 rows, header as in `BRIEF.md` |
| `data/search/HU_HU12/municipalities.csv` | the 187 LAU 2021 units (spatial join output) |
| `data/search/HU_HU12/build_municipalities.py` | the spatial join (NUTS 2021 + LAU 2021) |
| `data/search/HU_HU12/build_csv.py` | reads the VGT3 annex and writes the CSV; the per-source rules are in the script |

Re-run: download the VGT3 annex, then `python data/search/HU_HU12/build_municipalities.py <nuts3.shp> <lau.shp>`
and `python data/search/HU_HU12/build_csv.py <2_1_melleklet_ivovizbazisok.xlsx>`.
