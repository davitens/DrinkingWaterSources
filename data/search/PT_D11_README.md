# Portugal, Lisboa district (LAU_ID prefix 11): main drinking-water source per freguesia (redo)

Output: `data/search/PT_D11.csv`, 134 rows, one per GISCO LAU 2021 unit with `LAU_ID` starting `11`.

## Result

| Status | Count |
|---|---|
| found | 0 |
| needs check | 0 |
| no source found | 134 |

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

## Top 20 by population

The 20 most populous units are marked in their `notes`. For these, no opened page for the freguesia or its
concelho was found, so none is verified under the CONTRIBUTING minimum-work rule.

## Notes for the merge

- This is a documented negative. The Lisboa district stays grey on the map.
- To move rows to `found`, a source is needed that names each concelho served by EPAL, or a municipal characterisation
  report (as for Valongo in Porto district) that gives the intake for each concelho.
