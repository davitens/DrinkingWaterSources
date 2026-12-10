# Kanton Luzern (CH-LU) — main drinking-water source per municipality

Output: `data/search/CH_LU.csv` — 87 rows for the 87 GISCO LAU 2021 units inside the canton: 82 political
municipalities and 5 lake units (Baldeggersee, Sempachersee, Hallwilersee (LU), Zugersee (LU),
Vierwaldstättersee (LU)). Built by `CH_LU/build_ch_lu.py`; the municipality list is
`CH_LU/municipalities.csv`, made by `CH_LU/build_municipalities.py` (spatial join, see below).

## Result in one line

13 municipalities are newly sourced (53,115 people); 30 already had an original trinkwasser.ch value in
`data/places_ch_communes.csv` and were deliberately not re-researched (236,823 people); 5 are `needs check`;
34 were not reached in the time box and 5 are lake units. Together with the existing trinkwasser.ch values,
**70.2 % of the canton's 413,120 people have an original value**.

| status | rows |
|---|---|
| found | 13 |
| needs check | 5 |
| no source found | 69 |

Of the 69 `no source found`: 30 are existing trinkwasser.ch rows (not re-researched), 5 are lake LAU units,
and 34 were not searched in the time box (`notes = "not searched (time box)"`).

| found_category | rows |
|---|---|
| Groundwater | 11 |
| Surface water | 2 |
| Mixed | 0 |

| confidence | rows |
|---|---|
| high | 9 |
| medium | 1 |
| low | 3 |

**Population:** 53,115 in this file's `found` rows (12.9 % of the file). Adding the 30 existing
trinkwasser.ch rows gives **289,938 / 413,120 = 70.2 %** of the canton with an original value. The validator
prints 13 % because it counts only this file's `found` rows, as intended. The 80 % target was not reached:
Kriens (27,847), Rothenburg (7,678), Beromünster (6,624) and Adligenswil (5,460) — 11.5 % of the canton —
turned out to have several supply zones whose weights are not published, and the time box ended.

## Municipality list

Swiss LAU IDs do not encode the canton, so the list was built by a spatial join
(`CH_LU/build_municipalities.py`): the representative point of every Swiss LAU 2021 polygon in
`data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp` (`CNTR_CODE == 'CH'`) was tested against the Luzern canton
polygon of the 26-canton GeoJSON
`https://raw.githubusercontent.com/codeforgermany/click_that_hood/main/public/data/switzerland.geojson`.
A second test (more than 50 % of the LAU area inside the canton) returns the same 87 units. The five lake
units have population 0 and no supply of their own; they are kept so the file covers the LAU list exactly.

## Datasets and leads (see also `data/search/CH/leads.md`)

| Source | URL | What it gave |
|---|---|---|
| trinkwasser.ch (SVGW) supply-area pages | https://trinkwasser.ch/de/karte ; e.g. https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3793/sursee | **The main find of this search.** Each supply area has an "Infos" page with the origin shares and, where a utility buys all its water, the buying utility's own note on where it comes from. Used for Sursee, Schenkon, Oberkirch, Nottwil, Hildisrieden, Sempach, Eich and (as `needs check`) Beromünster, Rothenburg, Adligenswil, Dierikon. The 30 existing values in `data/places_ch_communes.csv` come from the same platform. |
| aquaregio ag (regional supplier, Sursee-Mittelland) | https://aquaregio.ch/ ; https://aquaregio.ch/unser-wasser.html | Names its eight member municipalities (Sursee, Oberkirch, Nottwil, Sempach, Eich, Schenkon, Beromünster, Hildisrieden) and links each to its trinkwasser.ch area — the route to the per-municipality shares. |
| Kanton Luzern UWE — Wassernutzung und Wasserversorgung (Grundlagenbericht 2021) | https://uwe.lu.ch/-/media/UWE/Dokumente/Themen/Gewaesser/Wassernutzung_Wasserversorgung_Kanton_LU_aktueller_Stand.pdf | Cantonal/regional background only: "In den 80 Gemeinden des Kantons stellen über 240 Wasserversorgungen … die öffentliche Versorgung sicher"; 2019 abstraction split ground/spring/lake per RET region (Fig. 3). No per-municipality values. |
| Kanton Luzern — Wasserversorgungsatlas | https://www.geo.lu.ch/wasserversorgungsatlas/ | **Login** (request by e-mail to grundwasser.uwe@lu.ch); the cantonal inventory of supply facilities would cover every utility. Not accessible to an agent. |
| Kanton Luzern DILV — Trinkwasser | https://lebensmittelkontrolle.lu.ch/trinkwasser | Quality inspection only; no origin per municipality. |
| Municipality and utility pages | see `source_url` in the CSV | Willisau (annual notice, 85 % ground / 15 % spring), Buchrain (groundwater from the Schiltwald), Ettiswil (85/15), Inwil (Schiltwald groundwater), Flühli (own springs). |
| Kriens | https://www.stadt-kriens.ch/stadtbuero/dienstleistungen/wasserinformation--trinkwasserqulitaet--wasserhaerte.page/660 | 40 % own springs + 60 % from ewl Luzern (spring/ground/lake mix) → `needs check`. |
| Reiden | https://www.reiden.ch/public/upload/assets/7016/Trinkwasserqualit%C3%A4t%20Langnau-Richenthal%202026.pdf | Annual quality sheet; sample points only, no kind or share → `needs check`. |

## Method and rules applied

- **Leads first:** seven Luzern leads were written to `CH/leads.md` before the first municipality
  (UWE supervision page, UWE Grundlagenbericht, Wasserversorgungsatlas, DILV, opendata.swiss,
  trinkwasser.ch coverage, ewl), plus the existing Swiss leads.
- **No cantonal register:** UWE, DILV and opendata.swiss publish no per-municipality origin; the
  Wasserversorgungsatlas is behind a login. The search therefore went utility by utility, largest first.
- **trinkwasser.ch as a region-wide pass:** the map page embeds every supply area with its link; all 60 areas
  whose point falls in the canton were read with `CH_LU/read_trinkwasser.py`. Areas that report "bought in
  100 %" were kept only where the buying utility states where the water comes from (the aquaregio group).
- **Majority reading:** spring water counts as groundwater; 85/15, 95/5 and 76+7+17 are groundwater;
  52/48 (Hildisrieden) is groundwater with `medium`; 100 % lake water is `Surface water`.
- **Utility-level rows** (`low`) carry "utility-level" in `notes`: Dierikon (Ebikon's area), Inwil (Inwil-Dorf
  cooperative only), Flühli (Flühli-Dorf only).
- **Existing values:** the 30 municipalities already in `data/places_ch_communes.csv` keep their value in
  `current_category`/`current_value_type` (`original`) and are not repeated as `found` rows.
- **Reading through a proxy:** the i-web.ch host (195.65.10.x) and ewl-luzern.ch time out from the research
  machine; those pages were opened through the r.jina.ai text proxy. Every quoted page was read there and
  re-opened when the direct route worked.

## What was not searched

The time box stopped the place-by-place pass after the largest municipalities. These 34 have
`no source found` with `notes="not searched (time box)"`, largest first: Dagmersellen (5,608), Hitzkirch
(5,428), Schötz (4,530), Schüpfheim (4,206), Eschenbach (LU) (3,627), Buttisholz (3,333), Entlebuch (3,280),
Grosswangen (3,249), Rain (2,831), Nebikon (2,695), Udligenswil (2,294), Zell (LU) (2,097), Altishofen
(1,959), Hergiswil bei Willisau (1,905), Hasle (LU) (1,736), Schwarzenberg (1,726), Wikon (1,520),
Meierskappel (1,451), Gisikon (1,412), Aesch (LU) (1,259), Luthern (1,238), Greppen (1,165), Gettnau (1,159),
Schongau (1,030), Altbüron (1,012), Ermensee (989), Ufhusen (888), Grossdietwil (854), Doppleschwand (789),
Fischbach (700), Roggliswil (698), Romoos (659), Alberswil (659), Honau (401).

`needs check` rows: Kriens (own 40 % springs + 60 % ewl mix), Rothenburg (village zone 100 % groundwater,
agricultural zone 25/25/25 + 50 % bought-in), Beromünster (four Ortsteil zones: town 77 % groundwater,
Gunzwil 100 % lake, Neudorf 100 % groundwater, Schwarzenbach from Mosen — no weights), Adligenswil (own
cooperative 20/40/40 vs Ebikon's 100 % groundwater area), Reiden (quality sheet without kind).

Sites that could not be read even through the proxy: `beromuenster.ch`, `schoetz.ch`, `nottwil.ch`
(connection failures), and several municipalities whose home pages carry no water link at all
(Dagmersellen, Hitzkirch, Eschenbach, Buttisholz, Entlebuch, Grosswangen, Rain, Nebikon, Zell, Altishofen,
Hergiswil, Hasle, Schwarzenberg, Wikon, Meierskappel, Gisikon, Aesch, Luthern, Greppen, Gettnau, Schongau,
Altbüron, Ermensee, Ufhusen, Grossdietwil, Doppleschwand, Fischbach, Roggliswil, Romoos, Alberswil, Honau).

## Reuse terms

13 `found` rows: **8** rest on `allowed with conditions` (trinkwasser.ch: citing allowed with a correct
source citation), **4** on `not stated` (Willisau, Buchrain, Inwil, Flühli — municipal sites with only an
Impressum/© footer), **1** on `not allowed`: **Ettiswil** ("Die Urheber- und alle anderen Rechte … verbleiben
ausschliesslich bei der Gemeinde"; no reuse without permission). Two `needs check` sources are also
`not allowed` (Kriens, Reiden). Details in `data/search/CH/reuse.csv`.

## Merge warnings

1. **30 duplicate LAU IDs** with `data/places_ch_communes.csv`: intentional, status `no source found`, so
   `build_search.py` drops them. Do not read them as new gaps.
2. **5 lake LAU units** (`CH9157`, `CH9163`, `CH9173`, `CH9176`, `CH9180`): population 0, not municipalities;
   kept for LAU completeness.
3. **Utility-level rows:** 3 (`Dierikon`, `Inwil`, `Flühli`) rest on a group utility's statement for part of
   the municipality; the other suppliers' share is not documented.
4. **Named lake missing:** Sempach and Eich are typed `Surface water` from "100 % aufbereitetes Seewasser",
   but the page does not name the lake, so `water_body` is left blank (not guessed).
5. **Same-platform values:** the new rows and the 30 existing rows both come from trinkwasser.ch supply-area
   readings, i.e. from the utilities themselves — one source family for two thirds of the canton.
6. Municipality names follow LAU 2021 (`Eschenbach (LU)`, `Zell (LU)`, `Hasle (LU)`, `Aesch (LU)`); the
   sources use the short names.

## Five rechecked `found` rows (2026-12-10)

| lau_id | municipality | category | URL checked | Quote checked |
|---|---|---|---|---|
| CH1102 | Sempach | Surface water | https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3822/sempach | "…bezieht die Wasserversorgung Sempach das Trink- und Brauchwasser vollumfänglich von diesem Verbund und bestehet aus 100 % aufbereitetem Seewasser." |
| CH1094 | Nottwil | Groundwater | https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3796/nottwil-hochzone | "…für die Hochzone zu 33% von der Wasserversorgung Emmen (Grundwasser) und 67% von Grundwasserpumpwerken aus Nottwil bezogen." |
| CH1052 | Buchrain | Groundwater | https://www.wasser-buchrain.ch/unser-wasser | "Wir beziehen das Trinkwasser über 5 Messschächte von der Wasserversorgung Ebikon. Diese gewinnt es aus dem Grundwasser im Schiltwald auf dem Gemeindegebiet Buchrain." |
| CH1151 | Willisau | Groundwater | https://willisau.ch/files/Files/Bilder/Inhalt/Leben_Wohnen/Wasserversorgung/Information_zum_Trinkwasser_in_Willisau_Homepageversion_2026.pdf | "Wasserverhältnis: Quellenwasser ca. 15 %, Grundwasser ca. 85 %" |
| CH1084 | Eich | Surface water | https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3823/eich | "…bezieht die Wasserversorgung Eich das Trink- und Brauchwasser vollumfänglich von diesem Verbund und bestehet aus 100 % aufbereitetem Seewasser." |

## Files

| File | Contents |
|---|---|
| `data/search/CH_LU.csv` | the search table (87 rows) |
| `data/search/CH_LU/municipalities.csv` | LAU list from the spatial join |
| `data/search/CH_LU/build_municipalities.py` | builds the list |
| `data/search/CH_LU/build_ch_lu.py` | curated findings + CSV builder |
| `data/search/CH_LU/read_trinkwasser.py` | reads the 60 trinkwasser.ch supply areas whose point falls in LU |
| `data/search/CH_LU/sweep.py`, `sitemaps.py`, `probe_paths.py`, `crawl.py` | discovery helpers (page fetch, sitemaps, path probe); results cached in `/tmp`, not committed |
| `data/search/CH/leads.md` | seven new Luzern leads appended |
| `data/search/CH/reuse.csv` | 18 new rows for the sources used here |
