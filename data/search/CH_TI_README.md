# Canton Ticino (CH-TI) — main drinking-water source per municipality

Output: `data/search/CH_TI.csv` — **115 rows**: the 111 inhabited comuni of the LAU 2021 list, the two
`Comunanza Cadenazzo/Monteceneri` units (shared communal property, population 0) and the two lake LAU
areas (`Lago di Lugano (ohne Campione, I)`, `Lago Maggiore`). Municipality list: `CH_TI/municipalities.csv`
(spatial join, see below); table built by `CH_TI/build_ch_ti.py`.

## Result in one line

**35 of 115 rows are `found` (123,092 people, 35 % of the file's population)**, 34 of them **Groundwater**
and one **Mixed**; 8 rows are `needs check` (19,244 people) and 72 are `no source found`, of which 62 were
not searched inside the time box.

| status | rows | people |
|---|---|---|
| found | 35 | 123,092 |
| needs check | 8 | 19,244 |
| no source found | 72 (62 `not searched (time box)`, 10 documented: 4 searched, 6 with an existing trinkwasser.ch value) | 209,155 |

| found_category | rows |
|---|---|
| Groundwater | 34 |
| Mixed | 1 |
| Surface water / Bank filtration | 0 |

| confidence | rows |
|---|---|
| high | 17 |
| medium | 14 |
| low | 4 |

Nothing in Ticino was typed from a national or cantonal average; every `found` row rests on the
municipality's, its utility's or the canton's own statement. **The file is still partial**: Ticino has ~110
small municipal water utilities, each publishing its own label, and the one cantonal register that holds
the data per comune (the PCAI comprensorio reports) is not online.

### This pass (search/ch-ti2, 2026-12-10)

The first pass reached 21 found (56,433 people, 16 %) with 9 `needs check`. This follow-up closed the
largest gaps and cut the `needs check` set to 8:

* **22 rows changed**: 14 from `needs check`/`no source found` to `found` (Locarno, Mendrisio, Losone,
  Stabio, Caslano, Paradiso, Tenero-Contra, Coldrerio, Muralto, Melano, Rovio, Maroggia, Sant'Antonino,
  Breggia — 66,659 people); 3 from `no source found` to `needs check` (Agno, Riviera, Orselina); 5
  `needs check` rows rewritten with better evidence and notes (Massagno, Melide, Muzzano, Morcote,
  Vico Morcote — their operators publish the kinds without a share, and no share was found).
* The decisive new source is the **Gran Consiglio subsidy reports** (one per subsidised supply work), which
  name the producer and the kind of water: that is how Locarno, Losone, Muralto, Tenero-Contra and part of
  Orselina were typed. It is reusable for the comuni still open (see "What is left").

## Municipality list

Swiss LAU IDs (`CH0001`…) do not encode the canton, so the list is a spatial join
(`CH_TI/build_municipalities.py`): the official canton polygon of the swisstopo/geo.admin.ch layer
`ch.swisstopo.swissboundaries3d-kanton-flaeche.fill` (feature `21`, 2,815 km²), the representative point
of every Swiss LAU 2021 polygon (`data/raw/gisco_lau/LAU_RG_01M_2021_4326.shp`, `CNTR_CODE == 'CH'`,
2,242 units) inside it. **115 units**; a cross-check with the area join (more than 50 % of the LAU area
inside the canton) returns exactly the same 115.

**Not 106.** The brief expected about 106 comuni; LAU 2021 is the 1 January 2021 state and still has
units that have merged since: Maroggia and Rovio (now Val Mara, 2022), Croglio, Monteggio, Ponte Tresa
and Sessa (now Tresa, 2022). They are kept because `lau_id` must be the LAU 2021 code. The two
`Comunanza Cadenazzo/Monteceneri` units (CH5391, CH5394) are shared communal property with population 0,
not comuni.

## Existing trinkwasser.ch values: 6 of 115

`data/places_ch_communes.csv` holds 514 trinkwasser.ch rows, but only **six** fall in Ticino:
**Lugano (Mixed, 2025), Bellinzona (Mixed, 2025), Collina d'Oro (Groundwater, 2025),
Monteceneri (Groundwater, 2025), Novazzano (Groundwater, 2022), Brissago (Groundwater, 2025)**.
Those six rows record `current_category` / `current_value_type = original` in this file and were **not**
re-researched, as the brief asks. `data/places_ch_communes.csv` was not modified.

## Datasets and leads (details in `data/search/CH/leads.md`)

Twelve Ticino leads were added before the first comune search, twelve more in this pass (232 checked
leads for Switzerland in total). The useful ones:

| Source | URL | What it gave |
|---|---|---|
| **Gran Consiglio — Rapporto 8617 R (30.10.2025)** | https://www4.ti.ch/fileadmin/POTERI/GC/allegati/rapporti/29491_8617%20R.pdf | **New in this pass.** LEA «si occupa della produzione e distribuzione dell'acqua potabile ai Comuni di Locarno, Losone e Muralto»; its Morettina wells «captano l'acqua dallo strato superiore della falda freatica» and are «l'indispensabile fonte di approvvigionamento». Typed Locarno, Losone, Muralto (and Orselina in part). |
| **Gran Consiglio — Rapporto 8611 R (30.10.2025)** | https://www4.ti.ch/fileadmin/POTERI/GC/allegati/rapporti/29488_8611%20R.pdf | **New.** Tenero-Contra: the Valle dei Mulini springs feed the upper network, the intercommunal Brere wells the lower one. Typed Tenero-Contra. |
| **Corriere del Ticino, 22.07.2026** — «Da dove arriva l'acqua del Mendrisiotto?» | https://www.cdt.ch/news/ticino/da-dove-arriva-lacqua-del-mendrisiotto-un-labirinto-sotto-i-piedi-434759 | **New.** The only text found that names the intake per comune, quoting the operators: Mendrisio (Prati Maggi wells, Paolaccio springs), Coldrerio (water from Novazzano and Stabio), Stabio (its own well), Chiasso (Rovagina spring supported by the Prà Tiro well). Typed Mendrisio and Coldrerio. |
| **Comune di Val Mara — MM 9-26 (29.10.2026)** | https://www.valmara.ch/MM-09-26-Approvazione-convenzione-Acquedotto-Regionale-del-Mendrisiotto-3406ac00?MasterId=g1_229&i=1&vis=3 | **New.** «L'approvvigionamento idrico di Val Mara si fonda sul pozzo di captazione di Sovaglia, sulle sorgenti di Rovio e Melano e … sul pozzo di Maroggia». Typed Melano, Rovio, Maroggia (low: the statement is per merged comune). |
| **PCAI Malcantone — rapporto conclusivo 2011** | https://bioggio.ch/MM-2012-05-concernente-la-costituzione-del-Consorzio-per-la-realizzazione-e-la-gestione-delle-opere-di-interesse-regionale-d-approvvigionamento-idrico-per-i-Comuni-di-Agno-Alto-Malcantone-Aranno-Bedigliora-Bioggio-Cademario-Croglio-Curio-Mi-6ac6ec00?i | **New.** The four Malcantone supply areas **with their base source**, e.g. «Basso Malcantone (Caslano, Magliaso, Ponte Tresa e Pura) … fa capo alla falda del delta della Magliasina». Typed Caslano. |
| **Comune di Losone — MM 055 (12.09.2023)** | https://www.losone.ch/MM-no-055-Mandato-di-prestazione-concessione-a-Locarnese-Ente-Acqua-LEA-per-la-gestione-totale-del-Servizio-di-approvvigionamento-e-distribuzione-dell-acqua-potabile-a-Losone-fdff9f00 | **New.** «Assoluta dipendenza dai pozzi di captazione alla Morettina»; typed Losone (high). Also describes what the PCAI comprensorio studies collect per comune. |
| **Locarnese Ente Acqua — Rendiconto esercizio 2024** | https://lea-ti.ch/media/1k3jgcd5/rendiconto-esercizio-2024.pdf | **New.** LEA's works: «i pozzi alla Morettina, il comparto delle sorgenti alla Cusorina e il serbatoio Paradiso». Confirms wells + springs, no lake intake. |
| **Azienda Comunale di Stabio (AMS)** | https://amstabio.ch/acqua/qualita | **New.** «Provenienza – Pozzo Santa Margherita (acqua di falda)»; the network page adds the 15 m well, the Savoy emergency well and the two San Pietro springs out of service. Typed Stabio. |
| **Comune di Breggia — Servizio approvvigionamento idrico** | https://www.comunebreggia.ch/Acqua-Potabile | **New.** Lists its five karst spring groups per frazione, plus AIM water for Roncapiano and Scudellate. Typed Breggia. |
| **Comune di Sant'Antonino — Azienda Acqua Potabile** | https://www.santonino.ch/ambiente-e-territorio/azienda-acqua-potabile | **New.** «circa il 95% … è il pompaggio della falda in zona Boschetti … le captazioni sorgive … circa il 5%». Typed Sant'Antonino. |
| **Comune di Paradiso — Guida del Comune (2010), capitolo Acquedotto** | http://www.paradiso.ch/pdf/pubblicazioni/opuscoloParadiso.pdf | **New.** The 2009 production table: springs 680,163 m³, lake 792,302 m³, AIL 95,969 m³. Typed Paradiso `Mixed`. |
| **Comune di Riviera — MM 4/2017** | https://www.comuneriviera.ch/Messaggio-Municipale-42017-Scioglimento-delle-aziende-comunali-acqua-potabile-di-Cresciano-Iragna-e-Lodrino-e-integrazione-del-servizio-di-distribuzione-dell-acqua-potabile-nella-gestione-ordinaria-del-nuovo-Comune-di-Rivierapdf-51347100?i=1 | **New.** «captazioni a riale, sorgenti e pozzi in falda» with a per-quarto table. Three kinds, no share → `needs check`. |
| Associazione Acquedotti Ticinesi (AAT) — member list | https://www.acquedotti.ch/soci/ | **Index, not an origin**: the operator of nearly every comune. |
| cca-lab.ch — «Etichette acqua distribuita» | https://www.cca-lab.ch/analisi-acque/etichette-acqua-distribuita/ | Hosts the water labels of **AIL SA** (32 zones) and **AGE SA** (5 attachments). The AIL PDFs are image-only (read by rendering/OCR). |
| AIL SA — Etichettatura 2026 | https://www.ail.ch/privati/acqua/informazioni/etichettatura.html | «Provenienza dell'acqua» per comune/quartiere. |
| AIL SA — La rete di distribuzione | https://www.ail.ch/privati/acqua/informazioni/la-rete-di-distribuzione.html | 103 springs on Monte Tamaro (Cusello), Vedeggio water table ≈ 25 % of the Lugano aqueduct's demand, Lake Ceresio as «riserva strategica». No share. |
| AGE SA — Etichettatura 2025 (attachments) | https://www.cca-lab.ch/etichettatura-acque/ | Which source feeds which Basso Mendrisiotto comune (Prà Tiro, Rovagina, Seseglio, Prà Grand). |
| Azienda Multiservizi Bellinzona (AMB) | https://www.amb.ch/privati/acqua/analisi-acqua-potabile-zone-di-ticino-e-bellinzona/ | One label per quartiere with «Provenienza»: `Acqua sorgiva e acqua di falda`, `Acqua sorgiva`, and for Moleno/Preonzo `Acqua da riale`. Note: **AMB does use stream water** in part of the Bellinzona comprensorio. |
| Locarnese Ente Acqua (LEA) | https://lea-ti.ch/it/informazioni/comprensorio-servito/ | Operator of Locarno, Losone and Muralto since 1.1.2024, with inhabitants and volumes. |
| Cantone Ticino — UPAAI / PCAI | https://www4.ti.ch/dt/da/spaas/upaai/temi/acqua-protezione-e-approvvigionamento/protezione-e-approvvigionamento/approvvigionamento-idrico/pcai/comprensori-e-stato-davanzamento | The PCAI status sheet (I1-R-1, January 2025): the 29 comprensori and their adoption dates. The comprensorio reports themselves are still not published. |
| Consorzio Acquedotto Regionale del Mendrisiotto (ARM) | https://www.consorzio-arm.ch/ | Ten member comuni; the lake plant at Riva San Vitale starts in 2027 and will cover up to 60 % of the district's demand. Not yet a current source. |
| Cantone Ticino — Laboratorio cantonale | https://www4.ti.ch/dss/dsp/lc/informazioni-e-servizi/dettaglio?tx_tichdsslabcantonale_lcschede%5Baction%5D=show&tx_tichdsslabcantonale_lcschede%5Bcontroller%5D=Scheda&tx_tichdsslabcantonale_lcschede%5Bidc%5D=x&tx_tichdsslabcantonale_lcschede%5Bscheda%5D=11&cHash=1048605d2dff7ff6d26ff91633fdba7c | Per-comune trace elements and hardness — chemistry only, never the origin. |
| Geoportale Ticino | https://map.geo.ti.ch/s/protezione_acque | The public water theme has waste layers only; no supply or intake layer. |

**No region-wide register exists in the open.** Unlike Geneva (one operator, four origin zones) or Vaud
(one commune → distributor table), Ticino publishes its origin data comune by comune in ~110 labels, and
the cantonal plan that holds the data per comune is not online. The best remaining structured source is
the **Gran Consiglio's subsidy reports**, one per subsidised supply work, which name the producer and the
kind (see "What is left").

## Method

1. Municipality list by spatial join (`CH_TI/build_municipalities.py`).
2. Leads first (24 rows in `CH/leads.md`), then the operators: AIL, AGE/SIBM, AMB, LEA, AAT index.
3. Gap pass, largest population first: the comune's own website (or its utility's), looking for
   `etichettatura`, `provenienza dell'acqua`, `sorgenti`, `falda`, `pozzi`, `captazione a lago`.
4. Reading rules applied as in `CONTRIBUTING.md`: springs and wells are **Groundwater**; a share above
   50 % (or "perlopiù"/"esclusivamente") gives that kind; a list of several kinds with no share is
   **`needs check`**, not `Mixed`.
5. `needs check` where several kinds are named without shares (Massagno, Muzzano, Morcote, Melide,
   Vico Morcote, Ollon-like cases), or the operator is known but part of the supply is undocumented
   (Orselina), or three kinds are listed (Riviera, Agno).

## What is left

* **62 comuni `not searched (time box)`**, largest first: Torricella-Taverne (3,104), Cadenazzo (2,942),
  Cugnasco-Gerra (2,782), Riva San Vitale (2,654), Terre di Pedemonte (2,625), Maggia (2,609),
  Savosa (2,199), Serravalle (2,075), Comano (2,047), Ponte Capriasca (1,907), Vezia (1,877),
  Sorengo (1,835), Acquarossa (1,813) … then everything smaller.
* **8 `needs check`** (19,244 people): Massagno, Agno, Riviera, Melide, Muzzano, Orselina, Morcote,
  Vico Morcote. Each names its operator and its sources, but no share (or, for Orselina, only part of the
  supply is documented).
* **4 comuni searched with no usable statement**: Minusio, Biasca, Gambarogno, Arbedo-Castione (their
  water pages describe the service, the regulations and the fees, never the origin). Six further
  `no source found` rows are the comuni that already carry a trinkwasser.ch value (Lugano, Bellinzona,
  Collina d'Oro, Monteceneri, Novazzano, Brissago), recorded but not re-researched.
* **The cantonal register is still closed**: the PCAI comprensorio reports (spring yields, groundwater and
  surface-water concessions per comune) exist but are not published; asking UPAAI remains the single
  highest-value action. The SVGW *Wasserstatistik* is behind a members' login.
* **Next method that works**: search `www4.ti.ch/fileadmin/POTERI/GC/allegati/rapporti/` for the Gran
  Consiglio report of each subsidised work (they are numbered R-8xxx): every report describes the
  comune's sources, the frazioni they feed and often the volumes. The same holds for the comuni's own
  "messaggi municipali" (Losone 055, Val Mara 9-26, Riviera 4/2017, Paradiso 11/2020 and others).
* **The Mendrisiotto lake plant changes the answer from 2027**: ARM's intake at Riva San Vitale will
  supply up to 60 % of the district, and Coldrerio, Castel San Pietro and Breggia will then be supplied
  entirely or mostly by lake water (CdT 10.11.2026). The rows record today's sources.

## Merge warnings

1. **Bellinzona conflicts with the existing value.** trinkwasser.ch gives Bellinzona `Mixed` (2025);
   AMB's own per-zone labels say «Provenienza: Acqua sorgiva e acqua di falda» for the main network but
   `Acqua da riale` (stream water) for Moleno/Preonzo, i.e. the comprensorio really does mix kinds. The
   row keeps the existing value (the brief says not to re-research the six covered comuni) and the
   conflict is written into its `notes`.
2. **Lugano is `Mixed` in trinkwasser.ch and would not be better from AIL.** AIL's labels give a
   four-kind mixture with no shares, so a fresh search would land on `needs check`, not on a category.
3. **Paradiso is the only `Mixed` row**, and it is `low`: the shares come from the commune's 2009
   production volumes (lake 50.5 %, springs 43.3 %, AIL 6.2 %) and the lake plant was replaced in 2024.
   If the maintainer prefers 2026 data only, it should go back to `needs check`.
4. **Utility-level rows.** Locarno, Losone, Muralto (LEA), Mendrisio (AIM), Tenero-Contra, Caslano,
   Melano/Rovio/Maroggia (whole Val Mara) and the AGE rows rest on the operator's or the canton's
   statement, not on a per-comune share; `notes` say `utility-level` where that applies.
5. **The Val Mara trio is `low`**: the statement covers the merged comune, and the LAU units Melano,
   Rovio and Maroggia predate the merger.
6. **Orselina is supplied by LEA only in part** («approvvigionando anche in parte»): `needs check`.
7. **AIL labels are image-only PDFs** (re-read by rendering/OCR on 2026-12-10); re-open before quoting.
8. **LAU 2021 vs today**: six LAU units here have since merged (Maroggia, Rovio, Croglio, Monteggio,
   Ponte Tresa, Sessa). Three of them are now typed from the Val Mara statement; Croglio, Monteggio,
   Ponte Tresa and Sessa stay `not searched (time box)`; the successor comuni (Val Mara, Tresa) are not
   in the LAU list.
9. **No lake LAU area is typed**: `CH9710` and `CH9711` have population 0 and no supply.
10. Municipality names follow LAU 2021 (`Prato (Leventina)`, `Bosco/Gurin`).

## Reuse terms (see `data/search/CH/reuse.csv`)

| reuse | found rows (validator count) |
|---|---|
| not allowed | 19 |
| not stated | 14 |
| allowed with conditions | 1 (Losone MM 055: non-commercial + attribution) |
| not checked | 1 (Castel San Pietro: its footer rendered as binary, terms not read) |

Sources behind `found` rows that are **not allowed**: **AIL SA** (ail.ch, "All Rights Reserved"),
**AGE SA** (age-sa.ch, «TUTTI I DIRITTI RISERVATI»), the **Cantone Ticino** (ti.ch legal notice: reuse
only on prior written request), the **Corriere del Ticino** («Riproduzione riservata»), and the comuni
of Ascona, Capriasca, Airolo, Lumino, Mergoscia, Aranno, Vacallo, Coldrerio and Paradiso, whose footers
say «tutti i diritti riservati». Comuni with only a bare © or no line at all (Gordola, Cevio, Faido,
Canobbio, Manno, Vernate, Melide, Bioggio, Stabio, Agno, Breggia, Sant'Antonino, Riviera, Val Mara) are
`not stated`. The facts (a category derived from a published label) are recorded;
republishing the wording needs the maintainer's decision.

## Five rechecked `found` rows (2026-12-10, second pass)

Each URL was re-opened after the file was written and the quoted wording compared with the live page
(PDFs re-downloaded and re-parsed, the scanned Val Mara message re-OCR'd).

| lau_id | municipality | category | What was checked | Result |
|---|---|---|---|---|
| CH5113 | Locarno | Groundwater | 8617 R PDF — «falda freatica», «Locarno, Losone e Muralto», «l'indispensabile fonte di approvvigionamento» | ✔ all three present |
| CH5254 | Mendrisio | Groundwater | cdt.ch article — «Prati Maggi», «Paolaccio», «Arzo, Tremona e Besazio» | ✔ |
| CH5266 | Stabio | Groundwater | amstabio.ch/acqua/qualita — «Pozzo Santa Margherita», «acqua di falda» | ✔ |
| CH5171 | Caslano | Groundwater | bioggio.ch MM 2012-05 (PCAI-MAL) — «falda del delta della Magliasina», «Caslano, Magliaso, Ponte Tresa e Pura» | ✔ |
| CH5197 | Melano | Groundwater | valmara.ch MM 9-26 (scanned, re-OCR) — «Sovaglia», «sorgenti di Rovio e Melano» | ✔ |
| CH5108 | Gordola (first-pass row) | Groundwater | gordola.ch «Approvvigionamento idrico» — «Tutta l'acqua erogata proviene dalle sorgenti» | ✔ (text unchanged, 12 springs in Valle del Carcale, ~450,000 m³/yr) |

## Files

| File | Contents |
|---|---|
| `data/search/CH_TI.csv` | the search table (115 rows) |
| `data/search/CH_TI/municipalities.csv` | LAU 2021 list from the spatial join (115 units) |
| `data/search/CH_TI/build_municipalities.py` | builds the municipality list |
| `data/search/CH_TI/build_ch_ti.py` | writes the CSV from the evidence collected below |
| `data/search/CH_TI/crawl_municipal_sites.py` | the crawler (homepage + one nav level + sitemap) that found the water pages of 91 comuni; it writes to `/tmp`, no page is committed |
| `data/search/CH/leads.md` | 24 Ticino leads appended (232 checked leads for Switzerland in total) |
| `data/search/CH/reuse.csv` | 12 rows added in this pass (41 Ticino rows in total) |
