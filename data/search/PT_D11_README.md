# Portugal, Lisboa district (LAU_ID prefix 11): main drinking-water source per freguesia

Output: `data/search/PT_D11.csv`, 134 rows, one per GISCO LAU 2021 unit with `LAU_ID` starting `11`
(the district code is the first two digits of `LAU_ID`; region split by district, largest population first).

## Result

| Status | Count |
|---|---|
| found | 0 |
| needs check | 0 |
| no source found | 134 |

No category, confidence or evidence is recorded for any freguesia in this file.

## What was searched

- **ERSAR RASARP (annual water sector report).** The national report is the most likely source for per-entity water
  origin. Volume 1 (`https://www.cm-murca.pt/cmmurca/uploads/document/file/2463/rasarp2019_volume1.pdf`) could not be read:
  the fetch failed with "maxContentLength size of 10485760 exceeded" (file over 10 MB). Volume 2 (quality control, by
  concelho) was not opened. No per-municipality origin table has been seen or verified.
- **INE / PORDATA.** Search results only show national water-quality and connection indicators. No municipal
  groundwater/surface-water breakdown was found.
- **EPAL (Lisbon metropolitan supply).** Search snippets (not opened) describe Castelo do Bode and the Tejo at Valada as
  its main intakes and name some Grande Lisboa municipalities as supplied from it. This is utility-level context only.
  No official list of supplied concelhos was verified, so no row uses it.

## What was not searched

- Municipality by municipality (time box). Every row is marked `not searched (time box)`.
- Individual utility pages and the RASARP Volume 2 tables.

## Notes for the merge

- The file records a documented negative, not a finished source list. It adds no colour to the map; the district stays
  grey.
- If the RASARP Volume 1 can be obtained in a smaller extract (specific pages), the origin tables should be checked
  before any row is filled.
