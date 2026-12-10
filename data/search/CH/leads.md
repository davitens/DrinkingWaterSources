# Switzerland (CH): dataset leads

Discovery question used: "Which datasets or registers identify the drinking-water source (groundwater, spring, lake,
river) per municipality, utility or supply zone, covering Switzerland / Kanton Zürich?" Checked 2026-12-10 before the
municipality search. One file for the whole country; Zürich and later Swiss regions append to it.

| Lead | URL | Checked | Verdict | What it gives |
|---|---|---|---|---|
| trinkwasser.ch (SVGW) | https://trinkwasser.ch/de/karte | 2026-12-10 | usable | Voluntary national map: each participating supplier publishes its shares of spring, ground and lake water. The existing `data/places_ch_communes.csv` already carries 514 municipalities from it, 82 of the 164 Zürich LAU units. Suppliers that do not take part are absent, so it is a partial register, not a complete one. |
| AWEL — Wasserversorgung (Kanton Zürich) | https://www.zh.ch/de/umwelt-tiere/wasser-gewaesser/wasserversorgung.html | 2026-12-10 | no source type | Cantonal supervision page. "Die Gemeinden und Städte im Kanton Zürich werden durch 245 Wasserversorgungen mit Trink- und Brauchwasser versorgt." It explains the Generalle Wasserversorgungsprojekt (GWP) and publishes consumption/network charts per utility (litres per person per day, network metres per person), but no source kind or share per municipality/utility. |
| Züri Trinkwasser Map / cantonal drinking-water quality OGD | https://www.zh.ch/de/gesundheit/lebensmittel-gebrauchsgegenstaende/lebensmittel/trinkwasser.html | 2026-12-10 | no source type | The Kantonales Labor publishes concentration ranges per Verteilzone (Observable notebook, data at `https://daten.statistik.zh.ch/ogd/daten/ressourcen/KTZH_00001362_00006004.csv`, columns include `gemeinde_name`, `verteilzone`, `analyt`, `kategorie`). Quality only; no origin, no source type. The page also states the cantonal aggregate: "Aus den unterirdischen Gewässern des Kantons werden 60 Prozent des Trinkwassers gewonnen" (a cantonal figure, not a municipality value). |
| Wasserversorgung Zürich (WVZ) | https://www.stadt-zuerich.ch/de/umwelt-und-energie/wasser/trinkwasser.html | 2026-12-10 | partial | City utility: "Heute fliessen in den Leitungen rund 70 Prozent aufbereitetes Wasser aus dem See sowie je 15 Prozent Grund- und Quellwasser." Its area page adds: "Zum Versorgungsgebiet gehören 67 weitere Gemeinden … Diese beziehen einen Teil ihres Wasserbedarfs von der Stadt Zürich." No list of the 67 and only part of their demand, so the city's 70 % lake water cannot be applied to them. |
| BFS — Trinkwasser (je-d-02.03.01.01) | https://www.bfs.admin.ch/asset/de/je-d-02.03.01.01 | 2026-12-10 | wrong level | National annual time series of drinking-water abstraction by origin (spring, ground, lake) since 1945, plus consumption per person. Country level only; the national average already used in `build_national_average.py` rests on BAFU. No municipality/utility rows. |
| BAFU — Wasser / Trinkwasser | https://www.bafu.admin.ch/de/wasser | 2026-12-10 | no source type | Federal environment office topic pages (water protection, hydrology, lakes, groundwater). National policy and monitoring; the 80 % groundwater / 20 % lake figure used for the national average is on the BAFU groundwater page, but there is no per-municipality register. |
| SVGW — Wasserstatistik | https://www.svgw.ch/wasser/wasserstatistik/ | 2026-12-10 | login | The utilities' association collects annual operating data (waterstatistic.ch, "Login Datenerfassung"); the Wasserstatistik report is sold in the SVGW shop. Aggregate/utility statistics, not an open per-municipality source table. |
| Kantonales Labor Zürich — Trinkwasser | https://www.zh.ch/de/gesundheit/lebensmittel-gebrauchsgegenstaende/lebensmittel/trinkwasser.html | 2026-12-10 | no source type | Cantonal food/drinking-water control: chemical and microbiological quality, inspections, the Züri Trinkwasser Map. Says nothing about the kind of source of a municipality's water. |
| opendata.swiss — search "Trinkwasser", "Wasserversorgung", "Wasserversorgungsatlas" | https://opendata.swiss/de | 2026-12-10 | no source type | The Swiss open-data catalogue has no per-municipality drinking-water-origin dataset for Zürich. Hits are the BFS national table, the cantonal quality data above, protection-zone/groundwater maps and the Valais "Grundwasseraustritte, Fassungen und Anreicherungsanlagen" layer (abstraction points, another canton). |

## What this means for the search

- There is no open cantonal register that types the drinking water of every Zürich municipality. trinkwasser.ch is the
  only national register and covers half of the canton's municipalities.
- The 82 Zürich municipalities without a trinkwasser.ch row are searched one by one, largest population first: the
  utility's own page (Genossenschaft/Stadtwerke/Wasserversorgung), then the municipality's page. Many publish a
  "Wasserqualität & Herkunft" section with spring/ground/lake shares.
- The cantonal quality map (Züri Trinkwasser Map) is useful to confirm which utility/Verteilzone serves a place, but it
  cannot type the source.
- The three big utilities checked (WVZ, Dübendorf, Illnau-Effretikon) publish shares on their own pages; this is the
  pattern to look for. Utility-level attribution is used only where the utility demonstrably serves the municipality.
