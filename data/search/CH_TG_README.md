# Kanton Thurgau (CH-TG) — drinking-water source search

Canton-level file for the Swiss dataset. `data/search/CH_TG.csv` has **81 rows**, one per GISCO LAU 2021 unit
inside the canton: **80 political municipalities + 1 lake unit** (`Bodensee (TG)`, no inhabitants). Swiss LAU IDs
(`CH0001`…) do not encode the canton, so the list was built by geometry, not by an ID prefix.

## What is in the file

| Status | Rows | Population |
|---|---|---|
| `found` | 27 | 91,053 (32.6 % of the file's population) |
| `needs check` | 5 | 12,502 |
| `no source found` | 49 | 175,992 |
| of which: already has a trinkwasser.ch original (not re-researched) | 21 | 139,628 |
| of which: lake area, no supply of its own | 1 | 0 |
| of which: searched, nothing usable | 2 | 5,074 |
| of which: not searched (time box) | 25 | 31,290 |

| `found_category` | Rows |
|---|---|
| Groundwater | 12 |
| Surface water | 15 |
| Mixed | 0 |

| `confidence` | Rows |
|---|---|
| high | 13 |
| medium | 2 |
| low | 12 (all but one utility-level, see warning 2) |

**Population coverage.** `status = found` alone reaches 33 % of the file, because **21 of the 80 municipalities
already carry a trinkwasser.ch original** in `data/places_ch_communes.csv` and were deliberately not re-researched.
Counting those existing originals together with this file's `found` rows, **82.5 % of the canton's population
(230,681 of 279,547) has a sourced value**; what is left is the 25 municipalities in the time box, the 2 searched
without result, 5 `needs check` and the lake unit. The validator's 33 % is therefore not the canton's coverage —
see merge warning 1.

## Municipality list

`data/search/CH_TG/municipalities.csv` (81 rows), built by `build_municipalities.py`:

1. the official canton polygon of Thurgau (FSO canton 20, 994 km²) from the swisstopo layer
   `ch.swisstopo.swissboundaries3d-kanton-flaeche.fill` through the geo.admin.ch API;
2. the 2,242 Swiss LAU 2021 polygons of `data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp` (read-only, main checkout),
   reprojected to LV95, kept when their representative point falls inside the canton polygon;
3. area overlap as a check: the lowest share inside TG is 93.9 % (one unit) and only four units are below 97 %, so
   no unit is ambiguous.

Thurgau has no enclave, so no special geometry handling was needed (unlike St. Gallen).

## Datasets and statements used

Every row was read on the live page named in `source_url`; the wording is quoted and translated in `evidence`.

| Source | URL | Applies to | Kind of evidence |
|---|---|---|---|
| trinkwasser.ch (SVGW), existing originals | https://www.trinkwasser.ch/karte | 21 municipalities | supply: shares per supply area, already in `data/places_ch_communes.csv`; recorded in `current_*` only |
| Energie Kreuzlingen — Trinkwasser-Information 2025 (PDF) | https://www.energiekreuzlingen.ch/application/files/3217/7148/5028/Trinkwasser-Information-2025_Energie-Kreuzlingen.pdf | Kreuzlingen | supply: "100 % aufbereitetes Wasser aus dem Bodensee" |
| Politische Gemeinde Tägerwilen — Trinkwasser-Information 2025 (PDF) | https://www.taegerwilen.ch/public/upload/assets/3116/2025.10.30%20Trinkwasser%20Info%20Bev%C3%B6lkerung.pdf?fp=1 | Tägerwilen | supply: "100% Wasser aus dem Bodensee, über Seewasserwerk Kreuzlingen" |
| Gemeinde Gottlieben — Trinkwasser-Information 2024 | https://www.gottlieben.ch/service/aktuelles/aus-der-gemeindekanzlei.html/11/news/979 | Gottlieben | supply: the joint Tägerwilen/Gottlieben sheet, 100 % lake water |
| Wasserversorgung Region Kreuzlingen (WRK) | https://www.wasserversorgung-region-kreuzlingen.ch/wasser | Ermatingen, Münsterlingen, Berg, Kemmental, Wigoltingen, Bottighofen, Salenstein, Birwinken, Wäldi, Raperswilen | utility: joint board with its own lake water works, 15 named members |
| Politische Gemeinde Langrickenbach — Trinkwasserqualität 2025 (PDF) | https://www.langrickenbach.ch/public/upload/assets/1024/Wasserqualit%C3%A4t_2025.pdf?fp=1 | Langrickenbach | supply: "100% aufbereitetes Wasser aus dem Bodensee" (group Thurgauer Oberland) |
| Politische Gemeinde Gachnang — Information zum Trinkwasser 2025 (PDF) | https://www.gachnang.ch/public/upload/assets/2758/Information%20zum%20Trinkwasser%202025.pdf?fp=1 | Gachnang | supply: "100 % aus Grundwasserstrom der Thur" |
| Politische Gemeinde Sulgen — Information zum Trinkwasser 2024 (official notice) | https://gewerbe-aachthurland.ch/wp-content/uploads/2024/09/Gemeindemitteilungen-September-2024.pdf | Sulgen, Erlen | supply: "100 % Thur-Grundwasser GWPW Auholz Sulgen", delivered to Erlen |
| Politische Gemeinde Bürglen — Informationen zum Trinkwasser 2025 (official notice) | https://www.buerglen-tg.ch/public/upload/assets/2473/10_Gemeindemitteilungen%20Oktober.pdf?fp=1759304375352 | Bürglen (TG) | supply: shares per village (69/11/20 %, Opfershofen and Leimbach 100 % each) |
| Stadt Steckborn — Technische Betriebe | https://www.steckborn.ch/aemter/24179 | Steckborn | supply: "durchschnittlich 55 Prozent Seewasser und 45 Prozent Quellwasser" |
| Gemeinde Horn — Wasserversorgung | https://www.horn.ch/dienstleistungen/32810 | Horn | supply: "Das Wasser stammt vom eigenen Grundwasserpumpwerk Langergeten" |
| Gemeinde Märstetten — Trinkwasserversorgung | https://www.maerstetten.ch/verwaltung/abteilungen/technische-gemeindewerke/trinkwasserversorgung.html/201 | Märstetten | supply: "stammt grösstenteils aus dem Thur-Grundwasser-Strom" |
| Gemeinde Felben-Wellhausen — Wasser | https://www.felben-wellhausen.ch/verwaltung/ver-und-entsorgung-.html/55 | Felben-Wellhausen | supply: "Mischung von Quell- und Grundwasser" + bought Frauenfeld groundwater |
| Politische Gemeinde Rickenbach — Information zur Wasserqualität | https://www.rickenbach-tg.ch/gemeinde/aktuelles/amtliche-publikationen-archiv/information-zur-wasserqualitaet-in-rickenbach.html | Rickenbach (TG) | supply: "besteht aus 100% Grundwasser" |
| Gemeinde Affeltrangen — Wasserversorgung | https://www.affeltrangen.ch/versorgung-entsorgung/wasser.html/55 | Affeltrangen | supply: RVM-Süd Thur groundwater, Lauchetal groundwater, springs in Buch/Märwil |
| Politische Gemeinde Wilen — Botschaft zur Gemeindeversammlung 2023 (PDF) | https://www.wilen.ch/_docn/4297865/Botschaft_zur_Gemeindeversammlung_2023.pdf | Wilen (TG) | supply: list of its groundwater pumping works and spring works |
| Gemeinde Tobel-Tägerschen — Information zur Trinkwasserqualität 2025 (PDF) | https://www.tobel-taegerschen.ch/userdata/gemeinde/Aktuelles/2025-gemeinde-tobel-taegerschen-information-zur-trinkwasserqualitaet.pdf | Tobel-Tägerschen | supply: "ca. 60% Grundwasser, ca. 40% Quellwasser" |
| Sitterbericht — Trink- und Brauchwassernutzung (PDF) | https://diesitter.ch/wp-content/uploads/2023/08/06_Trink-_und_Brauchwasser_lang_01.pdf | Zihlschlacht-Sitterdorf | utility: Vogelsang groundwater is "das wichtigste Standbein (3/4 der Wasserversorgung)" of the local corporation |
| Kanton TG — Koordinierte Trinkwasserversorgungsplanung 2018, Technischer Bericht (PDF) | https://umwelt.tg.ch/public/upload/assets/77304/20190304_KWVP_Technischer_Bericht.pdf?fp=4 | Berlingen (`needs check`) | the six lake water works of the canton with their concessions (Steckborn, Berlingen, Kreuzlingen, Kesswil, Romanshorn, Arbon) |
| Gemeinde Egnach — Wasserversorgung / Budget 2025 | https://www.egnach.ch/wasserversorgung | Egnach (`needs check`) | several suppliers, own groundwater works Oberwiese/Olmishausen, lake water from Romanshorn and Arbon |
| St. Galler Tagblatt, 2 Aug 2018 | https://www.tagblatt.ch/ostschweiz/kreuzlingen/in-altnau-guettingen-und-langrickenbach-wird-das-wasser-knapp-ld.1042169 | Altnau (`needs check`) | the Thurgauer Oberland group supplies Altnau and takes its water from the Kesswil lake water works |
| Gemeinde Güttingen — amtliche Mitteilung | https://www.guettingen.ch/verwaltung/aktuelles-amtliche-mitteilungen/detail.html/109/news/1990 | Güttingen (`needs check`) | joint notices with the Thurgauer Oberland group |
| Gemeinde Matzingen — Entwarnung zur Trinkwasserqualität | https://www.matzingen.ch/politik-verwaltung/aktuelles/allgemein.html/207/news/2918 | Matzingen (`needs check`) | "Unsere Wasserversorgung erfolgt über das Pumpwasserwerk Lützelmurg" |

Leads checked before the municipality pass are in `data/search/CH/leads.md` (13 Thurgau leads added; the file now
holds 85 checked leads for Switzerland as a whole).

## Canton-level figures (README only, never in a row)

- "Das im Kanton Thurgau bereitgestellte Trinkwasser wird zu rund 60 % aus Quell- und Grundwasser und zu rund 40 %
  aus Seewasser gewonnen." — Amt für Umwelt, https://umwelt.tg.ch/gewaesserqualitaet-und-nutzung/wassernutzungen/trinkwasser.html/12552
- "Im Kanton Thurgau werden rund 33 Mio m³ Wasser pro Jahr gewonnen: Grundwasser 16 Mio. m³/Jahr (49 %), Seewasser
  13 Mio. m³/Jahr (40 %), Quellwasser 4 Mio. m³/Jahr (11 %). Seewasserwerke: total 17 … davon sechs im Kanton
  Thurgau." — Amt für Umwelt, Zahlen und Fakten,
  https://umwelt.tg.ch/gewaesserqualitaet-und-nutzung/wassernutzungen/trinkwasser/zahlen-und-fakten.html/13292
- "50% Grundwasser, 40% Seewasser aus dem Bodensee, 10% Quellwasser" for "rund 120 Wasserversorgungen" —
  Kantonales Laboratorium, https://kantlab.tg.ch/trinkwasser/wasserversorgung.html/3539
- "Es gibt im Kanton Thurgau insgesamt 123 Wasserversorgungskörperschaften (Stand Juni 2024). Davon sind 70
  Gemeindewasserversorgungen" — Amt für Umwelt, Wasserversorgungen,
  https://umwelt.tg.ch/gewaesserqualitaet-und-nutzung/wassernutzungen/trinkwasser/wasserversorgungen.html/12553
- The six cantonal lake water works and their concessions (2018): Steckborn 1,800 m³/d, Berlingen 800, Kreuzlingen
  27,600, Kesswil (Amriswil) 10,200, Romanshorn (Romanshorn-Bischofszell) 11,420, Arbon 25,920 — KWVP Technischer
  Bericht, Tabelle 5.
- "Im Thurgau werden rund 110'000 Personen mit Seewasser versorgt." — Amt für Umwelt interview in forumKirche,
  https://www.forumkirche.ch/de/article/der-see-ist-eine-wertvolle-trinkwasserquelle

These are cantonal or regional figures and were **not** applied to any municipality.

## What was not searched, and what could not be reached

- **25 municipalities, `not searched (time box)`** (31,290 inhabitants): Bussnang (2,458), Hauptwil-Gottshaus
  (1,993), Uttwil (1,893), Schlatt (TG) (1,777), Wagenhausen (1,713), Homburg (1,542), Thundorf (1,488), Salmsach
  (1,477), Amlikon-Bissegg (1,341), Warth-Weiningen (1,333), Bettwiesen (1,226), Stettfurt (1,224), Lommis (1,211),
  Hefenhofen (1,210), Wuppenau (1,118), Herdern (1,115), Uesslingen-Buch (1,084), Neunforn (1,048),
  Schönholzerswilen (846), Hüttlingen (842), Braunau (815), Dozwil (683), Mammern (659), Sommeri (610), Hohentannen
  (584). Nearly all publish a yearly "Information zum Trinkwasser" under TBDV art. 5 that names the resource, so the
  remaining population is reachable commune by commune — that is the next pass.
- **A whole hosting provider is unreachable from the search machine.** `horn.ch`, `steckborn.ch`, `wilen.ch`,
  `bottighofen.ch` and `altnau.ch` (the GOViS/backslash hosting on this range) do not answer at all (TCP connect
  timeout over https). Pages there were read through the text reader `r.jina.ai`; the affected rows say so in
  `notes`. `thurgauerzeitung.ch` puts a Cloudflare check in front of every article, which is why the Müllheim
  newspaper report is not cited.
- **The cantonal Wasserversorgungsatlas is confidential** ("Der Wasserversorgungsatlas ist vertraulich … werden auf
  ein begründetes Gesuch hin an bezeichnete Personen ausgeliehen") — the one register that would type every supply.
  Candidate for the "Needs a human" list.
- **No per-municipality origin dataset exists in the cantonal open data.** 475 datasets on `data.tg.ch` (CC BY 4.0)
  were searched through the API; the closest is "Grundwasseraustritte, -fassungen und -Anreicherungsanlagen", a point
  layer of intakes (wrong level: location of abstraction, not who is supplied).
- The water-hardness sheet per municipality (`kantlab.tg.ch`) gives no origin; it was used only to see which
  communes buy from several supplies (multi-range hardness such as Amriswil 15-39 or Egnach 16-36 °fH).

## Warnings for the merge

1. **The 21 municipalities that already have a trinkwasser.ch original** carry `current_category`/
   `current_value_type` and `status = no source found` with a note. They were not re-researched, as instructed; the
   merge must keep the existing original, otherwise 50 % of the canton's population loses its value. This is why the
   validator's "sourced population: 33 %" looks low.
2. **Twelve `found` rows are `confidence=low`.** Ten are `utility-level`: the WRK bulk supplier (Ermatingen,
   Münsterlingen, Berg, Kemmental, Wigoltingen, Bottighofen, Salenstein, Birwinken, Wäldi, Raperswilen) is a joint
   board of exactly these communes with a single lake water works, but its water is not measured per commune. One is
   corporation-level (Zihlschlacht-Sitterdorf, where the local water corporation draws 3/4 from one groundwater
   catchment) and one is village-level (Bürglen, where three villages drink groundwater and Opfershofen lake water
   from Berg, with no population split).
3. **Two rows conflict with trinkwasser.ch.** (a) **Roggwil (TG)** has a trinkwasser.ch **Groundwater** original
   (2023), while Arbon Energie's drinking-water information 2025 lists "Roggwil-Stachen" among the partner communes
   it supplies with 100 % lake water — the commune is probably mixed; the existing original was left untouched.
   (b) **Bischofszell** has a trinkwasser.ch **Groundwater** original, but the canton's KWVP lists the lake water
   works "Romanshorn-Bischofszell" with a 11,420 m³/d concession, which suggests a lake water share.
4. **Kreuzlingen's supply area is missing from `data/places_ch_communes.csv`** although the city has a value here:
   the supplier entry declares its water as 100 % "Zugekauft", and `build_ch.py` drops areas with a bought-in share
   of 50 % or more. The same mechanism probably hides other Thurgau communes that buy all their water from a group.
5. **Altnau, Güttingen, Egnach and Matzingen are `needs check`,** so they stay grey: their group or pumping works
   is named but no reachable page states the kind for the commune itself (Altnau's and Güttingen's own sheets sit on
   hosts that time out from this machine).
6. **Berlingen is `needs check`:** the canton lists a lake water works named after the commune, but naming a plant is
   not a supply statement, and the plant also feeds neighbours.
7. **Populations** are GISCO POP_2021 throughout; the utilities' own "versorgte Einwohner" figures (Kreuzlingen
   23,407; Tägerwilen 5,761 incl. Gottlieben; Langrickenbach 1,580; Gachnang 4,730; Bürglen 4,141) are not used, to
   keep one population source.
8. `Bodensee (TG)` is a GISCO lake unit with 0 inhabitants and no supply of its own.

## Reuse terms

Recorded in `data/search/CH/reuse.csv` (22 rows added for this canton); nothing was dropped because of its terms.

| `reuse` | `found` rows resting on it | `needs check` rows |
|---|---|---|
| `not allowed` | 13 (the 10 WRK rows, plus Langrickenbach, Felben-Wellhausen, Tobel-Tägerschen) | 1 (Matzingen) |
| `allowed with conditions` | 0 | 1 (Berlingen, via the KWVP report: private use free, commercial use needs the publisher's consent) |
| `not stated` | 1 (Kreuzlingen — Energie Kreuzlingen's Impressum has a liability disclaimer only) | 0 |
| `not checked` | 13 (Steckborn, Horn, Wilen, Märstetten, Gachnang, Sulgen, Erlen, Bürglen, Rickenbach, Affeltrangen, Zihlschlacht-Sitterdorf, Gottlieben, Tägerwilen) | 3 (Egnach, Altnau, Güttingen) |

`not allowed` sources: **Wasserversorgung Region Kreuzlingen (WRK)** ("© WRK 2026. Alle Rechte vorbehalten"),
**Gemeinde Langrickenbach**, **Gemeinde Felben-Wellhausen**, **Gemeinde Tobel-Tägerschen**, **Gemeinde Matzingen**
(all: "Für die Reproduktion jeglicher Elemente ist die schriftliche Zustimmung der Urheberrechtsträger im Voraus
einzuholen"). The facts they state (which kind of water a commune drinks) are quoted with attribution; their text and
images may not be redistributed.

## Checked by hand after the build

Five `found` rows were re-opened and re-read (URL, quote, category) on 2026-12-10:

| Municipality | URL | Quote re-read | Category |
|---|---|---|---|
| Kreuzlingen | energiekreuzlingen.ch …/Trinkwasser-Information-2025…pdf | "Herkunft des Wassers 100 % aufbereitetes Wasser aus dem Bodensee." | Surface water ✔ |
| Steckborn | steckborn.ch/aemter/24179 (via text reader) | "durchschnittlich 55 Prozent Seewasser und 45 Prozent Quellwasser" | Surface water ✔ |
| Affeltrangen | affeltrangen.ch/versorgung-entsorgung/wasser.html/55 | "unbehandeltes Grundwasser … aus dem Grundwasserstrom des Thurtals sowie Grundwasser aus dem Lauchetal" | Groundwater ✔ |
| Tobel-Tägerschen | tobel-taegerschen.ch …/information-zur-trinkwasserqualitaet.pdf | "Herkunft des Wassers: ca. 60% Grundwasser, ca. 40% Quellwasser" | Groundwater ✔ |
| Langrickenbach | langrickenbach.ch …/Wasserqualität_2025.pdf | "Herkunft des Wassers 100% aufbereitetes Wasser aus dem Bodensee" | Surface water ✔ |

Validation: `python data/search/validate_countries.py --require-leads CH_TG` → ALL OK.

## Helper scripts (not committed data)

| File | Purpose |
|---|---|
| `CH_TG/build_municipalities.py` | canton polygon from geo.admin.ch + LAU 2021 spatial join → `municipalities.csv` |
| `CH_TG/build_csv.py` | assembles `data/search/CH_TG.csv` from the researched rows (source strings, quotes, reuse notes) |

Downloaded PDFs (the KWVP technical report, the drinking-water information sheets) are not committed; their URLs
are in the table above.
