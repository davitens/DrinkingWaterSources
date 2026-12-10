# Porto district (PT_D13): concelho-level redo

Search unit: the concelho (18 units). Results are in `PT_D13/units_result.csv`; `expand_units.py` copies each
concelho's row to its 243 freguesias. Earlier freguesia-level rows are replaced.

**Result: 14 concelhos found (12 Mixed low, utility-level, AdDP; Valongo Surface water low; Marco Mixed medium, operator's own
site); 3 needs check (Santo Tirso, Trofa, Vila do Conde: Águas do Norte is bulk supplier, no intake named); 1 no source found
(Póvoa de Varzim: operator not identified). 86% of the district's population is found.**

## Opened sources
- AdDP clients list, 2025 volumes: https://www.addp.pt/clientes/os-clientes/ . Lists 13 Porto-district concelhos as clients.
  Recheck of five entries (Gondomar, Paredes, Amarante, Penafiel, Matosinhos) passed.
- AdDP activity page: https://www.addp.pt/o-que-fazemos/atividade/ : "Captamos água em 6 rios (Douro, Paiva, Ferreira,
  Ferro, Vizela e Ovil) e numa origem subterrânea (Carregal – Ovar)". No split per concelho.
- AdDP Lever page: https://www.addp.pt/o-que-fazemos/infraestruturas/eta-de-lever/ : surface origin on the Douro and
  a sub-alluvial origin with 3 wells.
- Valongo PDM, Relatório de Caracterização, 7. Infraestruturas: Lever intakes on the Douro (surface).
- Companhia da Água Marco, qualidade da água: https://companhia-agua-marco.pt/qualidade-da-agua/ : "A captação é realizada
  na Albufeira do Torrão" (Tâmega); some zones groundwater; one zone bought from Águas do Norte. (aguasdomarco.pt redirects here.)
- INDAQUA Santo Tirso/Trofa, qualidade da água: https://www.indaquastirsotrofa.pt/qualidade-da-agua/ : three zones for
  Santo Tirso and Trofa; "Captada e tratada pela Entidade Gestora em Alta, Águas do Norte" (main zone). No intake named.
- INDAQUA Vila do Conde, qualidade da água: https://www.indaquavconde.pt/qualidade-da-agua/ : "A água fornecida é captada e
  tratada pela empresa Águas do Norte S.A." No intake named.
- Santo Tirso municipal page: https://www.cm-stirso.pt/servicos/areas-de-intervencao/ambiente-territorio-e-mobilidade/ambiente/agua
  : bulk "em alta" by Águas do Norte, S.A.
- Águas do Porto 2016 report, p. 13: bulk supply by AdDP.

## Caveats
- The 12 AdDP-based found rows are utility-level. AdDP delivers to them, with no concelho-specific share. Mixed because AdDP
  uses rivers and groundwater.
- Amarante and Baião: the AdDP list names Águas do Norte as managing entity; AdDP is still listed as their client.
- Matosinhos municipal page says water is bought from AdDP, but that text was only in a summary, not verbatim; not used.
- Valongo and Marco have their own concelho-level statement; Marco's groundwater share is not given, hence medium.

## Not reached or not identified
- Póvoa de Varzim: no operator identified. The INDAQUA group list does not include Póvoa; Águas do Cávado's site does not
  resolve (DNS); the municipal page names no operator; a 1998 paper (not opened) places Póvoa in a Cávado-fed system.
  Not used as evidence. This is the remaining minimum-work gap.
- Porto (porto.pt has no water text). Vila Nova de Gaia (gaia.pt parked, cm-gaia.pt 403, gaia.pt/pt 404).
- Felgueiras and Baião (municipal sites HTTP 503 on retries). Trofa (municipal site DNS). Marco de Canaveses municipal
  site (DNS).
- Decreto-Lei 264/2001 body was empty on the fetch; not used.
