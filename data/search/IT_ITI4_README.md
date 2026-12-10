# Italy — Lazio (NUTS 2 ITI4): drinking-water source search

Lazio = the five provinces of Viterbo (056), Rieti (057), Roma (058), Latina (059) and Frosinone (060).
**378 municipalities**, 5,720,796 inhabitants (GISCO LAU 2021, `data/search/lau_2021_list.csv`).

Output: `data/search/IT_ITI4.csv`. Municipality list: `data/search/IT_ITI4/municipalities.csv`.
Helper scripts and the per-source extracts are in `data/search/IT_ITI4/`.

## Counts

| Status | Municipalities | Population |
|---|---|---|
| `found` | 253 | 5,279,943 |
| `needs check` | 1 (Ponza) | 3,311 |
| `no source found` | 124 | 437,542 |
| **total** | **378** | **5,720,796** |

| `found_category` | Count |
|---|---|
| Groundwater | 251 |
| Mixed | 1 (Civitavecchia) |
| Desalinated seawater | 1 (Ventotene) |
| blank (`needs check` / `no source found`) | 125 |

| `confidence` | Count |
|---|---|
| high | 38 |
| medium | 215 |
| low | 0 |
| blank | 125 |

By province:

| Province | found | needs check | no source found |
|---|---|---|---|
| 056 Viterbo | 2 | 0 | 58 |
| 057 Rieti | 21 | 0 | 52 |
| 058 Roma | 111 | 0 | 10 |
| 059 Latina | 32 | 1 | 0 |
| 060 Frosinone | 87 | 0 | 4 |

## What the file rests on

Every `found` row quotes the operator's own sentence for that municipality or supply zone,
with the Italian original next to the English gloss. Four sources:

| Source | Unit | Rows | URL |
|---|---|---|---|
| Acea Ato 2 S.p.A. (ATO2 Roma), "Qualità dell'acqua" sheet per supply zone | Supply zone inside a municipality | 105 | zone map <https://www.aceaato2.a-acqua.it/qualita-acqua>; zone list `content/dam/acea-ato2/json/mappa-qualita-ato-2.json`; one PDF per zone (see `acea_ato2_zones.csv`) |
| Acea Ato 5 S.p.A. (ATO5 Frosinone), "Carta d'identità dell'acqua" per supply basin | Supply basin inside a municipality | 83 | <https://www.aceaato5.a-acqua.it/qualita-acqua>; basins `content/dam/acea-ato5/json/old/mappa-qualita-ato-5.json`; one PDF per basin (see `acea_ato5_basins.csv`) |
| Acqualatina S.p.A. (ATO4 Lazio Meridionale), "Qualità dell'acqua per Comune" | Municipality (some split into 2–3 zones) | 37 | <https://www.acqualatina.it/qualita-dellacqua-per-comune/> |
| Autorità di Bacino Distrettuale dell'Appennino Centrale (AUBAC), Osservatorio permanente sugli utilizzi idrici, report of May 2025 | Municipality (statements of the operator / the district authority) | 28 | <https://cms.aubac.it/sites/default/files/2025-06/Presentazione%20Osservatorio%20AUBAC%20Maggio%202025.pdf> |

Numbers behind the rows:

- **ATO2** — 274 supply-zone sheets read; 105 municipalities have at least one zone listed
  (Acea Ato 2 serves 113 municipalities in Roma province). 38 rows are `high` because the
  whole municipality is one zone.
- **ATO5** — 180 supply basins over 86 municipalities; each basin's `DESCRIZ` reads
  `Comune di X (FR)  Fonte: …`.
- **ATO4** — 44 sheets over 38 municipalities (Latina is split into Nord, Sud/Est and Borghi Nord;
  Formia and Gaeta into two zones each; Anzio into the town and Lavinio).
- **AUBAC** — Rieti province and the Sabina municipalities of Roma province: Rieti, Montorio Romano,
  Nerola, Montelibretti, Palombara Sabina, Moricone, Monteflavio, Leonessa, Rivodutri, Colli sul Velino,
  Ascrea, Paganico Sabino, Collegiove, Fiamignano, Petrella Salto, Cantalice, Poggio Bustone, Vallinfreda,
  Contigliano, Greccio, Forano, Magliano Sabina, Castel Sant'Angelo, Cantalupo in Sabina, Stimigliano,
  Tarano, Toffia, Borgorose.

A note on the ATO5 category: Acea Ato 5's 2025 sustainability report describes its sources as
"75 active, divided between wells, wellfields and springs" and its water as "about 51% from wells,
39% from springs and 12% from other aqueduct systems"
(<https://aceaato5.a-acqua.it/content/dam/acea-ato5/pdf/chi-siamo/2025/relazione-sostenibilita-acea-ato-5-2025.pdf>).
Groundwater is therefore about 90% of the volume, well above the 50% threshold.

## Rows that are not plain groundwater

- **Ventotene (059033)** — `Desalinated seawater`, high. Acqualatina's sheet for the municipality is
  headed "Impianto Dissalazione" (desalination plant), with the Montagnozzo, Cimarone, Parata Grande
  reservoirs and the public fountains as sampling points.
  <https://www.acqualatina.it/download/ventotene/>
- **Civitavecchia (058032)** — `Mixed`, three supply zones: zone 1 is the Peschiera Capore aqueduct
  (limestone springs) "mixed with the waters of the Mignone river, treated" [miscelato con le acque
  del fiume Mignone potabilizzato]; zone 2 is "served with treated Mignone river water" alone
  [è servita delle acque del fiume Mignone potabilizzato]; zone 3 is a mixture from the Tuscia
  integrated water service and the Medio Tirreno consortium. No share is published.
  <https://www.aceaato2.a-acqua.it/content/dam/acea-ato2/pdf/it/mappe-qualita/civitavecchia_zona_1_centro.pdf>
- **Ponza (059018)** — `needs check`. The Acqualatina sheet gives the supply as "by tanker vessel"
  [a mezzo nave cisterna] and does not say where the water is abstracted.
  <https://www.acqualatina.it/download/ponza/>

Two further municipalities name a river next to springs and are typed `Groundwater`, because their
sheets call the river contribution occasional: Allumiere ("eventualmente miscelate con le acque del
fiume Mignone") and Tolfa ("saltuariamente aggiunte le acque del fiume Mignone"). The evidence text
says so.

## Not searched, and why

**124 municipalities have `no source found` / "not searched (time box)".** In practice:

- **Viterbo province, 58 of 60.** The operator, Talete S.p.A. (ATO1 Lazio Nord), publishes a
  per-municipality water-quality section, but both `taletespa.eu` and `ato1vt.it` refused every
  connection from this machine on 2026-12-10 (DNS resolves, TCP times out). Nothing else per
  municipality was found for the ATO1 area.
- **Rieti province, 52 of 73.** Acqua Pubblica Sabina's "Qualità dell'acqua per comune" page
  (<https://acquapubblicasabina.it/qualita-2/shop/qualita-dell-acqua-per-comune>) renders empty and
  its sustainability report is a scanned image with no extractable text, so only the municipalities
  named in the AUBAC report could be typed.
- **Roma province, 10**: Ardea, Camerata Nuova, Cineto Romano, Magliano Romano, Mandela,
  Mazzano Romano, Riofreddo, Roccagiovine, Vallepietra, Vivaro Romano. Ardea has no zone sheet in the
  Acea Ato 2 map although Acea operates wellfields inside it.
- **Frosinone, 4**: Filettino, Paliano, Rocca d'Arce, San Biagio Saracinisco — not in Acea Ato 5's
  basin map.

No search was done for the remaining municipalities; they are honest gaps, not documented negatives.

## What was tried and did not give a per-municipality source

- **ISTAT Censimento delle acque per uso civile 2020** — the tables (Tav. 1–43) give abstraction by
  kind of source only by region and by river-basin district; nothing per municipality. This is the
  table already used for the Italian regional average.
  <https://www.istat.it/tavole-di-dati/censimento-delle-acque-per-uso-civile-anno-2020/>
- **Open Data Lazio** (`dati.lazio.it`) — no water-supply dataset: a search for "acquedotto" returns
  one cultural-heritage photo archive.
- **ARPA Lazio, "Ambiente Lazio 2025"** — a table of the 79 supply zones sampled under the drinking-water
  control plan (zone name, sampling municipality, volume). The "comune di prelievo" is where the sample
  was taken, not the municipalities served, so it cannot type a municipality.
  <https://www.regione.lazio.it/sites/default/files/2026-01/Ambiente%20Lazio%202025.pdf>
- **Regione Lazio Garante del SII, six-monthly reports** — discuss criticalities per ATO, not the source
  of each municipality. <https://www.regione.lazio.it/sites/default/files/2026-04/RAPPORTO-SII-agosto-2025-febbraio-2026.pdf>
- **Acqua Pubblica Sabina, Piano d'Ambito (2010)** — hydrogeological study of the ATO3 sources, no
  per-municipality supply register. <https://acquapubblicasabina.it/media/utenti/pda.pdf>
- **Acea Ato 2 per-municipality pages** (`/dove-operiamo/comune?id=…`) — the "Dipendenza da piccole
  fonti" indicator is drawn by JavaScript and is not in the HTML, so it cannot be quoted.

## Merge warnings

1. **No utility-level rows.** Every `found` row is a statement about that municipality or one of its
   supply zones; none applies a whole-utility figure to a municipality. The only utility-wide figure
   used is Acea Ato 5's well/spring split, and it is used only to name the *kind* of the sources that
   the per-municipality sheet already named.
2. **`high` vs `medium` for Acea Ato 2.** `high` means the municipality is a single supply zone;
   `medium` means several zones, where the quoted sheet is one of them and the rest are listed in
   `acea_ato2_zones.csv`. For the four municipalities where zones differ in kind, the row is `Mixed`
   and the other zone's PDF is repeated in `notes` (only Civitavecchia).
3. **Name spelling.** The ATO5 basin file writes `San Donato Val Comino` for LAU `San Donato Val di Comino`;
   the ATO2 sheets write `Montecompatri` and `Rocca S. Stefano`. All are mapped in `build_rows.py`
   (`ATO2_ALIAS`, `ALIAS` in `fetch_acea_ato5.py`). Check any future rerun for these three.
4. **Anzio and Nettuno** are in Roma province (058) but are served by Acqualatina (ATO4), and
   **Minturno, Castelforte, Spigno Saturnia, Santi Cosma e Damiano, Lenola, Vallecorsa, Giuliano di Roma**
   are in Frosinone province (060) with ATO4 sheets — the rows follow the operator, not the province.
5. **ATO5 overlap.** Acea Ato 5's basin map also covers three areas outside Lazio (Conca Casale,
   Rocca d'Evandro, both outside the region); they are ignored. For Ausonia the ATO5 sheet says only
   "Fonte: Acqualatina", so the row rests on the Acqualatina sheet instead.
6. **Population** is `POP_2021` from the LAU file for all 378 rows; none is missing.
7. **`current_category` / `current_value_type` are blank** on purpose: the existing pipeline value for
   Lazio is the ISTAT regional average in `data/places_it_average_communes.csv`, and that file is not a
   source for these rows.
8. The helper CSVs in `data/search/IT_ITI4/` (`acea_ato2_zones.csv`, `acea_ato5_basins.csv`,
   `acqualatina_sources.csv`) hold the full per-zone extracts, including zones of municipalities whose
   row quotes a different zone. They are text, not the downloaded PDFs.

## Re-checked before committing

Five random `found` rows were reopened on 2026-12-10 and the URL, quote and category confirmed:

| Municipality | Category | Sheet | What it says |
|---|---|---|---|
| Ceccano (060024) | Groundwater | [CEC04.pdf](https://www.aceaato5.a-acqua.it/content/dam/acea-ato5/pdf/mappe-qualita/CEC04.pdf) | "La zona è servita dalla fonte: Mola dei Frati" |
| Gallinaro (060040) | Groundwater | [GAL01.pdf](https://www.aceaato5.a-acqua.it/content/dam/acea-ato5/pdf/mappe-qualita/GAL01.pdf) | "La zona è servita dalla fonte: Madonna di Canneto" |
| Montelanico (058062) | Groundwater | [montelanico_zona_1_la_forma.pdf](https://www.aceaato2.a-acqua.it/content/dam/acea-ato2/pdf/it/mappe-qualita/montelanico_zona_1_la_forma.pdf) | "La Zona 1 del Comune di Montelanico è servita dall'acquedotto del Simbrivio NASC, costituito da una collezione di diverse fonti sotterranee" |
| Segni (058102) | Groundwater | [segni_zona_1_piglione.pdf](https://www.aceaato2.a-acqua.it/content/dam/acea-ato2/pdf/it/mappe-qualita/segni_zona_1_piglione.pdf) | "La Zona 1 di Segni è servita da pozzo locale riferibile ad un acquifero di natura mista (calcareo-vulcanica)" |
| Castel Sant'Angelo (057015) | Groundwater | [AUBAC May 2025](https://cms.aubac.it/sites/default/files/2025-06/Presentazione%20Osservatorio%20AUBAC%20Maggio%202025.pdf) | "Comune di Castel Sant'Angelo Località Paterno pozzo e adduttrice – Realizzazione Pozzo e condotta di collegamento" |

All 228 distinct `source_url` values in the CSV were requested on 2026-12-10 and returned HTTP 200
(the one 404, `MSGC01.pdf` for Monte San Giovanni Campano, is replaced by the zone-map page for that
basin, while the municipality's row cites a working basin PDF).

## Reproducing

```bash
python data/search/IT_ITI4/fetch_acea_ato2.py      # 274 zone sheets  -> acea_ato2_zones.csv
python data/search/IT_ITI4/fetch_acea_ato5.py      # 180 basins       -> acea_ato5_basins.csv
python data/search/IT_ITI4/fetch_acqualatina.py    # 44 sheets        -> acqualatina_sources.csv
python data/search/IT_ITI4/build_rows.py           # -> data/search/IT_ITI4.csv
python data/search/validate_countries.py IT_ITI4
```

The three `fetch_*.py` scripts cache their PDFs under `/tmp/opencode/`; nothing downloaded is committed.
