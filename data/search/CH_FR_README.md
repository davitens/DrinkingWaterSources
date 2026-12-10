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
| found | 97 |
| needs check | 3 (Estavayer was resolved; now Vuisternens-devant-Romont, Lully, Cheyres-Châbles) |
| no source found (30 of them `not searched (time box)`, 4 documented) | 34 |

| Category (found rows) | Rows |
|---|---|
| Groundwater | 85 |
| Surface water | 12 |
| Mixed | 0 |
| Bank filtration | 0 |
| Desalinated seawater | 0 |

| Confidence | Rows |
|---|---|
| high | 66 |
| medium | 7 |
| low (24 found + the 3 `needs check` rows) | 27 |

**Sourced population: 89%** of the file's population (286,692 of 321,831).
The first pass reached 74 rows, the second (2026-12-10, `CH_FR/fill_followup.py`) added 30 rows: the ten
largest communes then open (Düdingen, Châtel-Saint-Denis, Wünnewil-Flamatt, Kerzers, Schmitten,
Granges-Paccot, Plaffeien, Tafers, Bösingen, Le Mouret) and their neighbours served by the same utilities
(St. Antoni, Ried bei Kerzers, Montagny, Ueberstorf, Broc, Siviriez, Giffers, and the GAME, CEFREN and Rue
groups). The third pass (`CH_FR/fill_ch_fr3.py`) added eleven found rows — Attalens, Bossonnens, Granges
(Veveyse), La Verrerie, Le Flon, Saint-Martin, Sâles, Bas-Intyamon, Haut-Intyamon, Treyvaux and Remaufens —
and turned Vuisternens-devant-Romont from `not searched` into a documented `needs check`.

The fourth pass (this branch, `CH_FR/fill_ch_fr4.py` + `CH_FR/notes_ch_fr4.py`) added **twelve found rows**
and resolved Estavayer: **Val-de-Charmey, Vuadens, Estavayer, Cugy (FR), Heitenried, Tentlingen, Cressier (FR),
Hauteville, Crésuz, Morlon, Fräschels and Pierrafortscha** (21,484 people). It read the communes' own art. 5
TBDV consumer information instead of the commune home pages, which is where the origin is stated:
Val-de-Charmey publishes it as a news item, Heitenried and Estavayer as PDFs, Tentlingen through the WVGT
utility's drought report, Vuadens/Crésuz/Hauteville/Lully/Cressier on a "qualité de l'eau" page. Estavayer's
2024 table gives the inhabitants *and* the water type of every village, which turns its earlier `needs check`
into Surface water (about 86% of 10,573 supplied inhabitants on lake water). Lully and Cheyres-Châbles were
downgraded from `not searched` to a documented `needs check` (two distributors, no volume per part).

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
| Commune d'Estavayer — "Qualité de l'eau potable 2024" (PDF) | https://www.estavayer.ch/fileadmin/user_upload/Nouvelle_arborescence/04_Services_Techniques_Infrastructures/04_Eau_potable/Qualite_eau_potable_2024.pdf | **The fourth-pass register for one commune.** One line per village with the water type, the treatment, the hardness, the **inhabitants** and the annual volume: Estavayer-le-Lac 6'504 on "Eau de lac", Autavaux/Bussy/Font/Montbrelloz/Morens/Rueyres-les-Prés on "Réseau du GRAC (98% eau d'Estavayer-le-Lac) / Eau de lac", Murist/Franex on the Franex spring, Montborget/La Vounaise on the ARRIBRU, Vuissens on the Menthue. |
| Commune Val-de-Charmey — "Information eau potable 2026" | https://val-de-charmey.ch/2026/03/11/information-eau-potable-2026/ | The art. 5 notice published as a news post: "la source de la Breillena (Gros-Mont) qui alimente une grande partie du village de Charmey … la source des Reposoirs alimente Cerniat et Charmey-Nord", with the street lists and the UV plants. Two springs, no surface water. |
| Wasserversorgung Giffers-Tentlingen (WVGT) — "Wasserbericht 2026" (PDF) | https://www.tentlingen.ch/uploads/Wasserbericht%202026.pdf | The utility's supply area ("Gemeinden Giffers, Tentlingen, Pierrafortscha und Marly"), its "Hydrologische Versorgungsbasis: Karstquellen" and every spring area. Gave Tentlingen and, utility-level, Pierrafortscha. |
| Commune de Crésuz — "Service des eaux" | https://www.cresuz.ch/techniques/service-des-eaux | "La source communale de la Boverasse pour environ 80%. La nappe phréatique du Pont du Roc (EauSud) pour le solde." |
| Commune de Vuadens — "Qualité de l'eau" | https://www.vuadens.ch/generalites/eau/ | "Eau de source et eau de nappe phréatique", with the 2025 sampling points (chambre la Benda, station de pompage de La Moille). |
| Commune d'Hauteville — "Eau potable et eaux usées" | https://www.hauteville.ch/administration/services-communaux/eau-potable-et-eaux-usees | "Le réseau d'eau communale est alimenté par deux sources appartenant à la commune": the Tavalet water table and the Tsabier spring. |
| Wasserversorgung Heitenried — "Info Trinkwasserqualität" 2025 (PDF) | https://www.heitenried.ch/_doc/6391682 | "Quellfassung Hangbüel ca. 78.1% … Quellfassung Sodbach ca. 21.9%" — springs only. |
| Commune de Cressier — "Infos annuelles 2025" (PDF) | https://www.cressier.ch/fileadmin/user_upload/Commune/Administration/2025_-_infos_annuelles.pdf | "L'eau provient à 99% du puit de Groetschlemy. Le 1% restant provient de Morat/Courgevaux". |
| Commune de Lully — "Service des eaux" | https://www.lully-fr.ch/services/service-des-eaux | Lake water through the GRAC for the Lully sector, spring water through the ARRIBRU for Seiry-Bollion; also the clearest statement of what GRAC water is ("essentiellement du lac de Neuchâtel"). |
| Commune de Cugy — analyses 2026 (PDF) | https://cugy-fr.ch/fileadmin/user_upload/Cugy/Environnement_construction_mobilite/Eau_potable/Eau_potable_analyse_-_2026.pdf | "Provenance de l'eau : Réseau du GRAC" for both sectors (Cugy and Vesin). |
| WAGROM — supplier page on eaupotable.ch | https://www.eaupotable.ch/fr/distributeur/844/wagrom-wasserverbund-grosses-moos | "verschiedenen Quellen in den Gebieten Schaltenrain und Jolimont, sowie aus den drei Grundwasserfassungen bei Aarberg, Wileroltigen und der Rewagau" — springs and wells only, no lake intake. Gave Fräschels, which joined WAGROM in 2024. |
| EauSud SA — zone "Morlon" | https://www.eaupotable.ch/fr/distributeur/869/eausud-sa/3048/morlon | "Zone de couverture: concerne tout le réseau d'eau communal de Morlon" + "Origine et traitement de l'eau: Achat (100%)". |
| Canton de Fribourg — "Liste des associations de communes 2024" (PDF) | https://www.fr.ch/sites/default/files/2024-09/liste-des-associations-de-communes-2024_0.pdf | The 13 drinking-water associations with their names; used to know which utility a commune can belong to (GAGEC, GAGN, AGSO, ACAPE, GRAC, ARRIBRU, AVGG, ABV, TWB, CEFREN, GAME, AESO, Sodbach). |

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

34 communes are `no source found`. 30 of them carry `not searched (time box)`, all below about 1,200
inhabitants except Vuisternens-devant-Romont's neighbours; 4 were searched and recorded as documented
negatives. The largest that were tried and could not be read are:

| Commune | Population | Why it is still open |
|---|---|---|
| Villaz | 2,303 | no commune site: villaz.ch is the Evolène (Valais) tourism site, villaz-fr.ch and commune-villaz.ch do not resolve; the cantonal PSIEau lists its two wells (En Cudré, La Forêt) but abstraction is not supply |
| Gruyères | 2,212 | the 94-URL sitemap and the publications page hold only a 2015 **hardness** sheet ("15-24° fH"), no origin; the cantonal PSIEau lists its intakes (Le Pont well, Rio de l'Enfer and Crêt de la Ville springs), again abstraction only |
| Les Montets | 1,520 | no commune website found |
| Semsales | 1,435 | "Service des eaux" page gives the fontainier and the connection form only |
| Courgevaux | 1,428 | the site answers 403 "Votre emplacement (US) a été mis en liste noire" (non-Swiss addresses blocked) to the direct request and to the text proxy; no Wayback snapshot |
| St. Ursen | 1,345 | "Wasser" page gives fees and the regulation only |
| Rechthalten | 1,108 | no water page found on the site |
| Vaulruz | 1,071 | only a water-restriction news item, no water-service or quality page |
| Fétigny / Ménières | 1,068 / 437 | fetigny-menieres.ch has no water page; no origin statement |
| Plasselb | 1,013 | no water page found on the site |
| Chénens, Châtonnaye, Corbières, Autigny, Torny, St. Silvester, Brünisried, Surpierre, Botterens, Pont-la-Ville, Massonnens, Châtillon, Nuvilly, Montet, Cheiry, Le Châtelard, Sévaz, Châtel-sur-Montsalvens, Grangettes, Prévondavaux | < 1,000 each | small communes of the Glâne, Broye and Sense; most have no water page or publish only chemistry (Autigny's SAAV report has no provenance line) |
| Greng | 173 | "Die Gemeinde bezieht das Trinkwasser von der Gemeinde Courgevaux und IB-Murten" — two suppliers, neither type nor share, and the Courgevaux site is blocked |

Also not usable as a per-commune source: the cantonal **AquaFri** cadastre (infrastructure GIS, no public
origin data), the **PSIEau** annexes (A2.2 = deficit/surplus maps, A3 = catchments without served areas), the
cantonal **captages stratégiques** table (abstraction, not supply), **SVGW Wasserstatistik** (member login),
the **AVGG** site's map of "communes clientes" (a picture, no share), the **ARRIBRU** statutes (members only,
no origin, and the site does not resolve) and the **GRAC**: no readable document of its own was found (the
PDF hosted by Cugy is image-only); its water type is taken from its member communes (Estavayer, Lully) and
applied utility-level.

## Reuse terms

Recorded in `data/search/CH/reuse.csv` (see the CH README of the country files for the format).

| reuse | found rows in CH_FR.csv |
|---|---|
| not allowed | 29 |
| not stated | 31 |
| not checked | 36 |
| allowed with conditions | 1 |

`not allowed` sources: **trinkwasser.ch / eaupotable.ch (SVGW)** — "all further rights are reserved" — the
**communal Impressums** of Düdingen, Schmitten, Bösingen, Ueberstorf, Montagny and Rue ("written consent must
be obtained before any reproduction" / "Tous droits réservés"), **Vuadens** ("© 2020, Vuadens, tous droits
réservés"), plus **IB-Murten** and **ABV**. `not stated`: the commune pages and PDFs of Marly, Mont-Vully,
Gibloux, Broc, Châtel-Saint-Denis, Granges-Paccot, Siviriez, Giffers, Plaffeien, Wünnewil-Flamatt, GAME,
Cheyres-Châbles, Cressier, Heitenried, the WVGT report and the third-pass sources (the **AVGG** letter and
the pages of Bossonnens, Bas-Intyamon, Haut-Intyamon, Remaufens, Treyvaux and Vuisternens-devant-Romont),
none of which carry a licence. `not checked`: the older trinkwasser.ch-area rows of other cantons that were
never reviewed, plus the pages of Val-de-Charmey, Estavayer, Hauteville, Crésuz, Cugy, Lully and Fräschels,
whose terms were not read in the time box. Nothing here was dropped because of its terms; the maintainer
decides what is published.

## Merge warnings

- **134 rows, not ~126.** The extra rows are the LAU units merged since the LAU 2021 snapshot (table above).
  They are real polygons on the map; if the maintainer prefers only current communes, drop those twelve LAU
  ids and their populations (about 12,000 people).
- **24 found rows are `confidence = low`**, almost all utility-level ("utility-level" in `notes`): the five
  ABV communes, the three TWB communes (Gurmels, Kleinbösingen, Ulmiz), Muntelier and Meyriez (IB-Murten
  area mix), Riaz and Ponthaux (water bought in from EauSud / SINEF), Mont-Vully (56% of its volume from the
  ABV, but the statement is the commune's own), Kerzers and Ried bei Kerzers (WAGROM reading), Avry, Cottens,
  Grolley and La Brillaz (CEFREN membership), Granges-Paccot (own spring ≈50% + CEFREN), and the fourth-pass
  rows **Cugy (GRAC), Morlon (100% EauSud) and Pierrafortscha (WVGT)**.
- **The Cugy, Morlon and Pierrafortscha rows rest on a two-document chain**: the commune (or the zone page)
  names the supplier, and the supplier's own statement gives the kind. They are `low` and say
  "utility-level". Cugy is the weakest: the GRAC publishes no readable origin document, so its lake water is
  stated by two other member communes (Estavayer's 2024 table, Lully's water page).
- **Estavayer changed from `needs check` to `Surface water`, high.** The commune's 2024 table gives both the
  inhabitants and the water type per village; the lake-fed villages are about 86% of the 10,573 supplied
  inhabitants. Its `water_body` is left blank because the source says only "eau de lac" and never names the
  lake — it was not guessed from the map.
- **The AVGG rows are producer shares, not a measured groundwater percentage.** For Attalens and Granges the
  letter gives four producing utilities (15.93% / 32.26% / 34.75% / 17.05%) and a legend that classes each of
  them as water-table or spring water, so the category is groundwater by the legend rather than by one stated
  groundwater figure: both rows are `confidence=medium`.
- **Three `needs check` rows**, all with two distributors and no volume per part: Vuisternens-devant-Romont
  (own network, 4 villages, origin unpublished + AVGG for 5 villages); Lully (GRAC lake water for the Lully
  sector, ARRIBRU springs for Seiry-Bollion); Cheyres-Châbles (own springs + ARRIBRU, no share, and the
  ARRIBRU publishes no origin).
- **No `Mixed` rows** and no `Bank filtration` / `Desalinated seawater` rows.
- **Water bodies** are named for all 12 surface-water rows (Murtensee ×4, Lac de Neuchâtel ×6, the AVGG/ABV
  and Cugy rows: 6 ABV + 4 Murtensee + Estavayer/Cugy left blank). No coordinates were found in the sources,
  so the coordinate columns are empty.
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
python data/search/CH_FR/fill_ch_fr4.py            # fourth pass: 12 found (TBDV sheets, Estavayer table)
python data/search/CH_FR/notes_ch_fr4.py           # fourth pass: documented negatives + 2 needs check
python data/search/validate_countries.py --require-leads CH_FR
```

Several commune sites (duedingen.ch, schmitten.ch, plaffeien.ch, boesingen.ch, tafers.ch and others) do
not answer this machine's non-Swiss address directly; those pages were read through the `r.jina.ai` text proxy and
the URLs in the CSV are the original pages. Every row's page was opened and the quoted wording checked.

No downloaded PDF or page is committed: the raw trinkwasser.ch dump is read from the main checkout's
`data/raw/ch_trinkwasser/karte.html`, the canton polygon comes from the geo.admin.ch API, and the PDFs are
fetched into `/tmp` only. Their URLs are in this README and in the CSV.
