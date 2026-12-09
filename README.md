# Drinking Water Sources of Europe

The main source of drinking water for each municipality or supply zone in Europe, with the official source behind every
value.

![Map](output/map_europe_lau.png)

Each area gets one of five categories:

| Category | Meaning |
|---|---|
| Groundwater | Wells, boreholes and springs |
| Bank filtration | Wells next to a river or lake that draw river water through the bank (Ranney wells included) |
| Surface water | Rivers, lakes, reservoirs; river water infiltrated into an aquifer (artificial recharge) also counts here |
| Mixed | No single kind supplies more than 50% |
| Desalinated seawater | Seawater or brackish water through desalination plants |

Grey areas have no value yet.

## Rules

- **Every value has a source.** Each row carries the evidence it rests on (shares, intake counts or a quote) and the URL
  of the official page, file or table it was taken from.
- **No averages and no gap filling.** No national or regional shares are spread over municipalities, nothing is
  interpolated, and no area is extended by distance (no buffers). Where nothing was found the area stays grey.
- **Majority rule.** The kind above 50% of the supply wins; otherwise "Mixed". Where only intake counts are known (Spain),
  a network takes a kind only when all its intakes are of that kind.
- **Supply first.** A source that says which water reaches an area beats one that only says where water is abstracted.
  Order of precedence in `build_map.py`: supply registers, then city or utility statements, then abstraction statistics.

## Coverage

56.8% of the 535 M people in scope (EU27, United Kingdom, Switzerland, Norway, Iceland, Liechtenstein, Western Balkans),
counted on the GHS-POP 2020 1 km grid. December 2026.

| Country | Source | Unit | Kind of evidence | Areas typed |
|---|---|---|---|---|
| France | [SISE-Eaux, Ministère de la Santé](https://www.data.gouv.fr/datasets/5cf8d9ed8b4c4110294c841d) (Licence Ouverte 2.0) | Commune | Supply: nature of the water in each distribution unit (UDI), linked to communes | 34,818 communes |
| Spain | [SINAC, Ministerio de Sanidad](https://sinac.sanidad.gob.es/CiudadanoWeb/ciudadano) | Municipality | Supply: intakes of each distribution network (download still in progress) | 2,307 municipalities |
| Germany | [Regionaldatenbank, table 32211-01-02-4](https://www.regionalstatistik.de/datenbank/online/table/32211-01-02-4) | District (Kreis) | Abstraction by kind of water in the district, 2022 | 373 districts (10,945 municipalities) |
| Germany, 80 large cities | Utility pages, via the [Wikipedia list of German cities' supply](https://de.wikipedia.org/w/index.php?title=Liste_der_Trinkwasserversorgung_deutscher_Gro%C3%9Fst%C3%A4dte&oldid=266819220) | Municipality | Supply: utility statement | 80 cities |
| Poland | [GUS Bank Danych Lokalnych, subject P3928](https://bdl.stat.gov.pl/bdl/dane/podgrup/temat/9/220/3928) | Gmina | Abstraction for the public network by intakes in the gmina, 2023 | 2,348 gminas |
| England and Wales | [Environment Agency water resource zones](https://ckan.publishing.service.gov.uk/dataset/water-resource-zones168) + each company's WRMP24 | Water resource zone | Supply: sources of the zone from the company's plan | 60 of 112 zones |
| Netherlands | [RIVM Drinkwaterbronnen 2026](https://data.rivm.nl/geo/alo/wfs) | Supply area | Supply: areas by kind of source | Whole country |
| Denmark | [Schullehner 2022 supply areas](https://doi.org/10.22008/FK2/I5R1SS) (CC BY 4.0) + GEUS Jupiter waterworks | Supply area | Supply: water type of the waterworks linked to each area | 1,978 areas |
| Norway | [SSB KOSTRA table 11786](https://www.ssb.no/statbank/table/11786/) | Municipality | Supply: residents by main source of their waterworks | 361 municipalities |
| Switzerland | [trinkwasser.ch (SVGW)](https://trinkwasser.ch/karte) | Municipality | Supply: shares of spring, ground and lake water published by each supplier | 514 municipalities |
| Other countries | City or utility statements, one by one (`build_cities.py`) | Municipality | Supply: utility statement | 64 cities in 20 countries |

Abstraction statistics (Germany, Poland) say where water is taken, not where it is delivered. A district that imports
its water (Stuttgart drinks Lake Constance water) is typed by its own intakes unless a city statement overrides it.

### Where no open per-area source was found

| Country | What exists |
|---|---|
| Italy | ISTAT water census by region and river basin only; the supply-zone register (AnTeA) is not public |
| Sweden | SGU's register of water sources is not public; Svenskt Vatten statistics need an account |
| Finland | VEETI utility register, no open export |
| Czechia | Per-municipality PDF cards in each region's water plan (PRVK), 14 different sites |
| Ireland | EPA SAFER drinking-water file lists the source of every public supply, but the download needs a CAPTCHA |
| Romania, Hungary, Slovenia, Portugal, Greece, Bulgaria, Slovakia, Austria | National or county figures only |
| EU | EEA reporting of large supply zones under the Drinking Water Directive; the EEA data services were down when last tried |

## Data files

All tables use GISCO LAU 2021 municipality codes (`country` + `lau_id`, joined as `GISCO_ID`, with GR written EL).

| File | Contents |
|---|---|
| `data/places_*_communes.csv` | One row per municipality: `country, lau_id, name, category, evidence, year, basis, source_url` |
| `data/places_*_zones.gpkg` | Supply-zone polygons (GB, DK, NL) with the same fields |
| `data/coverage.csv` | Municipalities and population with a value, per country |
| `output/map_europe_lau.png` | The map |

`build_map.py` also writes `data/places_communes.gpkg`, every typed municipality with its polygon and source. It is not
in the repository because of its size.

## Reproducing

Python 3.10+ with `geopandas pandas numpy rasterio matplotlib requests`.

Each country script reads its raw files from `data/raw/<country>_<source>/` and writes its table to `data/`. Most
scripts download their raw files when they are missing. The raw files are not in the repository; the docstring at the
top of each script says where they come from.

```bash
python build_fr.py
python build_es.py fetch 8 28      # province codes; slow, the SINAC pages are fetched one by one
python build_es.py parse
python build_de.py
python build_de_cities.py
python build_pl.py
python build_gb.py
python build_nl.py
python build_dk.py
python build_no.py
python build_ch.py
python build_cities.py
python build_map.py
```

Shared inputs, also not in the repository:

| Path | Source |
|---|---|
| `data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp` | [Eurostat GISCO, Local Administrative Units 2021](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units/local-administrative-units) |
| `data/external/ne10m_admin1/` | [Natural Earth 1:10m admin 1](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-1-states-provinces/), used for the land mask and borders |
| `data/external/GHS_POP_E2020_GLOBE_R2023A_4326_30ss_V1_0.tif` | [JRC GHS-POP R2023A, 2020, 30 arc-seconds](https://human-settlement.emergency.copernicus.eu/download.php?ds=pop) |
| `data/external/points_dk_jupiter.parquet` | Active waterworks with GW/SW water type from the [GEUS Jupiter](https://www.geus.dk/produkter-ydelser-og-faciliteter/data-og-kort/national-boringsdatabase-jupiter) WFS |
| `data/raw/de_regionalstatistik/32211-01-02-4_2022.txt` | Transcribed from the Regionaldatenbank page above; the table download needs an account |

## Adding a country or a city

- A country table is a CSV `data/places_<cc>_communes.csv` with the columns above, or a zone GeoPackage
  `data/places_<cc>_zones.gpkg`. Name the file `..._withdrawal_communes.csv` if it gives abstraction by location rather
  than supply, so that supply sources win over it.
- A single city goes in the list in `build_cities.py`: the LAU units it covers, the category, the wording it rests on
  and the URL.

## Licence of the data

Each source keeps its own licence (Licence Ouverte 2.0 for France, CC BY 4.0 for the Danish supply areas, the
statistical offices' terms for Germany, Poland and Norway, and so on). Cite the original source given in `source_url`
when you use a value.
