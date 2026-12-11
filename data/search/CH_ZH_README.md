# Kanton Zürich (CH-ZH) — main drinking-water source per municipality

Output: `data/search/CH_ZH.csv` — 164 rows (all 164 GISCO LAU 2021 units in the canton: 162 political
municipalities and 2 lake areas). Built by `CH_ZH/build_ch_zh.py`; the municipality list is
`CH_ZH/municipalities.csv`, produced by `CH_ZH/build_municipalities.py` (spatial join, see below).

## Result in one line

24 municipalities are newly sourced (197,543 people); 82 already had an original trinkwasser.ch value in
`data/places_ch_communes.csv` and were deliberately not re-researched; 9 are `needs check`; 47 have no
value (44 not reached in the time box + 3 whose sites timed out) and 2 are lake LAU areas. Together with
the existing trinkwasser.ch values, **83.7 % of the canton's 1,539,275 people have an original value**.

| status | rows |
|---|---|
| found | 24 |
| needs check | 9 |
| no source found | 131 |

Of the 131 `no source found`: 82 are the existing trinkwasser.ch rows (not re-researched), 2 are lake
areas, 3 are top-20 municipalities whose sites timed out, and 44 were not reached in the time box.

| found_category | rows |
|---|---|
| Groundwater | 16 |
| Surface water | 7 |
| Mixed | 1 |

| confidence | rows |
|---|---|
| high | 4 |
| medium | 19 |
| low | 1 |

**Population:** 197,543 in `found` rows (12.8 % of the file). Adding the 82 existing trinkwasser.ch rows
(1,090,930 people) gives **1,288,473 / 1,539,275 = 83.7 %** of the canton with an original value. The
validator prints 13 % because it only counts this file's `found` rows, as intended.

## Municipality list

Swiss LAU IDs do not encode the canton, so the list was built by a spatial join (`CH_ZH/build_municipalities.py`):
the representative point of every Swiss LAU 2021 polygon in
`data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp` (`CNTR_CODE == 'CH'`) was tested against the Zürich canton
polygon from the 26-canton GeoJSON
`https://raw.githubusercontent.com/codeforgermany/click_that_hood/main/public/data/switzerland.geojson`.
A second test (more than 50 % of the LAU area inside the canton) returns the same 164 units. The two lake
LAU units `CH9040 Greifensee` and `CH9051 Zürichsee (ZH)` have no population and no supply of their own;
they are kept as rows so the file covers the LAU list exactly.

## Datasets and leads (see also `data/search/CH/leads.md`)

| Source | URL | What it gave |
|---|---|---|
| trinkwasser.ch (SVGW) | https://trinkwasser.ch/de/karte | The 82 existing Zürich values in `data/places_ch_communes.csv` (not re-researched). Its supplier page URLs from the older site now return 404. |
| AWEL — Wasserversorgung | https://www.zh.ch/de/umwelt-tiere/wasser-gewaesser/wasserversorgung.html | Confirms 245 utilities and the GWP supervision; no source kind/share per municipality. |
| Züri Trinkwasser Map / KLZH quality OGD | https://www.zh.ch/de/gesundheit/lebensmittel-gebrauchsgegenstaende/lebensmittel/trinkwasser.html ; CSV `https://daten.statistik.zh.ch/ogd/daten/ressourcen/KTZH_00001362_00006004.csv` | Quality per Verteilzone; no origin. The page gives the cantonal aggregate “60 Prozent des Trinkwassers” from underground water (README only, not a row). |
| Wasserversorgung Zürich (WVZ) | https://www.stadt-zuerich.ch/de/umwelt-und-energie/wasser/trinkwasser.html | City of Zürich: 70 % lake, 15 % ground, 15 % spring (already in trinkwasser.ch). It supplies 67 other municipalities with *part* of their demand, so its mix was not applied to them. |
| Gruppenwasserversorgung Lattenbuck (GWL) | https://www.lattenbuck.ch/wasserqualitaet/trinkwasser-der-gwl.html ; members https://www.lattenbuck.ch/ueber-uns.html | Groundwater for Bassersdorf, Wangen-Brüttisellen, Dietlikon, Lindau, Nürensdorf (and Illnau-Effretikon, which has its own explicit shares). |
| Gruppenwasserversorgung Furttal (GWF) | https://gwf-wasser.ch/wasser/ | Two zones: Zone Chrästel (groundwater) and Zone Ibig (mostly Lake Zürich water), with the member municipalities named. |
| Wasserversorgung HTRK | https://www.htrk.ch/ | Spring water from the Bibertal for the contract municipalities Horgen, Thalwil, Rüschlikon, Kilchberg (Thalwil turned out to have two zones, see below). |
| Municipal utilities (own pages) | see `source_url` in the CSV | Dübendorf, Volketswil, Illnau-Effretikon, Schwerzenbach, Opfikon, Wiesendangen: explicit shares or a majority statement. |

## Method and rules applied

- **Leads first:** nine leads checked and written to `CH/leads.md` before the municipality search
  (`--require-leads` passes).
- **No cantonal register:** AWEL, the Züri Trinkwasser Map and the open-data catalogue have no per-municipality
  source kind. The search therefore went utility by utility, largest population first.
- **Group utilities:** applied only to the municipalities their own page names as members/contract
  municipalities, with `confidence=low`/`medium` and “utility-level” in `notes`. Their water may be
  supplemented by local sources, which the pages do not quantify.
- **Majority reading:** “hauptsächlich”, “grösstenteils”, “praktisch rein” count as a majority. Thalwil and
  Wetzikon have two zones with different mixes and no share, so they are `needs check`.
- **Existing values:** the 82 municipalities already in `data/places_ch_communes.csv` keep their value in
  `current_category`/`current_value_type` (`original`) and are **not** repeated as `found` rows. Their old
  trinkwasser.ch supplier URLs now return 404, so no URL is copied into this file; `build_search.py` ignores
  rows whose status is not `found`, so there is no duplicate.

## What was not searched

The time box stopped the place-by-place pass after the top of the file. These 47 municipalities have
`no source found` (3 sites timed out, 44 with `notes="not searched (time box)"`): Zollikon, Langnau am Albis,
Seuzach (sites timed out), Obfelden, Neftenbach, Erlenbach (ZH), Bonstetten, Zumikon, Greifensee, Bäretswil,
Oetwil am See, Rafz, Winkel, Bachenbülach, Höri, Rickenbach (ZH), Fischenthal, Lufingen, Freienstein-Teufen,
Andelfingen, Henggart, Brütten, Hochfelden, Aeugst am Albis, Marthalen, Dachsen, Dinhard, Aesch (ZH),
Ossingen, Flurlingen, Seegräben, Rifferswil, Hagenbuch, Trüllikon, Hüntwangen, Dägerlen, Thalheim an der Thur,
Ellikon an der Thur, Dättlikon, Schleinikon, Altikon, Bachs, Berg am Irchel, Wasterkingen, Regensberg,
Truttikon, Volken.

`needs check` rows: Wetzikon (two zones, seasonal spring/ground vs lake, no shares), Dielsdorf (two GWF
zones), Kloten (GVG member, GVG gives no kind), Männedorf (Goldinger spring + lake works, no shares),
Urdorf (operates groundwater works but no supply statement), Wald (GWVZO lake-water option only),
Hombrechtikon (GWVZO option + historic Goldinger springs), Fällanden (GVG member, no kind), Thalwil
(upper zone mostly spring, lower zone mostly lake, no municipality-wide share).

## Merge warnings

1. **82 duplicate LAU IDs** with `data/places_ch_communes.csv`: intentional, status `no source found`, so
   `build_search.py` drops them. Do not read them as new gaps.
2. **2 lake LAU units** (`CH9040`, `CH9051`): population 0, not municipalities; kept for LAU completeness.
3. **Utility-level rows:** 18 rows (GWL 5, GWF 12, HTRK 1) rest on a group utility's statement, not on a
   measurement for the municipality. They are `low`/`medium` with “utility-level” in `notes`.
4. **Old data:** Opfikon's brochure is dated 2009 (data 31.12.2008); its 55/45 mix is still the operator's
   own statement but predates recent changes.
5. **Dead source URLs in the existing dataset:** all trinkwasser.ch `/de/versorger/<id>/<slug>/<area>`
   URLs in `data/places_ch_communes.csv` return 404 after the site redesign. The values are still in the
   dataset; only the links need updating by the maintainer (not changed here).
6. Municipality names follow LAU 2021 (`Wald (ZH)`, `Buchs (ZH)`, `Erlenbach (ZH)`); the sources use the
   short names.

## Five rechecked `found` rows (2026-12-10)

| lau_id | municipality | category | URL checked | Quote checked |
|---|---|---|---|---|
| CH0054 | Dietlikon | Groundwater | https://www.lattenbuck.ch/wasserqualitaet/trinkwasser-der-gwl.html | “In allen anderen Partnergemeinden gelangt praktisch reines Grundwasser zu den Konsumenten.” (GWL member list checked on `/ueber-uns.html`) |
| CH0089 | Niederglatt | Surface water | https://gwf-wasser.ch/wasser/ | Zone Ibig: “Grösstenteils Zürich Seewasser … Gemeinden: … Niederglatt …” |
| CH0191 | Dübendorf | Groundwater | https://www.wvd.ch/faq/ | “ca. 0,5 % Quellwasser, ca. 59,5 % Grundwasser und ca. 40 % Seewasser” |
| CH0101 | Steinmaur | Surface water | https://gwf-wasser.ch/wasser/ | Zone Ibig: “Grösstenteils Zürich Seewasser … Gemeinden: … Steinmaur” |
| CH0083 | Buchs (ZH) | Groundwater | https://gwf-wasser.ch/wasser/ | Zone Chrästel: “hauptsächlich mit Grundwasser … Gemeinden: … Buchs …” |

## Files

| File | Contents |
|---|---|
| `data/search/CH_ZH.csv` | the search table (164 rows) |
| `data/search/CH_ZH/municipalities.csv` | LAU list from the spatial join |
| `data/search/CH_ZH/build_municipalities.py` | builds the list |
| `data/search/CH_ZH/build_ch_zh.py` | curated findings + CSV builder |
| `data/search/CH_ZH/dig.py` | discovery helper (search.ch + page fetch); not needed to reproduce the CSV |
| `data/search/CH/leads.md` | nine checked Swiss leads |
