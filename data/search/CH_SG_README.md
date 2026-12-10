# Kanton St. Gallen (CH-SG) — drinking-water source search

Canton-level file for the Swiss dataset. `data/search/CH_SG.csv` has **80 rows**, one per GISCO LAU 2021 unit inside
the canton: **77 political municipalities + 3 lake units** (`Zürichsee (SG)`, `Walensee (SG)`, `Bodensee (SG)`).
Swiss LAU IDs (`CH0001`…) do not encode the canton, so the list was built by geometry, not by an ID prefix.

## What is in the file

| Status | Rows | Population |
|---|---|---|
| `found` | 11 | 65,130 (12.8% of the file's population) |
| `needs check` | 6 | 39,024 |
| `no source found` | 63 | 406,580 |
| of which: already has a trinkwasser.ch original (not re-researched) | 46 | 365,244 |
| of which: lake area, no supply of its own | 3 | 0 |
| of which: searched, nothing usable | 2 | 9,568 |
| of which: not searched (time box) | 12 | 31,768 |

| `found_category` | Rows |
|---|---|
| Groundwater | 10 |
| Surface water | 1 |
| Mixed | 0 |

| `confidence` | Rows |
|---|---|
| high | 5 |
| medium | 3 |
| low (all utility-level) | 3 |

**Population coverage.** `status = found` alone reaches only 13% of the file, because **46 of the 77 municipalities
already carry a trinkwasser.ch original** in `data/places_ch_communes.csv` and were deliberately not re-researched (the
task's rule). Counting those existing originals together with this file's `found` rows, **84.3% of the canton's
population (430,374 of 510,734) has a sourced value**; the rest is the 12 municipalities left in the time box plus the
6 `needs check` ones. The validator's 13% is therefore not the canton's coverage — see the merge warning 1.

## Municipality list

`data/search/CH_SG/municipalities.csv` (80 rows), built by `build_municipalities.py`:

1. the official canton polygon of St. Gallen (FSO canton 17) from the swisstopo layer
   `ch.swisstopo.swissboundaries3d-kanton-flaeche.fill` through the geo.admin.ch API, requested as **GeoJSON**
   (`&geometryFormat=geojson`);
2. the 2,242 Swiss LAU 2021 polygons of `data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp` (read-only, main checkout),
   reprojected to LV95, kept when their representative point falls inside the canton polygon;
3. the same test on area overlap as a check: the lowest share inside SG is 94.7% (unit 34182) and no unit is
   ambiguous.

**The enclave trap.** St. Gallen surrounds the two Appenzell cantons. With the ArcGIS ring list the service returns the
canton boundary without its hole, and 27 Appenzell communes (Herisau, Teufen, Appenzell, Speicher, Heiden, Gais,
Urnäsch …) fall "inside" St. Gallen — the first run produced 107 units. Requesting the same layer as GeoJSON keeps the
two holes (AR and AI) and gives exactly 77 municipalities. Anyone rebuilding this list must use the GeoJSON form.

## Datasets and statements used

Every row was read on the live page named in `source_url`; the wording is quoted and translated in `evidence`.

| Source | URL | Applies to | Kind of evidence |
|---|---|---|---|
| trinkwasser.ch (SVGW), existing originals | https://www.trinkwasser.ch/karte | 46 municipalities | supply: shares per supply area, already in `data/places_ch_communes.csv`; recorded in `current_*` only, not re-researched |
| trinkwasser.ch supplier pages (own entries, placed by hand) | https://trinkwasser.ch/de/versorger/1612/gemeindeverwaltung-widnau-wasserversorgung/3660/widnau (and the Zuzwil, Rebstein, Andwil-Arnegg, Marbach, Eichberg, Waldkirch pages) | 7 municipalities | supply: shares of spring/ground/lake/bought water per supply area |
| Wasserwerk Mittelrheintal (WMR) | https://wasserwerk-mittelrheintal.ch/ | Balgach, Berneck (and Rebstein's bought water) | utility: "Die Förderung des Wassers erfolgt aus Grundwasserpumpbrunnen im Rheinvorland" for the five member communes |
| Wasserkorporation Wittenbach | https://wasser-wittenbach.ch/ | Wittenbach | utility: 55% lake water, 45% spring water (own FAQ) |
| Werke Diepoldsau | https://www.werke-diepoldsau.ch/technische-betriebe/wasserversorgung.html/94 | Diepoldsau | utility: "100 Prozent Grundwasser" from own wells |
| Wasser- und Elektrizitätswerk Walenstadt | https://www.ew-walenstadt.ch/fakten-und-zahlen.html | Walenstadt | utility: "ausschliesslich aus eigenen Quellen", 24 springs |
| Technische Betriebe Grabs | https://www.tbgrabs.ch/wasser/wasserqualitaet | Grabs | utility: shares per spring (36/32/23/8%) + 1% groundwater |
| Gemeinde Sargans | https://www.sargans.ch/dienstleistungen/119245 | Sargans | utility: analyses at the springs and at the Baschär groundwater works (no surface intake) |
| RWSG, Geschäftsbericht 2025 | https://rwsg.ch/storage/rwsg_gb2025_web.pdf | Mörschwil (needs check) | utility: Lake Constance water, m³ delivered per partner |
| Technische Betriebe Wil | https://www.tb-wil.ch/wasser/ (via Wayback) | Wil (needs check) | utility: springs + the Thurau groundwater body + RVM-Süd water, no share |
| Gemeinde Neckertal | https://www.neckertal.ch/de/Gemeindeorganisation/Gemeindeverwaltung-und-Werkhof/Infrastruktur/Wasserversorgung | Neckertal (needs check) | lists ten water corporations, no origin |
| Kanton SG, AWE — *Wasserversorgung im Kanton St. Gallen, Leitbild 2014* | https://www.sg.ch/umwelt-natur/wasser/grundwasser---quellen-/grundwassernutzung/trinkwassernutzung.html | whole canton | the Verbund systems, their member utilities and the per-region spring/ground/lake volumes; the per-supply balances are in non-public "Beilagen" |

Leads checked before the municipality pass are in `data/search/CH/leads.md` (9 St. Gallen leads, 22 checked in the
file as a whole).

## Canton-level figures (README only, never in a row)

- "Die öffentlichen Wasserversorgungen im Kanton St. Gallen beliefern etwa 483'000 Personen … Pro Tag werden rund
  140'000 m³ Wasser geliefert. Davon sind 25 Prozent Seewasser, 40 Prozent Grundwasser und 35 Prozent Quellwasser." —
  AWE, https://www.sg.ch/umwelt-natur/wasser/grundwasser---quellen-/grundwassernutzung/trinkwassernutzung.html
- "Im Kanton St. Gallen gibt es rund 130 öffentliche Wasserversorgungen und über 150 Kleinwasserversorgungen." —
  Amt für Verbraucherschutz, https://www.sg.ch/gesundheit-soziales/verbraucherschutz/wasser/trinkwasser.html
- The Leitbild 2014 gives a split per supply region, e.g. Regio St. Gallen "zum überwiegenden Teil" from the four lake
  works Frasnacht, Frohheim (Rorschach), Grüebli (Thal) and Arbon; Toggenburg "zu rund 75 Prozent mit Quellwasser";
  Sarganserland-Werdenberg "zum überwiegenden Teil aus Quellen"; Regio Wil "zum überwiegenden Teil aus 24
  Grundwasserfassungen". These are regional statements and were **not** applied to individual municipalities.
- BAFU factsheet on the model region Werdenberg/Sarganserland: "In der Modellregion wird das gesamte Trinkwasser aus
  dem Grundwasser gewonnen" (284 groundwater catchments, ~86,000 inhabitants),
  https://www.bafu.admin.ch/dam/de/sd-web/B2Zqv1OgDPPN/Faktenblatt%20Modellregion%20Werdenberg%20und%20Sarganserland.pdf

## What was not searched, and what could not be reached

- **12 municipalities, `not searched (time box)`** — Sevelen (5,112), Jonschwil (3,834), Schmerikon (3,766),
  Nesslau (3,545), Niederhelfenschwil (3,136), Mosnang (2,847), Wildhaus-Alt St. Johann (2,606), Pfäfers (1,556),
  Niederbüren (1,505), Häggenschwil (1,390), Oberhelfenschwil (1,251), Muolen (1,220). Every one of them publishes a
  yearly "Information über die Qualität des Trinkwassers" (TBDV art. 5) that names the resource, so the remaining
  population is reachable commune by commune — that is the next pass.
- **A whole hosting provider is unreachable from the search machine.** The communes on `195.65.10.20–27`
  (Balgach, Berneck, Gossau, Grabs, Häggenschwil, Jonschwil, Mörschwil, Muolen, Nesslau, Pfäfers, Sargans, Schmerikon,
  Sevelen, Walenstadt, Widnau, Altstätten …) do not answer at all (TCP connect timeout over both https and http, from
  two different networks). Pages on those hosts were read through a text reader (`r.jina.ai`) or a Wayback snapshot,
  and the affected rows say so in `notes`. `tb-wil.ch` additionally blocks non-Swiss IPs (IP2Location country
  blocker) and was read through the Wayback Machine.
- **`wasser-portal.sg.ch`** — the canton's drinking-water analysis portal (origin sheet per supply) needs a login and
  CHF 750/year: candidate for the "Needs a human" list.
- The AWE's per-supply balances and the per-commune rating maps of the Leitbild 2014 are "nicht allgemein zugänglich"
  (explicitly not public); the geodata portal layer "Wasser Werkplan Gde" is a professional layer for the utilities.

## Warnings for the merge

1. **The 46 municipalities that already have a trinkwasser.ch original** carry `current_category`/`current_value_type`
   and `status = no source found` with a note. They were not re-researched, as instructed; the merge must keep the
   existing original, otherwise 71% of the canton's population loses its value. This is why the validator's "sourced
   population: 13%" looks low.
2. **Three `found` rows are `confidence=low` and `utility-level`**: Balgach and Berneck rest on the Wasserwerk
   Mittelrheintal's statement for its five member communes, Rebstein on the same statement for the 60% it buys. The
   WMR is a Zweckverband of exactly these communes, but it is not a measurement of each commune's delivered water.
3. **The trinkwasser.ch supplier pages had to be placed by hand.** Since 2026 the map at `trinkwasser.ch/karte` no
   longer embeds the yearly readings (`var regions` now carries only name, point and tooltip), so `build_ch.py` — which
   reads the old structure — cannot reproduce `data/places_ch_communes.csv` any more. Seven St. Gallen supply areas that
   the current Swiss table does not carry were read here from the supplier pages instead (four typed — Widnau, Zuzwil,
   Rebstein, Andwil — and three left `needs check`): four (Widnau, Rebstein, Marbach, Eichberg) because `build_ch.py`
   drops any area whose bought-in share is 50% or more, three (Zuzwil, Andwil-Arnegg, Waldkirch) because the extract has
   no reading for them. If the Swiss table is ever regenerated, these rows should be folded into it.
4. **The supplier entries are not always additive.** Widnau declares "Grundwasser (100%)" *and* "Zugekauft (100%)"
   (the bought water is groundwater from the same foreland); Waldkirch declares 25 + 25 + 50 + 50 = 150%; Andwil's
   shares add to 91%. These entries were read conservatively: a kind is used only where the supplier's own words put
   it above 50% (or all its intakes are of one kind), otherwise the row is `needs check`.
5. **Wil (24,159 inhabitants, the second-largest missing municipality) is `needs check`.** Its utility names springs, the
   Thurau groundwater body and bought RVM-Süd water without a share; the canton's Leitbild ("Regio Wil … zum
   überwiegenden Teil aus 24 Grundwasserfassungen") is regional and was not applied. A Swiss IP would settle this in
   one page.
6. **`needs check` rows carry no category**, so they will stay grey on the map: Wil, Marbach, Eichberg, Waldkirch,
   Mörschwil, Neckertal.
7. Population is the GISCO POP_2021 of the LAU unit throughout; the utilities' own "versorgte Einwohner" figures
   (e.g. WEW Walenstadt 6,082; RWSG >150,000) are not used, to keep one population source.
8. The LAU 2021 file is a pre-2023 snapshot for St. Gallen (e.g. Hemberg and Wattwil still appear separately). If the
   LAU list is refreshed, those rows will have to be re-keyed.

## Reuse terms

Recorded in `data/search/CH/reuse.csv` (21 rows added for this canton); nothing was dropped because of its terms.

| `reuse` | `found` rows resting on it | `needs check` rows resting on it |
|---|---|---|
| `not allowed` | 7 (the trinkwasser.ch supplier entries Widnau, Zuzwil, Rebstein, Andwil, plus Diepoldsau, Grabs, Sargans) | 3 (Marbach, Eichberg, Waldkirch, all trinkwasser.ch) |
| `not stated` | 4 (Wittenbach, Walenstadt, and the two WMR rows Balgach and Berneck) | 2 (Mörschwil via the RWSG report, Neckertal) |
| `not checked` | 0 | 1 (Wil — its site blocks non-Swiss IPs) |

`not allowed` sources (all say "all rights reserved" or require written consent for reproduction): **trinkwasser.ch
(SVGW)** and its supplier entries, **Werke Diepoldsau**, **Technische Betriebe Grabs**, **Gemeinde Sargans**,
**Gemeinde Steinach**, **Kanton St. Gallen (sg.ch)**. The facts they state (which kind of water a commune drinks) are
quoted with attribution; their text and images may not be redistributed.

## Checked by hand after the build

Five `found` rows were re-opened and re-read (URL, quote, category) on 2026-12-10:

| Municipality | URL | Quote re-read | Category |
|---|---|---|---|
| Grabs | tbgrabs.ch/wasser/wasserqualitaet | "Quellen Hugobühl: 36 %, Quelle Albrechtsbrunnen: 32 %, Quelle In den Bächen: 23 %, Quellen Rieseli: 8 %, Grundwasserpumpwerk Studnerbach: 1 %" | Groundwater ✔ |
| Walenstadt | ew-walenstadt.ch/fakten-und-zahlen.html | "Das vom WEW verteilte Wasser stammt ausschliesslich aus eigenen Quellen", 24 springs | Groundwater ✔ |
| Diepoldsau | werke-diepoldsau.ch … /wasserversorgung.html/94 | "Wasserdeklaration 100 Prozent Grundwasser" | Groundwater ✔ |
| Wittenbach | wasser-wittenbach.ch | "durchschnittlich zu 55 % aus Seewasser und 45 % aus Quellwasser" | Surface water ✔ |
| Zuzwil (SG) | trinkwasser.ch … /wasserkorporation-zuzwil/677/zuzwil-sg | "Grundwasser (100%)" | Groundwater ✔ |

Validation: `python data/search/validate_countries.py --require-leads CH_SG` → ALL OK.

## Helper scripts (not committed data)

| File | Purpose |
|---|---|
| `CH_SG/build_municipalities.py` | canton polygon from geo.admin.ch (GeoJSON, keeps the Appenzell hole) + LAU 2021 spatial join → `municipalities.csv` |
| `CH_SG/trinkwasser_sg.py` | lists the trinkwasser.ch supply areas whose name may match a St. Gallen municipality (helper `trinkwasser_sg_areas.csv`) |
| `CH_SG/trinkwasser_read.py` | prints the origin block (Einzugsgebiet, four shares, served PLZ) of a trinkwasser.ch supplier page |
| `CH_SG/probe.py` | fetch a page or PDF (falls back to a text reader) and print the sentences about water origin |
| `CH_SG/sites.py` | fetch a commune domain and list its water links |
| `CH_SG/find.py` | DuckDuckGo search for a municipality's water pages (search snippets are never evidence) |
| `CH_SG/jina.py` | read a blocked commune site through the text reader, or list its water links |
| `CH_SG/build_csv.py` | assembles `data/search/CH_SG.csv` from the researched rows |
| `CH_SG/add_reuse.py` | appends the reuse rows to `data/search/CH/reuse.csv` |

Downloaded PDFs (the Leitbild, the RWSG annual report, the BAFU factsheet) are not committed; their URLs are in the
tables above.
