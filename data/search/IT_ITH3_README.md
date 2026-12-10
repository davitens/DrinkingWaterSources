# Italy, Veneto (NUTS-2 ITH3): main drinking-water source per comune

Output: `data/search/IT_ITH3.csv`, 563 rows, one per GISCO LAU 2021 unit with `LAU_ID` starting
`023`–`029` (the seven provinces: Verona 023, Vicenza 024, Belluno 025, Treviso 026, Venezia 027,
Padova 028, Rovigo 029). Population 4,852,453 (GISCO `POP_2021`), matching the region's ~4.85 million.

The municipality list is `data/search/IT_ITH3/municipalities.csv`; the builder is
`data/search/IT_ITH3/build_ith3.py` (it holds the municipality–utility lists and the evidence texts).

## Result

| Status | Comuni | Population |
|---|---|---|
| found | 466 | 4,281,042 |
| needs check | 53 | 240,727 |
| no source found | 44 | 330,684 |

| Category | Comuni |
|---|---|
| Groundwater | 412 |
| Surface water | 54 |
| Mixed | 0 |
| (blank) | 97 |

| Confidence | Comuni |
|---|---|
| low | 519 |
| (blank) | 44 |

**Every `found` row is `confidence = low` and `notes` starts with "utility-level"**: the evidence is a
statement by the water utility (or by the ATO that regulates it) about the water *it* supplies, not a
measurement for the single comune. That is the honest level of this pass.

## The datasets and statements used

No dataset gives the source per comune for Veneto. What exists is operator-level: the seven Consigli di
Bacino (one per ATO) list which municipalities each utility serves, and each utility publishes the split
of its own sources. These are the pages, all opened and read on 2026-12-10:

| Utility (comuni in this file) | Evidence used | URL | Year |
|---|---|---|---|
| Acque Veronesi (77) | ~69 million m³ from potable deep aquifers, 33 from non-potable aquifers, 5 from springs; 205 wells, 154 springs; "nel resto della provincia utilizziamo l'acqua presente nelle falde sotterranee" | https://www.heraldo.it/2022/03/21/acque-sotterranee-rendere-visibile-linvisibile/ | 2022 |
| Azienda Gardesana Servizi (20) | "RIEPILOGO FONTI DI APPROVVIGIONAMENTO (24,4 milioni di mc): Pozzi 83%, Sorgenti 8%, Lago 9%" | https://www.ags.vr.it/uploads/files/Bilancio2025.pdf | 2025 |
| Viacqua (68) | "Le fonti di attingimento … sono sostanzialmente due: acqua di sorgente dalle zone montane dell'alto vicentino …; pozzi artesiani dal sistema multifalde dalla zona della media pianura vicentina" | https://atobacchiglione.it/servizio-idrico-integrato/gestori/viacqua-s-p-a/ | undated |
| Acquevenete, ex-CVS area (54) | "Trattandosi di acqua proveniente prevalentemente dall'Adige, necessita di importanti processi di potabilizzazione" | https://atobacchiglione.it/servizio-idrico-integrato/gestori/acquevenete-s-p-a/ | undated |
| AcegasApsAmga (12) | "L'approvvigionamento idrico deriva principalmente da pozzi artesiani … Esiste inoltre un esiguo apporto di acqua di fiume … Adige" | https://atobacchiglione.it/servizio-idrico-integrato/gestori/acegasapsamga-s-p-a/ | undated |
| Acque del Chiampo (10) | "78 punti di prelievo … di cui 27 pozzi nell'area di fondovalle e 51 sorgenti nell'area montana" for the 10 comuni of the ATO Valle del Chiampo | https://www.acquedelchiampospa.it/acquedotto-potabile/ | 2023 |
| ETRA (68) | "prelevando acqua da sorgenti e falde acquifere, senza dover ricorrere alla potabilizzazione di acque superficiali"; 2024: 77% aquifers, 23% springs, 173 intakes (111 wells, 62 springs) | https://www.etraspa.it/sites/etraspa.it/files/BS%20BE%202024_ETRA%20web%20%281%29.pdf | 2024 |
| Alto Trevigiano Servizi (51) | "184 fonti di prelievo: 65 sorgenti … e 119 pozzi … il 69% proviene da falda o da fonti sotterranee interne, il 29% da sorgenti di montagna, il 2% è acquistato all'ingrosso" | https://settimanadellasostenibilita.it/wp-content/uploads/2024/02/Bilancio-Sostenibilita-2021_ATS_Impaginato_rev05-HR.pdf | 2021 |
| Servizi Integrati Bellunesi (61 rows; 59 units per its own list) | "L'acqua della provincia di Belluno … Proviene per il 95% da sorgente" | https://www.sibspa.it/idrico/acqua-di-rubinetto-pura-e-controllata/ | undated |
| Veritas (36) | "L'acqua potabile erogata da Veritas è per la maggior parte di falda … Solo una piccola parte è prelevata dai fiumi Adige, Sile e Livenza" | https://www.gruppoveritas.it/cosa-facciamo/servizio-idrico-integrato | undated |
| Piave Servizi (11) | Fadalto springs and wells at Vittorio Veneto; artesian wells of Rai, Tempio, Lanzago; the report names the municipalities it serves from them | https://www.piaveservizi.eu/dam/jcr:b96c9bf3-be59-44f4-9401-94f9c3642adb/Bilancio%20di%20esercizio%202024.pdf | 2024 |
| Medio Chiampo (3, `needs check`) | "Medio Chiampo è il gestore … dei comuni di Montebello Vicentino, Zermeghedo e Gambellara … L'acqua viene prelevata da 5 fonti" — no kind given | https://www.viveracqua.it/soci/ | undated |
| Acquevenete, Polesine (50, `needs check`) | 2022 volumes: 30.8 million m³ (48%) surface (Adige 39%, Po 9%), 21.8 million m³ (35%) groundwater, 11.1 million m³ (17%) bought in | https://www.osservatoriodnf.it/production/dashboard/pdf5/36.pdf | 2022 |

Municipality lists came from the same pages, except:

- **Acque Veronesi / AGS**: the ATO Veronese list of its 97 comuni and the 20 "Area del Garda" comuni,
  in the Consiglio di Bacino Veronese technical report
  (https://www.atoveronese.it/images/stories/Consiglio_di_Bacino/Delibere_C.I/2025/ACVR_2025.pdf,
  2025). Acque Veronesi = the 97 minus the 20 of AGS.
- **Alto Trevigiano Servizi**: the 52 "comuni soci" listed in its Carta del servizio
  (https://altotrevigianoservizi.it/wp-content/uploads/2025/02/55_Carta-del-SII-2025.pdf, 2025).
- **Servizi Integrati Bellunesi**: the municipal shareholders listed in its 2020 accounts
  (https://sibspa.it/media/64514/gsp_bilancio_esercizio_2020.pdf).
- **ETRA**: the municipal selector on https://www.etraspa.it/servizi-ai-comuni (69 serviti, Mussolente
  excluded — ETRA says it does not run the water service there).
- **Livenza Tagliamento Acque**: the 41 comuni soci on https://www.lta.it/comuni-soci-1 (only the 12
  Venetian ones are in this region).

### Regional figures (README only, never in a row)

- ARPA Veneto: "In Veneto l'acqua che è distribuita da circa 800 reti di acquedotto ha origine per il 90%
  da pozzi e sorgenti, mentre il restante 10% proviene da acque superficiali correnti e dal Lago di
  Garda"; and "in pianura, le acque superficiali opportunamente trattate coprono il 75% della portata
  totale di acqua prelevata nel Polesine e nel sud delle province di Padova e Venezia; inoltre vengono
  utilizzate come portate di soccorso alla distribuzione nel Veneto Orientale"
  (https://www.arpa.veneto.it/temi-ambientali/acque-interne/acque-potabili/gestione-delle-risorse-idriche).
- ARPA Veneto's own table (from I.Stat, 2018) gives, for Veneto: 161,519 thousand m³ from springs, 461,750
  from wells, 62,385 from watercourses, 2,204 from natural lakes, 0 from reservoirs — 687,858 in total.
- Viveracqua (the consortium of the 12 Veneto utilities): 2,081 abstraction sources, 577 comuni, 4.7
  million people served (https://www.viveracqua.it/).
- The existing `data/places_it_average_communes.csv` value for Veneto comes from ISTAT's 2020 water
  census; it was **not** copied into any row.

## What was searched and rejected

- **ISTAT Censimento delle acque 2020** — regional only (already the source of the regional average).
- **Regione Veneto open data (`dati.veneto.it`)** — the keyword pages "acque potabili" and "acqua" hold
  only ARPAV's surface-water potabilisation quality file and a Vicenza consumption dataset; no table of
  supply sources per comune.
- **ARPAV GeoPortale / catasto delle fonti di pressione** — the WFS layer `v_approv_idrico` ("Pozzi di
  approvvigionamento idrico") has 163 point features, mostly private/industrial wells, with no comune
  field and no supply link; the spring cadastre deliberately excludes springs used for drinking water
  ("la localizzazione dei punti di captazione ad uso idropotabile è dato sensibile, DGR n. 3111/2005").
  Not usable.
- **ARPAV "Acque idonee alla produzione di acque destinate al consumo umano"** — a per-comune CSV, but it
  only covers the 12 surface-water stretches designated for potabilisation; presence of a surface intake
  is not the majority of a comune's supply, so it was not used to type any row.
- **ARERA** — operator performance, no source type (as noted in `potential_sources.md`).

## What was not searched (time box)

44 comuni are `no source found`, `notes = not searched (time box)`, 330,684 people. Mostly Treviso and
Venezia Orientale municipalities for which I could not obtain the list of the utility's municipalities or
its source statement in the time box:

Portogruaro, Oderzo, Marcon, Roncade, Cavarzere, Casale sul Sile, San Stino di Livenza, San Biagio di
Callalta, San Michele al Tagliamento, Caorle*, Casier, Motta di Livenza, Concordia Sagittaria, San
Vendemiano, Mareno di Piave, Ponte di Piave, Quarto d'Altino, San Fior, Vazzola, Salgareda, Meolo, Godega
di Sant'Urbano, Gaiarine, Fossalta di Portogruaro, Fontanelle, Codognè, Colle Umberto, Mansuè, Cappella
Maggiore, Pramaggiore, Monastier di Treviso, Gorgo al Monticano, Orsago, Annone Veneto, Castagnaro,
Chiarano, Cinto Caomaggiore, Sarmede, Meduna di Livenza, Gruaro, Teglio Veneto, Carceri, Vighizzolo
d'Este, Portobuffolè.

\* Caorle is in LTA's shareholder list; LTA's own page on the origin of its water could not be read. The
same applies to the other LTA municipalities above — the row cites LTA's comuni-soci page in
`source_name`/`source_url` but records no category.

Not attempted: the seven Consigli di Bacino "Piano d'Ambito" volumes (per-comune intake tables), the
per-comune ARPAV potabilisation pages, and the municipalities' own sites.

## Notes for the merge

- **All rows are utility-level.** 519 rows are `confidence = low`; a merge that treats them as
  municipality measurements will overstate precision. Alano di Piave and Quero Vas (now the comune of
  Setteville) appear both in ATS's Carta del servizio and in SIB's shareholder list; they are typed with
  ATS here, following the Consiglio di Bacino Dolomiti Bellunesi's statement that Setteville belongs to
  another bacino. Caorle is typed with Veritas, which states that the water delivered there comes from 17
  wells, although LTA lists Caorle among its shareholders.
- Mussolente (VI) is left `no source found`: the ETRA municipal selector lists it but ETRA's own accounts
  say it does not run the water service there, and ATS's Carta del servizio names 52 soci while printing
  51 names (Mussolente is not among them), so neither utility could be confirmed.
- Viacqua's ATO page has a header of "66 comuni" but prints 67 names, two of them run together
  ("Castegnero Nanto"); I read that as the two comuni Castegnero and Nanto, which gives 68 rows.
- **Belluno**: SIB is the only operator of the ATO "Alto Veneto", which covers 59 of the province's 61
  LAU units; the two units it does not cover are not named in the documents I read, so all 61 are typed
  with SIB (category unchanged in practice: the whole province is spring-fed).
- **Surface water** (54 comuni) is Acquevenete's ex-CVS area, where the ATO says the water comes
  "prevalentemente dall'Adige".
- **Piave Servizi**: only the 11 municipalities the utility names in its 2024 report are filled; the rest
  of its 39 shareholders stay `no source found`.
- **Rovigo** (50 comuni) is `needs check`, not `found`: acquevenete runs the Polesine area but I did not
  verify that every Rovigo comune is connected, and the only split available (48% surface, 35%
  groundwater, 17% bought in) is for the whole company.
- `LAU_NAME` "Vodo Cadore" in the GISCO list is "Vodo di Cadore" in SIB's; the ATO Bacchiglione page lists
  a "Santa Caterina d'Este" that is not a LAU 2021 comune (it matched nothing and is not a row).
- No duplicate `lau_id`; every one of the 563 listed municipalities has exactly one row;
  `python data/search/validate_countries.py IT_ITH3` passes.

## Five rows rechecked against the live pages (2026-12-10)

| lau_id | Comune | Category | What was confirmed |
|---|---|---|---|
| 024116 | Vicenza | Groundwater | ATO Bacchiglione page: Viacqua's sources are mountain springs and artesian wells of the middle plain, nothing else; Vicenza is in its list of 66 comuni |
| 023006 | Bardolino | Groundwater | AGS Bilancio 2025, p. 11: "Pozzi 83% / Sorgenti 8% / Lago 9%"; Bardolino is one of the 20 comuni soci |
| 028082 | Sant'Angelo di Piove di Sacco | Groundwater | ATO Bacchiglione page: "deriva principalmente da pozzi artesiani", with an "esiguo apporto" of Adige water; the comune is in the list of 12 |
| 025006 | Belluno | Groundwater | SIB page: "Proviene per il 95% da sorgente"; Belluno is one of the comuni serviti |
| 027042 | Venezia | Groundwater | Gruppo Veritas page: "L'acqua potabile erogata da Veritas è per la maggior parte di falda … Solo una piccola parte è prelevata dai fiumi Adige, Sile e Livenza" |
