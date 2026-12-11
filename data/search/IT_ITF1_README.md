# ITF1 — Abruzzo: drinking-water source search

Abruzzo (NUTS 2 `ITF1`), 305 comuni of the provinces of L'Aquila (066, 108 comuni),
Teramo (067, 47), Pescara (068, 46) and Chieti (069, 104). Population 1,285,256
(GISCO LAU 2021, `POP_2021`). The whole region is one water ambit (`ATUR`, governed by
**ERSI**) since L.R. 9/2011, served by six utility companies that correspond to the six
former ATOs.

- Table: `data/search/IT_ITF1.csv`
- Municipality list: `data/search/IT_ITF1/municipalities.csv` (filtered from
  `data/search/lau_2021_list.csv` on the prefixes 066–069)
- Utility per comune: `data/search/IT_ITF1/gestori.json` (transcribed from ERSI, Tabella 2)
- Build: `python data/search/IT_ITF1/build_it_itf1.py`
- Validate: `python data/search/validate_countries.py IT_ITF1`

## Counts

| Status | Rows | Population |
|---|---|---|
| `found` | 261 | 1,154,960 |
| `needs check` | 30 | 120,567 |
| `no source found` | 14 | 9,729 |
| **Total** | **305** | **1,285,256** |

Sourced population: **90%** of the file.

| `found_category` (261 rows) | Confidence `medium` | Confidence `low` |
|---|---|---|
| Groundwater | 142 | 119 |
| Surface water / Mixed / Bank filtration / Desalinated | 0 | 0 |

`needs check` rows carry `confidence=low` (a source is named but its type is not documented);
`no source found` rows carry no confidence.

## Main datasets

### 1. ERSI — Relazione sullo stato del Servizio Idrico Integrato, Anno 2025

<https://www.ersi-abruzzo.it/ERSI/wp-content/uploads/2025/12/4583-2025-Relazione_SII_2025.pdf>

Tabella 2 (pp. 12–13), "Perimetro gestionale gestori abruzzesi", lists **every comune served by
each of the six utilities**: Gran Sasso Acqua 32, CAM 33, SACA 30, ACA 62, Ruzzo Reti 39,
SASI 87. Tabella 3 (p. 14) lists the 18 comuni whose water service is still run directly by the
comune ("gestioni in economia"). Tabella 4 (p. 15) gives the population served and the volume
billed per utility (1,298,520 residents in total). This is the backbone of the file: it decides
*which utility supplies which comune*. It says nothing about the kind of water.

### 2. Regione Abruzzo — Rapporto sulla situazione idrica, aggiornamento 28 May 2026

<https://cms.aubac.it/sites/default/files/2026-05/Contributo_Abruzzo_28_05_2026.pdf>

Slides of the regional Department for the Environment presented to the Osservatorio permanente
sugli utilizzi delle risorse idriche del Distretto dell'Appennino Centrale. Organised by
sub-ambito (ex ATO), it names the intake works of each aqueduct and, for the Aquilano, Marsicano
and Peligno Alto Sangro sub-ambiti, the **comuni each aqueduct serves**:

- Aquilano: "LE SORGENTI PRINCIPALI DI APPROVVIGIONAMENTO sono: Sorgente del Gran Sasso;
  Sorgente di Chiarino; Pozzi di Acqua Oria"; the L'Aquila-Navelli-Subequana district table lists
  22 comuni; the Chiarino and "sorgenti locali" pages name Scoppito, Tornimparte, Lucoli, Pizzoli,
  Montereale, Cagnano Amiterno, Rocca di Cambio, Rocca di Mezzo, Villa S. Lucia.
- Marsicano: "COMUNI SERVITI" tables for the Liri, Verrecchie, Rio Pago, Rio Sonno, Trasacco,
  Balzone, Pantaneccia, Tassi, Pulciara-Ferriera, SS. Martiri, Monte Cervaro and
  S. Eugenia-Formarotta schemes. Every named source is a spring or a well field.
- Peligno Alto Sangro: "COMUNI SERVITI" for Gizio, Surriente (Cardillo and Santa Liberata well
  fields), Scanno-Villalago, Campo di Giove-Cansano, Pescasseroli (Gessaro and Colli Bassi well
  fields) and Rio Torto; and the 28.9 l/s that the Marsicano system cedes to SACA for Goriano
  Sicoli, Gagliano Aterno, Secinaro and Cocullo.
- Teramano: the Ruzzo scheme is fed by the Gran Sasso Traforo spring, the Fossaceca-Mescatore
  group and the two Vacelliere springs, "in parte" also by the Colle di Croce potabilisation
  plant, which "alimenta prevalentemente la parte dello schema idrico Ruzzo relativo ai comuni
  litoranei".
- Chietino: all sources are springs (Verde, Avello, Sinello, Taranta, Atessa, Sant'Onofrio,
  Pianello) plus an integrative well field.

Used for 94 rows of the Aquilano, Marsicano and Peligno sub-ambiti (81 with the comune named in a
"Comuni serviti" table, 13 typed at sub-ambito level), and for the `needs check` rows of
Montereale and Cagnano Amiterno.

### 3. ACA S.p.A. — Comuni (per-comune acquisition table)

<https://www.aca.pescara.it/azienda/comuni.html>

One row per comune: number of users, **"Acq. principale"** and **"Acq. secondario"** (the
aqueduct or source that feeds it), and whether ACA manages it. The named sources are La Morgia,
Giardino, Nora, Val di Foro, Rocca di Ferro, Tavo, Orfento and "Sorg proprie". This is the only
per-comune statement of its kind found for Abruzzo and it is used for 62 ACA comuni (61 `medium`,
plus Bussi sul Tirino at `low`).

### 4. ACA S.p.A. — Elenco impianti e fonti di approvvigionamento (Allegato A)

<https://acapescara.traspare.com/fs_public_action?do=download_anac_tender_attachment&id=13220>

The register behind the chlorination-plant tender: 61 intake works, each with the comune where it
stands and its type — `Sorgente` or `Pozzi` throughout, with no river or reservoir intake.
Giardino spring at Popoli 1,155 l/s, S. Rocco well field at Bussi sul Tirino 558 l/s, Val di Foro
spring at Pretoro 548 l/s, Mortaio d'Angri 249 l/s and Vitella d'Oro 334 l/s (the two springs
that feed the Tavo aqueduct), Pietra Rossa-Nora 30 l/s, La Morgia 145 l/s, Rocca di Ferro 35 l/s.
Its one unclassified entry is "ORFENTO, Scafa, Altro Acquedotto, 0.58 l/s", which is why the three
comuni whose main source is the Orfento aqueduct are `needs check`.

### 5. Ruzzo Reti S.p.A. — Fonti di approvvigionamento and I Comuni

<https://www.ruzzo.it/servizi/fonti-di-approvvigionamento/26-26.html> ·
<https://www.ruzzo.it/i-comuni/33.html>

"La quasi totalità dei volumi in distribuzione nella rete viene derivata dall'acquifero carbonatico
del Massiccio del Gran Sasso (sorgente Traforo del Gran Sasso, gruppo sorgentizio storico del Ruzzo
Fossaceca-Mescatore e sorgenti delle Vacelliere), mentre la restante parte è costituita da sorgenti
minori ubicate nel territorio provinciale." The comuni page lists the 39 comuni managed and names
the 8 of the province it does not serve (Fano Adriano, Arsita, Bisenti, Castiglione Messer Raimondo,
Castilenti, Montefino, Atri, Silvi — all of which ACA serves).

### 6. SASI S.p.A. — Acquedotto and Qualità dell'acqua

<https://sasispa.it/acquedotto/> · <https://sasispa.it/qualita-dellacqua/>

"La S.A.S.I. SpA preleva la risorsa idropotabile direttamente dalle sorgenti naturali e da pozzi";
"le principali fonti di approvvigionamento sono opere di captazione di sorgenti in galleria e, in
misura molto ridotta, pozzi e impianti che utilizzano acque superficiali". The acquedotto page
also lists the 19 comuni "non alimentati dall'ex Consorzio Acquedottistico, ma da acquedotti
locali" (Bomba, Borrello, Castelguidone, Castiglione Messer Marino, Civitaluparella,
Colledimacine, Colledimezzo, Fallo, Fraine, Gamberale, Montazzoli, Monteferrante, Pietraferrazzana,
Pizzoferrato, Quadri, Roio del Sangro, Rosello, Schiavi di Abruzzo, Torrebruna) — they are
`needs check`, because the type of those local sources is not stated.

### 7. CAM — I Comuni Serviti

<https://www.cam-spa.com/pagina134595_i-comuni-serviti.html>

"L'ATO n.2 Marsicano comprende complessivamente 35 Comuni … Ad oggi i Comuni di Canistro e
Civitella Roveto non hanno trasferito la gestione del Servizio Idrico Integrato al CAM SpA".
Used to document the negative for those two comuni.

## How the category was derived

- **No row is a measured share.** Every `found` row rests on a statement of *which works supply
  the comune or its aqueduct*, all of which are springs and well fields.
- **`medium` (142 rows).** The source names the comune and its aqueduct/source: the regional water
  report's "Comuni serviti" tables (Aquilano, Marsicano, Peligno) and ACA's per-comune table.
- **`low` (119 rows).** The utility is documented but only at utility level: SASI (72), Ruzzo Reti
  (33) and 13 comuni of the Aquilano/Marsicano/Peligno sub-ambiti whose aqueduct the regional
  report does not name individually, plus Bussi sul Tirino. Notes say "utility-level".
- **Springs are Groundwater** (project rule). Every spring and well field in the region is typed
  Groundwater; there is no surface-water row.

## What was not searched / remains open

- **14 `no source found` comuni**: Anversa degli Abruzzi, Barete, Barrea, Calascio, Campotosto,
  Capitignano, Castel del Monte, Civitella Roveto, Fano Adriano, Pacentro, Pennadomo, Rocca Pia,
  Villetta Barrea, Canistro. All but Canistro/Civitella Roveto are in the 18 "gestioni in
  economia" (the comune runs its own aqueduct); Campotosto and Pennadomo are in no utility
  perimeter at all. Their own sites were not reached inside the time box.
- **30 `needs check` comuni**, in four groups:
  1. the six coastal comuni of the Teramo province (Roseto degli Abruzzi, Giulianova,
     Martinsicuro, Pineto, Alba Adriatica, Tortoreto): the Ruzzo scheme is spring-fed overall, but
     the Colle di Croce plant on Vomano river water mainly feeds the coastal strip and no share is
     published;
  2. Montereale and Cagnano Amiterno: main supply bought from Lazio (ex CITT) of unstated type;
  3. Caramanico Terme, Salle and San Valentino in Abruzzo Citeriore: main source the Orfento
     aqueduct, whose intake ACA does not classify;
  4. the 19 SASI comuni fed by local aqueducts (see dataset 6).
- **Not done, in order of value for a later pass:**
  - the 18 comuni in economia (their acquedotti comunali are almost certainly spring-fed, but no
    statement was found);
  - the ARERA/ERSI district tariff files and the six utilities' *carte dei servizi*, which may give
    per-comune volumes and therefore shares;
  - the regional *Piano di Tutela delle Acque* (approved 2016), which should hold an acqueduct
    cadastre;
  - ARPA Abruzzo water-quality reports, which name the supply zone of each sample;
  - the 2024 edition of the regional water report
    (<https://cms.aubac.it/sites/default/files/2024-06/Contributo_Abruzzo_24_06_2024.pdf>),
    downloaded but not read.

## Warnings for the merge

- **No `high` confidence and no measured share anywhere.** If the merge prefers the labelled
  regional average (ISTAT 2020: Abruzzo 94% groundwater, 6% surface) over utility- and
  aqueduct-level evidence, the whole file can be treated as `low`.
- **All 261 found rows are Groundwater**, including the 30 `needs check` rows that would probably
  also be Groundwater. The regional 6% surface share is not represented at comune level: the only
  documented surface source is the Ruzzo Colle di Croce plant (Vomano river), which serves the
  coastal strip, and it is the reason those six comuni are `needs check` rather than `found`.
- **Utility-level rows**: the 151 `low` rows are utility-level or partial. They say which company
  supplies the comune and what that company's sources are, not what reaches the single comune.
- **`current_category` / `current_value_type`** are left blank: this file contains no averages. The
  existing ISTAT regional average is for the maintainer to apply to the comuni left grey.
- **Population** is GISCO `POP_2021` for every row, no blanks.
- **IDs** are GISCO LAU 2021 with leading zeros (066001 … 069XXX); 305 unique, all present in
  `lau_2021_list.csv`, none duplicated.
- **ERSI's own counts do not match its lists.** Tabella 4 gives 31 comuni for SACA and 89 for SASI,
  but Tabella 2 lists 30 and 87 names; the missing comune(s) could not be identified. The file
  follows the names, not the totals: a comune supplied by SACA or SASI but absent from Tabella 2
  would appear here as `no source found` (Campotosto and Pennadomo are in no perimeter at all).
- **Name spelling**: three LAU names differ from the utility documents — Città Sant'Angelo,
  Carpineto della Nora, Torre de' Passeri, San Valentino in Abruzzo Citeriore,
  Sant'Eufemia a Maiella, Castiglione Messer Raimondo, Isola del Gran Sasso d'Italia; the mapping
  is in `build_it_itf1.py`.
