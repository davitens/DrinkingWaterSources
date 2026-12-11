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
| found | 117 |
| needs check | 1 (Ménières) |
| no source found (5 of them `not searched (time box)`, 11 documented) | 16 |

| Category (found rows) | Rows |
|---|---|
| Groundwater | 104 |
| Surface water | 13 |
| Mixed | 0 |
| Bank filtration | 0 |
| Desalinated seawater | 0 |

| Confidence | Rows |
|---|---|
| high | 74 |
| medium | 11 |
| low (32 found + the 1 `needs check` row) | 33 |

**Sourced population: 95.7%** of the file's population (308,131 of 321,831).
The first pass reached 74 rows, the second (2026-12-10, `CH_FR/fill_followup.py`) added 30 rows: the ten
largest communes then open (Düdingen, Châtel-Saint-Denis, Wünnewil-Flamatt, Kerzers, Schmitten,
Granges-Paccot, Plaffeien, Tafers, Bösingen, Le Mouret) and their neighbours served by the same utilities
(St. Antoni, Ried bei Kerzers, Montagny, Ueberstorf, Broc, Siviriez, Giffers, and the GAME, CEFREN and Rue
groups). The third pass (`CH_FR/fill_ch_fr3.py`) added eleven found rows — Attalens, Bossonnens, Granges
(Veveyse), La Verrerie, Le Flon, Saint-Martin, Sâles, Bas-Intyamon, Haut-Intyamon, Treyvaux and Remaufens —
and turned Vuisternens-devant-Romont from `not searched` into a documented `needs check`.

The fourth pass (2026-12-10, `CH_FR/fill_ch_fr4.py` + `CH_FR/notes_ch_fr4.py`) added **twelve found rows**
and resolved Estavayer: **Val-de-Charmey, Vuadens, Estavayer, Cugy (FR), Heitenried, Tentlingen, Cressier (FR),
Hauteville, Crésuz, Morlon, Fräschels and Pierrafortscha** (21,484 people). It read the communes' own art. 5
TBDV consumer information instead of the commune home pages, which is where the origin is stated:
Val-de-Charmey publishes it as a news item, Heitenried and Estavayer as PDFs, Tentlingen through the WVGT
utility's drought report, Vuadens/Crésuz/Hauteville/Lully/Cressier on a "qualité de l'eau" page. Estavayer's
2024 table gives the inhabitants *and* the water type of every village, which turns its earlier `needs check`
into Surface water (about 86% of 10,573 supplied inhabitants on lake water). Lully and Cheyres-Châbles were
downgraded from `not searched` to a documented `needs check` (two distributors, no volume per part).

The fifth pass (2026-12-10, `CH_FR/fill_ch_fr5.py`) added **17 found rows**, resolved two of the three
`needs check` rows and turned one open commune into a documented `needs check`: **Villaz, Courgevaux,
Cheyres-Châbles, Vuisternens-devant-Romont, Mézières (FR), Torny, St. Silvester, Châtonnaye, Brünisried,
Botterens, Pont-la-Ville, Massonnens, Nuvilly, Le Châtelard, Sévaz, Grangettes and La Roche** (17,673
people), with Les Montets moved from `not searched` to `needs check`. It started from the canton's **Annuaire
des communes**, whose export table gives the official website of every commune (this is how Villaz —
`communevillaz.ch`, not the Valais `villaz.ch` — and Les Montets — `les-montets.ch` — were finally found),
then read the water associations' own consumer information: the **GAGN** statutes and 2025 letter for
Villaz/Torny/Châtonnaye, the **GAGEC** pages in Vuisternens' 2024 bulletin for Massonnens/Grangettes/Le
Châtelard/Mézières, the **ARRIBRU** type corroborated by Nuvilly and Estavayer for Cheyres-Châbles, and the
communes' art. 5 sheets for the rest (Pont-la-Ville, Botterens, Nuvilly, Sévaz, Courgevaux, St. Silvester,
Brünisried). For communes whose sites block non-Swiss addresses the route was an **Internet Archive**
snapshot or the `r.jina.ai` text proxy, and every note says which.

The sixth pass (2026-12-11, `CH_FR/fill_ch_fr6.py`) **resolved both remaining `needs check` rows** and typed
Fétigny: **Lully, Les Montets and Fétigny** (3,766 people). Lully and Les Montets were settled with the
communes' own *population per sector*, which is what the earlier passes lacked: Lully's art. 5 report (2024)
gives the GRAC lake water to the village of Lully and the ARRIBRU springs to Seiry and Bollion, and the
commune's village figures (Lully infos no 38, June 2026: 571 / 403 / 241) make the spring villages a 53%
majority; Les Montets' 2026 art. 5 PDF gives spring water to Aumont, Granges-de-Vesin and Montet and Lake
Neuchâtel water to Frasses, and the commune's village pages (Sept. 2022: 536 / 274 / 587 / 203) make spring
water 87%. Fétigny became possible because the merged commune **Fétigny-Ménières** publishes an "Eau" page
naming each village's supplier: Fétigny buys from **Payerne**, whose own art. 5 table is 29% spring + 71%
water-table water (100% groundwater). The same page names **CREB** as Ménières' supplier, but neither the
commune nor the CREB gives a type or share, so Ménières moved from `no source found` to `needs check`.
The six communes of the canton's water-association list and the postcode search of eaupotable.ch were
checked first and confirmed that no association or SVGW zone covers the communes still open.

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
| **Canton de Fribourg — Annuaire des communes, export des entités** | https://www.fr.ch/etat-et-droit/communes/reglements-annuaire-et-infoscom-pour-les-collectivites-publiques/annuaire-des-communes · https://www.fr.ch/diaf/scom/app/acom_entites/OTk5OTk5LTg0ODEyMzkyNA | **The index that unlocked Villaz and Les Montets.** One official table of all 134 communes with address, e-mail and website; gave `communevillaz.ch` (the previous passes had tried and failed with villaz.ch, the Valais namesake) and `les-montets.ch` (previously tried as lesmontets.ch). |
| **GAGN — statuts 2021 + information qualité de l'eau 2025** | https://www.chatonnaye.ch/_iserv/dlfiles/dl.php?ddl=gagn-statuts-signes-202107011.pdf · https://www.communevillaz.ch/_doc/6894553 | **The Glâne-Nord register.** The statutes name the members (Châtonnaye, Torny, Villaz) and the 2021 takeover of « la totalité des réseaux communaux »; the 2025 consumer information lists four spring catchments (La Côte, Rialet, Les Noutes, La Praly) and two wells (Au Bois, En Cudré), the Torny well being fire-defence only. Gave Villaz (high), Torny and Châtonnaye (utility-level). |
| **GAGEC — consumer information in the Vuisternens-devant-Romont bulletin, mai 2024** | https://vuisternens.ch/fileadmin/user_upload/public/Administration__autorites_et_informatique/Assemblees_communales/Bulletins_communaux/Vuisternens_Bulletin_Mai_2024_.pdf | **The Glâne-Sud-Ouest register.** « GAGEC (Grangettes, Le Châtelard, Massonnens, Mézières, secteur de Berlens, Vuisternens-devant-Romont, secteurs de Estévenens et La Neirigue) … L'eau de notre réseau provient de la source du Mausson, sise sur la commune de Grangettes ». Also gives Vuisternens' own La Berleire spring and the AVGG/EauSud shares. Gave Massonnens, Grangettes, Le Châtelard and Vuisternens-devant-Romont. |
| **Commune de Pont-la-Ville — "Information sur l'eau potable 2026" (PDF)** | https://www.pont-la-ville.ch/v2/index.php/download_file/force/868e260c-4331-4d8c-a06f-15f79451f628/310 · page https://www.pont-la-ville.ch/v2/index.php/service-technique/gestion-de-leau | Explicit shares: « Environ 62% par la commune de La Roche : Eau de source • Environ 38 % par l'ACAPE : Eau de nappe » (86/14 in the 2025 sheet). Gave Pont-la-Ville (high) and, utility-level, La Roche. |
| **Commune de Botterens — "Eau potable"** | https://www.botterens.ch/vivre/eau-potable/ | « L'eau potable distribuée dans la commune provient de la source des Baumes à Villarbeney et des captages d'EauSud du Pont de Roc et de Grandvillard. » Gave Botterens. |
| **Commune de Nuvilly — "Eau"** | https://nuvilly.ch/construction-environnement/eau | « L'eau de Nuvilly provient essentiellement du captage de Nuvilly (eau de source), du captage des Montets (eau de source) et de l'Arribru (eau de source). » Gave Nuvilly, and the ARRIBRU's water type used for Cheyres-Châbles. |
| **Gemeinde St. Silvester — "Wasserversorgung"** | http://www.stsilvester.ch/wasserversorgung.html | « Beim Trinkwasser unserer Gemeinde handelt es sich um Grundwasser. » Gave St. Silvester. |
| **Gemeinde Brünisried — "Trinkwasser"** | https://www.bruenisried.ch/trinkwasser.php | Lower zone: « zwei Quellen bei der Hohlmatt und einer Quelle im Tromoos »; upper zone: « durch Einspeisung der Gemeinde Plaffeien ». Gave Brünisried. |
| **Commune de Courgevaux — "Eau potable" (2025)** | https://courgevaux.ch/index.php/fr/les-themes/eau-potable-eau-usee/eau-potable | « Provenance de l'eau : Eau de source » (sample 25-FR-32331, 10.09.2025). The site blocks non-Swiss addresses; read from the Wayback Machine snapshot of 9 Nov 2025. Gave Courgevaux. |
| **Commune de Sévaz — "Eau potable" / Commune des Montets — "Eau potable"** | https://sevaz.ch/contact/eau-potable · https://les-montets.ch/constructions-environnement/eau-potable | Sévaz is supplied « via le réseau du GRAC » (lake water, utility-level). Les Montets states the type per sector — spring for Aumont/Granges-de-Vesin/Montet, Lake Neuchâtel for Frasses — and was resolved in the sixth pass with the commune's own village populations (see the row below). |
| **Internet Archive — Wayback CDX and snapshots** | http://web.archive.org/cdx/search/cdx | The route for commune sites that answer 403/connection reset to non-Swiss addresses (Courgevaux, Brünisried, Villaz, Gruyères…). Also the only readable copy of some communal PDFs. Every row filled this way names the snapshot in its notes. |
| **AESO — "Devoir d'information" 2025 (PDF, hosted by Neyruz)** | http://www.neyruz.ch/fileadmin/neyruz/Administrations_et_services/pdf/Devoir_d_information_2025_-_AESO.pdf | Per-member provenance table (Avry, La Brillaz, Prez/Noréaz/Prez-vers-Noréaz/Corserey, Cottens, Neyruz) with nappe/source/eau de surface shares and the AESO resources. A better source than the CEFREN membership of five earlier rows; **not applied here** because existing found rows must be preserved — a later correction pass can use it. |
| **Commune de Lully — "Service des eaux" + "Rapport annuel d'analyses d'eau potable 2024"** | https://www.lully-fr.ch/services/service-des-eaux · https://www.lully-fr.ch/fileadmin/user_upload/public/service_technique/service_des_eaux/documents/Eau-rapport_2024_Commune_de_Lully.pdf | **The sixth-pass register for Lully.** The art. 5 report states it village by village: « Pour le village de Lully, l'eau provient du GRAC. Pour les villages de Seiry et Bollion, l'eau provient l'ARRIBRU »; the web page adds the types (GRAC « essentiellement du lac de Neuchâtel », ARRIBRU « les sources de la région »). With the commune's village figures (Lully infos no 38: 571 / 403 / 241) the spring villages are 53% of the inhabitants. |
| **Commune des Montets — "Qualité de l'eau potable en 2026" (PDF)** | https://les-montets.ch/fileadmin/user_upload/documents/administration/PDF/Qualite_de_l_eau_2026.pdf | The art. 5 table per sector: « Eau de source » for Aumont, Granges-de-Vesin and Montet, « Eau du lac de Neuchâtel » for Frasses. The commune's village pages give the inhabitants of each (Aumont 536, Montet 587, Granges-de-Vesin 274, Frasses 203, Sept. 2022), so spring water is 87%. |
| **Commune de Fétigny-Ménières — "Services communaux", Eau** | https://fetigny-menieres.ch/administration-services/administration-services-services-communaux/ | Names each village's supplier: « L'eau consommée à Fétigny est achetée à la commune de Payerne » and « L'eau consommée à Ménières est achetée à l'Association intercommunale des réseaux d'eau de la rive droite de la Broye (CREB) ». Gave Fétigny (with Payerne's page) and put Ménières in `needs check`. |
| **Ville de Payerne — "Information sur votre eau de consommation"** | https://www.payerne.ch/infrastructures/information-sur-votre-eau-de-consommation | The 2025 provenance table: « Eau de source » 29% (divers captages) + « Eau de nappe » 71% (Corcelles, La Vernaz) = 100% groundwater. Payerne's 2017 Trait d'Union names « 9'674 (Payerne) + 975 (Fétigny) » inhabitants supplied. Typed Fétigny, utility-level. |
| **Canton de Fribourg — Liste des associations de communes 2024 (PDF)** | https://www.fr.ch/sites/default/files/2024-09/liste-des-associations-de-communes-2024_0.pdf | The canton's 13 drinking-water associations (A7101 CEFREN … A7113 TWB). Confirms that the communes still open run their own communal networks and belong to no water association. |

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

16 communes are `no source found`. 5 of them carry `not searched (time box)` and 11 were searched and
recorded as documented negatives. One more is `needs check` (Ménières). The largest that were
tried and could not be read are:

| Commune | Population | Why it is still open |
|---|---|---|
| Gruyères | 2,212 | the 94-URL sitemap and the publications page hold only a 2015 **hardness** sheet ("15-24° fH"), no origin; its one PDF (`info_durete_de_leau.pdf`) is a scanned page not archived by the Wayback Machine, so it could not be read; PSIEau lists its intakes (Le Pont well, Rio de l'Enfer and Crêt de la Ville springs), again abstraction only |
| Semsales | 1,435 | "Service des eaux" page gives the fontainier and the connection form only; the 105-page *Rapport de gestion 2024* reports leaks and 132,390 m³ consumed but no origin; no TBDV sheet on the site |
| St. Ursen | 1,345 | "Wasser" page gives fees and the regulation only; its water is operated jointly with Rechthalten ("Trinkwasserversorgung Rechthalten – St. Ursen" notice), but that utility publishes no origin |
| Rechthalten | 1,108 | no water page found on the site; the joint utility with St. Ursen publishes no origin |
| Vaulruz | 1,071 | "Édilité / service de l'eau" page gives contacts only; its 2012 water regulation names no source; the only trace is EauSud's note that 20% of the Riaz network is spring water bought from Vaulruz |
| Plasselb | 1,013 | the "Wasserversorgung" page gives the waterwart and the hardness only; its intake list is in PSIEau (abstraction) and Tafers' 2026 balance books the 145,000 m³ it buys from Plasselb as « Quellwasser » (spring water), a statement about the exported water only |
| Corbières | 908 | "Évacuation des eaux" page and the 44-page *Journal communal* (autumn 2026) carry no water origin; its Entente Botterens–Corbières–Hauteville is named by the canton but publishes no origin |
| Chénens | 842 | only SAAV analysis reports; the AESO gives it an "approvisionnement exceptionnel d'un secours" only |
| Autigny | 796 | the 2026 SAAV analysis reports give chemistry and name the AESO and La Brillaz as suppliers of two sectors, but not the origin of the commune's own sector |
| Surpierre | 725 | "Eau & épuration" page lists the water-protection zones, plans and regulations only; no origin |
| Ménières | 437 | **needs check**: the commune now states it buys its water from the CREB (Connexion des Réseaux d'Eau communaux de la rive droite de la Broye), but neither the commune nor the CREB gives the water type or a share |
| Châtel-sur-Montsalvens | 295 | the Entente Crésuz–Châtel-sur-Montsalvens is named by the canton, but no document of the entente gives an origin; the commune's "Eau & épuration" page covers storm-water retention only |
| Greng | 173 | "Die Gemeinde bezieht das Trinkwasser von der Gemeinde Courgevaux und IB-Murten" — two suppliers, neither type nor share |
| Châtillon, Montet (Glâne), Cheiry, Prévondavaux | < 500 each | `not searched (time box)` — small Broye/Glâne communes; their sites have no water page or were not reached |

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
| not allowed | 31 |
| not stated | 48 |
| not checked | 37 |
| allowed with conditions | 1 |

`not allowed` sources: **trinkwasser.ch / eaupotable.ch (SVGW)** — "all further rights are reserved" — the
**communal Impressums** of Düdingen, Schmitten, Bösingen, Ueberstorf, Montagny and Rue ("written consent must
be obtained before any reproduction" / "Tous droits réservés"), **Vuadens** ("© 2020, Vuadens, tous droits
réservés"), **Botterens** ("Tous droits réservés © 2026"), **IB-Murten**, **ABV**, and from the sixth pass
**Lully** ("©2026 Tous droits réservés"), **Fétigny-Ménières** ("©2026 Commune de Fétigny-Ménières | Tous
droits réservés") and the **Ville de Payerne** ("© 2026 Ville de Payerne, tous droits réservés"). `not stated`:
the
commune pages and PDFs of Marly, Mont-Vully, Gibloux, Broc, Châtel-Saint-Denis, Granges-Paccot, Siviriez,
Giffers, Plaffeien, Wünnewil-Flamatt, GAME, Cheyres-Châbles, Cressier, Heitenried, the WVGT report, the
third-pass sources (the **AVGG** letter and the pages of Bossonnens, Bas-Intyamon, Haut-Intyamon, Remaufens,
Treyvaux and Vuisternens-devant-Romont), and the fifth-pass sources (Villaz/GAGN, Courgevaux, Pont-la-Ville,
Nuvilly, Sévaz, Les Montets, St. Silvester, Brünisried, the **GAGN** statutes, the **GAGEC** pages in the
Vuisternens bulletin and the Mézières SAAV report), none of which carry a licence. `not checked`: the older
trinkwasser.ch-area rows of other cantons that were never reviewed, plus the pages of Val-de-Charmey,
Estavayer, Hauteville, Crésuz, Cugy and Fräschels, whose terms were not read in the time box. Nothing
here was dropped because of its terms; the maintainer decides what is published.

## Merge warnings

- **134 rows, not ~126.** The extra rows are the LAU units merged since the LAU 2021 snapshot (table above).
  They are real polygons on the map; if the maintainer prefers only current communes, drop those twelve LAU
  ids and their populations (about 12,000 people).
- **32 found rows are `confidence = low`**, almost all utility-level ("utility-level" in `notes`): the five
  ABV communes, the three TWB communes (Gurmels, Kleinbösingen, Ulmiz), Muntelier and Meyriez (IB-Murten
  area mix), Riaz and Ponthaux (water bought in from EauSud / SINEF), Mont-Vully (56% of its volume from the
  ABV, but the statement is the commune's own), Kerzers and Ried bei Kerzers (WAGROM reading), Avry, Cottens,
  Grolley and La Brillaz (CEFREN membership), Granges-Paccot (own spring ≈50% + CEFREN), the fourth-pass
  rows **Cugy (GRAC), Morlon (100% EauSud) and Pierrafortscha (WVGT)**, the fifth-pass rows **Mézières,
  Massonnens, Grangettes, Le Châtelard, Sévaz and La Roche**, and the sixth-pass rows **Lully** (53% spring
  majority by village population) and **Fétigny** (buys Payerne water).
- **The fifth-pass utility-level rows rest on a two- or three-document chain** and all say "utility-level" in
  `notes`: Châtonnaye and Torny (GAGN statutes + the group's 2025 consumer information), Massonnens,
  Grangettes and Le Châtelard (the GAGEC consumer information published in Vuisternens' bulletin),
  Mézières (the SAAV sector name "avec Eau de Romont" + Romont's own groundwater reading + the GAGEC
  statement for Berlens), Sévaz (the commune names the GRAC; the lake type comes from Estavayer's and
  Lully's pages). **La Roche is the weakest row in the file**: its own consumer information could not be
  found and the type comes only from Pont-la-Ville's sheet ("La Roche … plusieurs sources … Eau de source").
  If the maintainer prefers only first-hand statements, La Roche should go back to `no source found`.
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
- **Only one `needs check` row remains**: **Ménières**, which now names its supplier (the CREB) but no type or
  share. **Lully and Les Montets were resolved in the sixth pass with the communes' own population per
  sector**: Lully's art. 5 report gives the GRAC lake water to the village of Lully and the ARRIBRU springs to
  Seiry and Bollion, and the commune's village figures (571 / 403 / 241) make the spring villages 53% of the
  inhabitants; Les Montets' 2026 art. 5 table gives spring water to Aumont, Granges-de-Vesin and Montet and
  Lake Neuchâtel water to Frasses, and the commune's village pages (536 / 274 / 587 / 203) make spring water
  87%. Vuisternens-devant-Romont and Cheyres-Châbles were resolved in the fifth pass.
- **Lully is the narrowest majority in the file (53/47) and is `low`**: the category follows the commune's
  village populations, not a measured volume per sector. If the maintainer prefers only volume-based splits,
  Lully should go back to `needs check`; the commune does not publish volumes per sector.
- **Fétigny is `low` and utility-level**: the commune states it buys its water from Payerne, and Payerne's own
  art. 5 information is 29% spring + 71% water-table water (100% groundwater); Payerne's 2017 consumer
  information names Fétigny among its supplied inhabitants. No Fribourg-side document states the type.
- **Cheyres-Châbles is `medium`, not `high`**: the ARRIBRU's water type comes from two other member communes
  (Nuvilly's page, Estavayer's 2024 table), not from the ARRIBRU itself.
- **No `Mixed` rows** and no `Bank filtration` / `Desalinated seawater` rows.
- **Water bodies** are named for 10 of the 13 surface-water rows (Murtensee ×4, Lac de Neuchâtel ×6). Estavayer,
  Cugy and Sévaz are left blank: their sources say "eau de lac" or name only the GRAC without naming the
  lake, and it was not guessed. No coordinates were found in the sources, so the coordinate columns are empty.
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
python data/search/CH_FR/fill_ch_fr5.py            # fifth pass: 17 found, 2 needs check resolved, 1 new needs check
python data/search/CH_FR/fill_ch_fr6.py            # sixth pass: Lully + Les Montets resolved, Fétigny found, Ménières needs check
python data/search/validate_countries.py --require-leads CH_FR
```

Several commune sites (duedingen.ch, schmitten.ch, plaffeien.ch, boesingen.ch, tafers.ch and others) do
not answer this machine's non-Swiss address directly; those pages were read through the `r.jina.ai` text proxy and
the URLs in the CSV are the original pages. Every row's page was opened and the quoted wording checked.

No downloaded PDF or page is committed: the raw trinkwasser.ch dump is read from the main checkout's
`data/raw/ch_trinkwasser/karte.html`, the canton polygon comes from the geo.admin.ch API, and the PDFs are
fetched into `/tmp` only. Their URLs are in this README and in the CSV.
