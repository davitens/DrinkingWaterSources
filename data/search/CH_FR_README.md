# Canton de Fribourg / Kanton Freiburg (CH-FR) — drinking-water source search

Search file: `data/search/CH_FR.csv` · municipality list: `data/search/CH_FR/municipalities.csv` ·
helper scripts in `data/search/CH_FR/`.

Fribourg is the French- and German-speaking canton in western Switzerland (FSO canton number 10, 1,675 km²).
The two main sources are groundwater (springs and wells, dominant) and lake water (Lac de Neuchâtel and
Murtensee in the north, Lac de la Gruyère through the CEFREN plant).

## Where the number of communes comes from

Swiss LAU IDs do not encode the canton, so the list was built by geometry (`CH_FR/build_municipalities.py`):
the official swisstopo canton polygon (layer `ch.swisstopo.swissboundaries3d-kanton-flaeche.fill`, record `FR`)
intersected with the Swiss LAU 2021 units by representative point.

That selection returns **139 units**, of which five are not communes and were dropped:

- `CH9153` Lac de Neuchâtel (FR), `CH9276` Lac de la Gruyère, `CH9295` Murtensee/Lac de Morat (FR) — lake units;
- `CH2391` Staatswald Galm;  — a state forest with no commune (BFS object type `kantonsgebiet`);
- `CH0669` Münchenwiler — a **Bernese** enclave whose representative point falls inside the Fribourg polygon
  (checked with the swisstopo municipality layer, `CH_FR/verify_canton.py`).

**134 communes** remain, total LAU 2021 population 321,831. This is more than the "about 126" announced,
because the Swiss block of the GISCO LAU 2021 layer is older than 2021: it still lists units that have merged
since. Twelve of the 134 no longer exist as separate communes in 2026 and are typed under their historic name
(the map still draws their LAU polygon):

| LAU unit kept | Merged into (2026) |
|---|---|
| Chapelle (Glâne), Ecublens (FR), Auboranges | Rue |
| Montet (Glâne) | Ursy |
| St. Antoni, Alterswil | Tafers |
| Ponthaux | Grolley-Ponthaux |
| Senèdes, Arconciel, Ependes (FR) | Bois-d'Amont |
| Galmiz, Gempenach, Clavaleyres | Murten |
| Ulmiz | Gurmels |
| Cheiry | Surpierre |
| Fétigny, Ménières | Fétigny-Ménières |

`CH_FR/canton_check.csv` holds the swisstopo check for all 139 units; `CH_FR/municipalities.csv` is the
shortlist actually searched.

## Counts

| Status | Rows |
|---|---|
| found | 85 |
| needs check | 2 (Estavayer, Vuisternens-devant-Romont) |
| no source found (47 of them `not searched (time box)`) | 47 |

| Category (found rows) | Rows |
|---|---|
| Groundwater | 75 |
| Surface water | 10 |
| Mixed | 0 |
| Bank filtration | 0 |
| Desalinated seawater | 0 |

| Confidence | Rows |
|---|---|
| high | 58 |
| medium | 7 |
| low (21 found + the 2 `needs check` rows) | 22 |

**Sourced population: 82%** of the file's population (264,116 of 321,831).
The first pass reached 74 rows, the second (2026-12-10, `CH_FR/fill_followup.py`) added 30 rows: the ten
largest communes then open (Düdingen, Châtel-Saint-Denis, Wünnewil-Flamatt, Kerzers, Schmitten,
Granges-Paccot, Plaffeien, Tafers, Bösingen, Le Mouret) and their neighbours served by the same utilities
(St. Antoni, Ried bei Kerzers, Montagny, Ueberstorf, Broc, Siviriez, Giffers, and the GAME, CEFREN and Rue
groups). The third pass (`CH_FR/fill_ch_fr3.py`) added eleven found rows — Attalens, Bossonnens, Granges
(Veveyse), La Verrerie, Le Flon, Saint-Martin, Sâles, Bas-Intyamon, Haut-Intyamon, Treyvaux and Remaufens —
and turned Vuisternens-devant-Romont from `not searched` into a documented `needs check`.

Of the 16 Fribourg communes that already had a trinkwasser.ch value in `data/places_ch_communes.csv`,
`current_category` / `current_value_type` are recorded and the existing value is kept as `current_*`; the row's
own `found_category` is the reading used here (they rest on the same supplier platform, not on a new search).

## Main datasets found

| Dataset | URL | What it gave |
|---|---|---|
| trinkwasser.ch / eaupotable.ch (SVGW/SSIGA supplier platform) | https://trinkwasser.ch/karte · https://www.eaupotable.ch/fr/carte | 47 supply areas with a reading in Fribourg (28 communes), with the supplier's own wording naming the intake ("nappe de Pont du Roc", "Source des Monts", "L'entier de l'eau est fourni par le CEFREN"). Used as the region-wide pass (`CH_FR/trinkwasser_fr.py`). |
| IB-Murten Trinkwasserinformation 2025 (PDF) | https://www.ibmurten.ch/fileadmin/user_upload/ibmurten/PDF-Downloads/Wasser/IB-Murten_Trinkwasserinformation_2025_DE.pdf | Per-village origin for the Murten commune and its parts (Murten 85 % lake, Galmiz 72 % lake, Clavaleyres 60 % groundwater, Gempenach TWB mix). |
| ABV (Association des eaux Broye-Vully) annual report 2025 (PDF) | https://a-b-v.ch/fileadmin/user_upload/abv/Technique/Qualite_de_l_eau/Rapports_annuels/info_qualite_membres_25.pdf | "L'eau distribuée par l'association provient du lac de Neuchâtel" — the bulk supplier of Belmont-Broye, Delley-Portalban, Gletterens, Mont-Vully, Saint-Aubin, Vallon (member list: https://a-b-v.ch/informations/communes-membres). |
| Commune de Marly, qualité de l'eau 2025 (PDF) | https://www.marly.ch/fileadmin/user_upload/marly.ch/Technique/Eau_Assainissement/Infos_offcielles_Eau_Devoir_info_2025.pdf | Explicit percentages: 50.1 % Auge plain aquifer, 27.1 % springs, 17 % Zamachu well, 3 % CEFREN, 2.8 % Tinterin. |
| Commune de Gibloux, information annuelle (PDF) | https://commune-gibloux.ch/fileadmin/user_upload/Documents/Gibloux/WWW/Users/Service_technique/Eau/Qualite_de_l_eau_-_18.2023v_finale_3010_PAE.pdf | "L'eau provient de 12 sources, 4 puits, et 6 stations de pompages". |
| Commune de Mont-Vully, information sur l'eau 2025 | https://mont-vully.ch/services-techniques/eaux/information-sur-leau | 44 % own springs, 56 % ABV water from Lake Neuchâtel. |
| Canton de Fribourg — PSIEau (2025) and SEn pages | https://www.fr.ch/sites/default/files/2025-05/plan-sectoriel-des-infrastructures-d-eau-potable-psieau.pdf · https://www.fr.ch/energie-agriculture-et-environnement/eau/eaux-souterraines | Cantonal context only (see below); annexe A3 (every catchment with its commune and type) is an abstraction list, not a supply source. |
| région-eau.ch — CEFREN / AESO / Régi'EAU 1700 joint site | https://www.region-eau.ch/l--association.php · https://www.region-eau.ch/infos.html | The Centre-Fribourg supplier: CEFREN "assure l'approvisionnement en eau potable pour 10 communes sarinoises et du Haut-Lac" with the Lac de la Gruyère concession at Port-Marly; the page lists the member communes with their populations. Gave Avry, Cottens, Grolley and La Brillaz (utility-level, with the CEFREN reading). |
| CEFREN supply area on eaupotable.ch | https://www.eaupotable.ch/fr/distributeur/1469/cefren/3394/zone-de-distribution | 2025 reading "Eau de source 1% / Eau souterraine 75% / Eau de lac 24% / Achat 76%", plus the member and client lists. The four figures do not sum to 100, so the origin of the bought-in part is not stated. |
| WAGROM "Druckzone Arnen" on eaupotable.ch | https://www.eaupotable.ch/fr/distributeur/844/wagrom-wasserverbund-grosses-moos/725/druckzone-arnen | "Versorgt die Gemeinde Kerzers und den Vertragspartner Ried b. Kerzers mit Trinkwasser", 2022 reading spring 1% / ground 99%. Gave Kerzers and Ried bei Kerzers. |
| GAME (Le Mouret) — Puits de captage | https://game-le-mouret.ch/installations/puits-de-captage/ | The group's single well at Le Mouret (17–36 m deep) feeds the whole network; the commune page names the four members (Bois-d'Amont, Ferpicloz, Le Mouret, Villarsel-sur-Marly). Gave 6 LAU rows. |
| Commune de Rue — qualité de l'eau 2025 (per-sector provenance) | https://rue.ch/wp-content/uploads/2026/09/2025_tableau-qualite-des-eaux-1.pdf | One tableau per sector with distributor and provenance (EauSud Charmey/Grandvillard water tables 100% and 99.6%, Rue/Ursy "eaux de nappe et de source", AIESFE "source"). Gave Rue, Chapelle (Glâne), Ecublens and Auboranges. |
| Communal TBDV Art. 5 sheets (Düdingen, Châtel-Saint-Denis, Wünnewil-Flamatt, Schmitten, Plaffeien, Bösingen, Montagny, Ueberstorf, Broc, Siviriez, Giffers) | see the `source_url` of each row | The yearly consumer information each distributor must publish; the fastest per-commune route, often a PDF or a "Wasser"/"Eau potable" page. |
| **AVGG — Association régionale Veveyse-Glâne-Gruyère, "Qualité de l'eau" 2025** (letter to the member communes, PDF) | https://avgg.ch/wp-content/uploads/bsk-pdf-manager/2026/03/infoqualite-eau_2025.pdf · member list https://avgg.ch/association/ | **The third-pass register.** One provenance table per sector, by producing utility with a share, plus a legend that classes each producer as `Eau de nappe` or `Eau de source`: sector Chapelle/La Verrerie/Le Flon/Rue/Saint-Martin/Sâles/Vuisternens = EauSud (Charmey, Grandvillard) 100%; sector Attalens/Bossonnens/Granges = EauSud 15.93% + Châtel-St-Denis 32.26% + Chardonne (Barussels) 34.75% + Remaufens 17.05%. Typed 7 communes (Attalens, Granges, La Verrerie, Le Flon, Saint-Martin, Sâles and, with its own page, Bossonnens). The same PDF is hosted by the member communes (e.g. https://www.attalens.ch/wp-content/uploads/2026/03/infoqualite_eau_2025_AVGG.pdf, text-extractable) and by Bossonnens (https://www.bossonnens.ch/wp-content/uploads/2026/03/infoqualite_eau_2025_AVGG-002.pdf); all three copies carry the same sector tables. |
| Commune de Treyvaux — "Eau potable, eaux claires et eaux usées" | https://www.treyvaux.ch/Commune/Eau-potable-eaux-claires-et-eaux-usees | Explicit shares: 70% own springs (Burgerwald / La Joux) + 30% GAME groundwater. |
| Commune de Bas-Intyamon — "Service des eaux" | https://bas-intyamon.ch/services-communaux/service-des-eaux | Each village's supplier and origin (own spring for Enney and Estavannens, Grandvillard's spring for Villars-sous-Mont). |
| Commune de Haut-Intyamon — "Information 2025" (PDF) | https://haut-intyamon.ch/wp-content/uploads/bsk-pdf-manager/2026/03/Information_2025.pdf | Main network on the Tsuatsaux spring, backed by the Île well; the Les Allières network is fed by the "eau de Lausanne" pipe. |
| Commune de Bossonnens — "Gestion des eaux" | https://www.bossonnens.ch/gestion-des-eaux/ | Names the well: Pont du Roc (Charmey) in the water table, then the Dally reservoir at Vuadens. |
| Commune de Remaufens — "Service des eaux" | https://remaufens.ch/service-des-eaux/ | Four catchments at Petit Mology (~455,000 m³/yr), pumping well for emergencies only. |
| ARRIBRU — page on the Cheyres-Châbles site | https://www.cheyres-chables.ch/arribru | Member communes (Cheyres-Châbles, Estavayer, Lully, Rovray, Yvonand) and the statutes; **no origin and no shares**. |

## Cantonal and regional figures (README only, never in a row)

- Canton of Fribourg, indicator "Eaux": **"75 % de l'eau potable consommée dans le canton de Fribourg provient
  des eaux souterraines"** (75% of the drinking water consumed in the canton comes from groundwater)
  — https://www.fr.ch/energie-agriculture-et-environnement/environnement/etat-de-lenvironnement-indicateurs/eaux-indicateurs
- PSIEau 2025, planning region Nord (Murtensee/Seeland): 83% of production from strategic **lake** intakes,
  7% important intakes, 10% other; region Sud (Gruyère): 3 strategic groundwater intakes. The canton counts
  ~150 public distributors, 15 strategic intakes (two thirds of the canton's drinking water).
- CEFREN (18 member communes) treats **Sarine water from Lac de la Gruyère** at Port-Marly, 60,000 l/min
  concession; its 2025 reading is 1% spring, 75% groundwater, 24% lake water.
- EauSud SA supplies "more than 46 communes of southern Fribourg" from the Pont du Roc (Charmey) and
  Fin de la Porta (Grandvillard) **groundwater** catchments (https://www.eausud.ch/fourniture-d-eau/qualite-de-leau/).

## What was not searched

47 communes are `no source found` with notes `not searched (time box)`, all of them below about 2,600
inhabitants. The largest that were tried and could not be read are:

| Commune | Population | Why it is still open |
|---|---|---|
| Val-de-Charmey | 2,538 | the commune's "Eau potable" service page describes the service but names no intake; the EauSud Pont du Roc (Charmey) water table is an abstraction, not a supply statement |
| Vuadens | 2,435 | the "Eau potable" page publishes only an image of the 2025 analysis, no provenance line (the Bossonnens page names the Dally reservoir *at* Vuadens, which is a storage site, not this commune's supply) |
| Cheyres-Châbles | 2,317 | Cheyres = own springs + ARRIBRU, Châbles = ARRIBRU + one spring; the ARRIBRU publishes no origin and the page gives no volume per part |
| Villaz | 2,303 | no commune site found (villaz.ch is the Valais namesake; villaz-fr.ch and commune-villaz.ch do not resolve) |
| Gruyères | 2,212 | no water page in the 94-URL sitemap; only services and regulations |
| Cugy (FR) | 1,767 | its water comes from "le réseau du GRAC" and GRAC's own PDF is image-only |
| La Roche | 1,744 | "Service des eaux" page opened, no origin statement |
| … and 40 smaller communes | | see the CSV, `notes = not searched (time box)` |

Also not usable as a per-commune source: the cantonal **AquaFri** cadastre (infrastructure GIS, no public
origin data), the **PSIEau** annexes (A2.2 = deficit/surplus maps, A3 = catchments without served areas), the
cantonal **captages stratégiques** table (abstraction, not supply), **SVGW Wasserstatistik** (member login),
the **AVGG** site's map of "communes clientes" (a picture, no share), the **ARRIBRU** statutes (members only,
no origin) and the two communes whose site is not reachable or does not exist (Vuisternens-devant-Romont
answers only through the `r.jina.ai` proxy; Villaz has no site).

## Reuse terms

Recorded in `data/search/CH/reuse.csv` (see the CH README of the country files for the format).

| reuse | found rows in CH_FR.csv |
|---|---|
| not allowed | 28 |
| not stated | 27 |
| not checked | 30 |

`not allowed` sources: **trinkwasser.ch / eaupotable.ch (SVGW)** — "all further rights are reserved" — the
**communal Impressums** of Düdingen, Schmitten, Bösingen, Ueberstorf, Montagny and Rue ("written consent must
be obtained before any reproduction" / "Tous droits réservés"), plus **IB-Murten** and **ABV**. `not stated`:
the commune pages and PDFs of Marly, Mont-Vully, Gibloux, Broc, Châtel-Saint-Denis, Granges-Paccot, Siviriez,
Giffers, Plaffeien, Wünnewil-Flamatt, GAME, and the third-pass sources (the **AVGG** letter and the pages of
Bossonnens, Bas-Intyamon, Haut-Intyamon, Remaufens, Treyvaux and Vuisternens-devant-Romont), none of which
carry a licence. `not checked`: the older trinkwasser.ch-area rows of other cantons that were never reviewed.
Nothing here was dropped because of its terms; the maintainer decides what is published.

## Merge warnings

- **134 rows, not ~126.** The extra rows are the LAU units merged since the LAU 2021 snapshot (table above).
  They are real polygons on the map; if the maintainer prefers only current communes, drop those twelve LAU
  ids and their populations (about 12,000 people).
- **21 rows are `confidence = low`**: the 20 found rows of which 18 are utility-level ("utility-level" in
  `notes`): the five ABV communes, the three TWB communes (Gurmels, Kleinbösingen, Ulmiz), Muntelier and
  Meyriez (IB-Murten area mix), Riaz and Ponthaux (water bought in from EauSud / SINEF), Mont-Vully (56% of its
  volume from the ABV, but the statement is the commune's own), Kerzers and Ried bei Kerzers (WAGROM reading),
  Avry, Cottens, Grolley and La Brillaz (CEFREN membership), and Granges-Paccot (own spring ≈50% + CEFREN). The
  remaining low rows are the two `needs check` communes (Estavayer, Vuisternens-devant-Romont).
- **The CEFREN rows (Avry, Cottens, Grolley, La Brillaz) and Kerzers/Ried are the weakest new rows.** The CEFREN
  reading mixes 75% groundwater and 24% lake water with 76% bought-in volume of unstated origin; Kerzers' 99%
  is a 2022 WAGROM reading. All are `confidence=low` and say "utility-level" in `notes`.
- **The AVGG rows are producer shares, not a measured groundwater percentage.** For Attalens and Granges the
  letter gives four producing utilities (15.93% / 32.26% / 34.75% / 17.05%) and a legend that classes each of
  them as water-table or spring water, so the category is groundwater by the legend rather than by one stated
  groundwater figure: both rows are `confidence=medium`. The other five AVGG communes are in a sector stated as
  100% EauSud (water table) and are `confidence=high`.
- **Two `needs check` rows**: Estavayer — four zones (town/GRAC on 100% lake water, three hamlet zones on
  springs or ARRIBRU mix) with no volume per zone, so no kind reaches 50% of the commune; Vuisternens-devant-
  Romont — the commune's own network (4 villages) has no published origin while the AVGG serves the other five
  villages with 100% water-table water, and no volume per part is given.
- **No `Mixed` rows** and no `Bank filtration` / `Desalinated seawater` rows.
- **Water bodies** are named for all 10 surface-water rows (Murtensee ×4, Lac de Neuchâtel ×6); no coordinates
  were found in the sources, so the coordinate columns are empty.
- Rows from the supplier platform start with `region-wide: trinkwasser.ch …` in `notes` (the map hatches them).
- The 16 communes that already had a trinkwasser.ch value keep it in `current_category` / `current_value_type`
  (`original`); no existing file was modified.
- Population comes from GISCO LAU 2021 (`POP_2021`), as in the other Swiss region files.

## Method / reproducibility

```bash
python data/search/CH_FR/build_municipalities.py   # canton polygon × LAU 2021 → 134 communes
python data/search/CH_FR/verify_canton.py          # swisstopo check of every unit (canton, mergers)
python data/search/CH_FR/trinkwasser_fr.py         # 47 supply areas in Fribourg, URLs opened and checked
python data/search/CH_FR/build_csv.py              # CH_FR.csv
python data/search/CH_FR/fill_followup.py          # second pass: 30 rows (largest communes + utility groups)
python data/search/CH_FR/fill_ch_fr3.py            # third pass: 11 found + 1 needs check (AVGG and commune pages)
python data/search/validate_countries.py --require-leads CH_FR
```

Several commune sites (duedingen.ch, schmitten.ch, plaffeien.ch, boesingen.ch, tafers.ch and others) do
not answer this machine's non-Swiss address directly; those pages were read through the `r.jina.ai` text proxy and
the URLs in the CSV are the original pages. Every row's page was opened and the quoted wording checked.

No downloaded PDF or page is committed: the raw trinkwasser.ch dump is read from the main checkout's
`data/raw/ch_trinkwasser/karte.html`, the canton polygon comes from the geo.admin.ch API, and the PDFs are
fetched into `/tmp` only. Their URLs are in this README and in the CSV.
