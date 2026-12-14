# Canton de Vaud (CH-VD) — drinking-water source search

Canton-level file for the Swiss dataset. `data/search/CH_VD.csv` has **316 rows**, one per GISCO LAU 2021 unit
inside the canton (312 communes + 4 lake areas). Swiss LAU IDs (`CH0001`…) do not encode the canton, so the list was
built by geometry, not by ID prefix.

## Result in one line

**135 of 316 units are sourced (635,169 of 806,285 people = 78.8 %)**; 4 municipalities are `needs check` and 177
have no value (171 not searched, 2 with an older trinkwasser.ch original only, 4 lake areas).

| Status | Rows | Population |
|---|---|---|
| `found` | 135 | 635,169 (78.8 % of the file's population) |
| `needs check` | 4 | 12,224 |
| `no source found` | 177 | 158,892 |
| of which: not searched (time box) | 171 | 151,467 |
| of which: already has a trinkwasser.ch original (not re-researched) | 2 | 7,425 |
| of which: lake area, no supply of its own | 4 | 0 |

| `found_category` | Rows |
|---|---|
| Groundwater | 90 |
| Surface water | 44 |
| Mixed | 1 |

| `confidence` | Rows |
|---|---|
| high | 26 |
| medium | 7 |
| low (utility-level or partial) | 102 |

First pass (2026-12-10): 70 found / 515,640 people (64.0 %). Second pass (2026-12-14): **+65 found rows,
+119,529 people**, every earlier row preserved.

## Municipality list

`data/search/CH_VD/municipalities.csv` (316 rows), built by `build_municipalities.py`:

1. the official canton polygon of Vaud (FSO canton 22) from the swisstopo layer
   `ch.swisstopo.swissboundaries3d-kanton-flaeche.fill` through the geo.admin.ch API
   (https://api3.geo.admin.ch/rest/services/api/MapServer/find?layer=ch.swisstopo.swissboundaries3d-kanton-flaeche.fill&searchText=VD&searchField=ak&returnGeometry=true);
2. the 2,242 Swiss LAU 2021 polygons of `data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp` (read-only, main checkout),
   reprojected to LV95, kept when their representative point falls inside the canton;
3. the same test done on area overlap to be sure: 316 units lie >90% inside Vaud, the next candidate
   (Céligny, an enclave of Geneva) is at 15.6%, so no unit is ambiguous.

The four lake units (`Lac Léman (VD)`, `Lac de Neuchâtel (VD)`, `Lac de Joux`, `Murtensee/Lac de Morat (VD)`) are
LAU units without inhabitants and without a supply; they are kept as rows so that the file matches the LAU list, with
a note saying so.

## Datasets and statements used

Every row was read on the live page named in `source_url`; the wording is quoted in `evidence`.

### Intercommunal distributors (one document → several communes)

| Source | URL | Communes typed | Kind of evidence |
|---|---|---|---|
| SITSE, Services industriels de Terre Sainte et Environs | https://sitse.ch/images/documents/circulaire_qualite_de_l_eau.pdf | 9 (Bogis-Bossey … Tannay) | utility: "30 % d'eau en provenance des sources et 70 % d'eau en provenance du lac" per year (90 % lake in summer) |
| ACRG, Association des communes de la région de Grandson | https://www.acrg.ch/2017/03/le-but-optionnel-eau.html | 13 (Bonvillars … Tévenon) | utility: "L'eau potable est fournie par des sources locales et les réserves souterraines. Le pompage dans le lac n'est autorisé que lorsque les autres ressources sont insuffisantes" |
| Groupement Vy de Mauraz | https://cossonay.ch/documents/1-administration/9-eau-potable-et-epuration?download=3384:devoir-dinformation-a-la-population-vy-de-mauraz-2025 | 8 (Chavannes-le-Veyron … Senarclens) | utility 2025 notice: "provient des sources des Mousses … les sources de Vuichime … nos puits de captage « En Fayet »" |
| ValRégiEaux, Vallée de Joux | https://www.communeduchenit.ch/wp-content/uploads/2025/05/Tableau-dinformation-sur-les-eaux-potables-VDJ-2025.pdf | 3 (Le Chenit, L'Abbaye, Le Lieu) | utility 2024: "provient de sources et de puits", per village |
| AIAE, Echallens et environs | https://www.bavois.ch/files/1770911987-bavois_formulaire-autocontrole-2025-4551.pdf | 12 (Echallens … Vuarrens, incl. Bavois) | utility 2025: "L'eau alimentant le réseau communal provient de sources … la redondance est assurée via le réseau SEL (Lausanne)" |
| AIESFE, Servion – Ferlens – Essertes | https://www.oron.ch/data/dataimages/Upload/Info_qualite_eau_2025_AIESFE.pdf | 1 (Servion) | utility 2025: six named spring/well resources on Servion and Les Cullayes |
| EPUDEHL, Haut-Lac | https://epudehl.ch/ + https://www.noville.ch/qualite-de-l-eau-potable/ | 1 (Noville) | utility: three spring catchments (Saxelles, Tinière, Lizettes) feed the Pissot network |
| SIGE, Vevey | https://vevey.ch/sites/default/files/2026-05/23.03.2026_SIGE%C2%A0-%20Information%20qualit%C3%A9%20de%20l%27eau%20_0.pdf | 8 | utility: 82 % springs, 18 % Lake Léman (10-year mean) |
| SIDERE, Rolle | https://sidere.ch/le-sidere | 12 | utility: 22 springs ≈45 %, Lake Léman plant 55 % |
| SI Nyon / SAPAN | https://www.sinyon.ch/nos-energies/eau/l-essentiel-sur-l-eau | 6 | utility: 2025 shares 56 % springs, 28 % lake, 16 % water table |
| Ville de Lausanne / SiL (eauservice) | https://www.lausanne.ch/vie-pratique/energies-et-eau/eau/qualite/reservoir-recherche.html | 21 | utility: "provient majoritairement du lac Léman" + serviced-commune list |
| SAGENORD | member communes' notices (Ependes, Cheseaux-Noréaz) | 10 | utility: 58.3 % well field + 29.4 % springs vs 6 % lake |

### Commune documents (one document → one commune)

| Source | URL | Commune |
|---|---|---|
| Commune de Moudon 2025 | https://www.moudon.ch/sites/default/files/documents/2025/08/Information%20qualit%C3%A9%20eau%20potable-JUI-2025.pdf | "provient exclusivement du pompage à la Nappe de Plan-Dessous" |
| Commune de Noville | https://www.noville.ch/qualite-de-l-eau-potable/ | three named springs |
| Commune de Romainmôtier-Envy 2025 | https://romainmotier.ch/wp-content/uploads/2025/01/reseau-eau-2025.pdf | "captages du Bois de Ban" |
| Ville de Grandson 2025 | https://www.grandson.ch/wp-content/uploads/2026/01/Grandson_Fiche_eau_2025v2.pdf | nappe d'Onnens + sources de Novalles |
| Commune de Jorat-Mézières 2025 | https://www.jorat-mezieres.ch/files/1771415731-info_qualite_eau_25_etat_02-26-23633.pdf | Lake Léman + Lac de Bret + springs → `Mixed` |
| Commune de Blonay – Saint-Légier | https://www.blonay-saint-legier.ch/_rte/tour/14947 | springs on the Pléiades (two LAU rows, one commune since 2022) |
| Commune de Vallorbe | https://www.vallorbe.ch/_rtr/amt_7402 | source "La Gerlette" |
| Commune d'Etoy 2025 | https://www.etoy.ch/N1716/2025-information-qualite-de-l-eau.html | Chanivaz + Vosettaz well fields, source Jotterand |
| Commune de Froideville | https://www.froideville.ch/_doc/6683984 | 46 % springs + Rossy water table |
| Commune de Begnins | https://www.begnins.ch/_doc/7303732 | local springs, two pressure zones |
| Commune de Montanaire 2025 | https://montanaire.ch/wp-content/uploads/2026/01/Donnees-sur-leau-Montanaire-2025.pdf | "Origine de l'eau" per village, all springs |
| Commune de Genolier | https://www.genolier.ch/informations/service-des-eaux/ | 2025: 76 % Le Montant, 23 % Bas-des-Côtes, 1 % SAPAN |
| Commune de Savigny | https://savigny.ch/wp-content/uploads/2026/06/1673359831-distributiondel-eauinformationannee2013-f1_fr-5735-731.pdf | 23 spring catchments, 55 % (2011) to 90 % (2013) |
| Commune de Penthalaz | https://www.penthalaz.ch/eau/ | Islettaz plant + Lausanne lake water → `needs check` |
| Commune de Chexbres | https://chexbres.ch/officiel/services-communaux/service-technique-batiments-eaux-parcs-routes-voirie.html | own springs + bought Lausanne water → `needs check` |
| Commune de Forel (Lavaux) 2026 | https://www.forel.ch/fileadmin/documents/forel.ch/pdf/Eau/Information_qualit%C3%A9_eau_piliers_publics_mars_2026.pdf | AIEJ network + Charbonnières springs → `needs check` |
| Commune d'Oron 2025 | https://www.oron.ch/data/dataimages/Upload/info-qualite-de-l-eau-2025.pdf | 46.6 % own well/springs, 53.4 % bought → `needs check` |
| trinkwasser.ch supplier entries, new URL scheme | `/de/versorger/<supplier>/<slug>/<reading-id>/<area>` | Leysin, Puidoux, Yvorne, Chéserex, Villeneuve, Gland, Nyon |

Earlier sources (first pass) are listed in the git history of this file: Aubonne, Cheseaux-Noréaz, Orbe, Ollon, Bex,
Aigle, Payerne, Pully, Morges, Lutry, Ependes, Gland. Leads checked before each pass are in
`data/search/CH/leads.md` (20 checked, 7 of them in the second pass).

## The trinkwasser.ch re-check (second pass)

The platform changed: `https://trinkwasser.ch/karte` no longer embeds the readings. `var regions = [...]` now carries
only `name`/`lat`/`long`/`tooltip` (1,154 areas), and each tooltip links
`https://trinkwasser.ch/de/versorger/<supplier-id>/<supplier-slug>/<reading-id>/<area-slug>`. The origin shares are on
that page in a Chart.js pie (`labels: ["Quellwasser (80%)", "Zugekauft (20%)"], data: [80, 20]`).

All 1,154 areas were placed on the Vaud LAU polygons (`CH_VD/trinkwasser_vaud_pages.py`): **19 areas with a reading fall
inside 9 Vaud communes** — the same 19 as the previous pass. Only 26 suppliers publish for the whole canton, so the
platform stays a thin lead for Vaud; what it did give is a better-quality source for Villeneuve and new rows for
Leysin, Puidoux, Yvorne and Chéserex (5 rows, 14,507 people).

## Canton-level figures (README only, never in a row)

- "70 to 80% of the drinking water consumed in Vaud communes comes from groundwater", ~1,400 public catchments —
  DGE, *Qualité des eaux souterraines 2018-2022*,
  https://www.vd.ch/fileadmin/user_upload/themes/environnement/eau/fichiers_pdf/DIREV_PRE/Qualite-eaux-souterraines-2018-2022.pdf
- "Lake Léman water supplies 100% of the canton of Geneva and 60% of the canton of Vaud" — État de Vaud,
  1,2,4-triazole page, https://vd.ch/environnement/eaux/eau-potable/124-triazole-dans-leau-potable
- The canton counts "quelques 280 distributeurs" (https://www.vd.ch/environnement/eaux/eau-potable), against 344 in
  2011 (PDCn fiche F43, https://www.vd.ch/fileadmin/user_upload/themes/territoire/amenagement/PDCn/4quinquies/F43_Eau_potable.pdf).
- The OFCO table of active distributors (juin 2022) lists 40 distributors for 188 communes; 24 of them are
  intercommunal bodies, which is why one document can type a whole group.

## What was not searched, and what could not be reached

- 171 communes, `not searched (time box)`, 151,467 people — the largest are Saint-Prex (5,766), Oron (5,661,
  `needs check`), Bourg-en-Lavaux (5,343), Chavornay (5,130), Avenches (4,295), Lucens (4,199), Belmont-sur-Lausanne
  (3,774), Château-d'Oex (3,456), Yvonand (3,432), Valbroye (3,295), Vully-les-Lacs (3,274), Echichens (3,071),
  Arzier-Le Muids (2,807), La Sarraz (2,646), Saint-Cergue (2,589), Corcelles-près-Payerne (2,564), Gimel (2,236).
  Each has its yearly `information sur la qualité de l'eau` notice (OPBD art. 5), which always names the resource, so
  the rest is reachable the same way; the 2026-12-14 pass did about one commune per minute of research.
- **SIRE**, the canton's water-network geoportal (catchments, pipes, reservoirs, per supply zone) needs a
  distributor login: https://www.vd.ch/environnement/eaux/eau-potable/systeme-dinformation-des-reseaux-deau-sire.
  This is the single dataset that would give the whole canton at once. → "Needs a human" list.
- The small intercommunal distributors have no website at all: `aiej.ch`, `eauxdujorat.ch`, `la-menthue.ch`,
  `aism.ch`, `aidev.ch` do not resolve; `sagep.ch` is a parked "site en construction". AIEJ (8 communes),
  AIAE La Menthue (9), SAGEP (11), AIDEV (6), AISM (6), AIVB (3), AIEM (5), EIEVMV (3), RIPO (2) and the remaining
  ententes can only be typed through a member commune's notice.
- lausanne.ch and several commune sites sit behind a bot filter (WAF): on 2026-12-14 the lausanne.ch quality page
  answered "Request Rejected" to this machine's client, so the Lausanne quote could not be re-read this time; it was
  read with a browser user-agent in the first pass and is unchanged. The same filter blocked `villeneuve.ch`.
- Wikimedia/Bing/Google HTML endpoints return JS-only pages and DuckDuckGo blocks the machine, so discovery was done
  by crawling the commune domains directly and by using the hydrocal.ch atlas as an index of primary documents
  (`CH/leads.md`, second pass).
- **trinkwasser.ch throttles the machine.** The 19 Vaud area pages were opened one by one between 11:53 and 12:00 on
  2026-12-14 (every one HTTP 200, the shares parsed from the page) and the five rows built from them are kept. From
  about 12:55 the host stopped answering (`curl` timeouts, no HTTP code) after roughly forty area requests, while the
  municipal PDFs above still answered 200. A later pass should re-open the five pages before merging them.

## Warnings for the merge

1. **102 rows are `confidence=low`; 104 rows carry "utility-level" in `notes`.** They rest on a distributor's
   statement applied to the communes that distributor serves, named in the distributor's own page or in the
   communes' documents. By BRIEF.md they are usable, but they are not commune-level measurements. The big blocks are
   Lausanne (21), SITSE (9), AIAE (12), ACRG (13), Vy de Mauraz (8), SIDERE (12), SIGE (8), SAGENORD (10),
   ValRégiEaux (3), SAPAN/SI Nyon (6).
2. **The AIAE block is a majority call.** The AIAE's own 2025 notice states the Lausanne lake-water supply and the
   member communes' notices state "provient de sources" with Lausanne only as redundancy; the 2025 Bavois sheet calls
   the Lausanne supply "très faible". The lake share moves from year to year, so those 12 rows are `low`.
3. **`Mixed` is used once** (Jorat-Mézières): its notice names Lake Léman, Lac de Bret and spring water without any
   share. No `Bank filtration` row was needed.
4. **Blonay and Saint-Légier-La Chiésaz are two LAU 2021 rows for one commune** (merged 1 January 2022); both rows
   carry the same network and the same URL.
5. **The 2 remaining trinkwasser.ch originals** (Bourg-en-Lavaux, Duillier) keep `current_category`/
   `current_value_type` and `status = no source found`. Bourg-en-Lavaux's five supply areas disagree (13 % to 93 %
   spring, the rest bought in) so no kind reaches 50 %, and the origin of the bought-in volume is not published;
   Duillier has no public area page. Both stay unsourced until a commune document is found.
6. **The 4 lake LAU units** are not communes; they will stay grey on the map. Nothing is missing there.
7. **Savigny's newest published notice is the 2013 one** (55 % spring in 2011, 90 % in 2013): the row is
   `confidence=medium` for that reason.
8. **Oron, Penthalaz, Chexbres and Forel (Lavaux) are `needs check`**: each names two or more resources (or buys more
   than half its volume) and publishes no share, so no kind can be shown above 50 %.
9. **Payerne** also supplies Fétigny (canton of Fribourg); **Payerne** and **Grandson** sit in the SAGENORD/ACRG area
   where the OFCO table and the communes' notices do not always list the same distributors. The commune's own notice
   was preferred wherever it exists.
10. Population is the GISCO POP_2021 of the LAU unit, not a figure from the water notices; where a notice gives its
   own "habitants approvisionnés" it is not used, to keep one population source across the file.
11. The LAU 2021 file is a pre-July-2021 snapshot for Vaud (Reverolle, Bussy-Chardonney, Apples, Pampigny, Sévery,
   Cottens still appear separately). If the LAU list is refreshed, those rows will have to be re-keyed.

## Checked by hand after the build

Five `found` rows re-opened and re-read on 2026-12-14 (URL, quote, category):

| Commune | URL | Quote re-read | Category |
|---|---|---|---|
| Moudon | moudon.ch 2025 PDF | "L'eau alimentant le réseau communal provient exclusivement du pompage à la Nappe de Plan-Dessous" | Groundwater ✔ |
| Genolier | genolier.ch service des eaux | "En 2025, environ 76 % … du Montant, 23 % des sources du Bas-des-Côtes et 1 % de la SAPAN" | Groundwater ✔ |
| Pully (existing row) | pully.ch circulaire 2025 (PDF) | "eau achetée à la Ville de Lausanne: 91.16 % … (lac Léman)" | Surface water ✔ |
| Founex (SITSE) | sitse.ch circulaire PDF | "30 % d'eau en provenance des sources et 70 % d'eau en provenance du lac" | Surface water ✔ |
| Grandson | grandson.ch fiche 2025 | "nappe phréatique d'Onnens … eau des sources de Novalles" | Groundwater ✔ |

The first pass re-checked Pully, Gland, Orbe, Rolle and Ependes (2026-12-10); those rows are unchanged.
See `CH_ZH_README.md` § "Five rechecked `found` rows" for the Zurich equivalent.

Validation: `python data/search/validate_countries.py --require-leads CH_VD` → ALL OK.

## Helper scripts (not committed data)

| File | Purpose |
|---|---|
| `CH_VD/build_municipalities.py` | canton polygon from geo.admin.ch + LAU 2021 spatial join → `municipalities.csv` |
| `CH_VD/diag_overlap.py` | prints the area share of each LAU unit inside Vaud (border check) |
| `CH_VD/trinkwasser_vaud.py` | old pass: places the areas of the JSON embedded in the map page (that JSON no longer carries the readings; kept for the record) |
| `CH_VD/trinkwasser_vaud_pages.py` | **current** pass: places every area on the Vaud LAU polygons and reads its 19 supplier pages (new URL scheme) → `trinkwasser_areas_pages.csv` |
| `CH_VD/parse_fournisseurs.py` | reads the OFCO distributor XLSX → `commune_distributors.csv` |
| `CH_VD/probe.py` | fetch a page and print the sentences about water origin (search helper) |
| `CH_VD/build_csv.py` | assembles `data/search/CH_VD.csv` from the researched rows |

Downloaded files (the OFCO XLSX, the PDFs) are not committed; their URLs are in the table above.
