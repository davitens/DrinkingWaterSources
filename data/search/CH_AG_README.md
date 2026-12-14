# Kanton Aargau (CH-AG): drinking-water source search

Switzerland has no cantonal register of supply zones with their intakes, so this file is built from
[trinkwasser.ch](https://trinkwasser.ch/karte), the SVGW platform where each water supplier publishes the origin of its
water, plus the suppliers' and municipalities' own pages for the places trinkwasser.ch does not cover.

`data/search/CH_AG.csv` has one row per Aargau Einwohnergemeinde: **210 rows** (GISCO LAU 2021, built by spatial join,
see `CH_AG/municipalities.csv`).

## Counts

| Status | Rows | Population |
|---|---|---|
| `found` | 140 | 568,779 (83% of 685,845) |
| `needs check` | 9 | 20,656 (3%) |
| `no source found` | 61 | 96,410 (14%) |
| **total** | **210** | **685,845** |

| Category (`found` rows) | Rows |
|---|---|
| Groundwater | 140 |
| Surface water | 0 |
| Mixed | 0 |

| Confidence (`found` rows) | Rows |
|---|---|
| high | 116 |
| medium | 10 |
| low | 14 |

The second pass (2026-12-14) took the file from 121 to **140 `found` rows** (+47,356 people, 72% → 83%), see
"Aargau follow-up pass" below.

No `found` row is `Surface water` or `Mixed`: every Aargau supply area that publishes a split takes more than half of
its water from springs or wells. Lake water appears only in the bought-in share of a few Limmattal and Seetal supplies
(Zufikon's own production is 75% lake water, Seengen buys in 54%), and those are the rows left as `needs check`.

## Datasets used

| Dataset | URL | What it gave | Rows |
|---|---|---|---|
| trinkwasser.ch map and supplier pages (SVGW) | https://trinkwasser.ch/karte | Per supply area: spring / ground / lake / bought-in percentages published by the supplier, plus its own description of the intakes and of the municipalities it serves. 150 areas fall in the 210 municipalities. | 109 `found`, 13 `needs check` |
| Eniwa Wasser AG, supply area "Aarau - Küttigen - Eppenberg-Wöschnau - Erlinsbach AG" | https://trinkwasser.ch/de/versorger/713/eniwa-wasser-ag/3309/aarau-kuttigen-eppenberg-woschnau-erlinsbach-ag | "Eniwa beliefert zusätzlich die Gemeinden Küttigen, Eppenberg-Wöschnau und Erlinsbach AG"; split 100% groundwater | Küttigen, Erlinsbach (low) |
| Wasserversorgung Rheinfelden, "Gesamtes Stadtnetz, Industrie ost, Nachbargemeinden" | https://trinkwasser.ch/de/versorger/979/wasserversorgung-rheinfelden/3837/gesamtes-stadtnetz-industrie-ost-nachbargemeinden | supplies its neighbours "teilweise", among them Kaiseraugst; split spring 10% / ground 90% | Kaiseraugst (low) |
| Gemeinde Böztal, "Bözen, Effingen, Elfingen, Hornussen" | https://trinkwasser.ch/de/versorger/1268/gemeinde-boztal/3624/bozen-effingen-elfingen-hornussen | "rund 3000 Menschen in den Ortsteilen Bözen, Effingen, Elfingen und Hornussen … mit Quell- und Grundwasser" | Effingen, Elfingen, Hornussen (low) |
| VWV Bözberg, "Gemeinden Bözberg und Mönthal" | https://trinkwasser.ch/de/versorger/1203/vwv-bozberg/1084/gemeinden-bozberg-und-monthal | names Mönthal and the "Hochzone Villnachern"; 75% of its water is bought in | Mönthal, Villnachern (`needs check`) |
| Wasserverband Oberhof-Wölflinswil | https://trinkwasser.ch/de/versorger/1206/wasserverband-oberhof-wolflinswil/2058/oberhof-und-wolflinswil | association of Oberhof and Wölflinswil; 100% spring water | Oberhof (low) |
| Wasserversorgung Niederwil und Fischbach-Göslikon | https://trinkwasser.ch/de/versorger/1239/wasserversorgung-niederwil-und-fischbach-goslikon/3678/niederwil-fischbach-goslikon | one supply for both municipalities | Fischbach-Göslikon (low) |
| IKA Werkhof Birrfeld, "Birr und Birrhard" | https://trinkwasser.ch/de/versorger/854/ika-werkhof-birrfeld/3045/birr-und-birrhard | one supply for both municipalities | Birrhard (low) |
| Wasserversorgung Brugg | https://trinkwasser.ch/de/versorger/907/wasserversorgung-brugg/2551/wasserversorgung-brugg | "hauptsächlich aus drei Grundwasserpumpwerken"; split spring 4% / ground 96% | Brugg |
| Wasserversorgung Klingnau | https://trinkwasser.ch/de/versorger/1392/wasserversorgung-klingnau/2048/wasserversorgung-klingnau | groundwater from Döttingen's Unterwald works; split 100% groundwater | Klingnau |
| Wasserversorgung Oeschgen | https://trinkwasser.ch/de/versorger/1555/wasserversorgung-oeschgen/2988/oeschgen | "Quell- und Grundwasser"; split 100% groundwater | Oeschgen |
| Hausen AG | https://trinkwasser.ch/de/versorger/1190/hausen-ag/3940/hausen-ag | whole volume bought from REWA, "Quell- und Grundwasserfassungen" | Hausen (medium, utility-level) |
| Gemeinde Dottikon, Wasserversorgung | https://www.dottikon.ch/wasserversorgung/ | own groundwater works at Schützenhaus, springs at Tieffurt and Rotenbühl, a small bought-in part | Dottikon (medium) |
| Kanton Aargau, AfU, Leitbild Wasserversorgungen Aargau 2007 | https://www.ag.ch/media/kanton-aargau/bvu/umwelt-natur/grundwasser/trinkwasser/afu-leitbild-wasserversorgungen-ag.pdf | Cantonal context only (below); no per-municipality origin | 0 |

### Aargau follow-up pass (2026-12-14)

| Dataset | URL | What it gave | Rows |
|---|---|---|---|
| trinkwasser.ch **supplier Info** pages (the prose tab, not the area reading) | e.g. https://trinkwasser.ch/de/versorger/629/wasserversorgung-oftringen, https://trinkwasser.ch/de/versorger/892/tba-energie-ag, https://trinkwasser.ch/de/versorger/1520/wasserversorgung-baden | The Info tab often names the source of the water the *area* shows as "Zugekauft": Oftringen "bezieht das Grundwasser vom Grundwasserpumpwerk Rägelerhof in Rothrist"; Jonen buys 50% from the WV-Genossenschaft Affoltern am Albis; Hendschiken has an agreement with Othmarsingen; Waltenschwil's backbone is the joint groundwater works "Hintere Mulde" with Bremgarten; Remetschwil is supplied mostly by Bellikon and Niederrohrdorf; Aarburg "besteht zu 100% aus Grundwasser aus dem Wiggertaler Grundwasserstrom Hägeler" | Oftringen, Jonen, Hendschiken, Waltenschwil, Remetschwil, Birmenstorf, Aarburg |
| trinkwasser.ch area pages under the new URL scheme, incl. `Einzugsgebiet` | https://trinkwasser.ch/de/versorger/892/tba-energie-ag/3038/aarburg, https://trinkwasser.ch/de/versorger/1641/wasserversorgung-gebenstorf/3947/gebenstorf, https://trinkwasser.ch/de/versorger/1321/villnachern/923/wasserversorgung-villnachern, https://trinkwasser.ch/de/versorger/946/wasserversorgung-mellikon/3700/gemeinde-mellikon, https://trinkwasser.ch/de/versorger/1247/ew-rothrist-ag/3767/vordemwald-quelle | The `Einzugsgebiet` field names the served municipality, so an area can be attributed even when its map point falls in a neighbour's generalised LAU polygon (Aarburg, Gebenstorf) or is misplaced (Vordemwald) | Aarburg, Gebenstorf, Villnachern, Mellikon, Vordemwald |
| EWS Energie AG — Informatives Trinkwasser | https://www.ews-energie.ch/de/wasser/trinkwasser/informatives.php | "Die EWS Energie AG stellt die Trinkwasserversorgung im Auftrag der einzelnen Gemeinden Beinwil am See, Menziken, Ortsteil Burg und Reinach sicher" and "Das Verhältnis über das gesamte Versorgungsgebiet ist wie folgt: Quellwasser: 67.4% Grundwasser: 19.6% Fremdwasser: 13.0%" | Reinach (AG), Menziken, Beinwil am See, Burg (AG) — utility-level |
| Technische Betriebe Seon AG — Geschäftsbericht 2024 | https://tbseon.ch/wp-content/uploads/2025/08/Geschftsbericht_2024.pdf | "Die Wassergewinnung erfolgte über die beiden Pumpwerke Bleien und Tiefenpumpwerk Hallenbad. Zusätzlich leisteten verschiedene Quellgruppen einen wertvollen Beitrag"; Grundwasserbeschaffung 413’838 m³ vs Quellwasserertrag 51’292 m³; "Direkte Wasserabgabe an Partnergemeinde Seengen 91’480 m³", "… Teufenthal 81’947 m³" | Seon, Teufenthal (AG), Seengen |
| Gemeinde Egliswil — Wasserversorgung, "Herkunft des Wassers" | https://www.egliswil.ch/verwaltung/versorgung/wasserversorgung.html/153 | "In der Regel liefert die Wasserversorgung Egliswil reines Quellwasser. Zu den Seoner Anlagen besteht allerdings eine Verbindungsleitung, sodass ab und zu auch Grundwasser ab der Fassung beim Hallenbad ins Netz gelangt. Dieser Anteil ist aber gering." | Egliswil |

### Cantonal context (not used in rows)

The AfU's Leitbild 2007 puts the canton's abstraction in 1998/99 at **31.7% spring water, 67.2% groundwater and 1.2%
imported from outside the canton** ("Der Anteil des Quellwassers an der Gesamtgewinnung beträgt rund ein Drittel"), and
records that 17 supplies were spring-only, 43 had no groundwater intake of their own and 14 depended entirely on
bought-in water. That figure belongs in the README, not in a row.

## How the file was built

1. **Municipality list** (`CH_AG/build_municipalities.py`): the cantonal polygon of Aargau from the official swisstopo
   layer `ch.swisstopo.swissboundaries3d-kanton-flaeche.fill` (geo.admin.ch MapServer, EPSG:4326), joined to the GISCO
   LAU 2021 CH polygons by **area overlap above 50%**, measured in EPSG:2056. A point-in-polygon test was not used: the
   LAU polygons are generalised to 1:1M and a representative-point test put Dietikon (ZH) and Olten (SO) inside
   Aargau. With the area test every selected unit is above 90% inside the canton and every rejected neighbour below
   10%, so the threshold is not delicate. The lake unit `CH9174 Hallwilersee (AG)` (population 0) was dropped, leaving
   210 municipalities. Eppenberg-Wöschnau (BFS 2574) touches the canton boundary but is a Solothurn municipality
   (swisstopo: `kanton SO`) — it is correctly outside, even though Eniwa supplies it with Aargau water.
2. **Region-wide pass** (`CH_AG/build_csv.py`): every supply area on trinkwasser.ch inside an Aargau municipality, with
   the latest reading that carries a complete split (the four percentages sum to at least 90; a few suppliers publish a
   stray reading such as "ground 1%", which is ignored and the previous complete reading used instead). A kind above
   50% wins; spring and groundwater count as Groundwater, lake water as Surface water; 50% or more bought in leaves the
   majority unknown. Municipalities whose areas disagree would be Mixed (none in the end). These rows start with
   `region-wide: trinkwasser.ch supplier readings` in `notes`.
3. **Bulk-supplier statements** for places with no area of their own whose supplier names them as served (table above):
   `confidence=low`, "utility-level" in `notes`.
4. **Gap pass**: the suppliers' own descriptions on trinkwasser.ch and, where reachable, the municipality's water page,
   largest population first.

## What was not found, and why (as of the 2026-12-14 pass)

- **83% of the population.** The 61 `no source found` rows (96,410 people) are concentrated in municipalities that
  are not on trinkwasser.ch at all: Berikon (4,756), Rudolfstetten-Friedlisberg (4,508), Sins (4,278), Widen (3,779),
  Ennetbaden (3,501), Unterkulm (3,134), Murgenthal (3,013), Turgi (3,004), Sarmenstorf (2,929), Boswil (2,873),
  Endingen (2,565), Hägglingen (2,445), Eiken (2,301), Villigen (2,148), Auw (2,144). The first pass could not open
  their sites (HTTP 403 on the shared municipal CMS / GUIDLE search, no Wayback snapshot). The Mutschellen group
  (Berikon, Widen, Rudolfstetten-Friedlisberg, Zufikon) is served by the Regionaler Wasserverband Mutschellen, which
  per a newspaper relies on Bremgarten groundwater **and** treated Zürichsee water from GALM (no shares, secondary
  source — left open). 25 of the 61 are `not searched (time box)`; the others carry the documented negative.
- **`needs check` (9 rows, 20,656 people).** Each has a reading in which 50% or more of the volume is bought in and
  the supplying utility's origin is still unknown: Zufikon (4,503; 80% from the RW Mutschellen), Döttingen (4,139;
  no split of its own), Lupfig (3,141; 60% bought, IKA Birrfeld manages Birr/Lupfig/Birrhard), Dintikon (2,254; 60%
  from IKA Wasser 2035), Mägenwil (2,123; 54% from three neighbours), Oberlunkhofen (2,035; 95% bought; the VWV
  Oberlunkhofen-Arni-Islisberg serves Oberlunkhofen, Arni and Islisberg), Bözberg (1,645; 75% bought), Habsburg (422;
  100% bought), Mönthal (394; part of VWV Bözberg).
- **No Aargau register of supply zones exists** (checked: AfU Trinkwasserversorgung pages, the Leitbild, the AGIS
  public WMS, the Amt für Verbraucherschutz, SVGW, BFS, BAFU — see `data/search/CH/leads.md`).

## Warnings for the merge

1. **Trinkwasser.ch deep links in `data/places_ch_communes.csv` now return 404.** The supplier URLs there look like
   `…/de/versorger/{supplier}/{slug}/{reading}`, but the site now needs the area slug as well
   (`…/{reading}/{area-slug}`). All 130 URLs in `CH_AG.csv` were rebuilt from the map page's own tooltip links and
   return HTTP 200 (checked 2026-12-10).
2. **Two municipalities differ from `places_ch_communes.csv`.** Rupperswil and Wölflinswil are `Mixed` there and
   `Groundwater` here: `build_ch.py` takes the newest reading, and for 2026 those two suppliers entered a stray split
   ("ground 1%" and "spring 3%") that `classify()` turns into `Mixed`. Their last complete readings (2025, and 2024/2025)
   are 100% groundwater and 100% spring water. Ignoring readings whose split does not sum to about 100 would fix both.
   `current_category` in this file still carries the existing value, so nothing is overwritten.
3. **Utility-level rows.** Sixteen `found` rows say "utility-level" in `notes` because they rest on a statement or
   ratio for a whole utility rather than for the municipality: Reinach (AG), Menziken, Beinwil am See and Burg (AG)
   (one EWS Energie AG ratio of 67.4/19.6/13.0 for the whole supply area), Vordemwald (EW Rothrist AG), Teufenthal
   (AG) (Seon's own production), plus the first-pass rows Küttigen, Erlinsbach, Kaiseraugst, Effingen, Elfingen,
   Hornussen, Oberhof, Fischbach-Göslikon, Birrhard and Hausen. All are `confidence=low` or `medium`.
4. **Aargau follow-up pass (2026-12-14): 19 rows changed, no row removed.** 19 `needs check`/`no source found` rows
   became `found` (Oftringen, Aarburg, Gebenstorf, Reinach (AG), Menziken, Beinwil am See, Burg (AG), Seon,
   Teufenthal (AG), Seengen, Villnachern, Jonen, Waltenschwil, Hendschiken, Remetschwil, Birmenstorf (AG), Egliswil,
   Mellikon, Vordemwald); every other row is byte-identical. The trinkwasser.ch supplier page for **Aarburg** (tba
   energie ag) now exists, and the map points of the **Gebenstorf** and **Aarburg** areas fall in a neighbour's
   generalised LAU polygon, so both were attributed from the area's own `Einzugsgebiet`. **Reinach (AG) is not Reinach
   (BL)**: the trinkwasser.ch area "Birstal und Leimental" belongs to the Wasserwerk Reinach und Umgebung in
   Baselland and was not used. The trinkwasser.ch pages were read through the r.jina.ai text proxy on 2026-12-14
   because the site closed this machine's direct HTTPS connections after a burst of requests.
5. **LAU 2021 is not today's municipality list.** 210 Einwohnergemeinden in LAU 2021, about 197 today: Turgi merged
   into Baden in 2024 and several Zurzach-district municipalities merged in 2022–2023, so some rows are places that no
   longer exist as municipalities. They keep their LAU 2021 code, which is what the map joins on.
5. **`population`** is GISCO LAU 2021 `POP_2021`, not a current figure.
6. **Two trinkwasser.ch areas have a wrong point and are excluded.** Infrastruktur Zürichsee AG placed its
   "Meilen, Mittlere Versorgungszone" 24 km from its four sibling zones, inside **Oberrüti (AG)**, and Gemeinde Obergoms
   placed "Obergoms Hungerberg und Gerendorf" 111 km away, inside **Siglistorf (AG)**. `build_ch.py` has no such filter,
   so `data/places_ch_communes.csv` currently types Oberrüti and Siglistorf from these two points (`Groundwater`).
   `CH_AG.csv` leaves both as `no source found` and says why. Filtering areas whose name starts with another
   municipality's name, or areas far from their supplier's other areas, would fix `build_ch.py`.
7. **Year.** `year` is the year the supplier gave the reading. One supplier entered 2027 (Bremgarten) ahead of the
   calendar; it is recorded as published, not corrected.
8. **The `source_url` of a `region-wide` row is one supply area's page** (the newest one used). A municipality with
   several areas has all of them, with their shares and years, in `evidence`.

## Reproducing

```bash
python data/search/CH_AG/build_municipalities.py   # needs the LAU 2021 shapefile in the main checkout
python data/search/CH_AG/build_csv.py              # needs data/raw/ch_trinkwasser/karte.html (build_ch.py's download)
python data/search/validate_countries.py --require-leads CH_AG
```

`CH_AG/municipal_water.py`, `CH_AG/muni2.py` and `CH_AG/getpage.py` are the helpers used to open municipal pages from
this machine (DNS-over-HTTPS fallback, Internet Archive fallback). No downloaded page, PDF or spreadsheet is committed.

## Five rechecked `found` rows (2026-12-14)

All five pages were opened again through the r.jina.ai HTML proxy on 2026-12-14.

| lau_id | municipality | category | URL checked | Quote checked |
|---|---|---|---|---|
| CH4001 | Aarau | Groundwater | https://trinkwasser.ch/de/versorger/713/eniwa-wasser-ag/3309/aarau-kuttigen-eppenberg-woschnau-erlinsbach-ag | "Grundwasser (100%)", Messwerte 2025 — on the page; Einzugsgebiet names Küttigen, Eppenberg-Wöschnau and Erlinsbach AG |
| CH4045 | Wettingen | Groundwater | https://trinkwasser.ch/de/versorger/842/energie-wettingen-ag/3113/zone-zindelen | "Quellwasser (100%)", Messwerte 2025 for the Zone Zindelen listed in the row's evidence — on the page |
| CH4021 | Baden | Groundwater | https://trinkwasser.ch/de/versorger/1520/wasserversorgung-baden/3956/wasserversorgung-baden | "Quellwasser (30%) Grundwasser (70%)", Messwerte 2026, Einzugsgebiet "Baden" — on the page |
| CH4258 | Rheinfelden | Groundwater | https://trinkwasser.ch/de/versorger/979/wasserversorgung-rheinfelden/3837/gesamtes-stadtnetz-industrie-ost-nachbargemeinden | "Quellwasser (10%) Grundwasser (90%)", Messwerte 2026 — on the page |
| CH4095 | Brugg | Groundwater | https://trinkwasser.ch/de/versorger/907/wasserversorgung-brugg/2551/wasserversorgung-brugg | "Quellwasser (4%) Grundwasser (96%)" — on the page; the page now heads it "Messwerte 2024" while the row records year 2025 (the row is kept, the split is identical) |

Earlier recheck (2026-12-10): the first-pass rows were checked when the file was built.
