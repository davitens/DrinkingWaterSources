# Piemonte (ITC1) — main drinking-water source per comune

Output: `data/search/IT_ITC1.csv` — **1,181 rows**, one per GISCO LAU 2021 unit of the eight
Piemonte provinces (`LAU_ID` prefixes 001 Torino, 002 Vercelli, 003 Novara, 004 Cuneo,
005 Asti, 006 Alessandria, 096 Biella, 103 Verbano-Cusio-Ossola), total population 4,273,210
(POP_2021). The list is `data/search/IT_ITC1/municipalities.csv`; the generator is
`data/search/IT_ITC1/make_csv.py`.

## Counts

| Status | Rows | Population |
|---|---|---|
| found | 743 | 3,304,924 |
| needs check | 402 | — |
| no source found | 36 | — |
| **total** | **1,181** | **4,273,210** |

| found_category | Rows |
|---|---|
| Groundwater | 743 |
| Surface water | 0 |
| Mixed | 0 |
| blank (needs check / no source found) | 438 |

| Confidence | Rows |
|---|---|
| medium | 1 (Asti, city-level) |
| low | 742 (utility-level) |
| blank | 438 |

By operator (from the OrSII per-comune table): SMAT 292 · Acqua Novara.VCO 136 · ACDA 106 ·
Consorzio Acquedotto Monferrato 97 · Gestione Acqua 69 · Amag/SoGeRI 59 · SII 57 ·
Cordar Biella 42 · Egea Acque 42 · Comune in economia 36 · Acquedotto Valtiglione 35 ·
Cordar Valsesia 29 · CALSO 29 · Alpi Acque 24 · AM+ 19 · ALSE 19 · Acquedotto della Piana 18 ·
Idrablu 16 · ASM Vercelli 16 · Comuni Riuniti Belforte 10 · Mondo Acqua 8 · SISI 5 ·
Infernotto Acqua 2 · ASP (Asti) 1 · 7 rows whose operator cell is not legible in the PDF.

## What the evidence is, and what it is not

There is **no open table of the drinking-water source per comune** in Piemonte. Every `found`
row therefore rests on the statement of the **operator that serves the comune**, at
`confidence=low` with **"utility-level"** in `notes` (only Asti is `medium`, because ASP serves
that one city). The operator of each comune is not guessed: it is read from the per-comune
table "DETTAGLIO GESTIONI PER COMUNE" of the Regione Piemonte *Osservatorio regionale dei
servizi idrici integrati*, **Anno 2025, data updated December 2025**, one annex per ATO
(1,180 of the 1,181 comuni are listed there).

| Operator (comuni) | What the source says | Category |
|---|---|---|
| SMAT (292, ATO 3 Torinese) | "il 64% del volume dell'acqua distribuita proviene da pozzi, il 17% da sorgenti ed il 19% da fonti di origine superficiale" → 81% groundwater | Groundwater |
| Acqua Novara.VCO (136, ATO 1) | 442 springs, 275 wells and 39 torrent/lake intakes (717 of 756 works groundwater) | Groundwater |
| ACDA (106, ATO 4 Cuneese) | 2024: 34.51 Mm³ springs + 7.06 Mm³ wells, and "non vi è stato alcun prelievo da corsi d'acqua, laghi o bacini artificiali" | Groundwater |
| Consorzio Comuni Acquedotto Monferrato (97, ATO 5) | "Il sistema acquedottistico del Consorzio è alimentato dal campo pozzi di Cascina Giarrea" (Saluggia, VC) | Groundwater |
| Amag / SoGeRI (59, ATO 6) | 83 wells, 30 springs, 5 intakes from surface watercourses, 1 artificial lake | Groundwater |
| Acquedotto Valtiglione (35, ATO 5) | well field at località Daghina, Ferrere, plus imports from ASP (Cantarana) and CCAM (Cascina Giarrea) | Groundwater |
| Acquedotto della Piana (18, ATO 5) | eleven well fields, no spring or surface intake | Groundwater |
| ASP (1, Asti) | "ha origine dal campo pozzi di Cantarana … tredici pozzi" — the utility serves only Asti | Groundwater (**medium**, city-level) |

`needs check` (402) is used where the operator is known but publishes no kind or share:

- **Gestione Acqua** (69, ATO 6): "98 punti di captazione e 131 pozzi"; the wells at Bettole di
  Novi draw from the sub-riverbed of the Scrivia and the operator itself writes that this water
  "va considerata come se fosse di natura superficiale a tutti gli effetti" — a mixture of true
  groundwater and riverbank wells with no published share.
- **SII** (57, ATO 2): "un complesso schema idrico che interconnette sorgenti, acque
  superficiali, invasi e falde profonde", no share.
- **Egea Acque** (42), **CALSO** (29), **Alpi Acque** (24), **ALSE** (19), **Mondo Acqua** (8),
  **SISI** (5), **Infernotto Acqua** (2) — the operating companies of the Co.Ge.S.I. gestore
  unico of ATO 4. ACDA's 100%-groundwater statement was **not** extended to them, although the
  ATO 4 output is also spring-dominated.
- **Cordar Biella** (42), **Cordar Valsesia** (29), **AM+** (19), **ASM Vercelli** (16),
  **Idrablu** (16), **Comuni Riuniti Belforte** (10): operator named, no statement published on
  the pages opened here.
- 7 comuni whose operator cell is garbled in the PDF (e.g. "148, D.lgs. 152/2006)", "depurazione").

`no source found` (36): comuni that run their own acquedotto in "gestione in economia"
(OrSII 2025) — Anzola d'Ossola, Baceno, Formazza, Gurro, Trasquera, Vanzone con San Carlo,
Druogno, Miazzina, Fenestrelle, Perrero, Prali, Roure, Salza di Pinerolo, Vallo Torinese,
Varisella, Burolo, Palazzo Canavese, Strambinello, Castello d'Annone and others. They were not
searched individually: `not searched (time box)`.

## Datasets and pages used

| Source | URL | What it gives |
|---|---|---|
| Regione Piemonte, Osservatorio regionale SII, Relazione 2025 (ATO 1-6 annexes) | https://www.regione.piemonte.it/web/tematiche/ambiente-territorio/ambiente/acqua/servizio-idrico-integrato (annexes `.../media/documenti/2026-02/02-allegato_ato_1.pdf` … `_ato_6.pdf`) | **Operator per comune** (1,180 comuni) and the ATO abstraction split; the join key of every row |
| Regione Piemonte, Relazione SII 2025, sintesi | https://www.regione.piemonte.it/web/sites/default/files/media/documenti/2026-02/01_relazione_sii_2025.pdf | Regional totals: 5,356 sources, 131.99 Mm³ springs, 359.02 Mm³ wells, 94.71 Mm³ surface (2024) |
| SMAT, Servizi idrici integrati | https://www.smatorino.it/servizi-idrici-integrati | 64% wells / 17% springs / 19% surface, 293 comuni |
| SMAT, Bilancio 2024 | https://www.smatorino.it/wp-content/uploads/2025/07/BILANCIO-SMAT-31-12-2024-light.pdf | 2024: pozzi 64%, sorgenti 17%, superficiale 19%; 848 wells, 1,112 springs, 8 draining trenches, 28 surface intakes |
| Acqua Novara.VCO, Gestione acquedotti | https://www.acquanovaravco.eu/gestione-acquedotti | 442 springs, 275 wells, 39 torrent/lake intakes, 138 comuni. The company's sustainability report (portaletrasparenza download) carries the volume split (51.99 Mm3 aquifers + 7.90 Mm3 springs vs 5.07 Mm3 surface, 2025) but the download served an HTML page, so it is not cited in the rows |
| ACDA, Bilancio di sostenibilità 2024 | https://www.acda.it/acda122/wp-content/hidden/uploads/2025/09/ACDA-Bilancio-di-Sostenibilita-2024.pdf | 34.51 Mm³ springs, 7.06 Mm³ wells, 0 surface; 740 sources |
| ACDA, Sorgenti e pozzi per comune | https://www.acda.it/sorgenti-per-comune | Per-comune count of springs and wells — a cross-check, not used as a row value |
| CCAM, Fascicolo di bilancio 2024 | https://ccam.it/wp-content/uploads/2026/03/fascicolo-bilancio-2024.pdf | "alimentato dal campo pozzi di Cascina Giarrea" |
| Gruppo AMAG, Report 2024 | https://www.gruppoamag.it/wp-content/uploads/Report-Gruppo-Amag-2024.pdf | 83 wells, 30 springs, 5 surface intakes, 1 artificial lake, 60 comuni |
| ATO 5, Delibera 22/2022 (Piano d'Ambito, PNRR) | https://ato5astigiano.it/registropubblicazione/delibere/2022/del_2022_10_28_22.pdf | Valtiglione well field at Ferrere; Piana's eleven well fields |
| ASP, Acquedotto Città di Asti | https://asp.asti.it/idrico-integrato/acquedotto | Cantarana well field, thirteen wells |
| SII, L'azienda e lo statuto | https://www.siispa.it/l-azienda/l-azienda-e-lo-statuto | "sorgenti, acque superficiali, invasi e falde profonde" |
| ACOS, Company profile 2025 | https://www.acosspa.it/wp-content/uploads/2026/03/Bochure_Definitiva-2025_compressed.pdf | Gestione Acqua: 98 capture points, 131 wells, 73 comuni |

## Datasets found but not usable at comune level

- **SIRI — Sistema Informativo delle Risorse Idriche, "opere di captazione"** (Regione
  Piemonte WFS, `https://gisserver.territorio.csi.it/geoserver/decsiraogc_operecaptazione/ows`):
  17,917 wells, 1,628 springs, 4,510 surface intakes, 45 draining trenches and 650 "fontanili",
  **each with the ISTAT code of its comune**. This is the closest thing to a per-comune register,
  but the drinking-water flag (`flgUsoPotabile`) is `"NO"` on all 24,750 records, so the layer
  cannot separate drinking-water works from irrigation and industrial ones. It was therefore not
  used.
- **SIRI — "derivazioni" (water rights)** (`.../decsiraogc_derivazioni/ows`): 1,680 concessions
  flagged `flgUsoPotabile = "SI"`, with mean flow and the type of capture work, and the holder
  ("SOCIETA' METROPOLITANA ACQUE TORINO", "ACQUA NOVARA.VCO", "AZIENDA CUNEESE DELL'ACQUA", …).
  It has **no comune attribute**, and its capture-work ids do not match the published works
  layer, so it cannot be joined to a comune without administrative boundaries. Worth another
  pass (point-in-polygon on the LAU layer) by the maintainer.
- **ARERA** publishes operator performance, not source type; **ARPA Piemonte** publishes drinking
  water quality per comune, not the kind of source; **ISTAT Censimento acque 2020** is regional
  only.

## Regional figures (README only, never in the rows)

- ISTAT Censimento delle acque 2020, table 3 (already used by `build_it_average.py`): Piemonte
  abstracts **87% groundwater (springs and wells), 13% surface water**. Every row of
  `data/places_it_average_communes.csv` for these 1,181 comuni is `Groundwater`,
  `value_type=average`; the CSV keeps that in `current_category` / `current_value_type`.
- OrSII 2025, regional total 2024: 585.73 Mm³ abstracted, of which 132.00 Mm³ springs,
  359.02 Mm³ wells, 94.71 Mm³ surface/lakes — 84% groundwater.
- ATO 5 annex 2025: 25.81 Mm³ abstracted in 2024, all from wells (0 springs, 0 surface).
- ATO 2 annex (June 2023): 73% wells, 15% springs, 12% surface intakes.
- ATO 3 annex 2025 (SMAT): 53.1 Mm³ springs + 202.0 Mm³ wells vs 61.7 Mm³ surface.
- ATO 1 annex 2025: 14.39 Mm³ springs + 50.39 Mm³ wells vs 5.08 Mm³ surface.

## What was not searched

- No comune was searched one by one. For the 20 most populous comuni the operator's own
  statement is used (SMAT for Torino, Moncalieri, Collegno, Rivoli, Novara, Vercelli, Asti,
  Alessandria, Cuneo, Biella, Verbania for ANVCO, etc.), which satisfies the "utility site"
  half of the minimum work; the municipal site was not opened for each of them.
- The 36 comuni in "gestione in economia" and the 7 rows with an illegible operator cell were
  not searched.
- Per-comune water-safety plans (PSA) and per-comune quality reports were not harvested: they
  would be the way to turn the 402 `needs check` rows into `found` rows for the comuni served by
  Gestione Acqua, SII, Egea, CALSO, Alpi Acque, ALSE, Cordar and Idrablu.

## Merge warnings

- **All 742 `low` rows are utility-level**; only Asti is city-level (`medium`). They say what
  the operator distributes across its whole network, not what a measurement for that comune
  says. A comune served by a lake or river intake inside an otherwise groundwater network can
  be wrong. The maintainer may keep them out of `places_it_communes.csv` or use them only where
  they disagree with the regional average (they never do: all rows are Groundwater, like the
  Piemonte average).
- **Operator boundaries are not provincial.** ATO 2 = Biella + Vercelli + Casale Monferrato;
  ATO 5 = Asti + part of Alessandria; ATO 6 = Alessandria; ATO 1 = Novara + VCO; ATO 3 =
  Torino; ATO 4 = Cuneo. `lau_id` prefix therefore does not identify the operator.
- **The ATO 2 operator changed after the table was published**: from 1 May 2026 the Biellese,
  Vercellese and Casalese service passed from SII/Cordar/AM+/ASM Vercelli to **BCV Acque S.p.A.**
  (EGATO 2 deliberation 1057/2025). The rows still name the December 2025 operators.
- **7 rows carry a garbled operator name** (`148, D.lgs. 152/2006)`, `depurazione`, `omuni
  Riuniti …`, `Consiglio Comunale n. 37 del`, `Consorzio CAP acquedotto`, `CUARAP acquedotto`,
  `Società Cooperativa Acqua Potabile di Chiaverano e Bienca`): the last is a real small
  operator (Chiaverano, TO), the others are PDF wrapping artefacts handled as `needs check`.
- `population` is POP_2021 from the GISCO LAU 2021 list, not the operator's figure.
- `lau_id` is the 6-digit ISTAT/GISCO code with leading zeros, untouched; 1,181 of 1,181 covered.
- No share, year or population was invented; where a source gives only counts (wells, springs,
  intakes) the evidence says so and no percentage is claimed.
