# Romania (RO): dataset leads

Shared by all Romanian regions. Discovery question: which datasets or registers identify the drinking-water source
(groundwater, spring, river, reservoir) per commune, operator or supply zone, covering a whole country or region?

| Lead | URL | Checked | Verdict | What it gives |
|---|---|---|---|---|
| Bacău county water master plan, cap. 2 | https://adibacau.ro/wp-content/uploads/bsk-pdf-manager/2022/03/Cap_2_Rev1.pdf | 2026-12-10 | usable | Capture fronts and the UAT (commune) table for Bacău county; source types per supply zone. |
| APAVITAL (Iași) sources booklet | https://www.apavital.ro/uploads/pages/438089/BROSURA%20APAVITAL.pdf | 2026-12-10 | usable | Source-to-commune lists for the Iași operator. |
| Neamț county water master plan, cap. 2 | https://www.adiaquaneamt.ro/wp-content/uploads/2014/07/REV.-Cap-2-Analiza-situatiei-existente.pdf | 2026-12-10 | usable | Systems, capacities and supply zones for Neamț county. |
| Aquavas Vaslui, RIM | https://anmap.gov.ro/documents/29689/71289772/RIM%20AQUAVAS%20SA%20-%20modificar%20rev.%201.pdf | 2026-12-10 | usable | Solești, Bârlad, Huși and Negrești sources for Vaslui county. |
| Botoșani county water master plan, cap. 2 | https://www.apabotosani.ro/documente/masterplan/Cap%202%20-%20Analiza%20situatiei%20existente_febr%202016.pdf | 2026-12-10 | usable | Bucecea, Darabani, Săveni and Ștefănești systems for Botoșani county. |
| DSP Suceava, drinking-water quality report 2024 | https://www.dspsv.ro/uploads/Rapoarte%20apa%202024/Raport%20judetean%20calitatea%20apei%20potabile%202024.pdf | 2026-12-10 | usable | Zone-level (ZAP) source types for Suceava county. |
| ACET Suceava study | https://campulungmoldovenesc.ro/files/infoHCL/anexa-3_2023-12-07-110644_mvfy.pdf | 2026-12-10 | usable | Per-town sources for the Suceava operator. |
| DSP Bacău, 2013 report | https://www.aspjbacau.ro/index.php?option=com_content&view=article&id=418 | 2026-12-10 | partial | 80/20 surface/deep split for the central plants; not per commune. |
| ANAR / data.gov.ro, “Captări de apă destinate potabilizării” | https://data.gov.ro/ | 2026-12-10 | wrong level | Protection-area proxy with no volumes; not usable as row evidence. |
| INS TEMPO | http://statistici.insse.ro:8077/tempo-online/ | 2026-12-10 | no source type | National/regional abstraction volumes, no commune source type. |

## What this means for the search

- No national per-commune register exists. County **master plans** and the county water operators' booklets are the
  usable leads; Botoșani and Vaslui are the weakest because their rural locality lists were not found.
- `RO_RO21.csv` uses the Bacău, APAVITAL, Neamț, Aquavas, Botoșani, DSP Suceava, ACET and DSP Bacău leads above.

### Centru (RO12) leads added 2026-12-10

| Lead | URL | Checked | Verdict | What it gives |
|---|---|---|---|---|
| DSP Alba, county drinking-water report 2024 | https://dspalba.ro/wp-content/uploads/2025/04/RAPORT-JUDETEAN-APA-2024.pdf | 2026-12-10 | usable | Supply zone → localities → source table for Alba county. |
| Harghita regional water-project feasibility study 2025 | https://hargitamegye.ro/wp-content/uploads/2025/05/Anexa-1-.pdf | 2026-12-10 | usable | System → UATs → intake for Harghita county. |
| Compania Apa Brașov, captarea apei brute | https://www.apabrasov.ro/servicii/captarea-apei-brute/ | 2026-12-10 | partial | Per-town source lines; Târlung lake >90% for the Brașov system, applied to listed customers. |
| DSP Sibiu, county report 2024 | https://www.dspsibiu.ro/ | 2026-12-10 | partial | Six large supply zones; not all communes. |
| AQUASERV Mureș, project area | https://www.aquaserv.ro/ | 2026-12-10 | partial | Company-wide surface-water statement applied to its UATs; full UAT list not published. |
| ABA Olt, management plan Anexa 9.2 | https://www.abaolt.ro/ | 2026-12-10 | partial | Boreholes and surface intakes for a few Covasna towns. |
