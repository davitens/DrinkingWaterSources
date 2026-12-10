# Switzerland (CH): dataset leads

Discovery question used: "Which datasets or registers identify the drinking-water source (groundwater, river, which
river) per municipality, utility or supply zone, covering the whole country or the canton of Aargau?"
Country-wide lead first, then the Aargau leads used for `data/search/CH_AG.csv`. Every URL below was opened on
2026-12-10 (German pages; translations in the "What it gives" column are the agent's).

| Lead | URL | Checked | Verdict | What it gives |
|---|---|---|---|---|
| trinkwasser.ch map (SVGW platform) | https://trinkwasser.ch/karte | 2026-12-10 | usable | The page embeds `var regions = [...]` (1,153 supply areas in December 2026) with each supplier's yearly reading: spring %, ground %, lake %, bought-in %, plus the supplier's own description of its intakes. 150 areas fall in the 210 Aargau municipalities; 110 Aargau municipalities already carry a value in `data/places_ch_communes.csv` from this page. This is the existing Swiss source (README) and the base of `CH_AG.csv`. |
| Kanton Aargau, AfU: Leitbild Wasserversorgungen Aargau 2007 (PDF, 51 pp.) | https://www.ag.ch/media/kanton-aargau/bvu/umwelt-natur/grundwasser/trinkwasser/afu-leitbild-wasserversorgungen-ag.pdf | 2026-12-10 | partial | Canton-wide origin of the water in 1998/99: spring 31.7%, groundwater 67.2%, imported from outside the canton 1.2% ("Der Anteil des Quellwassers an der Gesamtgewinnung beträgt rund ein Drittel"). Also: 17 supplies were spring-only, 43 had no groundwater intake of their own and covered the gap with bought-in water, 14 supplies depended entirely on bought-in water. The 16 "Leitbild-Regionen" tables are capacity/forecast, not origin. No per-municipality or per-supply origin table in the online part (the annex "Beilage Daten 2: Analyse Daten 1998/1999" is not published as a file there). |
| Kanton Aargau, AfU: Karte 1 Wassergewinnung (PDF, 1 page) | https://www.ag.ch/media/kanton-aargau/bvu/umwelt-natur/grundwasser/trinkwasser/afu-karte-1-uebersicht-gewinnung.pdf | 2026-12-10 | wrong level | 1:25,000 map of the abstraction works (spring intakes, groundwater pumping stations, reservoirs) of every supply. It shows where water is taken, not which municipality is supplied; reading it per municipality would be a buffer. |
| Kanton Aargau public WMS (AGIS) | https://wms.geo.ag.ch/public/?service=wms&version=1.3.0&request=GetCapabilities | 2026-12-10 | wrong level | About 1,000 layers, including `ch_ag_geo_afu_quellen` (spring cadastre), groundwater protection zones and the groundwater map. Locations of intakes and protection areas, not the source of a municipality's supply. |
| Kanton Aargau, Amt für Verbraucherschutz: Sektion Trink- und Badewasser; Thema Trinkwasser | https://www.ag.ch/de/themen/gesundheit/lebensmittel-und-umweltsicherheit/trinkwasser | 2026-12-10 | no source type | The cantonal food-safety office supervises drinking water ("Die Überwachung des Lebensmittels Trinkwasser und die Kontrolle der technischen Anlagen erfolgt durch das Amt für Verbraucherschutz") and analyses samples; the pages and the seminar presentations describe analysis and inspection, never the origin of a municipality's water. |
| Bundesamt für Statistik: Trinkwasser (opendata.swiss) | https://opendata.swiss/de/dataset/trinkwasser3 | 2026-12-10 | wrong level | National time series since 1945 of drinking-water abstraction by origin (spring, ground, lake water), consumption per person and use categories. No canton and no municipality break-down (table je-d-02.03.01.01). |
| BAFU: Fakten zum Schutz des Grund- und Trinkwassers | https://www.bafu.admin.ch/de/fakten-zum-schutz-des-grund-und-trinkwassers | 2026-12-10 | wrong level | "Grundwasser – dazu gehört auch das Quellwasser – deckt gut 80 Prozent des Trinkwasserbedarfs der Schweiz ab" and "Seewasser, das knapp 20 Prozent … beisteuert". This is the national figure already used as the Swiss average in the README; it says nothing about a single municipality. |
| SVGW Wasserstatistik | https://www.svgw.ch/de/wasser/wasserstatistik/ | 2026-12-10 | login | The statistics pages are behind a member/IP login ("Sie sind als IP-Benutzer eingeloggt", order forms refuse: "Sie können keine Bestellungen auslösen"). SVGW is the industry association that runs trinkwasser.ch, so the open part is already the map lead above. |
| Kanton Zürich: Trinkwasserqualität nach Gemeinden und Verteilzonen (opendata.swiss) | https://opendata.swiss/de/dataset/trinkwasserqualitat-im-kanton-zurich-nach-gemeinden-und-verteilzonen | 2026-12-10 | partial | A canton-level register of supply zones with their water quality, but for the canton of Zürich only. Listed because it shows the shape such a register would have in Switzerland; no Aargau equivalent was found. |

## What this means for the search

- There is no cantonal register of supply zones with their intakes for Aargau. trinkwasser.ch is the only source that
  states origin per supplier, and it is a voluntary publication: about 60% of Aargau's municipalities are on it.
- The rest has to be read from each municipality's utility: its "Wasserversorgung" page, a "Wasserqualität" notice, or
  the supplier description on trinkwasser.ch (which exists for some municipalities that published no shares).
- Bulk/regional suppliers that name their member municipalities are the cheapest way to cover several places at once:
  REWA (Regionale Wasserversorgung Birrfeld), GALM (Gruppenwasserversorgung Amt, Limmattal und Mutschellen), the
  Mutschellen associations (RWVM, VWV Oberlunkhofen-Arni-Islisberg), and the lake-water works on the Hallwilersee and
  Lake Zurich side of the Limmattal.
