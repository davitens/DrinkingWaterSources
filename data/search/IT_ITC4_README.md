# Lombardia (ITC4) — main drinking-water source per comune

Output: `data/search/IT_ITC4.csv` — **1,506 rows**, one per GISCO LAU 2021 unit of the Lombardy provinces
(`LAU_ID` prefixes 012 Varese, 013 Como, 014 Sondrio, 015 Milano, 016 Bergamo, 017 Brescia, 018 Pavia,
019 Cremona, 020 Mantova, 097 Lecco, 098 Lodi, 108 Monza e Brianza), total population 9,966,992 (POP_2021).
The list is `data/search/IT_ITC4/municipalities.csv`; the generator is `data/search/IT_ITC4/make_csv.py`.

## Counts

| Status | Rows |
|---|---|
| found | 1,011 |
| needs check | 495 |
| no source found | 0 |
| **total** | **1,506** |

| found_category | Rows |
|---|---|
| Groundwater | 1,011 |
| Surface water | 0 |
| Mixed | 0 |
| blank (needs check) | 495 |

| Confidence | Rows |
|---|---|
| high | 1 (Milano) |
| medium | 1 (Brescia) |
| low | 1,009 |
| blank (needs check) | 495 |

By province: Bergamo 243 found · Pavia 186 found · Como 146 found + 2 needs check · Varese 138 needs check ·
Cremona 113 found · Milano 133 found (CAP) + 1 found (Milano, MM) · Brescia 1 found (Brescia city, A2A) + 204 needs check ·
Sondrio 77 found · Lecco 84 needs check · Mantova 64 needs check · Lodi 60 found ·
Monza e Brianza 52 found + 3 needs check.

## What the evidence is, and what it is not

There is **no open table of the drinking-water source per comune** in Lombardy (see below). Every `found`
row therefore rests on the statement of the **gestore unico of the ATO** the comune belongs to, and is
`confidence=low` with **"utility-level"** in `notes`. Lombardy ATOs coincide with the provincial boundaries:
"ambiti territoriali ottimali (ATO) corrispondenti ai confini amministrativi delle province lombarde"
([Regione Lombardia, Relazione sul servizio idrico integrato 2023-2024](https://www.regione.lombardia.it/content/dam/rl/canali-tematici-servizi/06-ambiente-e-territorio/12-governo-delle-acque/02-servizio-idrico-integrato-sii/red-servizio-idrico-integrato-(sii)/accordion/allegati/Relazione_SII_23-24.pdf)).

Two categories were given only where the operator's own aggregate is a single kind and the operator
covers the ATO: the statement is about **the water the utility distributes**, which is the supply side of
the dataset, not an abstraction statistic.

| ATO | Operator | What the source says | Category given |
|---|---|---|---|
| Città metropolitana di Milano | Gruppo CAP (all comuni except Milano) | "Si tratta di acqua di falda, che viene estratta nel sottosuolo più profondo tramite pozzi" — 722 wells, 133 comuni | Groundwater |
| Milano | MM S.p.A. | "attingendo alla falda sotterranea mediante un sistema di oltre 500 pozzi" — ~584 wells in the second aquifer, 80-100 m | Groundwater (**high**, city-level) |
| Monza e Brianza | BrianzAcque | ATS Brianza: "basato prevalentemente sull'utilizzo di risorse sotterranee provenienti da oltre 400 pozzi autorizzati", 55 comuni | Groundwater |
| Bergamo | Uniacque | "L'intera fornitura d'acqua da noi distribuita proviene esclusivamente da fonti sotterranee" (63% springs, 37% wells, 2024) | Groundwater |
| Como | Como Acqua | 73,143 from wells and springs vs 2,047 from lake intakes, 2025 (≈97%), 316 wells + 519 springs, 141 comuni | Groundwater |
| Sondrio | SECAM | "alcuni pozzi sul fondovalle, ma soprattutto da oltre 950 sorgenti" | Groundwater |
| Pavia | Pavia Acque | "garantito prevalentemente dalle falde sotterranee... anche dalla captazione di sorgenti" — 322 wells, 177 springs, **no surface intake** | Groundwater |
| Cremona | Padania Acque | "L'acqua prelevata da Padania Acque proviene esclusivamente da acqua di falda" — 246 wells, 113 comuni | Groundwater |
| Lodi | SAL | "100% acqua erogata in provincia di Lodi proveniente dalla falda sotterranea" — 180-183 wells, 60 comuni | Groundwater |

`needs check` was used where the operator's own split mixes kinds and the comune-level share is not
published:

- **Brescia** (204): Acque Bresciane draws 67.3 Mm³ from 220 wells + 23.1 Mm³ from 319 springs (≈87%
  groundwater) against 14.0 Mm³ from 29 surface intakes (2024), and states that springs serve the hills,
  wells the plain and **lake intakes the comuni facing Lake Garda and Lake Iseo**. Brescia city is served
  by A2A Ciclo Idrico, not by Acque Bresciane: 41 deep wells and three springs (Mompiano, Cogozzo), so it is
  `found`, Groundwater, `medium` (Comune di Brescia, Osservatorio Acqua Bene Comune, 2nd report, 2019).
- **Lecco** (84): Lario Reti Holding — of 24.78 Mm³/yr, "tra i 12 e i 13 hanno origine dal Lago"; the
  Brianteo aqueduct fed from Lake Como supplies 64 comuni of Lecco, Como and Monza e Brianza.
- **Varese** (138): Alfa — "L'87% del prelievo è avvenuto tramite acque sotterranee", 303 wells, 366
  springs, **2 active lake intakes** (Leggiuno/Maggiore, Ponte Tresa/Ceresio), 101 comuni on the aqueduct.
- **Mantova** (64): AqA lists "n. 69 pozzi e n. 15 potabilizzatori" (wells only), but it served only 40-45
  of the 64 comuni (AIMAG served the rest until 1/1/2026); the per-comune operator split is not in a
  source opened here.
- **Giussano, Besana in Brianza, Cornate d'Adda** (Monza e Brianza): named by ATS Brianza as the local
  surface-water cases (Brianteo lake water; intakes at the Alzaia di Cornate d'Adda).
- **Como and Brunate**: served by LeReti, not Como Acqua; LeReti's system has 12 wells and 2 lake intakes,
  but no LeReti statement on the lake share was opened here.

## Datasets and pages used

| Source | URL | What it gives |
|---|---|---|
| Regione Lombardia, Atto di indirizzi per la politica di tutela delle acque, Tab. 6 (SIRe Acque 30/05/2022) | https://www.regione.lombardia.it/content/dam/rl/canali-tematici-servizi/06-ambiente-e-territorio/12-governo-delle-acque/red-piano-di-tutela-delle-acque-(pta)/allegati/Atto_indirizzi_AllegatoA.pdf | Gestore unico per ATO and the number of further (salvaguardated) gestioni per ATO |
| Regione Lombardia, Relazione sul SII 2023-2024 | https://www.regione.lombardia.it/content/dam/rl/canali-tematici-servizi/06-ambiente-e-territorio/12-governo-delle-acque/02-servizio-idrico-integrato-sii/red-servizio-idrico-integrato-(sii)/accordion/allegati/Relazione_SII_23-24.pdf | ATO = provincial boundaries; regional SII data |
| Gruppo CAP, acquedotto | https://www.gruppocap.it/it/cosa-facciamo/servizio-idrico-integrato/acquedotto | Groundwater from wells, 722 wells, 133 comuni |
| Ufficio d'Ambito Città Metropolitana di Milano / MM, Regolamento SII | https://atocittametropolitanadimilano.it/wp-content/uploads/Allegato-E-Regolamento-del-SII-MM-SpA.pdf | Milano's network draws from groundwater through >500 wells |
| ATS Brianza, Relazione sui controlli delle acque potabili 2025 | https://www.ats-brianza.it/images/Relazione_sui_controlli_delle_acque_potabili_anno_2025_ATS_Brianza.pdf | Province of Monza e Brianza and Lecco supply systems, per-operator and per-zone description |
| Uniacque, Report di sostenibilità 2024 | https://www.uniacque.bg.it/export/sites/default/.galleries/documenti/REPORT-2024_bassa.pdf | "esclusivamente da fonti sotterranee"; 63% springs / 37% wells; 5 inter-municipal aqueducts |
| Como Acqua, Bilancio di sostenibilità 2025 | https://comoacqua.it/wp-content/uploads/2026/04/BilancioSostenibilita2025_ComoAcqua.pdf | Withdrawal by source (groundwater vs lake), wells, springs, comuni served |
| SECAM, Servizio idrico integrato | https://www.secam.net/idrico | >950 springs, a few valley-floor wells |
| Pavia Acque, Acquedotto | https://www.paviaacque.it/attivita/acquedotto | Wells 20-200 m, springs in the Oltrepò, no surface intake |
| Padania Acque, Bilancio di sostenibilità 2025 | https://www.padania-acque.it/allegati/bilancio%20di%20sostenibilit%C3%A0%20padania%20acque%20s.p.a.%202025_260519104944.pdf | "esclusivamente da acqua di falda"; 246 wells |
| SAL, Report di sostenibilità 2023 | https://www.acqualodigiana.it/wp/wp-content/uploads/2025/01/RS2023-1.pdf | "100% acqua erogata in provincia di Lodi proveniente dalla falda sotterranea" |
| Comune di Brescia, Osservatorio Acqua Bene Comune, Secondo rapporto (2019) | https://www.comune.brescia.it/s3/906/allegati/docpubbl/amb/osservatorio-acqua-bene-comune/secondo-rapporto-osservatorio-acqua-bene-comune.pdf | Brescia city aqueduct: 41 wells in deep aquifers + Mompiano and Cogozzo springs |
| Acque Bresciane, Relazione annuale integrata 2024 (sintesi) | https://www.acquebresciane.it/sites/default/files/bilancio-sostenibilita/2025/AB_report_2025_SINTESI_WEB.pdf | Withdrawal by source; wells / springs / lake intakes; 113 comuni |
| Lario Reti Holding, Acquedotto | https://www.larioreti.it/servizio-idrico/ciclo-idrico-integrato/acquedotto | 24.78 Mm³/yr, 12-13 Mm³ from Lake Como; 83 wells, 437 springs |
| Alfa, Bilancio di sostenibilità 2024 | https://www.alfavarese.it/sites/default/files/2025-10/Bilancio-di-sostenibilita-2024-CAP3.pdf | "87%" groundwater; 303 wells, 366 springs, 2 lake intakes |
| AqA, Carta dei servizi idrici | https://teaspa.it/irj/go/km/docs/AQA/CLIENTI/carta-dei-servizi-idrici-aqa.pdf | 69 wells, 15 potabilizzatori, 40 comuni |
| Como Acqua, note on the LeReti acquisition | https://comoacqua.it/comunicati-stampa/como-acqua-lassemblea-dei-soci-approva-il-percorso-per-lacquisizione-del-ramo-idrico-di-lereti/ | Como and Brunate are LeReti's; 12 wells + 2 lake intakes |
| ARPA Lombardia / ISPRA, captazioni by ATO (PTUA 2006), cross-check only | https://www.isprambiente.gov.it/contentfiles/00003100/3175-relazione-arpa-lombardia.pdf | 3,090 spring intakes, 3,545 wells, 45 surface intakes; 84% of the abstracted volume from wells |

## Regional figures (README only, never in the rows)

- ISTAT Censimento delle acque 2020, table 3 (already used by `build_it_average.py`): Lombardy abstracts
  **97% groundwater, 3% surface water** for drinking water. Every row of `data/places_it_average_communes.csv`
  for these 1,506 comuni is therefore `Groundwater`, `value_type=average`; the CSV keeps that in
  `current_category` / `current_value_type`.
- PTUA 2006 (ARPA/ISPRA, table 6): region-wide, the volume abstracted for drinking water from wells was
  "84% of the total", with 3,090 spring intakes, 3,545 wells and 45 surface-water intakes.

## What was not searched

- **No open per-comune dataset exists** as far as this search reached: ISTAT publishes the Censimento delle
  acque at regional level only; ARERA publishes operator performance, not source type; ARPA Lombardia's open
  data are monitoring networks (groundwater/surface-water quality and piezometry), not supply; the
  regional geoportal's "captazioni ad uso potabile" layer (PTUA) and the "Acque di Lombardia" WebGIS are
  not open (WebGIS needs an account, the PTUA ArcGIS service did not answer). The only per-comune
  intake dataset on `dati.lombardia.it` is the SIPIUI extract for the **Città metropolitana di Milano**
  ("CITTA METROPOLITANA MILANO - Dati Pozzi, Piezometri e Punti di presa", 8fi9-ur23), which lists
  concessions by `uso`/`tipo_punto`; it was not used because concessions include non-drinking uses and
  the dataset covers only that province.
- **Per-comune supply plans (PSA) were not harvested one by one.** Acque Bresciane publishes a PSA PDF per
  comune (e.g. `.../psa/sicurezza_acqua_Caino.pdf`: "Il sistema idropotabile di Caino è costituito da un
  pozzo e da sette sorgenti"), Lario Reti publishes "Qualità dell'acqua di casa tua", AqA and Como Acqua
  publish per-comune quality pages. Fetching ~150 PDFs was outside the time box; that is the obvious way to
  turn the Brescia, Lecco, Varese and Mantova `needs check` rows into `found` rows.
- Municipal and local-news pages were not searched comune by comune (1,506 comuni).

## Merge warnings

- **All 1,010 `found` rows are utility-level** (`confidence=low`, "utility-level" in `notes`) except Milano
  (city-level, `high`). They say what the operator distributes in its ATO, not what a measurement for that
  comune says. The maintainer may prefer to keep them out of `places_it_communes.csv` and leave the
  regional average, or to use them only where they disagree with the average (they never do: every row is
  Groundwater, like the regional average).
- **The ATO is not a perfect proxy for the operator.** Further gestioni per ATO at 30/05/2022 (Regione
  Lombardia Tab. 6): Bergamo 18, Brescia 51, Como 9, Pavia 11, Varese 2, Mantova 2, Cremona 1, Lecco 1,
  Lodi 0, Monza 0, Città metropolitana di Milano 0, Sondrio 0. The Bergamo, Como and Pavia rows are given
  under that caveat; the exceptions are stated in each row's `notes`.
- **No `no source found` row**: every comune is covered either by a utility statement applied at ATO level
  (`found`, low) or by a documented `needs check`.
- `population` is POP_2021 from the GISCO LAU 2021 list, not the operator's figure.
- `lau_id` is the 6-digit ISTAT/GISCO code with leading zeros, untouched.
- No share, year or population was invented; where a source gives only a count (wells, springs, intakes) the
  evidence says so and no percentage is claimed.
