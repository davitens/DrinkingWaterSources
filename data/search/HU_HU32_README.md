# HU_HU32 — Észak-Alföld (NUTS HU32), drinking-water source search

Hungary is split by county/NUTS region because it has 3,155 LAU units. This file covers **Észak-Alföld**,
the NUTS 2021 level-2 region `HU32` = three counties (level-3 codes `HU321`, `HU322`, `HU323`):

| County | NUTS 3 | LAU units | Population 2021 |
|---|---|---|---|
| Hajdú-Bihar | HU321 | 82 | 526,164 |
| Jász-Nagykun-Szolnok | HU322 | 78 | 363,646 |
| Szabolcs-Szatmár-Bereg | HU323 | 229 | 545,321 |
| **total** | **HU32** | **389** | **1,435,131** |

## Counts

| | |
|---|---|
| Municipalities (GISCO LAU 2021) | **389** |
| Population 2021 (LAU list) | 1,435,131 |
| `found` | **281** (1,276,744 people, **89.0%** of the file) |
| `needs check` | **4** (Balmazújváros, Jászkisér, Nagykörű, Tiszasüly) |
| `no source found` | **104** (133,365 people, 9.3%; 2 checked with nothing usable, 102 `not searched (time box)`) |

By category (found rows): **Groundwater 273**, **Surface water 8**, `Bank filtration` 0, `Mixed` 0.
No bank filtration is registered in the region at all: the VGT3 register has **no** `P` (parti szűrés) base
in HU32 — the only surface intakes are the Szolnok works and one Keleti-főcsatorna base at Balmazújváros.

Confidence: `high` 1 (Debrecen), `medium` 216, `low` 64 (56 of them utility-level).

Per county, `found` rows share of population: Hajdú-Bihar 89.6%, Jász-Nagykun-Szolnok 93.5%,
Szabolcs-Szatmár-Bereg 85.4%.

### How the region list was built

Hungarian `LAU_ID`s are 5 digits and their leading digits do **not** encode the NUTS region, so the list is a
spatial join (`data/search/HU_HU32/build_municipalities.py`):

1. GISCO **NUTS 2021 level 3** boundaries,
   <https://gisco-services.ec.europa.eu/distribution/v2/nuts/download/ref-nuts-2021-01m.shp.zip>
   (`NUTS_RG_01M_2021_4326_LEVL_3.shp`, `NUTS_ID` in `HU321`, `HU322`, `HU323`).
2. GISCO **LAU 2021** polygons with `CNTR_CODE = HU`
   (`data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp`).
3. A LAU unit belongs to the region when its representative point falls inside one of the three county
   polygons. Cross-check by area overlay: one unit (`28945`) is split 94.4% / 5.6% between two counties;
   no other unit is split outside the 95–100% band. Budapest (`HU110`) and Pest (`HU12`) are separate files.

## Datasets used

| Dataset | URL | What it gave |
|---|---|---|
| **VGT3 (3rd river basin management plan), Annex 2-1 "Ivóvízbázisok"**, OVF | <https://vizeink.hu/wp-content/uploads/2022/10/VGT3/mellekletek/2_1_melleklet_ivovizbazisok.xlsx> | The register of drinking-water bases: settlement, base name, status (`üzemelő`, `üzemen kívül`, `tartalék`, `távlati`), water-type code (`P` parti szűrés = bank filtration, `R` rétegvíz, `T` talajvíz, `K` karszt, `E` egyéb hasadékos), protected production. **208 rows** filled from it (`region-wide: VGT3 2-1/b ivóvízbázisok`): 204 single-kind, 4 with two groundwater kinds. |
| **VGT3 Annex 2-1/a "Felszíni ivóvízbázisok"** (same workbook) | as above | The region's only registered surface-water drinking-water bases: **Szolnok** (Alcsi-Holt-Tisza, Tisza right bank) and **Balmazújváros** (Keleti-főcsatorna, 48+340 fkm). |
| **Nyírségvíz Zrt.** — Ellátott települések + Ivóvíz-szolgáltatás | <https://nyirsegviz.hu/ellatott-telepulesek> , <https://nyirsegviz.hu/ivoviz-szolgaltatas> | The operator's own service-area table (92 lines, 91 LAU units with "Ivóvíz: Igen") and the statement that the water is produced "helyben kitermelt vízből (rétegvíz)" — locally produced confined groundwater. **56 rows** that have no operating base of their own in the register. |
| **TRV Zrt. (Tiszamenti Regionális Vízművek)** — Szolnoki Felszíni Vízmű | <https://trvzrt.hu/szolnoki-felszini-vizmu/> | "A Szolnoki Felszíni Vízmű jelenleg Szolnokot és további 7 települést (Tószeg, Zagyvarékas, Újszász, Szászberek, Rákóczifalva, Rákócziújfalu, Szajol) lát el ivóvízzel" → **8 `Surface water` rows** naming the Tisza and Alcsi-Holt-Tisza intakes. |
| **Debreceni Vízmű Zrt.** — Ivóvízszolgáltatás | <https://www.debreceni-vizmu.hu/szolgaltatasok/ivovizszolgaltatas> | Settlement-level volumes for Debrecen: 26,000 m³/day lifted from the wells, 11,000 m³/day taken over from the Keleti-főcsatorna surface-water plant → about 70% confined groundwater. The only `high`-confidence row. |

`data/search/HU/leads.md` lists all 27 leads checked (including the unreachable ones) and
`data/search/HU/reuse.csv` their terms.

## Rows that are not per-municipality measurements

* **208 `region-wide:` rows** come from the VGT3 base register. The register lists the wells of the *public
  supply base at that settlement* and their water type; it is a base register (abstraction side), not a
  metered delivery split. A settlement whose operating bases are all of one type takes that type; four
  settlements (Jászapáti, Jászfényszaru, Mezőtúr, Jászboldogháza) have an `E` and an `R` base, both
  groundwater kinds, so the category does not change.
* **8 `Surface water` rows** rest on the operator's settlement list for the Szolnoki Felszíni Vízmű. The
  register lists only small local groundwater bases at these places (public taps at Szolnok, Tószeg,
  Rákóczifalva, one small works at Szajol, two wells at Újszász); the surface-water plant's 45,000+
  consumption points outweigh them, and the operator names each settlement as supplied.
* **56 utility-level rows** (`confidence=low`, "utility-level" in `notes`) are Nyírségvíz settlements with no
  base of their own; the category rests on the operator's own statement that it produces rétegvíz.
* **8 low-confidence base-name links** (`Balkány, Esztár, Furta, Gávavencsellő, Magosliget, Nyíregyháza,
  Panyola, Szerep, Tiszagyulaháza` — nine names, Nyíregyháza counted separately): the settlement has no base
  of its own, but a base elsewhere carries its name in its own title (e.g. `Balkány-Szakoly Közös Vízmű`).
  **Nyíregyháza** is the important one: four operating bases carry the town's name (`Nyíregyháza Regionális
  Vízmű Ibrány-Jásztelep`, `Nyíregyháza I. Vízmű Kótaj`, `Nyíregyháza II. Vízmű Nyírtelek-Gávavencsellő`,
  `Nyíregyháza Regionális Vízmű Paszab`), all type `R`.
* **Debrecen** is the only `high`-confidence row: the operator gives the daily volumes of its three works.

## What was not searched, and what is left

**104 municipalities (133,365 people, 9.3%).** The largest are **Hajdúhadház (12,811)**,
**Kunszentmárton (7,756)**, **Téglás (6,265)**, **Záhony (4,122)**, **Bocskaikert (3,897)**,
**Mándok (3,888)**, **Tuzsér (3,362)**, **Kocsord (2,851)**, **Nagyhegyes (2,771)**, **Porcsalma (2,713)**,
**Tornyospálca (2,645)**, **Biharnagybajom (2,508)**, **Báránd (2,414)**, **Cserkeszőlő (2,264)**,
**Nyírkarász (2,212)**, **Aranyosapáti (2,069)**, **Mérk (2,040)**, **Nagyrábé (1,933)**.

Three groups, and what is known about each:

1. **Settlements whose own base is shut down or is only a reserve** (Hajdúhadház, Kunszentmárton and the
   `tartalék`/`üzemen kívül` villages). The register documents the local base but explicitly does *not* count
   it as operating, so the town is supplied from a regional works the register does not name. Hajdúhadház:
   `Hajdúhadház, Hajdúhadház-Fényes telep vm.` is `üzemen kívül leállóban`; Kunszentmárton: both
   `Tiszazugi Regionális Vízellátó Rendszer` bases are `tartalék`. Their websites were opened and say nothing
   about the source (`checked, nothing usable`).
2. **Szabolcs-Szatmár-Bereg villages outside Nyírségvíz's service area** (Záhony, Mándok, Tuzsér, Kocsord,
   Porcsalma, Tornyospálca, Mérk, Nyírkarász, Ököritófülpös, Fábiánháza, Petneháza, Pócspetri, Pusztadobos,
   Őr, Nagyvarsány, Tiszabecs, Gyüre, Rohod, Komoró, Eperjeske, Lónya, Nyírgelse, Aranyosapáti…). The
   register's nearest operating works are the `Észak-Szabolcsi Regionális Vízmű` base at **Tiszabezdéd**
   (type `R`, 9,500 m³/day) and the `Térségi Vízmű` bases (Fehérgyarmat, Mátészalka, Vásárosnamény…), all
   `R`, but **no page found names the settlements they serve**, so nothing is attributed.
3. **Hajdú-Bihar and Jász-Nagykun-Szolnok villages** whose supply is a regional works not named per
   settlement (Téglás, Bocskaikert, Nagyhegyes, Biharnagybajom, Báránd, Nagyrábé, Cserkeszőlő…). Téglás and
   Bocskaikert are not in Debreceni Vízmű's settlement list either, so their operator is unknown.

Not usable for this task, recorded so nobody repeats it:

* **TRV Zrt.'s live site** (`trvzrt.hu`) answers **HTTP 403** with a "Hitelesítés / Verification" wall to
  every automated request (r.jina.ai too). Only the **Wayback Machine** copies could be read
  (2025-11-14 / 2026-11-17). Its `ivoviz-szolgaltatas-szennyvizkezeles` page gives "Hat megye, 254
  település, 700 ezer lakos" but **no settlement list and no statement of the water's kind**; the
  üzletszabályzat and the per-county operating-area PDFs would give the list, not the kind.
* **Debreceni Vízmű** covers only Debrecen and the southern Hajdú-Bihar villages; its per-settlement pages
  (`/telepulesek/<name>`) name no source kind, so only Debrecen itself could be typed from it.
* **ALFÖLDVÍZ Zrt.** makes a clean statement ("A lakosság vízellátását kizárólag felszín alatti
  vízbázisokból … biztosítjuk"), but its supply area is Békés/Csongrád — **no HU32 settlement** is in its
  table.
* No web search engine was available in this session (DuckDuckGo served a bot challenge, Bing and Brave
  returned nothing or 429, the SearXNG instances returned empty pages, Mojeek and Qwant refused). Municipal
  websites were therefore only reached by direct domain probing; the 102 `not searched (time box)` rows were
  never looked at one by one.
* **MEKH** licensee list (script-rendered), **KSH** (WAF), **data.gov.hu** (timeout), **NNGYK** annual report
  and per-settlement map (quality only, no origin), **OVF data.vizugy.hu** (hydrology) — as already recorded
  in `HU/leads.md` for Pest.

## Merge warnings

* **No bank filtration in the region.** Unlike Pest (70 bank-filtration rows on the Danube), HU32 has **no
  `P` base at all**, so no row is `Bank filtration`. The 8 `Surface water` rows name their water bodies
  (`Tisza (Szolnok); Alcsi-Holt-Tisza`); Balmazújváros (`needs check`) names `Keleti-főcsatorna (48+340 fkm)`.
* **Coordinates are empty.** The VGT3 workbook carries EOVX/EOVY for many bases, but the data owner's
  permission reported by mennyivizvan.hu excludes coordinates (see the first `reuse.csv` row), and the HU12
  precedent does not publish them. No coordinates are used here.
* **Hatching.** 208 rows carry `region-wide: VGT3 2-1/b ivóvízbázisok` in `notes`, so the map will hatch them.
* **Utility-level.** 56 rows are `confidence=low` and say "utility-level". They include the region's second
  city — **Nyíregyháza (116,554)** — and **Újfehértó (12,162)**, **Nagyhalász (5,400)**, **Napkor (3,664)**,
  **Nyírpazony (3,539)**, **Ajak (3,394)**: for these the category rests on Nyírségvíz's company-wide
  statement, not on a measurement at the settlement. Towns that do have a base of their own in the register
  (Mátészalka, Kisvárda, Nagykálló…) are `medium` from the register instead.
* **Where the Nyírségvíz statement is weakest.** It is company-wide. A village whose own base in the
  register is of another kind would contradict it — but **no Nyírségvíz settlement has a non-`R` operating
  base**, so no contradiction arises in this region (the register's Nyírség bases are all `R`).
* **Újszász** is `Surface water` from the TRV settlement list, while the register lists two small local
  wells (`R` 50 m³/day and one untyped artesian well, 51 m³/day). The operator's statement was preferred;
  the caveat is in the row.
* **Balmazújváros** is `needs check`: a surface-water base on the Keleti-főcsatorna and a 5,000 m³/day
  confined-groundwater works are both registered as operating, and no share is published. This is the one
  place where a `Surface water` value may be hiding.
* **Population** is `POP_2021` from the GISCO LAU list, the same source as the other country files.
* **IDs** are the 5-digit GISCO `LAU_ID` (leading zeros kept, e.g. `03045`, `04491`); 389 unique, none
  missing, none extra. The LAU list has **389** units, not the ~400 sometimes quoted for the three counties:
  the GISCO 2021 list is the authority here.

## Reuse terms

`data/search/HU/reuse.csv` (shared with the other HU regions).

| `reuse` | `found` rows |
|---|---|
| `not allowed` | 273 (VGT3 register 208; Nyírségvíz 56; Debrecen 1 — "Minden jog fenntartva" / "Copyright ©") |
| `not stated` | 8 (TRV Zrt.: no terms page reachable, the live site refuses automated requests) |

Sources marked `not allowed`: **VGT3, Annex 2-1/a and 2-1/b** (Országos Vízügyi Főigazgatóság: "A honlapon
megjelenő tartalommal és információval kapcsolatos felhasználási, megjelenítési jogokat az Országos Vízügyi
Főigazgatóság fenntartja."), **Nyírségvíz Zrt.** ("2026 © NYÍRSÉGVÍZ Zrt. Minden jog fenntartva.") and
**Debreceni Vízmű Zrt.** ("Copyright © 2017. Debreceni Vízmű Zrt."). For the VGT3 annex the data owner's
conditions are reported by mennyivizvan.hu (use granted under OVF 32881-0291/2026: no coordinates,
unmodified, source cited); the maintainer decides. No row was dropped because of its terms.

## Files

| File | Contents |
|---|---|
| `data/search/HU_HU32.csv` | 389 rows, header as in `BRIEF.md` |
| `data/search/HU_HU32/municipalities.csv` | the 389 LAU 2021 units (spatial join output, with `NUTS_ID`) |
| `data/search/HU_HU32/build_municipalities.py` | the spatial join (NUTS 2021 level 3 + LAU 2021) |
| `data/search/HU_HU32/build_csv.py` | reads the VGT3 annex and the utility lists and writes the CSV; the per-source rules (Nyírségvíz list, TRV Szolnok group, base-name links, the checked-nothing list) are in the script |

Re-run: download the VGT3 annex, write `data/search/HU_HU32/municipalities.csv` with
`python data/search/HU_HU32/build_municipalities.py <nuts3.shp> <lau.shp>`, then
`python data/search/HU_HU32/build_csv.py <2_1_melleklet_ivovizbazisok.xlsx>`.

## Recheck of five random `found` rows (2026-12-10)

| Row | Category | What was re-opened |
|---|---|---|
| Kokad (`17455`) | Groundwater, medium | VGT3 2-1-b: `Kokad vízmű`, `üzemelő`, type `R Q1 Iv7`, 56 m³/day — matches the row. |
| Fehérgyarmat (`18971`) | Groundwater, medium | VGT3 2-1-b: `Fehérgyarmat Térségi Vízmű`, `üzemelő`, `R Q3 Iv7`, 3,288 m³/day — matches. |
| Mesterszállás (`30234`) | Groundwater, medium | VGT3 2-1-b: `Mesterszállás Vízmű kútjai…`, `üzemelő`, `R Q1 Iv7`, 76 m³/day — matches. |
| Jászapáti (`22202`) | Groundwater, medium | VGT3 2-1-b: `E Q3 Iv` 1,370 m³/day and `R Q3 Iv7` 822 m³/day — both groundwater kinds, as the row says. |
| Sényő (`04491`) | Groundwater, low | `nyirsegviz.hu/ellatott-telepulesek` lists Sényő with "Ivóvíz: Igen"; the quote on `/ivoviz-szolgaltatas` is verbatim. |
| Szászberek (`05777`) | Surface water, medium | Wayback copy of `trvzrt.hu/szolnoki-felszini-vizmu/`: the settlement is named in the quoted sentence. |
