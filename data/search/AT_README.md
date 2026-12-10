# Austria (AT) — main drinking-water source per municipality

Output: `data/search/AT.csv` — one row per LAU unit, 2,095 rows.
List: `data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp`, `CNTR_CODE == 'AT'`, `LAU_ID` /
`LAU_NAME` / `POP_2021` (2021). Copy in `AT/municipalities.csv`.

Built with `AT/build_at.py` (curated evidence table + the LAU list). Re-run with
`python3 AT/build_at.py` from `data/search`.

## Result in one line

Austria's public drinking water is groundwater or spring water everywhere —
25 rows rest on a utility statement with a percentage, 46 on a utility or association
statement without a municipality-specific share, 174 on a regional supplier's or water
association's membership/delivery list. 1,850 municipalities have **no
municipality-specific source**; there is no open Austrian register that types the supply
of every municipality.

| status | rows |
|---|---|
| found | 245 |
| needs check | 0 |
| no source found | 1,850 |

| found_category | rows |
|---|---|
| Groundwater | 245 |
| Surface water | 0 |
| Mixed | 0 |

| confidence | rows |
|---|---|
| high | 25 |
| medium | 46 |
| low | 174 |

Population: 4.17 M of 8.93 M (46.7 %) sit in a municipality with a sourced value.
Median population of a `found` municipality: ~2,500.

By province (found rows): Niederösterreich 80, Burgenland 86, Steiermark 55,
Oberösterreich 7, Vorarlberg 6, Kärnten 4, Salzburg 3, Tirol 3, Wien 1. The second pass
of 2026-12-10 added 63 rows: Steiermark 35, Burgenland 19, Niederösterreich 3,
Oberösterreich 2, Salzburg 1, Tirol 1, Vorarlberg 1, Kärnten 1 — see below.

## Dataset-first pass — what exists and what does not

| Source | Unit | What it contains | Verdict |
|---|---|---|---|
| [WISA — Wasserinformationssystem Austria](https://umweltbundesamt.at/wasser/daten-karten/wisa), [data access](https://www.bmluk.gv.at/themen/wasser/wisa/daten/daten.html) | water body / measuring point | H2O water-quality database, national river-basin-management maps, eHYD hydrography, emissions register | No public per-municipality or per-supply-area source-type table. |
| Provincial WIS (Wasserversorgungsanlagen) — one shared platform for Kärnten, Salzburg, Vorarlberg, Tirol, Steiermark, Burgenland, Niederösterreich, Wien ([overview](https://www.bmluk.gv.at/themen/wasser/wisa/datenverbund/wis-bl.html), [Kärnten description](https://www.ktn.gv.at/Themen-AZ/Details?thema=32&subthema=37&detail=611)) | water supply plant (WVA) | plant register with spring/well intakes and sampling points | Access is password-protected for laboratories and authorities; the WVA/sampling-point download is inside the extranet. Not open data. Individual NÖ plants are public as [Wasserbuch extracts](https://wis.noe.gv.at/wbo_wb_auszug.aspx?ANL_ID=N5158196R3), but they cannot be enumerated per municipality. |
| [Österreichischer Trinkwasserbericht 2024](https://www.verbrauchergesundheit.gv.at/dam/jcr:8e1daac1-87b6-40b6-bb19-093525142d3f/%C3%96sterreichischer+Trinkwasserbericht+2024.pdf) | province × size class | number of WVA and population served (295 large WVA = 69 % of the population; ~4,700 WVA >10 m³/d) | Aggregate only: no plant names, no municipality, no source type. |
| [BMLUK, Wasser in Zahlen — Grundwasser](https://www.bmluk.gv.at/themen/wasser/wasser-oesterreich/zahlen/grundwasser.html) | country | "Das österreichische Trinkwasser wird fast zu 100 % aus Grund- und Quellwasser gewonnen." | National statement; already the national average in `build_national_average.py`. |
| [BML Trinkwassersicherungsplan](https://www.topagrar.com/dl/4/0/7/7/2/5/9/BML_Trinkwassersicherungsplan.pdf) | country / province | 55 % wells, 45 % springs; provincial variation, "Tirol über 90 %" springs; 93 % of the population on public networks, 7 % on house wells | Both wells and springs are groundwater, so the provincial split never changes the category. |
| [WIS Tirol open data "Wasserinformationen"](https://data-tiris.opendata.arcgis.com/datasets/tiris::wasserinformationen-1) (ArcGIS FeatureServer, 60,905 points) | water-right point, with `GEMNR` and `ANL_TYPE` | every water right in Tirol: Quelle, Grundwasseranlage, Fließgewässeranlage, … | Abstraction rights, not supply: includes irrigation, snowmaking and heat pumps. Could only be used as a low-confidence abstraction layer, so it was not used. |
| Kärnten "Wasserrechte" on data.gv.at ([dataset](https://www.data.gv.at/datasets/a926374c-fe1e-4f7a-bda9-95bbe2e8c3a7)) | water right | rights on surface waters and groundwater | Same limitation as Tirol. |
| [trinkwasserinfo.at](https://www.trinkwasserinfo.at/datenbank) | postcode / supplier | voluntary water-quality results | No source type. |
| [unsertrinkwasser.at — Wasserversorger in Österreich](https://unsertrinkwasser.at/wasserversorger-in-oesterreich) | supplier | directory of Austrian water suppliers with postcodes and website | Gives the supplier per postcode, not the source type; useful as a linking list for a future pass. |
| data.gv.at catalogue | — | ~40 water datasets from BMLUK (river network, gauges, treatment plants, flood maps) | Catalogue is a JavaScript app with no working CKAN/DCAT endpoint; searched by hand. No supply-source dataset. |

Conclusion: Austria has no national, open, per-municipality (or per-supply-area)
register of the origin of drinking water. The registers that exist (WIS) are
authority/laboratory extranets. The work therefore rests on utility and water-association
statements.

## What the 245 rows rest on

**Municipality-specific utility statements (high, 17).**
Wien, Graz, Linz, Salzburg, Innsbruck, Klagenfurt, Villach, St. Pölten, Wels,
Vöcklabruck, Dornbirn, Bregenz, Wiener Neustadt, Klosterneuburg (99 % own wells),
Krems (97 % groundwater), Lustenau (100 % own groundwater field), Kufstein
(spring + deep well).

**Utility statements without a municipality share (medium, 40).**
Steyr, Baden, Sieggraben, Pyhra and Gerersdorf (delivered by St. Pölten's groundwater
works), Lochau (supplied by Bregenz), Wolfsberg (83 springs), Mürzzuschlag (57 springs),
Freistadt (spring area + well field + deep well), Höchst (groundwater field
Bruggerhorn), Hallein (deep wells in Gamp), and the 29 member municipalities of the
[Wasserleitungsverband der Triestingtal- und Südbahngemeinden](https://www.wlv-voeslau.at/ueber-uns/verband/verbands-vertragsgemeinden/)
("53 Prozent aus Grund- und 47 Prozent aus Quellwasser", both groundwater).

**Supplier and association lists (low, 125).**
* [Wasserleitungsverband Nördliches Burgenland](https://www.wasserleitungsverband.at/service-infos/information-gemaess-6-trinkwasserverordnung.html)
  — 65 member municipalities, "Das Trinkwasser zu 100% aus dem Grundwasser"; supplies
  96 % of the districts Eisenstadt, Mattersburg and Neusiedl. **66 rows.** Mönchhof,
  Stotzing, Loretto and Leithaprodersdorf are named as exceptions by
  [ORF Burgenland](https://burgenland.orf.at/stories/3347530) and stay `no source found`.
* [Wasserverband Grazerfeld Südost und Umland Graz](https://wasserverband.at/wasserqualitaet)
  — 13 member municipalities, water "aus Grundwasserfeldern". **13 rows.**
* [EVN Wasser](https://www.evn.at/home/wasser/informationen-trinkwasserverordnung)
  — 640,000 people in 219 municipalities; "32 Millionen m³ quellfrisches Trinkwasser aus
  38 Brunnenfeldern mit 100 Brunnen" (groundwater). The list below the top level is only
  published district by district in the regional press, so **41 of the 219** are mapped:
  Bezirk Tulln (12, [meinbezirk](https://www.meinbezirk.at/tulln/c-wirtschaft/die-evn-ist-der-groesster-trinkwasserversorger-noes_a7476157)),
  Bezirk Waidhofen an der Thaya (6, [meinbezirk](https://meinbezirk.at/waidhofenthaya/c-wirtschaft/so-versorgt-evn-wasser-den-bezirk-waidhofenthaya_a7487497)),
  Bezirk Gänserndorf (23 "vollversorgt", [NÖN](https://www.noen.at/gaenserndorf/bezirk-gaenserndorf-wasserversorgung-hart-oder-weich-das-ist-die-frage-bezirk-gaenserndorf-darueber-spricht-noe-wasserversorgung-trinkwasserversorgung-evn-210436667)).
  Municipalities only "teilweise" or "bei Bedarf" supplied are not counted.
* [Wasserverband Leibnitzerfeld-Süd](https://lfsued.at/wasserverband/) — 5 member
  municipalities, "bezieht sein Wasser aus drei Grundwasserbrunnen des Verbandes sowie
  aus Gemeindebrunnen". **5 rows.**

Rows built from a membership or delivery list are marked `low` and say so in `notes`:
the supplier's source is not a per-municipality measurement, and a municipality may also
run its own wells.

## Second pass, 2026-12-10 (63 more rows)

Same two evidence types, searched largest population first, and the leads in `AT/leads.md`.

**Own utility statement (14 rows).**

| Municipality | What the utility says | Conf. |
|---|---|---|
| Amstetten | "drei regionale Trinkwasserfelder ... Etwa 85% des Gesamtwasserbedarfs werden aus diesen drei Werken gewonnen"; six works pumping spring or groundwater | high |
| Saalfelden am Steinernen Meer | water "aus den Karstquellen des Steinernen Meeres" (Kalmbach, Lärchbach, Öfenbach), plus the Friedlbrunn spring | high |
| Leoben | supply chain "von der Gewinnung des Grundwassers", checked "in den Brunneneinzugsgebieten" | high |
| Traun | "drei Brunnen (Oedt, Traunau, Wagram) mit einer Gesamtförderleistung von 2.000.000 m³ pro Jahr" | medium |
| Kapfenberg | "Die Brunnenanlagen Hafendorf und Schörgendorf decken zwei Drittel des Wasserbedarfs" | medium |
| Bludenz | springs on the Muttersberg and Furkla, "10% wird vom Grundwasserpumpwerk Brunnenfeld eingespeist" | high |
| Hall in Tirol | water caught in the "950 Meter langen Trinkwasserstollen Halltal ... direkt im Wettersteinkalk" | high |
| Bruck an der Mur | "In Bruck stammt das Trinkwasser zu 100 Prozent aus Grund- und Quellwasser"; 21 springs, 3 wells | high |
| Neunkirchen | "Das Trinkwasser in Neunkirchen stammt aus der 1. Wiener Hochquellenleitung (Wasserentnahme Stixenstein)" | high |
| Gmunden | "aus dem Grundwasserbegleitstrom der Traun, aus dem Heiligen Bründl und aus dem Traunstein ... Quelle Unterm Stein" | high |
| Leibnitz | "Im Leibnitzer Feld wird das Wasser aus 12 Brunnen gewonnen"; the HB Leibnitz report is valid for Leibnitz | medium |
| Judenburg | "9 Quellen, 4 Hochbehälter, 2 Brunnenanlagen und 80 km Leitungen" | medium |
| Langenlois | "Hauptsächlich Grundwasser vom Grundbegleitstrom des Kampflusses" | medium |
| Völkermarkt | plants list "Quellen: 5 Brunnen: 2"; both kinds groundwater | medium |

**Association member lists (49 rows).**

* [Wasserverband Südliches Burgenland](https://wvsb.at/unser-verband/) — "Unser Trinkwasser
  wird vom WVSB aus 20 Quellen und 25 Brunnen aus bis zu 300 Metern Tiefe gewonnen";
  19 municipalities are listed as "Vollversorgte Gemeinden" and get the value. **19 rows.**
  The 11 municipalities under "Teilversorgte Gemeinden" stay `no source found` (the share
  the association covers is not published).
* [Wasserverband Wasserversorgung Vulkanland](https://wasserversorgung.at/wasserqualitaet/)
  — "Die Wasseraufbringung erfolgt über 16 Brunnen in 9 Wassergewinnungsgebieten", from the
  Porengrundwasser of the Lower Mur valley; the association publishes the drinking-water
  report of each member municipality's local network. **30 rows.**

## Remaining municipalities

`AT/remaining_municipalities.txt` lists all 1,850 `no source found` rows
(`lau_id<TAB>name`). They are not "no water" — they are municipalities for which no
public statement names the intake. Austria's national figure (groundwater, ~55 % wells
and 45 % springs, plus ~7 % house wells) applies to them through
`build_national_average.py`.

What was tried and did not work, so the next pass does not repeat it:
* EVN's own "Versorgungsgebiet" page is an interactive check with a map image, no list;
  the per-district newspaper lists are partly paywalled.
* `wasser.echonet.at` (a per-municipality waterworks profile with source) is offline;
  `wasserwerk.at` / `unsertrinkwasser.at` link to ~74 municipal water pages, of which
  roughly one in eight states the source.
* ZWHS (Hochschwab Süd, 27 members) publishes only its handover points, not the member
  list; Wasserverband Eferding publishes its members but no source statement.
* Provincial WIS registers and the Wasserbuch are plant-level and not enumerable.

Practical routes left, in order of yield:
1. EVN Wasser's remaining district lists (178 of 219 municipalities) and the two big
   supra-regional suppliers in Niederösterreich.
2. The remaining water associations (ZWHS, Wagram, Wolkersdorf, Rheintal, the Salzburg
   and Carinthian associations) — one member list plus one source sentence each.
3. Municipal websites one by one (works, but ~1 request per municipality and the site
   layouts are inconsistent).

## Merge warnings

* **Do not read `no source found` as "no supply".** The column means no
  municipality-specific statement was found.
* **All 245 found values are Groundwater.** No Austrian municipality was found whose
  public supply is majority surface water. Rivers and lakes are used for industry,
  hydropower and irrigation, not for drinking water; the Vienna and Innsbruck systems
  are karst springs, not surface water.
* **`low` rows are utility/association-level.** If the merge wants originals only,
  filter `confidence in ('high','medium')` (71 rows). The `low` rows duplicate the
  national average's category, so dropping them loses no map colour.
* **Duplicated evidence is intentional:** the 66 Burgenland rows share one quote and
  one URL, the 41 EVN rows share one, the 29 Triestingtal rows another, the 19
  "Wasserverband Südliches Burgenland" rows one, the 30 Vulkanland rows one. They are not
  independent observations.
* **`year` on EVN rows is the year of the district list** (2025 for Tulln and
  Waidhofen, 2020 for Gänserndorf), not of EVN's source statement.
* **IDs** are GISCO LAU 2021 `LAU_ID` (5-digit Gemeindekennzahl, first digit =
  province). Names follow the shapefile, including "Weissenbach an der Triesting",
  "Sooß", "Sankt Andrä-Wördern" and "Sankt …" spellings.
* **Population** is `POP_2021` from GISCO, not a 2024/2025 figure.
* `current_category` and `current_value_type` are blank: no AT value existed in the
  pipeline before this file.
