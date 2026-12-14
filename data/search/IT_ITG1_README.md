# Sicilia (ITG1) — main drinking-water source per comune

Output: `data/search/IT_ITG1.csv` — **390 rows**, one per GISCO LAU 2021 unit of the nine Sicilian
provinces (`LAU_ID` prefixes 081 Trapani, 082 Palermo, 083 Messina, 084 Agrigento, 085 Caltanissetta,
086 Enna, 087 Catania, 088 Ragusa, 089 Siracusa), total population 4,840,876 (POP_2021).
The list is `data/search/IT_ITG1/municipalities.csv`; the generators are
`data/search/IT_ITG1/build_csv.py` (rows), `fetch_siciliacque.py` and `parse_prga.py` (inputs).
No PDF, spreadsheet or crawled page is committed.

## Counts

| Status | Rows |
|---|---|
| found | 335 |
| needs check | 6 |
| no source found | 49 |
| **total** | **390** |

| found_category | Rows |
|---|---|
| Groundwater | 212 |
| Mixed | 99 |
| Surface water | 24 |
| blank (needs check / no source found) | 55 |

| Confidence | Rows |
|---|---|
| medium | 75 |
| low | 260 |
| blank | 55 |

| Province (LAU prefix) | found | needs check | no source found | total |
|---|---|---|---|---|
| 081 Trapani | 21 | 0 | 3 | 24 |
| 082 Palermo | 57 | 6 | 19 | 82 |
| 083 Messina | 104 | 0 | 4 | 108 |
| 084 Agrigento | 24 | 0 | 19 | 43 |
| 085 Caltanissetta | 22 | 0 | 0 | 22 |
| 086 Enna | 16 | 0 | 4 | 20 |
| 087 Catania | 58 | 0 | 0 | 58 |
| 088 Ragusa | 12 | 0 | 0 | 12 |
| 089 Siracusa | 21 | 0 | 0 | 21 |

Caltanissetta, Catania, Ragusa and Siracusa are complete. **Agrigento (19) and Palermo (19 + 6) are the gaps**,
with Enna (4), Trapani (3: two islands) and the four Aeolian comuni of Messina.

## What the evidence is

There is **no open table of the drinking-water source per comune** published by ISTAT, ARERA or ARPA
Sicilia. Three original sources were used instead.

### 1. Siciliacque — per-comune supply zone and its source (119 rows)

Siciliacque S.p.A. is the regional wholesale (sovrambito) supplier: it captures, treats and delivers
water to the municipal reservoirs of 1.3 million Sicilians in the provinces of Agrigento,
Caltanissetta, Enna, Trapani and parts of Palermo, Messina and Ragusa. Its quality page publishes,
for each comune it serves, the **Zona di Fornitura Idro-potabile (ZFI)** and, for each ZFI, the
**"Fonte di approvvigionamento della ZFI"**:

`https://www.siciliacque.it/chi-siamo/qualita-dell-acqua/` (the map data is the `window.poiData`
array in that page; `fetch_siciliacque.py` extracts it: 121 comune labels → 118 distinct comuni and
26 ZFI).

The 26 ZFI are single-kind or two-kind lists, e.g. `Sorgente Alcantara` (one spring), `Potabilizzatore
Ancipa` (one reservoir), `Potabilizzatore Garcia + Pozzi Favara di Burgio` (reservoir + well field).
Classification: **potabilizzatore = Surface water**, because Siciliacque's own infrastructure page
names the raw water of each plant — "Blufi fiume Imera meridionale; Troina invaso Ancipa; Piano Amata –
invasi Fanaco, Leone; Sambuca invaso Garcia; Gela invasi Ragoleto e Disueri"
(`https://www.siciliacque.it/chi-siamo/infrastrutture/`); **sorgente / pozzi / galleria drenante =
Groundwater**. A ZFI that mixes the two kinds, or a comune served by two ZFIs of different kinds, is
`Mixed` (Siciliacque publishes no share for a zone).

All of these rows are `confidence=low` and say **"utility-level"**: the ZFI is the bulk delivery
zone, and the comune's own distribution may add local sources.

### 2. Regione Siciliana, PRGA 2006 — per-comune resource lists (98 rows)

The regional water-supply plan (Piano Regolatore Generale degli Acquedotti, published as All. 17 of
the Piano di Tutela delle Acque) contains, for each of the nine ATOs, a "Tabella XX/C – Comuni
dell'ATO" and the R1–R4 tables of **wells, springs, reservoirs and river diversions**, each with the
"Bacino di utenza della risorsa" — the comuni and frazioni that receive that water — and the annual
volume used for drinking water:

`https://www.regione.sicilia.it/system/files/2021-07/all.17%20-%20prga.pdf` (1.8 MB, 18,500 lines of
text; `parse_prga.py` extracts 1,810 resources and 827 (resource, utenza) pairs covering 164 comuni).

`confidence=medium` when three or more resources of one kind are named and no resource of the other
kind; `low` otherwise.

**Known limitation, stated in `notes` of every such row:** the plan's reservoir (R3) and river
diversion (R4) tables point to the "tabelle di dettaglio" (SA/A1–A11, AG/A1–A6 …) instead of naming
the comuni they feed, and those detail tables are not in this PDF. A surface-water contribution
delivered through an inter-municipal or sovrambito aqueduct can therefore be missing from a list that
names only springs and wells. That is why **every Palermo-province comune whose only evidence was
"springs and wells" in the PRGA was moved to `needs check`** (6 rows, e.g. Monreale), and why the
PRGA rows should be read as "the sources this plan names for this comune", not as a complete mix.

### 3. Operator statements (36 rows)

| Comune(s) | Operator | Statement | Category | Confidence |
|---|---|---|---|---|
| Palermo | AMAP (ATO 1) | "le acque di invaso contribuiscono mediamente per circa il 50% degli approvvigionamenti"; the rest is 4 springs (Scillato, Risalaimi, Gabriele, Presidiana), 21 wells and 2 river diversions | Mixed | medium |
| 34 other AMAP comuni | AMAP (ATO 1) | same statement; the comuni are on AMAP's published list of 49 managed comuni | Mixed | low (utility-level) |
| Messina | AMAM | Fiumefreddo aqueduct draws from two underground galleries (Bufardo, Torrerossa), Santissima from 11 spring groups / over 50 springs; wells supplement; "senza … volumi di stoccaggio quali dighe ed invasi" | Groundwater | medium |
| Siracusa | Comune / city assessor | "il prelievo dalla falda acquifera nell'area del Comune di Siracusa consente di soddisfare la domanda idropotabile"; wells meet almost the whole demand for most of the year | Groundwater | medium |
| Marsala, Mazara del Vallo, Petrosino | Comune of Mazara / Siciliacque project report | "hanno come unica fonte di approvvigionamento idrico acque profonde emunte da pozzi" | Groundwater | medium |

URLs: `https://www.amapspa.it/impianti-storia-e-progetti/andamento-riserve-idriche-disponibili-negli-invasi/`,
`https://www.amapspa.it/l-azienda/gestione-del-servizio-idrico-integrato/`, `https://www.amam.it/lacqua/`,
`https://www.siracusanews.it/siracusa-gradenigo-lc-captazione-acque-dallanapo-lassessore-raimondo-inattuabile-sarebbe-di-scarsa-qualita/`,
`https://mazara-del-vallo-api.municipiumapp.it/s3/20120/allegati/sito-web/tributi/idrico/carta-servizi-servizio-idrico-integrato.pdf`,
`https://va.mite.gov.it/File/Documento/667148`.

### 4. ATO plans, for comuni with no evidence above (83 rows, second pass 2026-12-11)

Applied only to comuni that had no Siciliacque, operator or PRGA 2006 row.

| Province | Source | What it says | Rows | Confidence |
|---|---|---|---|---|
| Siracusa | ATI Siracusa, Piano d'Ambito (2023), Tabella 9 | volume from wells and from springs **per comune** (2019); "l'approvvigionamento idro-potabile avviene esclusivamente dagli acquiferi sotterranei" (89% wells, 11% springs) | 13 | medium |
| Messina | ATI Messina, Piano d'Ambito (2022) | ATO production "per la quasi totalità derivanti da pozzi (74,2 Mm3) e sorgenti (30,2 Mm3) e in minima parte da dissalazione (2,5 Mm3)"; "non essendo presenti invasi e relativi potabilizzatori" | 38 | low (utility-level) |
| Catania | PRGA aggiornamento 2010, Relazione Generale, Tabella 9.1.1 | "La risorsa disponibile nel territorio delle province di Catania e Messina proviene esclusivamente da corpi idrici sotterranei": 212.9 Mm3 wells, 47.6 Mm3 springs | 27 | low (utility-level) |
| Ragusa | same table | 43.0 Mm3 wells, 10.1 Mm3 springs, 0.6 Mm3 one reservoir (99% groundwater) | 5 | low (utility-level) |

URLs: `https://www.regione.sicilia.it/system/files/2023-06/ALL.%2017_piano-ato-siracusa_def-v05_EM_signed.pdf`,
`https://www.dropbox.com/s/1ddbp4pt5dggyku/Relazione%20PDA.pdf` (the link the Region lists for the Messina plan),
`https://www.regione.sicilia.it/system/files/2022-01/A.01_Rel_Gen.pdf`.

Left out on purpose: the Aeolian comuni (Lipari, Leni, Malfa, Santa Marina Salina: desalination and tankers),
Favignana and Pantelleria (islands), Enna's four (Siciliacque's surface water dominates the province), and
Agrigento (the plan lists Favara's own wells as not usable without naming its supplier).

## Datasets and pages examined

| Source | URL | What it gives |
|---|---|---|
| Siciliacque, Qualità dell'acqua (map) | https://www.siciliacque.it/chi-siamo/qualita-dell-acqua/ | Per-comune ZFI and the source of each ZFI — **used** |
| Siciliacque, Infrastrutture | https://www.siciliacque.it/chi-siamo/infrastrutture/ | Raw water of each potabilizzatore (river/reservoir), 6 reservoirs, 5 plants, 7 well fields, 9 spring groups — **used** |
| Siciliacque, Sorgenti e pozzi | https://www.siciliacque.it/sorgenti-pozzi-siciliacque-dove-sono/ | 42% of Siciliacque's water comes from wells and springs; names the main well fields and spring groups — used for the README |
| Regione Siciliana, PRGA 2006 (PTA All. 17) | https://www.regione.sicilia.it/system/files/2021-07/all.17%20-%20prga.pdf | Per-comune resources per ATO, with volumes — **used** |
| ARPA Sicilia, PTA All. 15 (censimento acque superficiali potabili) | https://www.regione.sicilia.it/system/files/2021-07/all.15%20-%20cens%20e%20class%20acque%20potabili.pdf | Surface sources, their potabilizzatore and managing body — cross-check only |
| ARPA Sicilia WebGIS, acque destinate alla potabilizzazione | https://webgis.arpa.sicilia.it/lizmap/lizmap-web-client/lizmap/www/index.php/view/ | Monitoring points at the intakes; no supply link to comuni |
| ARPA Sicilia, Annuario dei dati ambientali 2022 | https://www.snpambiente.it/wp-content/uploads/2022/12/Annuario-Dati-Ambientali-ARPA-Sicilia-Edizione-2022-4.pdf | 17 surface sources used for drinking water, with classification and plant |
| Open Data Regione Siciliana (CKAN) | https://dati.regione.sicilia.it/dataset | No dataset with the source of each supply; only "Volumi invasati nelle dighe", waste and meteo |
| MASE, Organizzazione del SII al 31/12/2024 | https://www.mase.gov.it/portale/documents/d/guest/sii_allegato_2-pdf | The nine ATOs, their boundaries and their operators — used for the ATO/province mapping |
| AMAP (ATO 1 Palermo) | https://www.amapspa.it/l-azienda/gestione-del-servizio-idrico-integrato/ | The 49 comuni AMAP manages — **used** |
| A.M.A.M. (Messina) | https://www.amam.it/lacqua/ | Messina's two aqueducts, springs and wells — **used** |
| Iblea Acque (ATO 4 Ragusa), Relazione programmatica 2024 | https://iblea-acque.portaletrasparenza.net/download/attachment/110/6a8ebd90eeaaa5.32492746.pdf | 34 springs, 163 wells, 1 reservoir (S. Rosalia) in the ATO — not used per comune |
| Aretusacque (ATO 8 Siracusa) | https://www.aretusacque.a-acqua.it/ | Operator of 19 comuni of Siracusa; no per-comune source |
| ISTAT, Censimento delle acque 2020 | https://www.istat.it/tavole-di-dati/censimento-delle-acque-per-uso-civile-anno-2020/ | Regional only — already the `current_category` average |

**Dead ends:** no per-comune supply register from ARERA (operator performance only) or ARPA Sicilia
(monitoring networks, not supply); the Open Data portal has no water-source dataset; AMAP, AMAM and
Iblea publish water-quality pages per comune but not the source of each comune; the PRGA "tabelle A"
(inter-municipal and sovrambito aqueduct detail) were not found in the published PDF (all.18 returns
404).

## Regional figures (README only, never in a row)

- ISTAT Censimento delle acque 2020, table 3 (already used by `build_it_average.py`): for Sicilia the
  regional split of the water abstracted for drinking water is **83% groundwater (springs and wells),
  15% surface water, 1% sea**, majority rule → `Groundwater`, which is what every one of these 390
  comuni already carries in `data/places_it_average_communes.csv` and in `current_category` here.
  This search did not re-derive that split; the new per-comune rows show that the average is a poor
  description of the south and centre of the island, where Siciliacque's reservoirs dominate.
- Siciliacque: 42% of the water it puts into the bulk network comes from wells and springs, the rest
  from reservoirs, river intakes and (historically) desalination
  (https://www.siciliacque.it/sorgenti-pozzi-siciliacque-dove-sono/).
- Siciliacque's own 2006 slide gives 35.0% reservoir, 4.6% river intake, 21.5% desalinated, 38.9%
  springs and wells (Festival dell'Acqua 2019,
  https://festivalacqua.org/wp-content/uploads/atti2019/Mutamenti%20climatici/09%20-%20Massimo%20Burruano%20-%20Mutamenti%20climatici%20-%2011_15.pdf).

## What was not searched

- **49 comuni are still `no source found` with `notes = not searched (time box)`** (132 before the second pass; the list below is from the first pass). They are mostly the
  smaller comuni of the provinces of Messina (42), Catania (27), Agrigento (19), Palermo (19, outside
  AMAP and Siciliacque), Siracusa (13), Ragusa (5) and Enna (4). The largest of them are Paternò
  (45,756), Barcellona Pozzo di Gotto (40,263), Favara (32,446), Avola (30,492), Misilmeri (28,587),
  Gravina di Catania (25,116), San Giovanni la Punta (22,846), Floridia (21,138), Rosolini (20,667),
  Scordia (16,234); the rest are between 1,000 and 16,000 people.
- No comune-by-comune pass over municipal websites, per-comune water-quality PDFs (AMAP, AMAM, Iblea,
  Aretusacque publish one per comune) or local news. That is the obvious next step and would convert
  most of the 132 gaps.
- The three ATOs without a gestore unico (Messina, Trapani, Siracusa) and Catania (SIE not yet
  operating the whole province) have no single operator statement to lean on, which is why they are
  the weakest part.

## Merge warnings

- **190 of the 252 `found` rows are `confidence=low`**: 119 are utility-level (Siciliacque ZFI) or
  bulk-supply, 34 are the AMAP statement applied to a comune AMAP manages without a per-comune
  split, the rest are one-or-two-resource PRGA lists. Only 62 rows are `medium` (three or more
  resources of one kind in the PRGA, or a city-level operator statement).
- **The AMAP rows are the weakest family.** The ~50% reservoir figure is for AMAP's whole
  metropolitan system; for an inland comune on AMAP's list (Corleone, Caccamo, San Mauro
  Castelverde…) `Mixed` may overstate the surface share. The maintainer may prefer to drop the AMAP
  rows and keep the regional average for those comuni.
- **PRGA rows are 2006 data** (`year = 2006`) and are an allocation plan, not a measurement; they
  rank below a current operator statement and below the Siciliacque ZFI, which is why they are only
  used where nothing more recent exists.
- The Siciliacque and PRGA sources **disagree in places** (e.g. Palermo: PRGA names only the Gabriele
  spring and a well, Siciliacque/AMAP say about half the metropolitan supply is reservoir water). The
  more recent operator statement wins in those rows.
- **Siciliacque does not serve every comune it lists as a "comune" page**: three labels in its map
  are not comuni ("Castelvetrano (Marinella di Selinunte)", "Gela Serbatoio (Montelungo)",
  "Vicari." with a full stop); they were mapped onto the comuni they belong to.
- `population` is POP_2021 from the GISCO LAU 2021 list, not the operator's or ISTAT 2001 figure.
- `lau_id` is the 6-digit ISTAT/GISCO code with leading zeros, untouched.
- `current_category` / `current_value_type` repeat what `data/places_it_average_communes.csv` already
  puts on these comuni (`average`); the CSV does not add an average of its own.

## Rechecked rows (five random `found` rows, URL and quote opened again)

| lau_id | Comune | Category | Source | What was checked |
|---|---|---|---|---|
| 083038 | Letojanni | Groundwater | Siciliacque ZFI | page lists `Sorgente Alcantara` as the "Fonte di approvvigionamento della ZFI"; the Alcantara gallery is a groundwater intake |
| 083076 | Rometta | Groundwater | PRGA 2006 | R1/R2 rows name Pozzo Scarcelli, Pozzo S. Andrea 2, Pozzo Battaglia and two springs for Rometta |
| 082007 | Balestrate | Mixed | AMAP | comune is on AMAP's list of 49; the ~50% reservoir statement is on the invasi page |
| 085003 | Butera | Surface water | Siciliacque ZFI | ZFI "Potabilizzatore Ancipa + Potabilizzatore Blufi", both plants treat reservoir/river water |
| 086009 | Enna | Surface water | Siciliacque ZFI | ZFI "Potabilizzatore Ancipa" (+ the Ancipa+Blufi+Fanaco zone), all surface |
