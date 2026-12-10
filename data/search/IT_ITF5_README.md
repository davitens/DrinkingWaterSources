# ITF5 — Basilicata: drinking-water source search

Basilicata (NUTS 2 `ITF5`), 131 comuni of the provinces of Potenza (076, 100 comuni)
and Matera (077, 31 comuni). Population 547,579 (GISCO LAU 2021, `POP_2021`).

- Table: `data/search/IT_ITF5.csv`
- Municipality list: `data/search/IT_ITF5/municipalities.csv` (filtered from
  `data/search/lau_2021_list.csv` on the prefixes `076` and `077`)
- Build: `python data/search/IT_ITF5/build_it_itf5.py` (rewrites the CSV from the group
  assignments in the script; no downloaded file is read)
- Validate: `python data/search/validate_countries.py IT_ITF5`

## Counts

| Status | Rows | Population |
|---|---|---|
| `found` | 22 | 111,927 |
| `needs check` | 34 | 150,480 |
| `no source found` | 75 | 285,172 |
| **Total** | **131** | **547,579** |

Sourced population (status `found`): **20%** of the file — below the 80% target. The
three-hour box was spent on the dataset pass (see "What was not searched").

| `found_category` | Rows | Population | Confidence |
|---|---|---|---|
| Groundwater | 20 | 42,190 | `low` 20 |
| Surface water | 2 | 69,737 | `low` 2 |
| Mixed / Bank filtration / Desalinated | 0 | 0 | — |

| Confidence | Rows |
|---|---|
| high | 0 |
| medium | 0 |
| low | 22 |

By province:

| Province | Comuni | `found` | `needs check` | `no source found` |
|---|---|---|---|---|
| 076 Potenza | 100 | 6 (Groundwater) | 25 | 69 |
| 077 Matera | 31 | 16 | 9 | 6 |

Matera province is largely covered (16 of 31 comuni, 104,000 of 193,000 people); Potenza
province is not (6 of 100 comuni, 8,000 of 354,000 people). **Potenza itself, the regional
capital and the largest comune (65,988), is `no source found`.**

**No row is a measurement for a single comune.** The 22 `found` rows rest on
(i) an Acquedotto Lucano notice naming the comune among those fed by the Frida spring, plus
the Region's scheme-level 73% spring figure, and (ii) a regional-report sentence that names
Matera and Montescaglioso and their three external sources.

## The region in one paragraph

Basilicata has one water operator, **Acquedotto Lucano S.p.A.**, gestore unico of the
regional integrated water service. Its own page says it serves **130 comuni, 562,869
inhabitants and 295,840 users** with **2 potabilizzatori, 46 wells, 265 spring groups fed by
412 springs and 842 reservoirs**, and that the water is drawn "from spring systems, wells,
potabilizzatori and adduction systems of other water-service operators"
(<https://www.acquedottolucano.it/infrastrutture-gestite>). The regional supply is organised
in schemes — Basento-Camastra, Alta Val d'Agri, Pollino-Lagonegrese, Marmo-Platano,
Vulture-Melfese, Fascia Jonica, Collina Materana, Matera — and the Region's July 2025
water-crisis report gives the source mix of each (§ "Main sources"). Where the report names
the scheme but not the comuni, this file records the statement and leaves the comune
untyped. In the Vulture-Melfese the water comes from Acquedotto Pugliese's Sele aqueduct and
the Conza reservoir; in the Collina Materana from the Frida spring (73%) and low springs
(27%); around Matera from the Monte Cotugno and Pertusillo reservoirs.

## Main sources

1. **Acquedotto Lucano, press release "PROBLEMI NELL'EROGAZIONE IDRICA PER INTORBIDIMENTO
   SORGENTI FRIDA E SAN GIOVANNI" (22/12/2019)**
   <https://www.acquedottolucano.it/problemi-nellerogazione-idrica-per-intorbidimento-sorgenti-frida-e-san-giovanni>
   — turbidity of the Frida spring (San Severino Lucano) and the San Giovanni spring
   (Castelluccio Inferiore) stopped supply "in the following comuni", with the list.

2. **Acquedotto Lucano, press release "NUOVO AGGIORNAMENTO EROGAZIONE IDRICA COMUNI SERVITI
   DAL FRIDA" (23/12/2019)**
   <https://www.acquedottolucano.it/nuovo-aggiornamento-erogazione-idrica-comuni-serviti-dal-frida>
   — the same outage, described as affecting the "comuni served by the Frida spring"
   («comuni serviti dalla sorgente del Frida»), in three groups: restored, partial, still
   suspended. **This is the source URL of the 20 Groundwater rows.**

3. **Acquedotto Lucano, press release "COMPLESSO INTERVENTO DI RIPARAZIONE SU CONDOTTA
   MAESTRA DEL FRIDA" (25/09/2019)**
   <https://www.acquedottolucano.it/complesso-intervento-di-riparazione-su-condotta-maestra-del-frida>
   — a repair on the Frida main; lists the same comuni as those that may be affected. Read as
   corroboration, not as the source of any row.

4. **Regione Basilicata, "Crisi idrica — relazione del Presidente Bardi al Consiglio
   regionale", July 2025 (PDF, 18 pp.)**
   <https://agr.regione.basilicata.it/wp-content/uploads/2025/07/CRISI-IDRICA-LUGLIO.pdf>
   — the only document found that gives the source mix of each regional scheme (quotes
   below). **This is the source URL of the 34 `needs check` rows and of the two Matera
   rows.**

5. **EGRIB (Ente di Governo per i rifiuti e le risorse idriche della Basilicata), "Gestore"**
   <https://www.egrib.it/gestore/>
   — the authority's list of the comuni of each Acquedotto Lucano operational centre
   (Potentino, Materano, Metapontino, Vulture-Melfese, Pollino Lagonegrese, Valle dell'Agri),
   with the office addresses. Used to place a comune in its operational area; it says
   nothing about source type.

Background, read but used for no row:

- **Acquedotto Lucano, "La potabilizzazione: cos'è, come avviene"**
  <https://www.acquedottolucano.it/la-potabilizzazione-cose-come-avviene> — "the waters of
  the surface reservoirs treated by the potabilizzatori of the Camastra (Camastra dam) and of
  Montalbano Jonico (Senise dam) are classified in category A2".
- **ARPAB, "Acque dolci destinate alla produzione di acqua potabile"**
  <https://www.arpab.it/temi-ambientali/acqua/acque-dolci-destinate-alla-produzione-di-acqua-potabile/>
  — the three reservoirs monitored for potable production are Camastra, Pertusillo and Monte
  Cotugno; since 2025 monitoring was extended to the Basento intake at Albano di Lucania, the
  Trivigno weir (Brindisi di Montagna), the San Giuliano reservoir (Matera, Miglionico,
  Grottole) and the Pantano di Pignola.
- **Acquedotto Lucano, "Emergenza idrica — Schema idrico Basento Camastra"**
  <https://www.acquedottolucano.it/emergenza-idrica> — the 2024 emergency intake on the
  Basento at Castelmezzano/Albano di Lucania feeding the "Camastrino" and the Masseria
  Romaniello potabilizzatore; from 17 January 2025 the plant treats water "coming exclusively
  from the Camastra reservoir".
- **Acquedotto Lucano, "Infrastrutture gestite"**
  <https://www.acquedottolucano.it/infrastrutture-gestite> — the 130 comuni / 46 wells / 265
  spring groups / 2 potabilizzatori figures quoted above; "the surface sources, quantitatively
  more abundant but qualitatively more vulnerable" on the "La tua acqua" page
  <https://www.acquedottolucano.it/la-tua-acqua>.
- **Acquedotto Lucano per-comune lab reports (RDP 2024)**, one PDF per reservoir, listed at
  <https://www.acquedottolucano.it/comuni-dalla-a-alla-i> — these give the sampling point
  ("Serbatoio …") and the chemistry only, never the source type; one was downloaded and read
  to confirm that.

## The report's scheme statements (translated; original in brackets)

| Scheme | Comuni / people | What the report says | Kind |
|---|---|---|---|
| Basento-Camastra | not given | at criticality level 3; the Camastra plant "at full rate cannot treat more than 2,500 m³/h" | Surface water (reservoir) |
| Alta Val d'Agri | 17 comuni, 37,000 | "the system is fed by springs and wells of the Val d'Agri itself" | Groundwater |
| Pollino-Lagonegrese | 6 comuni, 40,000 | "the springs are at altitude" | Groundwater |
| Marmo-Platano | 10 comuni, 24,000 | "Marmo: served by the Laviano spring, in Campania"; "Melandro: fed by local wells" | Groundwater |
| Vulture-Melfese | 13 comuni, 74,000 | "86% of the supply comes from the Sele aqueduct (AQP) and only 14% from local resources" | not stated for the 86% |
| Fascia Jonica | 8 comuni (+ Ginosa Marina) | Montalbano Ionico plant on the Monte Cotugno reservoir + Missanello plant on the Pertusillo | Surface water |
| Collina Materana | 33 comuni, 130,000 | "fed 73% by the Frida spring and the remaining 27% by low springs" | Groundwater (springs) |
| Matera | Matera + Montescaglioso, 69,000 | "depend entirely on external supplies: Monte Cotugno (Parco del Marchese), Pertusillo (Missanello), Sele aqueduct via Altamura"; 300 l/s + 50 l/s | Surface water |

The report names no comune for any scheme except Matera and Montescaglioso. That is why 34
rows are `needs check`: the scheme is documented, the comune's membership of it is not.

## How the category was derived

- **Groundwater (20).** Acquedotto Lucano lists the comune as served by the **Frida spring**
  (turbidity in the spring interrupted supply; a repair on the "condotta maestra del Frida"
  reaches the same comuni). The Region's report puts the Collina Materana scheme at **73%
  Frida spring + 27% low springs** — all spring water. Springs count as Groundwater; the
  73% is a published majority. `confidence=low` because the statement is scheme-level and
  the per-comune share is unknown.
- **Surface water (2), Matera and Montescaglioso.** A named-comune sentence: three external
  sources, of which two are reservoirs, and 300 of the 350 l/s come from the Sinni/Pertusillo
  system. Montescaglioso's *rural zones* were also reached by the Frida spring in 2019, which
  is in the notes.
- **`needs check`, Vulture-Melfese (24).** The report gives a share (86% Sele aqueduct, 14%
  local resources) but does not say how much of the 86% is spring and how much is Conza
  reservoir water — it names both in the same section. A category would be an invention.
- **`needs check`, Fascia Jonica and Sinni side (10).** Two surface plants are documented for
  the area (Monte Cotugno/Montalbano Ionico, Pertusillo/Missanello) *and* the comune is named
  among those fed by the Frida spring in 2019. Both kinds, no share → not Mixed, `needs
  check` (see BRIEF: using both kinds is not `Mixed`).
- **`Mixed` is not used anywhere.** Every `needs check` row names more than one kind without
  a share, which is not a claim that neither is above 50%.

## What was not searched

**75 comuni, 285,172 people (52% of the region) are `no source found` with
`notes = "not searched (time box)"`.** They were not searched one by one; the box ended after
the dataset pass. Largest: Potenza (65,988), Policoro (17,868), Lauria (12,126), Bernalda
(11,894), Avigliano (10,739), Scanzano Jonico (7,514), Tito (7,179), Pignola (6,834),
Sant'Arcangelo (6,267), Picerno (5,672), Marsicovetere (5,597), Lagonegro (5,057),
Muro Lucano (5,037), Maratea (4,900), Tricarico (4,900).

Minimum-work note: the 20 most populous comuni were **not** each searched with their own
utility and municipal page. Potenza, Policoro, Lauria, Bernalda, Avigliano, Scanzano Jonico,
Tito, Pignola, Sant'Arcangelo and Picerno are unsourced, so this file does not meet the
"20 most populous searched one by one" minimum; it does exceed the "5 found" minimum.

Where the next pass should go, in order of value:

1. **Potenza (65,988).** The city is fed through the Basento-Camastra scheme and the Masseria
   Romaniello potabilizzatore (Camastra reservoir; Basento emergency intake). A statement
   naming Potenza was not found: the potabilizzatore pages describe the plant but not its
   served comuni. Candidates: the comune's "carta del servizio idrico"/piano d'emergenza
   comunale, the AL "Piano di Sicurezza dell'Acqua" (presented 2019 for the Sinni-Montalbano,
   Agri-Basento and Vulture-Melfese schemes), and the AL "Piano degli Interventi" on the
   transparency portal <https://www.enti33.it/ACQUEDOTTOLUCANO>.
2. **The scheme→comuni lists.** The report gives comuni counts (17, 6, 10, 13, 8, 33), not
   names. Any document that lists the comuni of one scheme (Piano d'Ambito ATO Basilicata, the
   Water Safety Plans, the 2024 emergency ordinances) would convert most of the 34
   `needs check` rows and add the Val d'Agri, Pollino, Marmo and Metapontino comuni.
3. **The AQP side of the Vulture-Melfese.** Acquedotto Pugliese's own pages on the Sele/Conza
   scheme would fix the kind of the 86% and turn the 24 Vulture rows into a category.
4. **Comune pages.** No municipal website was opened in this pass.

## Warnings for the merge

- **No `high` or `medium` confidence anywhere.** All 22 `found` rows are `low`: a utility
  notice naming the comune plus a scheme-level share, or a regional sentence covering two
  comuni. If the maintainer prefers the labelled ISTAT regional average over a scheme figure,
  the whole file can be treated as `low`.
- **The ISTAT regional average for Basilicata is Surface water (81% surface, 19% groundwater,
  2020).** This file carries **no** average: `current_category` and `current_value_type` are
  blank in every row, as required.
- **Groundwater rows can understate surface water.** The Frida scheme is a spring scheme, but
  several of its comuni also receive water from interconnected surface works (the 2019 notice
  itself shows Frida water reaching Metapontino comuni whose own scheme is the Monte Cotugno
  plant). The rows are typed by the spring that the utility names, not by a measured share.
- **Matera province is over-represented.** 16 of the 22 `found` rows are in Matera province
  because that is where the Frida scheme and the Matera statement point. Potenza province
  stays almost entirely on the regional average.
- **`needs check` rows carry a category?** No: `found_category` is blank for all 34, so the
  merge ignores them (the validator prints a note only when a category is present).
- **Population** is GISCO `POP_2021` for every row; no blanks, total 547,579.
- **IDs** are GISCO LAU 2021 with leading zeros (`076001`…`077031`); 131 unique, all in
  `lau_2021_list.csv`, all matching `IT_ITF5/municipalities.csv` (131 covered, 0 missing,
  0 extra).
- **Acquedotto Lucano says 130 comuni, the LAU list has 131.** The difference is not
  documented on the pages read; no row was dropped for it. It is probably one comune served
  by another operator or by a municipal network, which the file does not identify.
- **Name joins.** GISCO writes "Sant'Angelo Le Fratte" while the EGRIB page writes
  "Sant'Angelo le Fratte", "Brindisi Montagna" vs "Brindisi di Montagna", "Castronuovo di
  Sant'Andrea" vs "Castronuovo Sant'Andrea", "Corleto Perticara" vs "Corleto". All matches in
  this file were made on the GISCO spelling.
- **No downloaded file is committed.** The 2025 report PDF, the three press-release pages and
  one RDP lab report were read in `/tmp` only; their URLs are above.

## Five rows rechecked (2026-12-10)

| lau_id | Comune | Category | URL opened | Check |
|---|---|---|---|---|
| 077014 | Matera | Surface water, low | <https://agr.regione.basilicata.it/wp-content/uploads/2025/07/CRISI-IDRICA-LUGLIO.pdf> | "Infine Matera e Montescaglioso, con 69.000 abitanti … dipendono interamente da forniture esterne … dall'invaso di Monte Cotugno … dal Pertusillo … e dall'acquedotto del Sele via Altamura" — present, as quoted ✔ |
| 077017 | Montescaglioso | Surface water, low | same | same paragraph; "300 l/s dal sistema Sinni/Pertusillo; 50 l/s dalla Murgia" also present ✔ |
| 077008 | Ferrandina | Groundwater, low | <https://www.acquedottolucano.it/nuovo-aggiornamento-erogazione-idrica-comuni-serviti-dal-frida> | "comuni serviti dalla sorgente del Frida" and "Ferrandina (abitato e zona industriale)" both on the page ✔; 73% spring figure in the report ✔ |
| 077011 | Grassano | Groundwater, low | same | "Grassano" in the "erogazione ancora sospesa" list ✔ |
| 076034 | Francavilla in Sinni | Groundwater, low | same | "Francavilla" first in the "servizio tornato alla regolarità" list ✔ |

Also re-read while rechecking: `076020 San Paolo Albanese` and `076055 Noepoli` (same notice,
same paragraph), and the corroborating 25/09/2019 repair notice, which lists the same comuni
for the "condotta maestra del Frida".
