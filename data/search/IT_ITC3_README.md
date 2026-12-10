# Italy — Liguria (NUTS 2 ITC3): drinking-water source search

Liguria = the provinces of Imperia (008), Savona (009), Genova (010) and La Spezia (011).
**234 municipalities**, 1,509,805 inhabitants (GISCO LAU 2021, `data/search/lau_2021_list.csv`).

Output: `data/search/IT_ITC3.csv`. Municipality list: `data/search/IT_ITC3/municipalities.csv`.
Helper script and the per-comune extract are in `data/search/IT_ITC3/`.

## Counts

| Status | Municipalities | Population |
|---|---|---|
| `found` | 151 | 1,312,772 |
| `needs check` | 6 | 35,576 |
| `no source found` | 77 | 161,457 |
| **total** | **234** | **1,509,805** |

Sourced population (status `found`): **87%** of the file's population.

| `found_category` | Count |
|---|---|
| Groundwater | 133 |
| Mixed | 13 |
| Surface water | 5 |
| blank | 83 |

| `confidence` | Count |
|---|---|
| high | 63 |
| medium | 49 |
| low | 39 |
| blank (not found / needs check) | 83 |

By province:

| Province | found | needs check | no source found | population | found population |
|---|---|---|---|---|---|
| 008 Imperia | 38 | 0 | 28 | 208,585 | 182,234 |
| 009 Savona | 69 | 0 | 0 | 268,766 | 268,766 |
| 010 Genova | 13 | 6 | 48 | 816,916 | 646,830 |
| 011 La Spezia | 31 | 0 | 1 | 215,538 | 214,942 |

## What the file rests on

Liguria has five water authorities (one per province plus a split Savona) and no single regional
register of the source of each comune's water. The file is built from the **Piani d'Ambito** of those
authorities and from the operators' own pages.

| Source | Unit | What it says | URL | Year |
|---|---|---|---|---|
| ATO Centro Ovest 1 — Piano d'Ambito, Vol. 2 | Comune | Per-comune sheet `Approvvigionamenti`: % springs / % surface / % wells, for 40 comuni of the Savona province | <https://ato.provincia.savona.it/sites/default/files/allegati/pagina/VOLUME%202%20PDA%20ATO%20CO%201.pdf> | 2018 |
| ATO Centro Ovest 2 — Piano d'Ambito, Vol. 2 | Comune | Same per-comune sheet for the remaining Savona comuni (inland Bormida/Erro valleys) | <https://ato.provincia.savona.it/sites/default/files/allegati/pagina/pa-ato2-vol2.pdf> | 2015 |
| ATO Savonese — Piano d'Ambito, Cap. 2 | Operator | Intake counts and volumes per operator (79 springs, 49 wells and 1 river derivation for Acquedotto di Savona) and the list of comuni each operator serves | <https://ato.provincia.savona.it/sites/default/files/allegati/pagina/Cap2.pdf> | 2003 |
| ATO Ovest Imperiese — Piano d'Ambito 2024, Elaborati Cap. 5 | Intake / comune | Springs inventory (by comune served), well list (2024), and the concession table ("Concessioni") with the object of every derivation, including the Roja river concessions | <https://www.provincia.imperia.it/sites/default/files/allegati/allegato/Elaborati%20allegati%20Capitolo%205.pdf> | 2024 |
| Rivieracqua S.p.A. — Infrastrutture acquedotto | System | Which acqueduct (Rezzo, Lucinasco, Roja, Impero/Prino wells) serves which comune, and the history of the Marsaglia springs | <https://rivieracqua.it/infrastrutture_h2o/> | undated |
| ACAM Acque — Carta del Servizio Idrico Integrato | Utility | 358 intakes for the 31 comuni of the La Spezia province: 106 wells, 242 springs, 10 boreholes | <https://www.provincia.sp.it/flex/cm/pages/ServeAttachment.php/L/IT/D/e%252F7%252F0%252FD.4e9148956eaa00b1fb0a/P/BLOB%3AID%3D4002/E/pdf?mode=download> | 2016 (data 31/12/2015) |
| Regione Liguria / ACAM — VIA postuma "Acquedotto Fornola" | Well field | The Fornola well field (43 wells in the Magra flood plain) serves La Spezia, Lerici, Porto Venere and Vezzano Ligure | <https://docvia.regione.liguria.it/paur/U479/2%20-%20DOCUMENTAZIONE%20PROGETTUALE/2_Documenti_tecnici/Studio%20Impatto%20Ambientale/SIA_AMB.02_Quadro%20Programmatico_Fornola-signed.pdf> | 2024 |
| ATO Genovese — Piano d'Ambito 2009-2032 | System | The Genovese system (Brugneto, Noci, Gorzente, Busalletta reservoirs + Scrivia, Bisagno, Leiro-Cerusa intakes) and the Tigullio system (wells in the Entella basin) | <https://dati.cittametropolitana.genova.it/sites/default/files/PianificazioneTerritorio/PianoAmbito-2009-2032.pdf> | 2009 |
| Iren Acqua Tigullio — I nostri servizi | Utility | "Le fonti di approvvigionamento sono costituite da 83 sorgenti e 9 campi pozzi" for the Levante of the Genova ATO | <https://www.irenacquatigullio.it/it/i-nostri-servizi.html> | 2026 |

**Savona (69 comuni, `confidence=high`).** Both ATO plans print one sheet per comune with the
`Approvvigionamenti` split. Springs and wells both count as groundwater, so a comune is `Groundwater`
when springs + wells exceed 50%, `Surface water` when surface water exceeds 50%, `Mixed` otherwise
(no comune in Savona is exactly 50/50). Examples: Alassio 0/100/0 → Surface water; Savona 3/0/97 →
Groundwater; Vezzi Portio 52/48/0 → Groundwater; Noli 96/0/4 → Groundwater.

**Imperia (38 of 66 comuni).** The 2024 Piano d'Ambito inventories every spring and well by comune
served, and the concession table gives the object of each derivation. Comuni fed by the Roja main
plus local springs/wells are `Mixed` (no share published); comuni with springs/wells only are
`Groundwater`. The 28 comuni without a statement are small inland villages whose acqueduct is run
"in economia" by the comune and which the ATO documents do not describe source by source.

**La Spezia (31 of 32 comuni).** ACAM Acque serves 31 comuni; its Carta del Servizio itemises all 358
intakes as 106 wells, 242 springs and 10 boreholes, i.e. groundwater. La Spezia, Lerici, Porto Venere
and Vezzano Ligure additionally have the site-specific Fornola well-field statement (`medium`).
Maissana is not an ACAM comune and has no statement.

**Genova (13 found, 6 needs check, 48 not searched).** Only the two system-level statements of the
ATO plan and the Tigullio operator page were usable: Genova city on the reservoir/river system
(`Surface water`), the four main Tigullio towns on the Entella wells (`Groundwater`), and eight
smaller Tigullio comuni on the operator's 83 springs + 9 well fields (`low`, utility-level). The 48
remaining comuni (the western coast and the inland valleys) were not reached inside the time box.

## Rows that are not plain groundwater

- **Alassio (009001)** — `Surface water`, high: the ATO sheet gives 100% surface water.
- **Orco Feglino (009044)** — `Surface water`, high: 15% springs, 69% surface water, 17% wells.
- **Andora (009006)** — `Mixed`: Roja water plus wells and springs in the comune.
- **Genova (010025)** — `Surface water`, medium: the Genovese system uses four reservoirs and the
  Scrivia, Bisagno, Leiro-Cerusa intakes; wells are a local integration.
- **The 12 Imperia coastal comuni** (Imperia, Sanremo, Ventimiglia, Cervo, Cipressa, Costarainera,
  Diano Arentino, Diano Castello, Diano Marina, Diano San Pietro, San Bartolomeo al Mare,
  San Lorenzo al Mare) — `Mixed`: Roja water plus local springs and/or wells. The Roja is abstracted
  through radial wells in the riverbed ("subalveo") but the operator describes the acqueduct as
  taking water from the river ("capta acqua dall'omonimo fiume"); surface water and groundwater are
  both documented and no per-comune share is published.
- **Ospedaletti (008039)** — `Surface water`: on the Roja main, no well field or spring of its own.
- **Pigna (008042)** — `Surface water`, low: the only documented intake is a concession on the
  Tenarda dam.
- All the other Savona comuni are `Groundwater`: the coastal ones (Albenga, Loano, Laigueglia,
  Borghetto Santo Spirito, Borgio Verezzi, Celle Ligure, Ceriale, Finale Ligure, Pietra Ligure)
  draw from wells in the coastal alluvial aquifers (Centa, Varatella, Maremola, Pora, Quiliano,
  Letimbro, Sansobbia), the inland ones from springs.

## Not searched, and why

- **48 comuni of the Genova province** (Arenzano, Recco, Cogoleto, Serra Riccò, Campomorone,
  Sant'Olcese, Busalla, Camogli, Bogliasco, Ronco Scrivia, Sori, Carasco, Ceranesi, Mignanego,
  Masone, Casella, Savignone, Campo Ligure, Mele, Rossiglione, Bargagli, Avegno, Moconesi, Pieve
  Ligure, Torriglia, Ne, Uscio, Montoggio, Borzonasca, Davagna, Mezzanego, Lumarzo, Isola del
  Cantone, and the small mountain comuni) — `no source found`, notes `not searched (time box)`.
  The ATO plan describes the system but names only Genova, the four Tigullio towns and "the
  mountain comuni" as a class; no per-comune statement was found for them.
- **28 comuni of the Imperia province** (Vallecrosia, Camporosso, Dolceacqua, Perinaldo, Soldano,
  Seborga, Isolabona, Apricale, Pompeiana, Rocchetta Nervina, Vallebona, San Biagio della Cima,
  Triora, Molini di Triora, Prelà, Pietrabruna, Vasia, Airole, Aurigo, Cesio, Castel Vittorio,
  Caravonica, Olivetta San Michele, Mendatica, Aquila d'Arroscia, Montegrosso Pian Latte, Ranzo,
  Armo) — no source statement in the ATO documents; their acqueduct is run by the comune.
- **Maissana (011018)** — the only La Spezia comune not served by ACAM Acque; no statement found.
- **6 comuni** are `needs check`: Casarza Ligure, Cogorno, Coreglia Ligure, Moneglia, Sestri Levante
  and Zoagli (all Genova). Iren Acqua Tigullio lists them among its comuni but marks them
  "(fognatura e depurazione)", so it is not established whether it also runs the acqueduct.

## What was tried and did not give a per-comune source

- **ISTAT Censimento delle acque 2020** — abstraction by kind of source by region and river-basin
  district only; it is the table behind the existing regional average, not a source for these rows.
- **Regione Liguria open data (`dati.regione.liguria.it`)** — a CKAN search for *acquedotto*,
  *acquedotti*, *captazioni*, *derivazioni* and *acqua potabile* returns only the ATO boundaries
  (ds-345) and the PTA water-body layers; no supply-source dataset.
- **ARPAL** drinking-water pages — a landing page for the Water Safety Plans, a numeric dashboard
  behind a login and a GIS viewer; the public pages carry sampling points, not source types.
- **ASL 1/3/4 pages** — counts of acqueducts per province (e.g. ASL4 controls "252 reti di
  acquedotto"), but no per-comune source.
- **Iren and ACAM per-comune quality tools** — the "territorio servito" search and the quality
  sections are JavaScript applications/PDFs of analytical results, with no source field.

## Merge warnings

1. **Utility-level and system-level rows, confidence `low`.** 30 ACAM comuni (ACAM's intake mix is
   company-wide), 8 Iren Acqua Tigullio comuni (83 springs + 9 well fields company-wide) and
   Albissola Marina / Bergeggi (Acquedotto di Savona network) carry a utility-level statement and say
   so in `notes`. They must not outrank a per-comune source if one appears later.
2. **Savona percentages are from 2015 and 2018 plans.** They are the most recent per-comune split
   published by the two Savona ATOs; the operator (IRETI/Iren) has since absorbed most of them.
   Category is computed from the printed percentages, not re-estimated.
3. **Three Savona comuni have no percentages in the plan.** Albissola Marina and Bergeggi have a
   blank `Approvvigionamenti` sheet (they are served by the consortium acqueduct, typed `low` from
   the 2003 operator figures); Pietra Ligure has springs + wells with no percentage and is typed
   `Groundwater` from the source-type table.
4. **Onzo (009043) conflicts with the 2003 plan.** The 2003 ATO Savona plan records the region's only
   lake derivation at Onzo; the 2018 per-comune sheet gives 100% springs. The row uses the 2018
   sheet (`Groundwater`, high).
5. **Roja rows are `Mixed`/`Surface water` on the operator's wording.** The Roja is a river
   abstraction through radial wells in the riverbed. If the maintainer prefers `Bank filtration`,
   the 13 Roja comuni are the only rows to change.
6. **Genova city is a system-level statement.** The ATO plan says the Genovese system supplies
   "il Comune di Genova e i comuni limitrofi ad esso interconnessi" but does not name the
   interconnected comuni, so only Genova itself is typed from it.
7. **Population** is `POP_2021` from the LAU file for all 234 rows; none is missing.
8. **`current_category` / `current_value_type` are blank** on purpose: the existing pipeline value for
   Liguria is the ISTAT regional average in `data/places_it_average_communes.csv`, which is not a
   source for these rows.
9. **Name aliases.** ACAM writes "Porto Venere" (LAU: Portovenere), "Monterosso" (Monterosso al
   Mare), "Riccò del Golfo" (Riccò del Golfo di Spezia), "Rocchetta di Vara" (Rocchetta di Vara);
   the ATO plans write "S. Bartolomeo al mare", "S. Lorenzo al mare", "Albisola Marina" (Albissola
   Marina). All are mapped in `build_rows.py`; a rerun needs those aliases.
10. **Andora, Stellanello and Testico** are Savona-province comuni but are supplied within the
    Imperia ATO, so their rows rest on the Imperia documents, not the Savona ones.

## Re-checked before committing

Five `found` rows were reopened on 2026-12-10 and the URL, quote and category confirmed:

| Municipality | Category | Source | What it says |
|---|---|---|---|
| Alassio (009001) | Surface water | [ATO CO1, Vol. 2](https://ato.provincia.savona.it/sites/default/files/allegati/pagina/VOLUME%202%20PDA%20ATO%20CO%201.pdf) | Comune sheet: "% sorgenti 0% / % acque sup. 100% / % acque sotterranee 0%" |
| Savona (009056) | Groundwater | [ATO CO1, Vol. 2](https://ato.provincia.savona.it/sites/default/files/allegati/pagina/VOLUME%202%20PDA%20ATO%20CO%201.pdf) | Comune sheet: "% sorgenti 3% / % acque sup. 0% / % acque sotterranee 97%" |
| Imperia (008031) | Mixed | [rivieracqua.it](https://rivieracqua.it/infrastrutture_h2o/) | "La condotta di adduzione idrica «Roja» capta acqua dall'omonimo fiume ... rifornisce i Comuni di: Imperia ..." and "La rete è alimentata dagli acquedotti di Rezzo, Lucinasco e del Roja oltrechè dall'acqua captata dai pozzi sul torrente Impero e sul Torrente Prino." |
| La Spezia (011015) | Groundwater | [VIA Fornola](https://docvia.regione.liguria.it/paur/U479/2%20-%20DOCUMENTAZIONE%20PROGETTUALE/2_Documenti_tecnici/Studio%20Impatto%20Ambientale/SIA_AMB.02_Quadro%20Programmatico_Fornola-signed.pdf) | "Acquedotto Fornola ... a servizio dei comuni La Spezia, Lerici, Porto Venere e Vezzano Ligure ... n. 43 pozzi in totale" |
| Genova (010025) | Surface water | [ATO Genovese PdA](https://dati.cittametropolitana.genova.it/sites/default/files/PianificazioneTerritorio/PianoAmbito-2009-2032.pdf) | "Il sistema idrico Genovese ... Utilizza principalmente il sistema degli invasi artificiali del Brugneto, Noci, Gorzente e Busalletta e le prese dei torrenti Scrivia, Bisagno, Leiro-Cerusa." |

All nine distinct URLs in the CSV were requested on 2026-12-10. Every one returned a PDF or an HTML
page with the quoted text (the Fornola PDF answers `HEAD` with 500 but downloads normally with `GET`).

## Reproducing

```bash
# 1. download the sources into /tmp/opencode/itc3 (not committed)
cd /tmp/opencode/itc3
curl -sLO https://ato.provincia.savona.it/sites/default/files/allegati/pagina/Cap2.pdf
curl -sL -o co1.pdf "https://ato.provincia.savona.it/sites/default/files/allegati/pagina/VOLUME%202%20PDA%20ATO%20CO%201.pdf"
curl -sL -o co2.pdf "https://ato.provincia.savona.it/sites/default/files/allegati/pagina/pa-ato2-vol2.pdf"
curl -sL -o imperia.pdf "https://www.provincia.imperia.it/sites/default/files/allegati/allegato/Elaborati%20allegati%20Capitolo%205.pdf"
curl -sL -o genova.pdf "https://dati.cittametropolitana.genova.it/sites/default/files/PianificazioneTerritorio/PianoAmbito-2009-2032.pdf"
pdftotext -layout co1.pdf co1.txt && pdftotext -layout co2.pdf co2.txt
# 2. rebuild
python3 data/search/IT_ITC3/build_rows.py
python data/search/validate_countries.py IT_ITC3
```

`data/search/IT_ITC3/savona_ato_splits.csv` holds the per-comune percentages extracted from the two
Savona PDFs (text, not the PDFs themselves).
