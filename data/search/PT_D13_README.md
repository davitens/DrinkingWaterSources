# Porto district (PT_D13): concelho-level redo

Search unit: the concelho (18 units, all searched). Results are in `PT_D13/units_result.csv`; `expand_units.py`
copies each concelho's row to its 243 freguesias. Earlier freguesia-level rows (Valongo, Gondomar, Porto) are replaced.

**Result: 13 concelhos found (low, utility-level, Mixed except Valongo: Surface water); 1 needs check (Santo Tirso);
4 no source found (Trofa, Marco de Canaveses, Póvoa de Varzim, Vila do Conde). 83% of the district's population is found.**

## Opened sources
- AdDP clients list, 2025 volumes: https://www.addp.pt/clientes/os-clientes/ . Lists 13 Porto-district concelhos as
  clients (Porto, Vila Nova de Gaia, Matosinhos, Gondomar, Maia, Valongo, Paredes, Penafiel, Felgueiras, Paços de Ferreira,
  Amarante, Lousada, Baião). Recheck of five entries (Gondomar, Paredes, Amarante, Penafiel, Matosinhos) passed.
- AdDP activity page: https://www.addp.pt/o-que-fazemos/atividade/ : "Captamos água em 6 rios (Douro, Paiva, Ferreira,
  Ferro, Vizela e Ovil) e numa origem subterrânea (Carregal – Ovar)".
- AdDP Lever page: https://www.addp.pt/o-que-fazemos/infraestruturas/eta-de-lever/ : surface origin on the Douro
  (Crestuma-Lever reservoir) and a sub-alluvial origin fed by 3 wells. No split given.
- Valongo PDM, Relatório de Caracterização, 7. Infraestruturas: Lever intakes on the Douro (surface); the only source
  named for Valongo.
- Santo Tirso municipal page: https://www.cm-stirso.pt/servicos/areas-de-intervencao/ambiente-territorio-e-mobilidade/ambiente/agua :
  bulk management "em alta" by Águas do Norte, S.A.; no intake named.
- Águas do Porto 2016 report, p. 13: bulk supply by AdDP (no intake).

## Caveats
- The 12 AdDP-based found rows are utility-level. AdDP delivers to them; the page gives no concelho-specific share and
  no proof that AdDP is their only source. Mixed because AdDP takes water from both rivers and groundwater.
- Amarante and Baião: the AdDP list names Águas do Norte as managing entity. AdDP is still listed as their client.
- Matosinhos municipal page says the water is bought from AdDP, but that text was only in a summary, not verbatim,
  so it is not used as evidence.

## Municipal pages not readable
- Porto (porto.pt): page has no water text (35 characters).
- Vila Nova de Gaia: gaia.pt parked, cm-gaia.pt HTTP 403, gaia.pt/pt HTTP 404.
- Felgueiras, Baião: HTTP 503 on retries.
- Trofa: DNS error (retry later). Marco de Canaveses: DNS not found.
- Decreto-Lei 264/2001 (multimunicipal system): body empty on the fetch; not used.
