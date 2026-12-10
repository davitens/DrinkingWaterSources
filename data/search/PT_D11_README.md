# Lisboa district (PT_D11): concelho-level redo

Search unit: the concelho (16 units, all searched). Results are in `PT_D11/units_result.csv`; `expand_units.py` copies
each concelho's row to its 134 freguesias. Earlier freguesia-level rows are replaced.

**Result: 0 found; 5 units needs check (Lisboa city, Cascais, Loures, Odivelas, Vila Franca de Xira; all low, utility-level,
no category); 11 no source found. Stays a draft: fewer than 5 found.**

## Opened sources
- APRH congress paper, 1998 (data 1997), https://www.aprh.pt/congressoagua98/files/com/143.pdf : water "à entrada de Lisboa"
  from Castelo do Bode, Tejo and Alviela; EPAL system "essencialmente" surface water. No Lisbon-specific share.
- Matriz da Água de Cascais (2019), pp. 24 and 26: EPAL supplies "82 a 91%" (2013–2017). No EPAL intake mix.
- SIMAR Loures-Odivelas, quality report 3T 2022, zone LO1: https://www.cm-odivelas.pt/cmodivelas/uploads/document/file/9224/trimestrais_3t_2022_lo1.pdf .
  Lists the Loures and Odivelas parishes; names EPAL as bulk entity only for "EPAL - Zona 2".
- SMAS Vila Franca de Xira, Sistema de Abastecimento de Água, https://www.smas-vfxira.pt/pages/348 : supply "na sua totalidade,
  fornecida 'em Alta' pela empresa EPAL". No intake mix.

## Caveats
- Moscavide e Portela (Loures) is not in the LO1 zone list, but the expand step gives it the Loures value. Flagged here
  because the expand script applies one unit value to every freguesia.
- The EPAL intake mix (surface vs groundwater) is not stated for any Lisboa-district concelho except as a 1997 EPAL-wide
  statement, so no category is set.

## Searched, no source
- Sintra (SMAS site refused the connection; municipal page has no statement).
- Amadora and Oeiras: SIMAS pages are an index or not reached (cm-oeiras.pt refused). A thesis links Torneiro to SIMAS, not EPAL.
- Torres Vedras, Mafra (refused), Lourinhã (loading shell), Alenquer (placeholder), Azambuja (TLS error; the municipal
  regulation's AdVT mention is from a search snippet, not opened), Arruda dos Vinhos (no statement), Sobral de Monte Agraço
  (placeholder), Cadaval (no text).
- Lisboa municipal site cm-lisboa.pt: HTTP 403. epal.pt: connection refused (retried once per agent).
