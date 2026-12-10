# Canton Ticino (CH-TI) — main drinking-water source per municipality

Output: `data/search/CH_TI.csv` — **115 rows**: the 111 inhabited comuni of the LAU 2021 list, the two
`Comunanza Cadenazzo/Monteceneri` units (shared communal property, population 0) and the two lake LAU
areas (`Lago di Lugano (ohne Campione, I)`, `Lago Maggiore`). Municipality list: `CH_TI/municipalities.csv`
(spatial join, see below); table built by `CH_TI/build_ch_ti.py`.

## Result in one line

**21 of 115 rows are `found` (56,433 people, 16 % of the file's population)**, all of them **Groundwater**;
9 rows are `needs check` (37,964 people) and 85 are `no source found`, of which 74 were not searched
inside the time box. This is a **partial** file: Ticino has ~110 small municipal water utilities, each
publishing its own label, so the per-comune work is long and could not be finished in one session.

| status | rows |
|---|---|
| found | 21 |
| needs check | 9 |
| no source found | 85 (11 searched and documented, 74 `not searched (time box)`) |

| found_category | rows |
|---|---|
| Groundwater | 21 |
| Surface water / Mixed / Bank filtration | 0 |

| confidence | rows |
|---|---|
| high | 13 |
| medium | 8 |
| low | 0 |

Nothing in Ticino was typed from a national or cantonal average; the 21 rows each rest on the
municipality's or its utility's own statement.

## Municipality list

Swiss LAU IDs (`CH0001`…) do not encode the canton, so the list is a spatial join
(`CH_TI/build_municipalities.py`): the official canton polygon of the swisstopo/geo.admin.ch layer
`ch.swisstopo.swissboundaries3d-kanton-flaeche.fill` (feature `21`, 2,815 km²), the representative point
of every Swiss LAU 2021 polygon (`data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp`, `CNTR_CODE == 'CH'`,
2,242 units) inside it. **115 units**; a cross-check with the area join (more than 50 % of the LAU area
inside the canton) returns exactly the same 115.

**Not 106.** The brief expected about 106 comuni; LAU 2021 is the 1 January 2021 state and still has
units that have merged since: Maroggia and Rovio (now Val Mara, 2022), Croglio, Monteggio, Ponte Tresa
and Sessa (now Tresa, 2022). They are kept because `lau_id` must be the LAU 2021 code, and they are
marked `not searched (time box)`. The two `Comunanza Cadenazzo/Monteceneri` units (CH5391, CH5394) are
shared communal property with population 0, not comuni.

## Existing trinkwasser.ch values: 6 of 115

`data/places_ch_communes.csv` holds 514 trinkwasser.ch rows, but only **six** fall in Ticino:
**Lugano (Mixed, 2025), Bellinzona (Mixed, 2025), Collina d'Oro (Groundwater, 2025),
Monteceneri (Groundwater, 2025), Novazzano (Groundwater, 2022), Brissago (Groundwater, 2025)**.
Those six rows record `current_category` / `current_value_type = original` in this file and were **not**
re-researched, as the brief asks. `data/places_ch_communes.csv` was not modified.

## Datasets and leads (details in `data/search/CH/leads.md`)

Twelve Ticino leads were added to `CH/leads.md` before any comune search; the useful ones:

| Source | URL | What it gave |
|---|---|---|
| Associazione Acquedotti Ticinesi (AAT) — member list | https://www.acquedotti.ch/soci/ | **Index, not an origin**: the operator of nearly every comune (AIL Lugano, AMB Bellinzona, AIM Mendrisio, AGE/SIBM Chiasso, Locarnese Ente Acqua, Azienda Intercomunale Acqua Potabile Caslano, AMS Stabio, ~90 municipal services). Used to find whose page to read. |
| cca-lab.ch — «Etichette acqua distribuita» | https://www.cca-lab.ch/analisi-acque/etichette-acqua-distribuita/ | Hosts the legally required **water labels of AIL SA** (32 distribution zones) and **AGE SA** (5 attachments). The AIL PDFs are mostly image-only and were read by rendering/OCR — check any figure before reuse. |
| AIL SA — Etichettatura 2026 | https://www.ail.ch/privati/acqua/informazioni/etichettatura.html | «Provenienza dell'acqua» per comune/quartiere: `acqua di sorgente` (Arogno), `acqua di falda` (Cadempino), `miscela di acque di sorgenti e falda` (Pura), `miscela di acque di sorgenti, falda, lago e fiume` (Lugano and most quartieri). |
| AIL SA — La rete di distribuzione | https://www.ail.ch/privati/acqua/informazioni/la-rete-di-distribuzione.html | System-wide: Vedeggio water table ≈ 25 % of the Lugano aqueduct's demand, Monte Tamaro springs, Lake Ceresio as «riserva strategica», small purchases. No lake/spring share. |
| AGE SA — Etichettatura 2025 (attachments) | https://www.cca-lab.ch/etichettatura-acque/ | Which source feeds which Basso Mendrisiotto comune: Prà Tiro well → Balerna, Chiasso, Novazzano; Rovagina spring → Chiasso, Morbio Inferiore, Novazzano; Seseglio well → Seseglio; Prà Grand wells → Vacallo's lower network. |
| Azienda Multiservizi Bellinzona (AMB) | https://www.amb.ch/privati/acqua/analisi-acqua-potabile-zone-di-ticino-e-bellinzona/ | One label per quartiere with a «Provenienza» line: `Acqua sorgiva e acqua di falda` (main network), `Acqua sorgiva` (Daro-Artore). |
| Locarnese Ente Acqua (LEA) | https://lea-ti.ch/it/informazioni/comprensorio-servito/ | Operator of Locarno, Losone and Muralto since 1.1.2024, with inhabitants and volumes; **no origin published** → the three rows are `needs check`. |
| Cantone Ticino — UPAAI / PCAI | https://www4.ti.ch/dt/da/spaas/upaai/temi/acqua-protezione-e-approvvigionamento/protezione-e-approvvigionamento/approvvigionamento-idrico/pcai/comprensori-e-stato-davanzamento | The cantonal supply plan **does** collect, per comune, «la portata delle sorgenti; le concessioni di sfruttamento delle falde o di acque superficiali», but the comprensorio reports are not published online (verdict `no source type` for what is online). |
| Cantone Ticino — Laboratorio cantonale | https://www4.ti.ch/dss/dsp/lc/informazioni-e-servizi/dettaglio?tx_tichdsslabcantonale_lcschede%5Baction%5D=show&tx_tichdsslabcantonale_lcschede%5Bcontroller%5D=Scheda&tx_tichdsslabcantonale_lcschede%5Bidc%5D=x&tx_tichdsslabcantonale_lcschede%5Bscheda%5D=11&cHash=1048605d2dff7ff6d26ff91633fdba7c | Per-comune trace elements and hardness — chemistry only, never the origin. |
| Geoportale Ticino | https://map.geo.ti.ch/s/protezione_acque | The public water theme has waste layers only; no supply or intake layer. |

**No region-wide register exists in the open.** Unlike Geneva (one operator, four origin zones) or Vaud
(one commune → distributor table), Ticino publishes its origin data comune by comune in ~110 labels,
and the cantonal plan that holds the data is not online. That is the structural reason for the low
coverage here.

## Method

1. Municipality list by spatial join (`CH_TI/build_municipalities.py`).
2. Leads first (12 rows in `CH/leads.md`), then the operators: AIL, AGE/SIBM, AMB, LEA, AAT index.
3. Gap pass, largest population first: the comune's own website (or its utility's), looking for
   `etichettatura`, `provenienza dell'acqua`, `sorgenti`, `falda`, `pozzi`, `captazione a lago`. Two
   crawlers (`CH_TI/crawl_municipal_sites.py`) fetched the homepage, one navigation level and the
   sitemap of each comune with a resolvable domain (91 of 113), and kept the water pages.
4. Reading rules applied as in `CONTRIBUTING.md`: springs and wells are **Groundwater**; a share above
   50 % (or "perlopiù"/"esclusivamente") gives that kind; a list of four kinds with no share is
   **`needs check`**, not `Mixed`.
5. `needs check` where the operator is named but no source kind is published (LEA) or where a mix is
   named without shares (Melide, Vico Morcote, Massagno, Morcote, Muzzano, Coldrerio).

## What was not found / not searched

- **74 comuni `not searched (time box)`** — the small ones, all below 3,000 inhabitants; the full list is
  in the CSV (`notes = not searched (time box)`), largest first: Agno (4,314), Caslano (4,191),
  Paradiso (4,144), Riviera (4,103), Stabio (4,391) and then everything smaller. This is where the next
  session should continue.
- **11 comuni searched, nothing usable**: Minusio, Mendrisio, Biasca, Gambarogno, Arbedo-Castione,
  Losone/Arcegno (frazione), and others whose water page describes the service, the regulations and the
  fees but never the origin.
- **The cantonal register is closed**: the PCAI comprensorio reports (spring yields, groundwater and
  surface-water concessions **per comune**) exist but are not published; asking UPAAI is the single
  highest-value action left for Ticino. The SVGW *Wasserstatistik* (per-utility water gained by source)
  is behind a members' login.
- **The Mendrisiotto consortium**: coldrerio.ch says 60 % of its water comes from the «Consorzio
  Acquedotto Regionale del Mendrisiotto (CARM)», and CARM also feeds Mendrisio and Stabio, but no CARM
  website or statement was found in this session. If CARM's source is found, ~20,000 more people can be
  typed from one page.
- `needs check` is **not** a failure of the search: for Locarno, Losone and Muralto the operator is
  known and its served area confirmed, but LEA does not publish where the water comes from.

## Merge warnings

1. **Bellinzona conflicts with the existing value.** trinkwasser.ch gives Bellinzona `Mixed` (2025);
   AMB's own per-zone labels say «Provenienza: Acqua sorgiva e acqua di falda», i.e. **Groundwater**.
   The row keeps the existing value (the brief says not to re-research the six covered comuni) and the
   conflict is written into its `notes`. Whoever merges should decide whether to override.
2. **Lugano is `Mixed` in trinkwasser.ch and would not be better from AIL.** AIL's labels give a
   four-kind mixture with no shares, so a fresh search would land on `needs check`, not on a category.
3. **21 rows, all Groundwater, 16 % of the population** — the map will show most of Ticino unchanged
   (on the national average). This file must not be read as "Ticino is groundwater"; the sample is the
   mountain and Malcantone comuni, which are spring-fed, while the big lake-side towns (Lugano,
   Locarno, Mendrisio, Chiasso) are the ones still open.
4. **Utility-level rows.** Balerna, Chiasso and Morbio Inferiore rest on AGE's attachments, which say a
   given source supplies a comune «in maniera totale oppure parziale e in quantità variabili» — no share.
   They are `medium` and say `utility-level` in `notes`. The three comuni are also fed by other AGE
   sources that the five attachments do not cover.
5. **Melide and Vico Morcote mix a spring with purchased/lake water** and publish no share; both are
   `needs check`. Vico Morcote has a **lake intake** (filtered through quartz sand): if a share is found,
   it may well become `Surface water` or `Mixed`.
6. **AIL labels are image-only PDFs.** Most of the AIL `Etichettatura 2026` files contain no text layer;
   the origin line was read by rendering the page and OCR. Re-open the PDF before quoting it.
7. **LAU 2021 vs today**: six LAU units here have since merged (Maroggia, Rovio, Croglio, Monteggio,
   Ponte Tresa, Sessa). They are `not searched (time box)`; the successor comuni (Val Mara, Tresa) are
   not in the LAU list.
8. **No lake LAU area is typed**: `CH9710` and `CH9711` have population 0 and no supply.
9. Municipality names follow LAU 2021 (`Prato (Leventina)`, `Bosco/Gurin`).

## Reuse terms (see `data/search/CH/reuse.csv`)

| reuse | found rows |
|---|---|
| not allowed | 13 |
| not stated | 7 |
| not checked | 1 (Castel San Pietro: its footer rendered as binary, terms not read) |

Sources behind `found` rows that are **not allowed**: **AIL SA** (ail.ch, "All Rights Reserved" — 4 rows),
**AGE SA** (age-sa.ch, «TUTTI I DIRITTI RISERVATI» — 3 rows), **Locarnese Ente Acqua** (© LEA, for the
`needs check` rows) and the comuni of Ascona, Capriasca, Lumino, Mergoscia, Aranno, Vacallo, Vico
Morcote and Coldrerio, whose footers say «tutti i diritti riservati». Comuni with only a bare © or no
line at all (Gordola, Cevio, Faido, Canobbio, Manno, Vernate, Melide, Bioggio) are `not stated`.
The facts (a category derived from a published label) are recorded; republishing the wording needs the
maintainer's decision.

## Five rechecked `found` rows (2026-12-10)

Each URL was re-opened after the file was written and the quoted wording compared with the live page.

| lau_id | municipality | category | What was checked | Result |
|---|---|---|---|---|
| CH5310 | Cevio | Groundwater | cevio.ch/istituzionali/azienda-acqua-potabile/ — «L'acqua erogata è esclusivamente di provenienza sorgiva» | ✔ |
| CH5226 | Capriasca | Groundwater | capriasca.ch/AAP — «60% di essa è costituita da acqua di sorgente e l'altro 40% da acqua di falda» | ✔ |
| CH5194 | Manno | Groundwater | manno.ch «Acqua-potabile.html» — «i restanti due terzi provengono dalle sorgenti di proprietà del Comune» | ✔ |
| CH5108 | Gordola | Groundwater | gordola.ch «Approvvigionamento idrico» — «Tutta l'acqua erogata proviene dalle sorgenti» | ✔ |
| CH5242 | Balerna | Groundwater | cca-lab.ch «2025-Pra-Tiro» PDF — «Questa falda alimenta … i comuni di Balerna, Chiasso e Novazzano» | ✔ |
| CH5162 | Cadempino | Groundwater | cca-lab.ch AIL «28.-Etichettatura-Cadempino-2» PDF (image → rendered) — «Provenienza dell'acqua: acqua di falda» | ✔ |

## Files

| File | Contents |
|---|---|
| `data/search/CH_TI.csv` | the search table (115 rows) |
| `data/search/CH_TI/municipalities.csv` | LAU 2021 list from the spatial join (115 units) |
| `data/search/CH_TI/build_municipalities.py` | builds the municipality list |
| `data/search/CH_TI/build_ch_ti.py` | writes the CSV from the evidence collected below |
| `data/search/CH_TI/crawl_municipal_sites.py` | the crawler (homepage + one nav level + sitemap) that found the water pages of 91 comuni; it writes to `/tmp`, no page is committed |
| `data/search/CH/leads.md` | 12 Ticino leads appended (51 checked leads for Switzerland in total) |
| `data/search/CH/reuse.csv` | 29 rows appended for the Ticino sources |
