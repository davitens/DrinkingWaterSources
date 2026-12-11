# ITF4 — Puglia: drinking-water source search

Puglia (NUTS 2 `ITF4`), 257 comuni of the provinces of Foggia (071), Bari (072),
Taranto (073), Brindisi (074), Lecce (075) and Barletta-Andria-Trani (110).
Population 3,926,931 (GISCO LAU 2021, `POP_2021`).

- Table: `data/search/IT_ITF4.csv`
- Municipality list: `data/search/IT_ITF4/municipalities.csv` (filtered from
  `data/search/lau_2021_list.csv`)
- Build: `python data/search/IT_ITF4/make_csv.py`
- Validate: `python data/search/validate_countries.py IT_ITF4`

## Counts

| Status | Rows | Population |
|---|---|---|
| `found` | 171 | 1,922,447 |
| `needs check` | 86 | 2,004,484 |
| `no source found` | 0 | 0 |
| **Total** | **257** | **3,926,931** |

| `found_category` | Rows | Population | Confidence |
|---|---|---|---|
| Groundwater | 96 | 777,507 | `medium` 96 |
| Surface water | 75 | 1,144,940 | `low` 75 |
| Mixed / Bank filtration / Desalinated | 0 | 0 | — |
| (none, `needs check`) | 86 | 2,004,484 | — |

By province:

| Province | Comuni | `found` | `needs check` |
|---|---|---|---|
| 071 Foggia | 61 | 46 (Surface water) | 15 |
| 072 Bari | 41 | 0 | 41 |
| 073 Taranto | 29 | 29 (Surface water) | 0 |
| 074 Brindisi | 20 | 0 | 20 |
| 075 Lecce | 96 | 96 (Groundwater) | 0 |
| 110 Barletta-Andria-Trani | 10 | 0 | 10 |

**No row is a measurement for a single comune.** Three provinces have a
published *provincial* share (Lecce, Foggia, Taranto); the other three only have
statements naming the kinds of water without a share, which is why they are
`needs check`.

## The region in one paragraph

Puglia has essentially no surface water of its own and has been supplied since
1915 by **Acquedotto Pugliese (AQP)**, the sole gestore of the Puglia integrated
water service, which pipes water in from Campania and Basilicata. AQP describes
its own supply as **about 58% from five artificial reservoirs** (Sinni,
Pertusillo, Conza, Occhito, Locone), **28% from the Irpinian springs** of the
Sele and Calore, and **14% from 169 wells** concentrated in southern Puglia,
delivered through six heavily interconnected schemes (Sele-Calore, Pertusillo,
Sinni, Fortore, Locone, Ofanto). Because the schemes are interconnected and AQP
publishes no per-comune or per-supply-zone breakdown, the finest published
statements are *provincial*.

## Main datasets

1. **Acquedotto Pugliese, "Crisi idrica: conosciamola e affrontiamola" (FAQ)**
   <https://www.aqp.it/crisi-idrica>
   Read on 2026-12-10 through the Wayback snapshot
   <https://web.archive.org/web/20260311044853/https://www.aqp.it/crisi-idrica>
   (the live site did not respond from this network). It gives the AQP mix
   (58/28/14), and two provincial statements used in this file:
   - "La provincia di Foggia, oggi alimentata per il 75% dall'invaso di Occhito
     e per il 25% dallo schema Sele-Calore, da quello del Locone/Ofanto e dai
     pozzi" → **Foggia, Surface water, 75%**.
   - "La provincia di Taranto … attualmente è alimentata prevalentemente dallo
     schema idrico extraregionale Sinni-Pertusillo" → **Taranto, Surface water**
     (word "prevalently", no share).

2. **ASL Lecce with ARPA Puglia, "Report Ambiente e Salute in provincia di Lecce
   — Aggiornamento 2020"** (published 2021)
   <https://www.snpambiente.it/wp-content/uploads/2021/07/REPORT-AMBIENTESALUTE-IN-PROVINCIA-DI-LECCE_2020.pdf>
   - "l'80% dell'acqua potabile fornita ai cittadini della provincia di Lecce
     proviene dalla nostra falda … si approvvigiona dalla falda autoctona
     sotterranea profonda per l'80% delle proprie esigenze di acqua potabile" →
     **Lecce, Groundwater, 80%**.
   - Also describes the AQP wells that supply the comuni of the province, and
     notes that "l'AQP emunge gran parte dell'acqua destinata al consumo umano
     dalla falda profonda".
   - The same site (snpambiente.it) reposts the report; it is the ASL Lecce /
     ARPA Puglia publication, not a news article.

3. **Provincia di Brindisi, PTCP — Relazione di settore: Geologia e
   Idrogeologia** (July 2011), §7.2
   <http://sit.provincia.brindisi.it/ptcp/elaborati-del-ptcp/schema-ptcp/relazioni-di-settore/relazione-idrogeologica/RELAZIONE%20SETTORE%20IDROGEOLOGIA.pdf>
   - "Il fabbisogno idropotabile della Provincia di Brindisi è soddisfatto
     attraverso le acque derivate dagli acquedotti del Sele e del Pertusillo,
     quest'ultimo integrato con le acque dell'Acquedotto del Sinni." →
     **Brindisi, springs + reservoirs, no share → `needs check`**.

4. **Autorità Idrica Pugliese, Piano d'Ambito Puglia 2020-2045** (Relazione,
   23/11/2021), published as a ZIP on the regional open-data portal
   <https://dati.puglia.it/ckan/dataset/04ca61f4-f857-4a31-98b9-eeb3b68ab821/resource/91833f1c-2619-4797-b57f-b2738a9ad861/download/pda.zip>
   File inside: `PdA+VAS/PdA/Relazioni/Relazione_PDA_agg_23112021.pdf`.
   - §2.2 (pp. 88-93): the five/six schemes, the five reservoirs, the springs,
     "circa 200 pozzi in uso continuo", and the trunk mains — including "la
     diramazione per Bari" from the Sele-Calore Canale Principale and the
     Pertusillo water sent "verso il capoluogo attraverso la Gioia–Bari".
   - §2.5 (pp. 149-151): the comuni outside the ordinary AQP arrangement
     (Biccari and Volturara Appula autonomous; Carlantino, Celenza Valfortore,
     San Marco La Catola, Accadia, Volturino, Panni with municipal networks;
     Alberona, Celle di San Vito, Faeto, Castelluccio Valmaggiore, Roseto
     Valfortore, Motta Montecorvino, Anzano di Puglia, Monteleone di Puglia on
     the "Schema Molisano Destro").

Read for background, not used for a row:

- ARPA Puglia, *Acque destinate al consumo umano*
  <https://www.arpa.puglia.it/pagina2878_acque-destinate-al-consumo-umano.html>
  — the four source types, the named springs and reservoirs, "AQP utilizza
  mediamente da 180 a 200 pozzi".
- ARPA Puglia, *Acque destinate alla produzione di acqua potabile*
  <https://www.arpa.puglia.it/pagina3438_acque-destinate-alla-produzione-di-acqua-potabile.html>
  — only two reservoirs in Puglia are classified for potable production
  (Occhito/Fortore and Monte Melillo/Locone); Pertusillo, Sinni and Conza are
  outside the region.
- AQP, *Gli impianti* and *Sorgenti* (read through the Wayback Machine):
  the reservoirs "forniscono i due terzi della portata complessiva"; the springs
  are Sanità di Caposele and the Cassano Irpino/Montella group.
- AQP, *Report integrato 2024* and the 2015 presentation by G. Valentini
  (Ordine dei Chimici di Bari): per-source volumes (2013: Sele-Calore 28.5%,
  Sinni 19.8%+0.1%, Pertusillo 17.9%, Fortore 10.5%, Locone 7.0%, wells 16.3%).
- Regione Puglia press release on the Fortore–Locone–Ofanto interconnection
  (2023): it will let the Fortore scheme feed "i popolosi comuni della fascia
  costiera sino a Bari (capoluogo compreso)".

## How the category was derived

- **Lecce (96, `medium`).** A published provincial share: 80% of the drinking
  water supplied to the province's residents comes from the deep local aquifer.
  Wells and springs both count as Groundwater.
- **Foggia (46, `low`).** A published provincial share: 75% from the Occhito
  reservoir, i.e. surface water. The remaining 25% is springs, Locone/Ofanto and
  wells, all well below half.
- **Taranto (29, `low`).** AQP calls the Sinni–Pertusillo reservoirs the
  prevalent source for the province; no share is given and wells are a secondary
  source, so the category rests on the word "prevalentemente".
- **Bari (41), Brindisi (20), BAT (10): `needs check`, no category.** For each,
  the sources name *both* a spring-fed and a reservoir-fed supply line (Bari:
  Sele-Calore branch + Pertusillo; Brindisi: Sele + Pertusillo/Sinni; BAT:
  Canale Principale + Locone/Ofanto) and give no share. Under the majority rule
  no kind can be claimed.
- **15 Foggia comuni: `needs check`.** The plan puts them outside the ordinary
  AQP mix (autonomous management, municipal networks, or the separate "Schema
  Molisano Destro") and names no source type for them.

## What was not searched

- **No comune was searched one by one.** The dataset-first pass took the whole
  time box: the AQP per-comune water-quality lookup
  (`aqp.it/scopri-acquedotto/qualita-acqua`) is a dynamic POST/autocomplete form,
  not per-comune pages with stable URLs, and aqp.it did not respond from this
  network on 2026-12-10 (its pages were read through the Wayback Machine).
  No row is marked `not searched (time box)` because every comune does have a
  documented operator and a documented set of source kinds; the ones without a
  share are `needs check`.
- **Per-comune or per-zone shares** for Bari, Brindisi and BAT are the main
  gap. The next places to look: AQP's Water Safety Plan documents (AQP says
  controls will move from "base comunale" to "zone di fornitura"), the ATO
  tariff files on autoritaidrica.puglia.it (unreachable for the plan's district
  ZIPs here), and the DGR 1192/2024 / DGR 85/2021 well lists (per-comune wells,
  but capacity, not delivered share).
- **The 2011 Brindisi statement is the oldest source in the file**; a newer
  provincial statement would be worth replacing it.
- Not used: ISTAT Censimento delle acque 2020 (regional only; it is the current
  regional average, Puglia 45% groundwater / 55% surface), ARERA (no source
  type), Eurostat (excluded by the rules), EEA WISE DWD supply zones (no
  source-type field).

## Warnings for the merge

- **All 171 `found` rows are province-level, not per-comune.** Lecce is
  `medium` (a published 80% share), Foggia and Taranto are `low` (a published
  75% share and a qualitative "prevalently"). If the maintainer prefers to keep
  the labelled ISTAT regional average over an area figure, these rows can be
  treated as `average`-like; nothing in the file is a measurement for a single
  comune.
- **Bari province (41 comuni, 1.22 M people) and BAT (10 comuni, 0.38 M) have no
  category.** They will fall back to the ISTAT regional average. That is the
  largest remaining gap in the file.
- **No `high` confidence anywhere.**
- **Mixed is not used.** Where two kinds are documented without a share the row
  is `needs check` rather than `Mixed`, because "Mixed" would itself be a claim
  (no kind above 50%) that the sources do not make.
- **`current_category` / `current_value_type` are blank** for every row: no
  averages are stored in this file.
- **Population** is GISCO `POP_2021` for every row; no blanks.
- **IDs** are GISCO LAU 2021 with leading zeros (`071001`…`110001`); 257 unique,
  all present in `lau_2021_list.csv`, all matching `IT_ITF4/municipalities.csv`.
- **Source URLs.** The AQP rows cite a Wayback snapshot because the live site was
  unreachable; the other three sources were opened live. Every URL in the CSV was
  opened and its wording checked against the `evidence` text.

## Five rows rechecked (2026-12-10)

| lau_id | Comune | Category | URL opened | Quote found |
|---|---|---|---|---|
| 071024 | Foggia | Surface water, low | AQP crisis FAQ (snapshot) | "La provincia di Foggia, oggi alimentata per il 75% dall'invaso di Occhito…" ✔ |
| 071029 | Manfredonia | Surface water, low | same | same paragraph ✔ |
| 075035 | Lecce | Groundwater, medium | ASL Lecce/ARPA report PDF | "l'80% dell'acqua potabile fornita ai cittadini della provincia di Lecce proviene dalla nostra falda" ✔ |
| 075031 | Gallipoli | Groundwater, medium | same | same paragraph ✔ |
| 073027 | Taranto | Surface water, low | AQP crisis FAQ (snapshot) | "alimentata prevalentemente dallo schema idrico extraregionale Sinni-Pertusillo" ✔ |

Also rechecked: 074001 Brindisi (`needs check`; PTCP §7.2 quote present in the
downloaded PDF) and 072006 Bari (`needs check`; the PdA Relazione carries both
"la diramazione per Bari" and "verso il capoluogo attraverso la Gioia–Bari").
