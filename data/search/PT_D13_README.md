# Portugal, Porto district (LAU_ID prefix 13): main drinking-water source per freguesia

Output: `data/search/PT_D13.csv`, 243 rows, one per GISCO LAU 2021 unit with `LAU_ID` starting `13` (region split by
district, largest population first; Lisboa, D11, was merged in #5).

## Result

| Status | Count |
|---|---|
| found | 0 |
| needs check | 0 |
| no source found | 243 |

No category, confidence or evidence is recorded for any freguesia in this file.

## What was searched

- **Águas do Douro e Paiva / Águas do Porto (utilities).** Search snippets only; no page was opened and quoted. Snippets
  name a Douro intake at Lever as the raw-water origin for the south of Greater Porto, and Crestuma-Lever as a supply
  reservoir. This is utility-level context, not a per-freguesia statement, so no row uses it.
- **Historic groundwater, Porto city.** Search snippets mention the Paranhos and Salgueiros groundwater sources
  historically. They are not a current per-freguesia statement, so no row uses them.
- **Póvoa de Varzim.** A snippet says the network draws from the Cávado river. Not opened, not used.
- **National groundwater abstractions dataset (dados.gov.pt, "captações de água subterrânea").** The page returned HTTP
  404 when opened, so its fields and coverage could not be checked.
- **ERSAR RASARP (2019 volume 1).** Already known to be unreadable (over 10 MB fetch limit), see the Lisboa README.

## What was not searched

- Municipality by municipality (time box). Every row is marked `not searched (time box)`.

## Notes for the merge

- This is a documented negative, not a finished source list. The district stays grey on the map.
- Before filling any row, open a source page that names the intake per concelho or freguesia; the utility-level Douro
  statement would need `confidence=low` and "utility-level" in `notes`.
