# Kanton Bern / Canton de Berne (CH-BE) — main drinking-water source per municipality

Output: `data/search/CH_BE.csv` — **340 rows**, one per Bern municipality (Politische Gemeinde / commune
politique). The canton has 335 municipalities after the mergers of 2022–2023; the extra 5 are LAU 2021 units that
were merged afterwards and are still in the GISCO layer (see "Merge warnings").

Build: `python3 data/search/CH_BE/make_csv.py`, from the files in `data/search/CH_BE/` (below).

## Counts

| Status | Rows | Population (POP_2021) |
|---|---|---|
| found | 100 | 705,704 |
| needs check | 0 | — |
| no source found | 240 | 326,337 |
| **total** | **340** | **1,032,041** |

**Sourced population: 68%** of the canton's population (target about 80%). The time box (about 3 then 4 hours) ran
out before the long tail; see "What was not searched".

| found_category | Rows |
|---|---|
| Groundwater | 97 |
| Surface water | 2 (Biel/Bienne, Nidau — lake water) |
| Mixed | 1 |
| blank (no source found) | 240 |

| Confidence | Rows |
|---|---|
| high | 64 |
| medium | 6 |
| low | 30 (24 utility-level + the 6 trinkwasser.ch reservoir areas of the WVRB) |
| blank | 240 |

Where the 100 `found` rows come from:

| Evidence | Rows | What it is |
|---|---|---|
| already in `data/places_ch_communes.csv` (trinkwasser.ch) | 55 | the maintainer's existing originals, **carried over unchanged, not re-researched**; `current_category`/`current_value_type` are filled from that file. The dead URL was replaced by the supply area's current page, which shows the same shares. |
| trinkwasser.ch supply-area pages read for this file | 10 | Bern supply areas that `build_ch.py` did not use (areas whose point falls in a different municipality — six of them are WVRB reservoirs, marked utility-level and `low` — plus areas published after that extraction) |
| utility and municipality statements opened by hand | 35 | `findings.csv` (`findings.py`), 24 of them utility-level |

## Main datasets

| Dataset | URL | Unit | What it gives |
|---|---|---|---|
| trinkwasser.ch (SVGW) map + one page per supply area | https://trinkwasser.ch/de/karte | supply area | **Supply**: the supplier's own shares of Quellwasser / Grundwasser / Seewasser / zugekauftes Wasser under "Herkunft und Aufbereitung des Wassers", plus the PLZ served. Only 113 area points fall in Kanton Bern (76 municipalities), so it covers a minority of the canton. |
| Kanton Bern AWA — "Öffentliche Wasserversorgungen im Kanton Bern" (19.12.2019) | https://www.bvd.be.ch/content/dam/bvd/dokumente/de/awa/wasser/wasserversorgung/chlorothalonil/liste-der-wasserversorgungen-des-kantons-bern.pdf | supply | **Index only** (no source type): 349 supplies with name, address, PLZ, place and the utility's own website, used to find the right page per municipality (`awa_supplies_ch_be.csv`). |
| Kanton Bern AWA — Grundwasserschutz | https://www.bvd.be.ch/de/start/themen/wasser/gewaesserschutz/grundwasserschutz.html | canton | Cantonal context, **not used in a row**: "Im Kanton Bern werden 96% des Trinkwassers aus dem Grundwasser (inkl. Quellen) gewonnen" [96% of Bern's drinking water comes from groundwater, springs included]. |
| Kanton Bern — Gewässerschutzkarte | https://opendata.swiss/de/dataset/gewasserschutzkarte2 | polygon / point | Water-protection zones and the locations of the public groundwater and spring intakes. Not used: it says where water is abstracted, not which municipality is supplied (that would be a buffer). |
| Energie Wasser Bern (ewb) | https://www.ewb.ch/angebot/aues-fuer-baern/wasserversorgung/wasserqualitaet.php | city of Bern | "Aus Quellen 0% / Aus Grundwasser 100%" — the city of Bern row. |
| Wasserverbund Region Bern AG (WVRB) — Versorgungsgebiet | https://www.wvrb.ch/ueber-uns/versorgungsgebiet | 20 municipalities + ewb | Names the municipalities it supplies; its water is groundwater from five/six well fields in the Aare and Emmental valleys (`wvrb.ch/unser-wasser/dargebot-und-nachfrage`). Applied utility-level to 13 municipalities. |
| Wasserverbund Kiesental (WAKI) | https://www.waki.ch/ | Konolfingen + Kiesental | "2 Grundwasserfassungen, 4 Quellgebiete" — no surface water. Member municipalities on `waki.ch/geschichte/`. 9 rows, utility-level. |
| Energie Thun AG / WARET | https://energiethun.ch/privatkunden/wasser | Thun | "25 Prozent aus Quellen und 75 Prozent aus Grundwasser". |
| Industrielle Betriebe Interlaken (IBI) | https://www.ibi.ch/angebote-produkte/wasser/trinkwasserqualitaet | Interlaken, Matten, Unterseen | "98 % aus Quellen im Saxettal, die restlichen Mengen ... im Grundwasserpumpwerk Matten". |
| NetZulg (Steffisburg) | https://www.netzulg.ch/wasser | Steffisburg | "Steffisburger Trinkwasser stammt aus den Grundwasserpumpwerken Burgergut und Amerikaegge". |

Other pages used one by one: Münsingen (`inframuensingen.ch`), Urtenen-Schönbühl, Saanen (2025 quality notice),
Schwarzenburg, Sumiswald, Port (EWV, buys from the Seeland supply at Gimmiz), Ins (WAGROM volumes), Adelboden (LWA),
Konolfingen (WAKI). Every URL is in the `source_url` column of the CSV and in `findings.csv`.

## Helper files and scripts (`data/search/CH_BE/`)

| File | What it does |
|---|---|
| `build_municipalities.py` → `municipalities.csv` | spatial join: GISCO LAU 2021 units (`CNTR_CODE = CH`) against the swisstopo cantonal boundary of Bern (api3.geo.admin.ch, layer `ch.swisstopo.swissboundaries3d-kanton-flaeche.fill`, feature 2). A unit belongs to Bern when its representative point is inside the canton polygon or more than half of its area is. 344 units → 340 after dropping the 4 lake units (Brienzersee, Thunersee, Bielersee (BE), Lac de Neuchâtel (BE)) which have no population and no commune. |
| `parse_awa_list.py` → `awa_supplies_ch_be.csv` | the canton's supply list (PDF, `pdftotext -layout`) as a table: supply, PLZ, place, website. |
| `read_trinkwasser.py` → `trinkwasser_areas_be.csv` | reads the map JSON of trinkwasser.ch and the "Herkunft" block of every supply-area page inside the canton (113 pages). |
| `verify_carried_bern.py` → `carried_bern.csv` | re-checks the 57 Bern rows of `data/places_ch_communes.csv`: their trinkwasser.ch URLs were written in an older URL scheme and now return 404, so the current page of the same supply area is looked up and its shares compared with the evidence. 55 of 57 matched and give the same category (a few shares moved by a percentage point where the supplier updated
its figures, e.g. Wiedlisbach spring 100%→99%/ground 1%); the categories are unchanged in all 55. |
| `findings.py` → `findings.csv` | the statements opened by hand, with the quote and the URL. |
| `make_csv.py` → `../CH_BE.csv` | assembles the file. |
| `crawl_utilities.py`, `fetch_municipal_sites.py` | discovery helpers (fetch a utility/municipality site and keep the sentences about the origin). They write only to `/tmp/opencode/`; no page is committed. |

Downloaded pages, the AWA PDF and the trinkwasser.ch map HTML are **not** committed.

## What was not searched

240 municipalities (326,337 people, 32% of the canton) are `no source found` with `notes = "not searched (time box)"`.
They are the smaller places; the largest of them are Frutigen (6,940), Uetendorf (5,843), Jegenstorf (5,761),
Fraubrunnen (5,180), Saint-Imier (5,140), Huttwil (5,004), Pieterlen (4,651), Tramelan (4,580), Utzenstorf (4,376),
Brügg (4,370), Lützelflüh (4,197), Moosseedorf (4,130), Valbirse (4,012), Ipsach (3,968), La Neuveville (3,756),
Tavannes (3,570), Thunstetten (3,425), Hasle bei Burgdorf (3,326), Studen (3,294), Madiswil (3,275).

Also not searched: the 20 most populous municipalities were each looked at (utility site, and municipality site where
it loaded), but for several of them no page naming the origin could be opened. Three pages that did load (Urtenen-
Schönbühl, Saanen, Sumiswald) returned connection resets on re-check the same day; their `notes` say so and the
quotes come from the loaded copy.

What would close the gap: the per-municipality "Information über die Qualität des Trinkwassers" notices (TBDV Art. 5)
that most Bern communes publish once a year — they usually name the intake — and the utility pages of the smaller
supplies listed in `awa_supplies_ch_be.csv`.

## Merge warnings

- **24 rows are utility-level** (`confidence=low`): the Wasserverbund Region Bern (13), the Wasserverbund Kiesental
  (9), WAGROM for Ins, and Konolfingen (also covered by the WAKI row). Six further `low` rows are trinkwasser.ch
  reservoir areas of the WVRB (Köniz, Ittigen, Ostermundigen, Muri, Worb, Wohlen), placed in the municipality that
  contains the reservoir. They say what the utility distributes across
  its network, not what a measurement for that municipality says. A municipality whose water is bought from a
  neighbour inside an otherwise groundwater network can be wrong.
- **The rows from `data/places_ch_communes.csv` duplicate the map's existing value.** 55 Bern municipalities already
  have a trinkwasser.ch original; they are repeated here with the same category and the same evidence, marked as
  carried over, so that the file covers every municipality. The maintainer may drop them from the merge.
- **The trinkwasser.ch URLs in `data/places_ch_communes.csv` are dead** (the site moved to
  `.../versorger/<supplier>/<slug>/<reading>/<area-slug>`). 55 of the 57 Bern rows now carry a working URL with the
  same shares; `CH0573` Brienz ("Wasserversorgung Brienz, obere Druckzone") has no current page with that name and
  keeps the old URL. This affects the whole 514-row national file, not only Bern.
- **5 of the 340 rows are former municipalities.** The GISCO LAU 2021 layer still has units that Bern merged into a
  neighbour after 2021 (the canton has 335 municipalities today), e.g. Mötschwil, Deisswil bei Münchenbuchsee,
  Romont (BE), Zwieselberg and Willadingen — each is tiny and all five are `no source found`. They keep their LAU row
  because the schema asks for one row per LAU unit; the maintainer may want to drop or merge them.
- **The 4 LAU lake units are left out** on purpose (Brienzersee, Thunersee, Bielersee (BE), Lac de Neuchâtel (BE)):
  they are water surfaces with no population, not municipalities, so the file has 340 rows for 344 cantonal LAU units.
- `population` is POP_2021 from the GISCO LAU 2021 list, not the municipality's current figure.
- **Springs are counted as Groundwater** throughout (Münsingen, Urtenen-Schönbühl, Saanen, IBI/Interlaken, LWA
  Adelboden, and the trinkwasser.ch shares, where spring + ground are summed).
- No share, year or population was invented. Where a source gives only a list of intakes (WAKI, WVRB) the evidence
  says so and the confidence is `low`. Two rows (`CH0573` and the areas with "bought in" ≥ 50%) are flagged in the
  notes rather than re-typed.
