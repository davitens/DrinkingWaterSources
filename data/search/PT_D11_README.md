# Portugal, Lisboa district (LAU_ID prefix 11): main drinking-water source per freguesia (redo)

Output: `data/search/PT_D11.csv`, 134 rows, one per GISCO LAU 2021 unit with `LAU_ID` starting `11`.

## Result

| Status | Count |
|---|---|
| found | 0 |
| needs check | 37 (Lisboa city 24, Loures 9, Cascais 4; low, utility-level) |
| no source found | 97 |

No category is set for any freguesia. Not one municipality could be verified as EPAL-supplied from an opened page.

## What was checked

- **EPAL paper, 1998 (APRH congress, `https://www.aprh.pt/congressoagua98/files/com/143.pdf`, opened; text extracted locally).**
  Quote (translated): the EPAL system "supplies directly and indirectly about 2 300 000 inhabitants living in 22
  municipalities, is currently fed essentially by water of surface origin, though the groundwater intakes remain an
  indispensable resource" [O Sistema de Abastecimento gerido pela EPAL, que abastece de modo directo e indirecto cerca de
  2 300 000 habitantes residentes em 22 Municípios, é actualmente alimentado essencialmente por águas de origem superficial].
  Data is from 1997. The paper names neither the 22 municipalities nor any Lisboa-district concelho, so it applies to
  no row.
- **Decree-Law 190/81 (diariodarepublica.pt):** page opened, returned empty text.
- **Ordem dos Engenheiros EPAL presentation (PDF):** HTTP 403.
- **ICS outreach PDF (repositorio.ulisboa.pt):** HTTP 403.
- **EPAL's own site (epal.pt):** not reached; no page URL came up in search.
- **Search snippets (not opened, not used):** Castelo do Bode about 83% of EPAL production (2015); Alviela springs;
  Tejo at Valada.

## Needs check (opened source)

- **Cascais (4 units: Cascais e Estoril, São Domingos de Rana, Carcavelos e Parede, Alcabideche):** Matriz da Água de
  Cascais (2019), pp. 24–26, downloaded with curl and text extracted locally. Quotes: "A água fornecida à população de
  Cascais é maioritariamente proveniente do sistema adutor da [EPAL]" (p. 24); "A maior parte desta água provém do
  sistema adutor da EPAL (82 a 91% no período 2013-2017)" (p. 26). Own sources about 15%. The report does not say whether
  EPAL water is surface or groundwater, so no category is set.

- **Loures (9 units; Moscavide e Portela excluded):** SIMAR Loures-Odivelas quality report, 3rd quarter 2022, zone
  LO1 (`https://www.cm-odivelas.pt/cmodivelas/uploads/document/file/9224/trimestrais_3t_2022_lo1.pdf`, opened, text
  extracted locally). It lists the parishes served, and p. 2 names EPAL as bulk entity only for "EPAL - Zona 2". Origin
  not stated, so no category.
- **Oeiras, Amadora:** SIMAS Oeiras e Amadora serves Torneiro reservoir supply; no source linked it to EPAL or to an
  intake. Left as no source found.

- **Lisboa city (24 units):** APRH paper, 1998 (data 1997), p. 1 abstract: the water "proveniente dos subsistemas de
  Castelo do Bode, do Tejo e do Alviela" is compared "à entrada de Lisboa". P. 2: the EPAL system "é actualmente
  alimentado essencialmente por águas de origem superficial". No Lisbon-specific share; the Alviela subsystem is springs
  (groundwater under CONTRIBUTING), so no category is set.
- **Sintra, Vila Franca de Xira, Mafra:** searched, no opened source links the concelho to an intake. Left as no source found.

## Top 20 by population

The 20 most populous units are marked in their `notes`. For these, no opened page for the freguesia or its
concelho was found, so none is verified under the CONTRIBUTING minimum-work rule.

## Notes for the merge

- This is a documented negative. The Lisboa district stays grey on the map.
- To move rows to `found`, a source is needed that names each concelho served by EPAL, or a municipal characterisation
  report (as for Valongo in Porto district) that gives the intake for each concelho.
