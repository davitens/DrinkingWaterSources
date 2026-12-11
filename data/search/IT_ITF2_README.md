# ITF2 — Molise: drinking-water source search

Molise (NUTS 2 `ITF2`), 136 comuni of the provinces of Campobasso (070, 84 comuni) and
Isernia (094, 52 comuni). Population 296,547 (GISCO LAU 2021, `POP_2021`). One water
ambit for the whole region (`EGAM`, L.R. 4/2017); the bulk supplier is the regional
**ASR Molise Acque**, which delivers to the reservoirs of about 175 comuni in Molise,
Campania and Puglia, and the in-house operator `GRIM S.c.a.r.l.` took over the retail
service from 2022. Termoli is still run by **ACEA Molise** and Conca Casale by
**ACEA ATO 5** (Lazio).

- Table: `data/search/IT_ITF2.csv`
- Municipality list: `data/search/IT_ITF2/municipalities.csv` (filtered from
  `data/search/lau_2021_list.csv` on the prefixes 070 and 094)
- Build: `python data/search/IT_ITF2/build_it_itf2.py`
- Validate: `python data/search/validate_countries.py IT_ITF2`

## Counts

| Status | Rows | Population |
|---|---|---|
| `found` | 120 | 228,743 |
| `needs check` | 8 | 62,044 |
| `no source found` | 8 | 5,760 |
| **Total** | **136** | **296,547** |

Sourced population: **77%** of the file.

| `found_category` (120 rows) | Confidence `medium` | Confidence `low` |
|---|---|---|
| Groundwater | 106 | 14 |
| Surface water / Mixed / Bank filtration / Desalinated | 0 | 0 |

`needs check` rows carry `confidence=low` (the supplier is named but the kind of water is
not settled); `no source found` rows carry no confidence.

## Main datasets

### 1. ASR Molise Acque, *H2O* vol. 2 (2010) — the schemes and their comuni

<https://www.moliseacque.com/wp-content/uploads/2021/02/Molise-Acque-2.pdf>

The utility's own brochure, one chapter per scheme. It carries the only **per-comune
lists** found for three schemes, under the heading "I comuni molisani serviti sono":

- **Campate-Forme** (10): "L'acquedotto utilizza le sorgenti Campate e Forme e l'acqua
  emunta dai pozzi di Venafro" — Castel San Vincenzo, Colli al Volturno, Filignano,
  Montaquila, Pizzone, Pozzilli, Rocchetta al Volturno, Scapoli, Sesto Campano, Venafro.
- **Alto Molise** (6): springs Capo d'Acqua, Sant'Angelo di Vastogirardi, Fonte del Trocco
  di Belmonte del Sannio, Pezzella di Agnone, Sant'Erasmo — Agnone, Belmonte del Sannio,
  Castelverrino, Pietrabbondante, Poggio Sannita, Vastogirardi.
- **Basso Molise** (7): "L'acquedotto si avvale delle acque potabilizzate dall'impianto
  collocato appena a valle della diga di ponte Liscione" — Campomarino, Guglionesi,
  Larino, Portocannone, San Martino in Pensilis, Termoli, Ururi.
- **Iseretta** (3): Guardiaregia, Campochiaro, San Polo Matese.
- **Bojano** (1): "si serve delle acque di Santa Maria dei Rivoli - Maiella, sorgenti del
  fiume Biferno".
- The **Molisano Destro** chapter gives no list, but describes its intakes (Biferno
  galleries at Rio Freddo and Santa Maria dei Rivoli, Tammaro springs at Sepino) and says
  "circa il 60% delle risorse idriche dell'acquedotto alimenta il comune di Campobasso".

### 2. ASR Molise Acque, *Le strutture* — list of abstraction works

<https://www.moliseacque.com/le-strutture>

"Le disponibilità idriche per l'alimentazione dei sistemi acquedottistici sono sostenute
da captazioni di sorgenti e pozzi", followed by each spring or well field and, in brackets,
the aqueduct it feeds ("La Noce (Acquedotto di Miranda)", "Fonte degli Angeli (Acquedotto
di Pescopennataro)", "Gruppo Biferno (Acquedotto Molisano Destro, ...)"). It also lists
the regional "acquedotti locali", among them one named after almost every comune of the
province of Isernia. Used for 16 rows: the 6 comuni whose own aqueduct has a named spring
(`medium`) and 14 whose local aqueduct is only named (`low`, 12 of those also appear in
other groups).

### 3. Autorità di Bacino dell'Appennino Meridionale, Osservatorio sulle utilizzazioni idriche, 6 October 2026

<https://www.distrettoappenninomeridionale.it/wp-content/uploads/2026//10/OP/Osservatorio_2026_10_06_rev_2PC.pdf>

The Molise section (pp. 40–43) has one table per scheme, each with a **"COMUNI IMPATTATI"**
list and the scheme's **FONTI**: "SORGENTE BIFERNO (acquedotto molisano destro ed
acquedotto molisano centrale)", "SORGENTI SEPINO", "CAMPO POZZI PIETRECADUTE", "SORGENTE
S. ONOFRIO, SORGENTE SAN MAURO, POZZI PINCIO, POZZI SESSANO DEL M., POZZI SANTA MARIA DEL
MOLISE", "SORGENTI LE FORME, SORGENTI CAMPATE, POZZI DI VENAFRO", "SORGENTE CAPO D'ACQUA,
SORGENTI SANT'ANGELO, SORGENTE PEZZELLE, SORGENTE SANT'ERAMO". Used for 33 rows.

### 4. La Gazzetta del Mezzogiorno, 30 September 2024 — Molise Acque's notice to 41 comuni

<https://lagazzettadelmezzogiorno.it/news/foggia/1546415/molise-crisi-idrica-si-aggrava-verso-razionamento-acqua-in-10-comuni-del-foggiano.html>

Reproduces the utility's urgent note "ai sindaci di 41 Comuni della provincia di
Campobasso" about the falling yield of the Matese springs, with the full list of the
comuni: Casacalenda, Provvidenti, Bonefro, Santa Croce di Magliano, San Giuliano di
Puglia, Colletorto, Montorio nei Frentani, Montelongo, Rotello, Larino, Baranello, Boiano,
Busso, Campodipietra, Campolieto, Castellino sul Biferno, Cercemaggiore, Cercepiccola,
Ferrazzano, Gildone, Ielsi/Jelsi, Macchia Valfortore, Matrice, Mirabello Sannitico,
Monacilioni, Montagano, Morrone del Sannio, Oratino, Petrella Tifernina, Pietracatella,
Riccia, Ripabottoni, Ripalimosani, Sant'Elia a Pianisi, San Giovanni in Galdo, San Giuliano
del Sannio, Sepino, Toro, Vinchiaturo, Gambatesa, Tufara. This is the 41-comune list of the
Acquedotto Molisano Destro; it is what fills most of the Basso Molise interior. Used for
38 rows.

### 5. isNews, 4 December 2026 — twelve comuni on the Molisano Sinistro

<https://www.isnews.it/2026/12/04/lavori-sullacquedotto-molisano-sinistro-lunedi-acqua-a-singhiozzo-in-dodici-comuni>

Molise Acque's notice, reported by Grim: Trivento, Sant'Elena Sannita, Bojano, Lucito,
Roccavivara, Civitacomarano/Civitacampomarano, Castelmauro, Acquaviva Collecroce, San
Felice del Molise, Montefalcone nel Sannio, San Giacomo degli Schiavoni, Palata. Used for
the 8 comuni of that list that the district bulletin does not name.

### 6. EGAM, Piano d'Ambito, Relazione (aggiornamento 2021)

<https://www.egam.it/wp-content/uploads/2023/10/0_PIANO-D-AMBITO-RELAZIONE-AGGIORNAMENTO-2021_compressed.pdf>

Institutional and technical description of the region's schemes (§5.7). Used for one row
(Conca Casale) and for the regional statements quoted below; its list of the "acquedotti
locali" agrees with the Molise Acque page.

## How the category was derived

- **No row is a measured share.** Every `found` row rests on which works supply the comune
  or its aqueduct. All the sources named in the region are springs and well fields, with
  one exception, the Liscione reservoir.
- **`medium` (106 rows).** The comune is named in a list attached to a scheme whose sources
  are stated: Molise Acque's per-scheme lists (brochure), Molise Acque's 41-comune list
  (2024), the district bulletin's "Comuni impattati" tables (2026), Molise Acque's notice
  of 4 December 2026, and the 6 comuni whose local aqueduct has a named spring.
- **`low` (14 rows).** The comune's own local aqueduct is named by the utility but the type
  of its intake is not given individually.
- **Springs are Groundwater** (project rule). Every one of the 120 `found` rows is
  Groundwater.

### Regional figures (README only — not used in any row)

From ARPA Molise, Piano di Tutela delle Acque, R6 *Registro delle aree protette* (2016),
<https://www.arpamolise2.it/pianiacquemolise/pta/pdf/relazioni/R6.pdf>:

- "le acque superficiali attualmente utilizzate a tale scopo sono solo quelle dell'invaso
  del Liscione, mentre le altre acque impiegate a scopo potabile vengono derivate tramite
  pozzi e sorgenti" (the only surface water used for drinking water is the Liscione
  reservoir; everything else comes from wells and springs).
- "solo poco più del 9,3% di questi sono prelevati da derivazioni di acque superficiali ed
  in particolare dalla diga del Liscione" — of about 64.5 Mm³/yr abstracted for drinking
  water, 9.3% from surface water, the Liscione dam.
- "Le fonti di approvvigionamento sono gestite per circa l'85% da Molise Acque, che si serve
  in prevalenza di pozzi (48%) e sorgenti (45%), mentre gli acquedotti locali in capo ad
  altri gestori sono alimentati al 90% mediante 199 piccole sorgenti ed il rimanente 10% da
  33 pozzi."

The existing labelled regional average (`data/places_it_average_communes.csv`, ISTAT
Censimento acque 2020) was **not** used for any row.

## What was not searched / remains open

- **`needs check` (8).**
  1. The seven comuni of the Basso Molise aqueduct — Termoli, Campomarino, Guglionesi,
     Larino, Portocannone, San Martino in Pensilis, Ururi. Two official statements
     conflict: the 2010 Molise Acque brochure says the scheme treats water from the
     **Liscione reservoir** (surface), while the district bulletin of October 2026 says
     "anche il Basso Molise è alimentato quasi completamente dalle sorgenti del Matese"
     (groundwater), the Molisano Centrale having been built to replace the reservoir
     scheme. No share is published. These 7 comuni are 21% of the region's population, so
     this is the single largest gap in the file.
  2. Conca Casale: supplied by Acea ATO 5 (Lazio); the kind of that water is not documented.
- **`no source found` (8)**: Montecilfone, Mafalda, Tavenna, Montemitro, Castelbottaccio,
  Civitanova del Sannio, Pescolanciano, Lupara (5,760 people, 2%). Not reached inside the
  time box; all are small comuni of the Trigno and lower Basso Molise whose supply is
  probably a Molisano scheme or a local spring, but no statement naming them was found.
- **Not done, in order of value for a later pass:**
  - a per-comune statement for the Basso Molise comuni, from GRIM/ACEA Molise pages or the
    Molisano Centrale commissioning documents (would settle the 7 `needs check` rows);
  - the ASR Molise Acque *Carta dei servizi* (2009 and any later edition) and its
    amministrazione-trasparente delibere, which name the comuni served per scheme;
  - the regional PTA *Allegato 1, Tabelle A e B* (census of the drinking-water abstractions
    with comune of location and type), quoted by R6 but not downloaded;
  - ARPA Molise / ASREM drinking-water quality reports, which name the supply zone of each
    sample and would give a second, independent per-comune statement;
  - the EGAM cartography (Allegato 5 e, captazione e adduzione) and the Molise Acque
    "mappe dei comuni serviti" (three JPG maps, no comuni or legend readable at their size).

## Warnings for the merge

- **No `high` confidence and no measured share anywhere.** If the merge prefers the labelled
  ISTAT regional average over utility- and aqueduct-level evidence, the whole file can be
  treated as `low`. The value it adds is *which scheme* supplies each comune.
- **Groundwater everywhere in `found`.** That matches the ARPA Molise statement that the
  Liscione is the region's only surface source; the regional 9.3% surface share is not
  represented at comune level and is the reason the seven Basso Molise comuni are left
  `needs check` instead of being typed surface water.
- **Utility-level rows**: all 120 `found` rows are utility-level or scheme-level. They say
  which company and scheme supply the comune and what that scheme's sources are, not what
  reaches the single tap.
- **Two source types in one row.** Busso, Rotello, Guardiaregia, Campochiaro and San Polo
  Matese are named both in the Molisano Destro list and in a scheme of their own (Busso and
  Rotello local aqueducts, Iseretta for the other three); both give groundwater.
- **Petacciato and Montenero di Bisaccia** take Basso Molise water in summer, on top of the
  Molisano Sinistro (2010 brochure: "si avvale dell'integrazione, per i mesi estivi, di una
  concessione con l'Acquedotto Basso Molise"); they are typed Groundwater because the
  Sinistro springs are the base supply.
- **`current_category` / `current_value_type`** are left blank: this file contains no
  averages.
- **Population** is GISCO `POP_2021` for every row, no blanks; the sum is 296,547.
- **IDs** are GISCO LAU 2021 with leading zeros (070001 … 094052); 136 unique, all in
  `lau_2021_list.csv`, none duplicated.
- **Name spelling**: the sources write Boiano for Bojano, Ielsi for Jelsi, "Santa Croce del
  Sannio" (a Campania comune) next to Santa Croce di Magliano, "Rocchetta al V." for
  Rocchetta a Volturno, "Pettoranello del M." for Pettoranello del Molise; the mapping is in
  `build_it_itf2.py`.
