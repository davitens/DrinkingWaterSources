# Piemonte (ITC1) — main drinking-water source per comune

Output: `data/search/IT_ITC1.csv` — **1,181 rows**, one per GISCO LAU 2021 unit of the eight
Piemonte provinces (`LAU_ID` prefixes 001 Torino, 002 Vercelli, 003 Novara, 004 Cuneo,
005 Asti, 006 Alessandria, 096 Biella, 103 Verbano-Cusio-Ossola), total population 4,273,210
(POP_2021). The list is `data/search/IT_ITC1/municipalities.csv`.

## Counts

| Status | Rows | Population |
|---|---|---|
| found | 949 | 3,882,099 |
| needs check | 196 | 375,709 |
| no source found | 36 | 15,402 |
| **total** | **1,181** | **4,273,210** |

| found_category | Rows |
|---|---|
| Groundwater | 941 |
| Surface water | 8 |
| Mixed | 0 |
| blank (needs check / no source found) | 232 |

| Confidence | Rows |
|---|---|
| medium | 207 (141 from the ATO 2 register, 66 from the ATO 4 register) |
| low | 742 (utility-level operator statements) |
| blank | 232 |

Session of 2026-12-14 (this pass): found 743 → **949**, needs check 402 → **196**,
no source found 36 (unchanged), population found 3,304,924 → **3,882,099**.

## What the evidence is, and what it is not

Two kinds of rows, in this order of quality:

1. **Per-comune registers of the abstraction works** (207 rows, `confidence=medium`). The
   Piani d'Ambito of ATO 2 and ATO 4 publish one line per intake with its comune, its type
   (`Sorgente`, `Pozzo`, `Acque superficiali` / `Presa`) and its flow, exactly the "tank
   register" the country brief asks for. Neither of them is an average: they give the works.
2. **Utility-level statements** (742 rows, `confidence=low`, "utility-level" in `notes`). The
   operator of the ATO says what its whole network distributes; it is not a measurement for
   the comune. The operator of each comune is read from the per-comune table "DETTAGLIO
   GESTIONI PER COMUNE" of the Regione Piemonte *Osservatorio regionale dei servizi idrici
   integrati*, Anno 2025 (data updated December 2025), one annex per ATO.

### ATO 2 (Biellese-Vercellese-Casalese) — 140 rows

Annex **A1.2.2 "Tabelle impianti - Fonti di approvvigionamento"** of the ATO 2 Piano d'Ambito
2024-2053 (`data/search/IT_ITC1/ato2_fonti.py`): 1,223 works, each with comune, `Tipologia`,
`Portata massima`, `Portata media [l/s]`, `Attuale gestore` and UTM 32N coordinates.
1,212 parse; 146 comuni.

- Works marked "ATTUALMENTE NON IN USO" are dropped (44 of them).
- A comune whose works are all springs and/or wells is **Groundwater** (130 comuni); a comune
  whose works are all `Acque superficiali` is **Surface water** (9 comuni).
- 4 comuni are left `needs check` because the mean flow and the installed capacity point at
  different kinds: **Biella** (29.82 l/s from 30 springs against 6.50 l/s from the Furia, but
  the 65 l/s Oropa intake has no mean flow), **Donato**, **Sordevolo**, **Ailoche**.
- Only intakes standing in the comune are counted, so a comune fed by another comune's field
  would not appear: that is why 32 ATO 2 comuni (AM+ 9, Cordar Biella 9 and Biella with it,
  SII 5, Cordar Valsesia 3, ASM Vercelli 2, 4 rows with a garbled operator cell) are still
  `needs check`.
- The 8 `Surface water` rows carry the water body in the new `water_body` columns: Sagliano
  Micca (Presa Cervo), Vocca (ten rii), Caprile (Tassere), Valduggia (Stronella), Coggiola
  (Rio Ardeccia), Tollegno (Rio Stono), Andorno Micca (Rio Sobbia), Muzzano (Presa Janca).
  Coordinates are the annex's own "Coordinate X/Y" (EPSG:32632) converted to WGS84.

### ATO 4 (Cuneese) — 66 rows

Annex **A1.2.3 "TI 1 - Fonti di approvvigionamento"** of the ATO 4 Piano d'Ambito 2018-2047
(`data/search/IT_ITC1/ato4_fonti.py`): 1,531 works with the comune where the work stands, the
**"Comune servito"**, the `Tipo` (`Sorgente` / `Pozzo` / `Presa`), the mean flow and the
`Gestore`. 180 comuni. A work is counted both for the comune where it stands and for the
comune it serves (the `Comune servito` cell is empty on a third of the rows).

- Every `Presa` in the whole province is one: "Presa Tanaro Tefin" in Alba, with no flow, and
  it is the only work registered in Alba — so Alba stays `needs check` rather than being
  called Surface water on an intake without a flow.
- The other 66 comuni of the register that were `needs check` are **Groundwater**: springs
  and wells only, mean flows summed in the row.
- ACDA's 980 works dominate the register; the rows still name the `Gestore` the annex gives.

### Operator statements (742 rows, unchanged this session)

| Operator (comuni) | What the source says | Category |
|---|---|---|
| SMAT (292, ATO 3 Torinese) | "il 64% del volume dell'acqua distribuita proviene da pozzi, il 17% da sorgenti ed il 19% da fonti di origine superficiale" → 81% groundwater | Groundwater |
| Acqua Novara.VCO (136, ATO 1) | "442 sorgenti naturali", "275 pozzi", "39 punti di captazione (derivazioni) da torrenti e laghi" — 717 of 756 works groundwater | Groundwater |
| ACDA (106, ATO 4 Cuneese) | 2024: 34.51 Mm³ springs + 7.06 Mm³ wells, and "non vi è stato alcun prelievo da corsi d'acqua, laghi o bacini artificiali" | Groundwater |
| Consorzio Comuni Acquedotto Monferrato (96, ATO 5) | "Il sistema acquedottistico del Consorzio è alimentato dal campo pozzi di Cascina Giarrea" (Saluggia, VC) | Groundwater |
| Amag / SoGeRI (59, ATO 6) | 83 wells, 30 springs, 5 intakes from surface watercourses, 1 artificial lake | Groundwater |
| Acquedotto Valtiglione (35, ATO 5) | well field at località Daghina, Ferrere, plus imports from ASP (Cantarana) and CCAM (Cascina Giarrea) | Groundwater |
| Acquedotto della Piana (18, ATO 5) | eleven well fields, no spring or surface intake | Groundwater |
| ASP (1, Asti) | "ha origine dal campo pozzi di Cantarana … tredici pozzi" — the utility serves only Asti | Groundwater (city-level) |

`needs check` (196) is used where the operator is known but neither a per-comune register nor a
published share exists:

- **Gestione Acqua** (69, ATO 6): "131 pozzi", "98 punti di captazione" and three capture
  types, including the sub-riverbed of the Scrivia at Bettole di Novi, which the operator
  itself describes as "come se fosse di natura superficiale"; no volume share. The ATO 6 site
  publishes no Piano d'Ambito annex (see `IT/leads.md`), so these stay open. **This is the
  single biggest remaining block.**
- **Egea Acque** (30), **CALSO** (17), **ALSE** (9), **Alpi Acque** (4), **SISI** (3): their
  comuni are not in the ATO 4 register at all, i.e. they are supplied by works standing in
  another comune (Egea/Tecnoedil draws for Alba and Bra from plants in Monteu Roero, S. Stefano
  Roero and Sommariva Perno, which the register lists under the plant name and not under a
  comune, so they were left out rather than attributed by inference).
- **Idrablu** (16, ATO 1, Val d'Ossola) and **Comuni Riuniti Belforte** (12, ATO 6): their
  operators publish no source statement and neither ATO's register covers them.
- **AM+** (9), **Cordar Biella** (9, incl. Biella), **SII** (5), **Cordar Valsesia** (3),
  **ASM Vercelli** (2): ATO 2 comuni with no intake of their own in the ATO 2 register.
- 3 Co.Ge.S.I. comuni of the same register that carry a surface `Presa` in their "Comune
  servito" and are not settled by a flow (Alba plus the two below).
- 11 comuni whose operator cell is garbled in the OrSII PDF (`148, D.lgs. 152/2006)`,
  `depurazione`, `omuni Riuniti …`, `Consiglio Comunale n. 37 del`, `Consorzio CAP acquedotto`,
  `CUARAP acquedotto`, `unknown`) or that run their own acquedotto through a tiny cooperative
  (Società Cooperativa Acqua Potabile di Chiaverano e Bienca).

`no source found` (36): comuni in "gestione in economia" that were not searched individually
(`not searched (time box)`): Anzola d'Ossola, Baceno, Formazza, Gurro, Trasquera, Vanzone con
San Carlo, Druogno, Miazzina, Fenestrelle, Perrero, Prali, Roure, Salza di Pinerolo, Vallo
Torinese, Varisella, Burolo, Palazzo Canavese, Strambinello, Castello d'Annone and others.

## Datasets and pages used

| Source | URL | What it gives |
|---|---|---|
| EGATO 2 Piemonte, Piano d'Ambito SII 2024-2053, A1.2.2 Tabelle impianti — Fonti di approvvigionamento | https://drive.google.com/file/d/1i0V10y-mYJ3RUTAqA1hrjzOsjRCxodjq/view (index: https://www.egato2piemonte.it/piano-dambito-pda/) | **Per-comune register of the ATO 2 works**: 1,223 works, 146 comuni, type + mean flow + gestore |
| EGATO 4 Cuneese, Piano d'Ambito SII 2018-2047 (aggiornamento), A1.2.3 TI 1 Fonti di approvvigionamento | https://lnx.ato4cuneese.it/wp/wp-content/uploads/2026/12/AggPAmbito18/A1.2_ricognizioneRetiImp_ACQ/A1.2.3_tabelle%20impianti/3247-02-00601_TI%201%20-Fonti%20di%20approvvigionamento.pdf | **Per-comune register of the ATO 4 works**: 1,531 works, 180 comuni, "Comune servito", type, mean flow, gestore |
| Regione Piemonte, Osservatorio regionale SII, Relazione 2025 (ATO 1-6 annexes) | https://www.regione.piemonte.it/web/tematiche/ambiente-territorio/ambiente/acqua/servizio-idrico-integrato (annexes `.../media/documenti/2026-02/02-allegato_ato_1.pdf` … `_ato_6.pdf`) | **Operator per comune** (1,180 comuni) and the ATO abstraction split; the join key of every utility-level row. Not downloadable in this session (see `IT/leads.md`) |
| Regione Piemonte, Relazione SII 2025, sintesi | https://www.regione.piemonte.it/web/sites/default/files/media/documenti/2026-02/01_relazione_sii_2025.pdf | Regional totals: 5,356 sources, 131.99 Mm³ springs, 359.02 Mm³ wells, 94.71 Mm³ surface (2024) |
| SMAT, Servizi idrici integrati | https://www.smatorino.it/servizi-idrici-integrati | 64% wells / 17% springs / 19% surface, 293 comuni |
| SMAT, Bilancio 2024 | https://www.smatorino.it/wp-content/uploads/2025/07/BILANCIO-SMAT-31-12-2024-light.pdf | 2024: pozzi 64%, sorgenti 17%, superficiale 19%; 848 wells, 1,112 springs, 8 draining trenches, 28 surface intakes |
| Acqua Novara.VCO, Gestione acquedotti | https://www.acquanovaravco.eu/gestione-acquedotti | 442 springs, 275 wells, 39 torrent/lake intakes, 140 comuni (rechecked 2026-12-14) |
| ACDA, Bilancio di sostenibilità 2024 | https://www.acda.it/acda122/wp-content/hidden/uploads/2025/09/ACDA-Bilancio-di-Sostenibilita-2024.pdf | 34.51 Mm³ springs, 7.06 Mm³ wells, 0 surface; 740 sources (rechecked 2026-12-14) |
| ACDA, Sorgenti e pozzi per comune | https://www.acda.it/sorgenti-per-comune | Per-comune count of springs and wells — a cross-check, not used as a row value |
| CCAM, Fascicolo di bilancio 2024 | https://ccam.it/wp-content/uploads/2026/03/fascicolo-bilancio-2024.pdf | "alimentato dal campo pozzi di Cascina Giarrea" |
| Gruppo AMAG, Report 2024 | https://www.gruppoamag.it/wp-content/uploads/Report-Gruppo-Amag-2024.pdf | 83 wells, 30 springs, 5 surface intakes, 1 artificial lake, 60 comuni |
| ATO 5, Delibera 22/2022 (Piano d'Ambito, PNRR) | https://ato5astigiano.it/registropubblicazione/delibere/2022/del_2022_10_28_22.pdf | Valtiglione well field at Ferrere; Piana's eleven well fields |
| ASP, Acquedotto Città di Asti | https://asp.asti.it/idrico-integrato/acquedotto | Cantarana well field, thirteen wells |
| SII, L'azienda e lo statuto | https://www.siispa.it/l-azienda/l-azienda-e-lo-statuto | "sorgenti, acque superficiali, invasi e falde profonde" |
| ACOS, Company profile 2025 | https://www.acosspa.it/wp-content/uploads/2026/03/Bochure_Definitiva-2025_compressed.pdf | Gestione Acqua: 98 capture points, 131 wells, 73 comuni |
| ACOS, "Progetto: acqua da bere" (FestACOS 2024) | https://www.acosspa.it/wp-content/uploads/2019/05/FestACOS-presentazione-acqua.pdf | 131 wells, 98 capture points, the three capture types (pozzo, sorgente, subalveo) |

## Helper scripts

- `data/search/IT_ITC1/ato2_fonti.py` — parses the ATO 2 annex (pdftotext `-layout`) and fills
  the rows; documents the reading rules in its docstring.
- `data/search/IT_ITC1/ato4_fonti.py` — reads the ATO 4 annex with `pdfplumber.extract_tables()`.
- `data/search/IT_ITC1/add_water_bodies.py` — adds the `water_body` columns and fills them for
  the surface-water rows (names + UTM32N→WGS84 coordinates from the ATO 2 annex).
- `data/search/IT_ITC1/make_csv.py`, `parse_gestori.py`, `dl_wfs.py` — the first pass (operator
  per comune).

## Datasets found but not usable at comune level

- **SIRI — Sistema Informativo delle Risorse Idriche, "opere di captazione"** (Regione
  Piemonte WFS, `https://gisserver.territorio.csi.it/geoserver/decsiraogc_operecaptazione/ows`):
  17,917 wells, 1,628 springs, 4,510 surface intakes, 45 draining trenches and 650 "fontanili",
  **each with the ISTAT code of its comune**, but `flgUsoPotabile` is `"NO"` on all 24,750
  records, so the layer cannot separate drinking-water works from irrigation and industrial
  ones. It was therefore not used. The two Piani d'Ambito registers above supersede it for
  ATO 2 and ATO 4.
- **SIRI — "derivazioni" (water rights)**: 1,680 concessions flagged `flgUsoPotabile = "SI"`
  with mean flow, type of work and holder, but **no comune attribute**; still worth a
  point-in-polygon pass on the LAU layer.
- **ARERA** publishes operator performance, not source type; **ARPA Piemonte** publishes
  drinking-water quality per comune, not the kind of source; **ISTAT Censimento acque 2020** is
  regional only.

## Regional figures (README only, never in the rows)

- ISTAT Censimento delle acque 2020, table 3 (used by `build_it_average.py`): Piemonte
  abstracts **87% groundwater (springs and wells), 13% surface water**. Every row of
  `data/places_it_average_communes.csv` for these 1,181 comuni is `Groundwater`,
  `value_type=average`; the CSV keeps that in `current_category` / `current_value_type`.
- OrSII 2025, regional total 2024: 585.73 Mm³ abstracted, of which 132.00 Mm³ springs,
  359.02 Mm³ wells, 94.71 Mm³ surface/lakes — 84% groundwater.
- ATO 5 annex 2025: 25.81 Mm³ abstracted in 2024, all from wells (0 springs, 0 surface).
- ATO 2 annex (June 2023): 73% wells, 15% springs, 12% surface intakes.
- ATO 3 annex 2025 (SMAT): 53.1 Mm³ springs + 202.0 Mm³ wells vs 61.7 Mm³ surface.
- ATO 1 annex 2025: 14.39 Mm³ springs + 50.39 Mm³ wells vs 5.08 Mm³ surface.
- ATO 4 Piano d'Ambito 2018-2047: 95.5 Mm³ abstracted, "il 64 % da sorgente, il 33% da acque
  sotterranee e il restante 3 % prelevato da acque superficiali"; 1,500 capture works "per
  l'87% circa da sorgenti, il 12% circa da pozzi".

## What was not searched

- **ATO 6 (Alessandrino), 69 comuni of Gestione Acqua**: the Ente publishes no Piano d'Ambito
  technical annex and the operator publishes no share. Next step: ask EGATO 6 for the 2007
  plan's "fonti di approvvigionamento" tables, or use the per-comune water-safety plans (PSA).
- **Egea Acque / Co.Ge.S.I. sub-operators in ATO 4** (63 comuni left): their works stand in
  another comune, or under an "Impianto Intercomunale" name. The register names those plants
  ("Impianto Intercomunale di Monteu Roero loc. S. Bernardo", 7 wells; "… di S. Stefano Roero
  loc. Vareglio", 6; "… di Sommariva Perno loc. Sappelletto", 4) — attributing them to a comune
  needs the operator's own list of served comuni, which was not found.
- **32 ATO 2 comuni without an intake of their own**: AM+, Cordar Biella and SII comuni that
  ATO 2 feeds by adduction; the annex has no row for them.
- Per-comune water-safety plans and per-comune quality reports were not harvested.
- No comune website was opened individually in this session.

## Reuse terms

- 949 `found` rows; the 207 register rows come from the two Piani d'Ambito, whose sites carry a
  privacy notice only (`reuse = not stated` in `data/search/IT/reuse.csv`), the 742
  utility-level rows from operators whose pages are also `not stated` (SMAT, ANVCO, ACDA,
  ASP, ACOS) — no `not allowed` source is used.

## Merge warnings

- **207 rows are `medium`** because they rest on a per-comune register of works, not on a
  measurement of distributed volumes. The share is computed from the registers' own
  "Portata media [l/s]" column (arithmetic on the source's per-work data, not an average over
  comuni). Imports from neighbouring comuni are not counted, so a comune can draw on a kind
  the register does not show.
- **742 rows are utility-level** (`low`): they say what the operator distributes over its whole
  network, not what a measurement for that comune says.
- **Operator boundaries are not provincial.** ATO 2 = Biella + Vercelli + Casale Monferrato;
  ATO 5 = Asti + part of Alessandria; ATO 6 = Alessandria; ATO 1 = Novara + VCO; ATO 3 =
  Torino; ATO 4 = Cuneo. `lau_id` prefix therefore does not identify the operator.
- **The ATO 2 operator changed after the OrSII table was published**: from 1 May 2026 the
  Biellese, Vercellese and Casalese service passed from SII/Cordar/AM+/ASM Vercelli to **BCV
  Acque S.p.A.** (EGATO 2 deliberation 1057/2025). The `notes` of the register rows name the
  `Attuale gestore` of the plan (December 2025) and, where it differs, the OrSII cell.
- **The ATO 4 register is the 2017-2018 ricognizione**: works commissioned or dismissed after
  it are not in it. The `Tipo` and flows are the plan's, not a 2026 measurement.
- **Egea Acque was merged into Ireti S.p.A. on 1 December 2026** ("fusa per incorporazione"),
  and egeacque.it is now a stub pointing at ireti.it: the 30 comuni still marked Egea Acque
  are served by Ireti, whose per-comune sources were not searched.
- `population` is POP_2021 from the GISCO LAU 2021 list, not the operator's figure.
- `lau_id` is the 6-digit ISTAT/GISCO code with leading zeros, untouched; 1,181 of 1,181 covered.
- No share, year or population was invented; where a source gives only counts (wells, springs,
  intakes) the evidence says so and no percentage is claimed.
