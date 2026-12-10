# Austria (AT) — main drinking-water source per municipality

Output: `data/search/AT.csv` — one row per LAU unit, 2,095 rows.
List: `data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp`, `CNTR_CODE == 'AT'`, `LAU_ID` /
`LAU_NAME` / `POP_2021` (2021). Copy in `AT/municipalities.csv`.

Built with `AT/build_at.py` (curated evidence table + the LAU list). Re-run with
`python3 AT/build_at.py` from `data/search`.

## Result in one line

Austria's public drinking water is groundwater or spring water everywhere —
25 rows rest on a utility statement with a percentage in the first two passes, and 42 in
total; 52 on a utility or association statement without a municipality-specific share,
203 on a regional supplier's, water association's or audit report's membership/delivery
list. 1,798 municipalities have **no municipality-specific source**; there is no open
Austrian register that types the supply of every municipality.

| status | rows |
|---|---|
| found | 297 |
| needs check | 0 |
| no source found | 1,798 |

| found_category | rows |
|---|---|
| Groundwater | 297 |
| Surface water | 0 |
| Mixed | 0 |

| confidence | rows |
|---|---|
| high | 42 |
| medium | 52 |
| low | 203 |

Population: 4.70 M of 8.93 M (52.6 %) sit in a municipality with a sourced value.
Median population of a `found` municipality: ~2,900.

By province (found rows): Niederösterreich 98, Burgenland 86, Steiermark 56,
Oberösterreich 29, Vorarlberg 11, Kärnten 6, Tirol 6, Salzburg 4, Wien 1. The second pass
of 2026-12-10 added 63 rows: Steiermark 35, Burgenland 19, Niederösterreich 3,
Oberösterreich 2, Salzburg 1, Tirol 1, Vorarlberg 1, Kärnten 1; the third pass 52 more —
see below.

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

## What the first 245 rows rest on (passes 1 and 2)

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

## Third pass, 2026-12-10 (52 more rows)

Largest remaining towns first, then two supplier lists that name whole groups of
municipalities.

**Utility groups (31 rows, `low`).**

* [LINZ AG Wasser-ABC](https://www.linzag.at/portal/de/privatkunden/zuhause/wasser_1/wasser_abc),
  table "Zuordnung Wasserwerk – Umlandgemeinden": each municipality is assigned to one of
  the waterworks Goldwörth, Scharlinz, Plesching or Heilham. LINZ AG: "Das Wasser ...
  stammt zu 100 Prozent aus dem Grundwasserstrom der Donau sowie der Welser Heide"
  ([press release 2025](https://www.linz.at/medienservice/2025/files/PK20250320_Weltwassertag2025.pdf),
  27 wells). **21 rows** (Leonding, Ansfelden, Marchtrenk, Enns, Asten, Pasching, …).
  "St. Florian – Wambacher Berg" and "St. Florian – Betriebsgebiet Taunleiten" appear as
  parts of the municipality, so St. Florian is marked `low` like the rest. The list says
  only "Weißkirchen"; it is read as Weißkirchen an der Traun (Wels-Land), the only
  Weißkirchen in the list's area.
* [Stockerau's wells in the Stockerauer Au](https://www.noen.at/korneuburg/erhoehung-vier-gemeinden-muessen-fuers-stockerauer-wasser-mehr-bezahlen-a2520344):
  "Die Stadtgemeinde Stockerau liefert das Trinkwasser aus den Brunnen der Au an die
  Nachbargemeinden Spillern, Leitzersdorf, Niederhollabrunn und Sierndorf." Stockerau
  `high`, the four neighbours `low`. **5 rows.**
* [Gemeindewasserleitungsverband Ternitz und Umgebung](https://cdn.citiesapps.com/pages/ffff70800c0aac49a063b376/page-file-system/1759994170368_Energie-undUmweltstrategie.pdf)
  (Energie- und Umweltstrategie der Stadt Ternitz): "Verbandsmitglieder sind neben Ternitz
  noch die Gemeinden Wimpassing und Grafenbach-St.Valentin"; "Die Wassererschließung
  erfolgt im Brunnenfeld St. Johann auf dem insgesamt 6 Grundwasserbrunnen situiert sind."
  **3 rows** (Ternitz `high`, the two others `low`).
* Hard and Fußach share the
  [Wasserwerk Mittelweiherburg](https://www.rgpzt.at/projekte/mittelweiherburg):
  "Aus einem Großbrunnen ... werden bis zu 60 l/s Trinkwasser gefördert" from a
  "Grundwasservorkommen"; the Hard network "gibt im Bereich der Rheinbrücke das Wasser
  nach Fußach ab". **2 rows.**

**Own utility statement (21 rows).**

| Municipality | What the utility says | Conf. |
|---|---|---|
| Feldkirch | "Feldkirch kann dabei auf die beiden Quellen im Saminatal sowie das Grundwasser im Frastanzer Ried zurückgreifen"; about half from the Saminatal springs | high |
| Mödling | "Die Wassergewinnung ... erfolgt aus folgenden Anlagen: Horizontalfilterbrunnen Moosbrunn, Pumpwerk Mödling (3 Brunnen), Tiefbrunnen Meiereiwiese (246 m), Schrägbohrung Anningerquellen" | high |
| Schwechat | "stammt aus einem Horizontalfilterbrunnen und drei Tiefbrunnen in der Mannswörther Au" | high |
| Braunau am Inn | "Das Braunauer Trinkwasser wird im Ranneybrunnen im Lachforst gefasst" | high |
| Tulln an der Donau | "wird aus drei Brunnenfeldern nördlich und südlich der Donau gewonnen"; four horizontal filter wells | high |
| Perchtoldsdorf | "autarke Wasserversorgung mit derzeit acht Brunnen ... Tiefen bis zu 120 Meter ... Tiefquellwasser" | high |
| Wörgl | "unser Trinkwasser wird zu 100 % aus Grund- und Quellwasser bezogen"; 60 % groundwater, 40 % springs | high |
| Schwaz | four reservoirs fed by springs, "bei Bedarf aus dem Tiefbrunnen"; "Ein Großteil stammt aus naturnahen, hochgelegenen Quellen" | high |
| Hohenems | "mehreren Quellfassungen" plus the Trinkwasserverband Rheintal "der Zusatzwasserversorgung" (Rechnungshof Vorarlberg) | medium |
| Wals-Siezenheim | 10 % well water of the military service centre, the rest from the Wasserverband Salzburger Becken (Grundwasserwerk Taugl) (Rechnungshof) | high |
| Spittal an der Drau | "liefern die Quellen der Stadt Spittal derzeit nur mehr 58 Liter Wasser pro Sekunde" | medium |
| Knittelfeld | "zu je einem Drittel Grundwasser aus dem Tiefbrunnen ... und aus dem Wasserverbandsbrunnen in Großlobming-Murhof sowie Quellwasser aus der Graden" | high |
| Ried im Innkreis | "zu 2/3 aus dem Förderbrunnen St. Thomas und zu 1/3 aus den 3 Brunnen in Mehrnbach" | high |
| Rankweil | "Mit ca. 90% wird der überwiegende Anteil Trinkwasser vom Hochwuhr bezogen" | high |
| Brunn am Gebirge | inspection report: "Die Hauptversorgung erfolgt durch den Triestingtaler Wasserleitungsverband (ca. 80 %) und EVN Wasser (ca. 17 %)", own spring <5 % | medium |
| Hollabrunn | "Das Trinkwasser wird aus den unterirdischen Ausläufern der Urdonau über 4 Pumpwerke ... gepumpt" | high |
| Telfs | "Das Wasser stammt aus insgesamt 35 regionalen Quellen" plus two deep wells | high |
| Bad Ischl | two spring catchments (Wildenstein, Haiden) and a new deep well (2026) | medium |
| Feldkirchen in Kärnten | "17 Pumpstationen, zehn Quellen und einem Tiefbrunnen" | medium |
| Korneuburg | NÖ Wasserbuch: wells Bernoldau, Brunnboden, Brunnen III, "Gewässer: GR Grundwasser" | high |
| Leobendorf | Korneuburg's works supply "auch ... die Marktgemeinde Leobendorf" (BMLUK) | low |

Sources not yet usable for rows (checked in this pass): the
[Wasserschatz Österreichs study](https://www.bmluk.gv.at/dam/jcr:23a0a2fe-3b8c-4964-b398-01c3b184debf/Wasserschatz_%C3%96sterreichs_Hintergrunddokument.pdf)
built a per-municipality "Wasserherkunft" list but states that much of it had to be
estimated from consented volumes; springs and wells are both groundwater there, so it adds
no category. Details in `AT/leads.md`.

## Remaining municipalities

`AT/remaining_municipalities.txt` lists all 1,798 `no source found` rows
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
* St. Veit an der Glan's water pages (`stveit.com`) and its Wasserleitungsordnung state no
  origin; the town stays `no source found` until the Wasserschiene Kärnten or a water
  report names its springs. The same applies to the rest of the Klagenfurt–Villach ring.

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
* **All 297 found values are Groundwater.** No Austrian municipality was found whose
  public supply is majority surface water. Rivers and lakes are used for industry,
  hydropower and irrigation, not for drinking water; the Vienna and Innsbruck systems
  are karst springs, not surface water.
* **Three well fields sit in floodplains and could be read as bank filtration:**
  Braunau's Ranney well in the Lachforst, Schwechat's and Tulln's horizontal filter
  wells in the Donauauen, Stockerau's wells in the Stockerauer Au, and Korneuburg's
  Hofau wells. None of the pages says the river feeds the wells, and the NÖ Wasserbuch
  gives "Gewässer: Grundwasser" for Stockerau and Korneuburg, so they are typed
  groundwater. If the merge wants Ranney and horizontal filter wells counted as bank
  filtration, these are the rows to change.
* **`low` rows are utility/association-level.** If the merge wants originals only,
  filter `confidence in ('high','medium')` (94 rows). The `low` rows duplicate the
  national average's category, so dropping them loses no map colour.
* **Duplicated evidence is intentional:** the 66 Burgenland rows share one quote and
  one URL, the 41 EVN rows share one, the 29 Triestingtal rows another, the 19
  "Wasserverband Südliches Burgenland" rows one, the 30 Vulkanland rows one, the 21
  LINZ AG rows one, the 5 Stockerau-area rows one, the 3 Ternitz-area rows one, the 2
  Hard/Fußach rows one. They are not independent observations.
* **The LINZ AG rows** rest on a waterworks-to-municipality assignment table, not on a
  share. "St. Florian" is listed only with the parts "Wambacher Berg" and
  "Betriebsgebiet Taunleiten"; the list's "Weißkirchen" is read as Weißkirchen an der
  Traun (Wels-Land).
* **`year` on EVN rows is the year of the district list** (2025 for Tulln and
  Waidhofen, 2020 for Gänserndorf), not of EVN's source statement.
* **IDs** are GISCO LAU 2021 `LAU_ID` (5-digit Gemeindekennzahl, first digit =
  province). Names follow the shapefile, including "Weissenbach an der Triesting",
  "Sooß", "Sankt Andrä-Wördern", "Grafenbach-St. Valentin" and
  "Wimpassing im Schwarzatale".
* **Population** is `POP_2021` from GISCO, not a 2024/2025 figure.
* `current_category` and `current_value_type` are blank: no AT value existed in the
  pipeline before this file.
* **`water_body`, `water_body_lat`, `water_body_lon` are empty** — every value is
  groundwater.
* **`AT/reuse.csv` does not exist yet.** The reuse terms of the 71 sources behind the
  `found` rows still have to be recorded; the validator prints a warning for it.
