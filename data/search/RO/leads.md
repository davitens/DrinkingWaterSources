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

| DSP Alba, county drinking-water report 2024 | https://dspalba.ro/wp-content/uploads/2025/04/RAPORT-JUDETEAN-APA-2024.pdf | 2026-12-10 | usable | Supply zone → localities → source table for Alba county. |
| Harghita regional water-project feasibility study 2025 | https://hargitamegye.ro/wp-content/uploads/2025/05/Anexa-1-.pdf | 2026-12-10 | usable | System → UATs → intake for Harghita county. |
| Compania Apa Brașov, captarea apei brute | https://www.apabrasov.ro/servicii/captarea-apei-brute/ | 2026-12-10 | partial | Per-town source lines; Târlung lake >90% for the Brașov system, applied to listed customers. |
| DSP Sibiu, county report 2024 | https://www.dspsibiu.ro/ | 2026-12-10 | partial | Six large supply zones; not all communes. |
| AQUASERV Mureș, project area | https://www.aquaserv.ro/ | 2026-12-10 | partial | Company-wide surface-water statement applied to its UATs; full UAT list not published. |
| ABA Olt, management plan Anexa 9.2 | https://www.abaolt.ro/ | 2026-12-10 | partial | Boreholes and surface intakes for a few Covasna towns. |

### Sud-Vest Oltenia (RO41) leads, 2026-12-10
| DSP Olt, county drinking-water report 2024 | https://dspolt.ro/wp-content/uploads/2025/02/RAPORT-CALITATE-APA-POTABILA-2024.pdf | 2026-12-10 | usable | 113 supply zones (ZAP), each with „Sursa de apă: profunzime (captare prin foraje)”; every zone in Olt is groundwater. A 2025 edition exists at https://dspolt.ro/wp-content/uploads/2026/03/RAPORT-CALITATE-APA-POTABILA-JUDETUL-OLT-2025.pdf |
| DSP Gorj, county drinking-water report 2024 | https://dsp-gorj.centruldecalcul.ro/wp-content/uploads/2025/03/Raport-Judetean-Calitatea-Apei-Potabile-2024.pdf | 2026-12-10 | usable | 7 large zones with source (Târgu Jiu and Bumbești-Jiu „mixtă”, Rovinari from the Izvarna main) plus 31 small zones with „profunzime: n foraje” or a named stream. |
| DSP Mehedinți, county report 2025 | https://www.dspmh.ro/data_files/content/raport-calitate-apa-potabila/files/raport-judetean-calitatea-apei-potabile-2025-mehedinti.pdf | 2026-12-10 | usable | 37 zones with „profunzime – put forat”, Eșelnița and Dubova surface; large zones Drobeta (surface) and Orșova (deep). The 2023 edition (…/raport-judetean-apa-2023-mehedinti.pdf) has 56 zones with the field „suprafață/adâncime”. |
| Compania de Apă Oltenia, UAT table „Situația existentă” | https://www.apaoltenia.ro/wp-content/uploads/2022/07/apa.pdf | 2026-12-10 | usable | 27 Dolj (and one Gorj) UATs, each with „Sursa de apă (captari, nr. foraje)”: Jiu at Ișalnița, the Izvarna spring adduction, Gioroc/Marica drains, the Danube at Calafat and Poiana Mare, borehole counts elsewhere. |
| Dolj PATJ, environmental report | https://cjdolj.ro/portal/siteweb/documente%202020/Raport%20de%20mediu%20PATJ.pdf | 2026-12-10 | usable | Per-town sources (Craiova, Calafat, Băilești, Filiași, Segarcea, Bechet, Dăbuleni) and the county statement that the rural systems draw groundwater from medium/deep boreholes and drains. |
| Dolj county strategy 2021-2027 | https://www.cjdolj.ro/dm_dolj/site.nsf/atasament/CB36DC3E091B7628422587D5003C21AD/$FILE/SDJ18.01.2022.pdf?Open= | 2026-12-10 | partial | Names the 35 communes without a water system in 2020 (so the other 69 have one); no sources. |
| Vâlcea county strategy 2023-2030 | https://cjvalcea.ro/images/cjvalcea/anunturi/2024/SIDD_RO_JudValcea.pdf | 2026-12-10 | usable | Chapter 6.2.2.1 lists APAVIL's sources and the UATs each serves: Brădișor/Brezoi, Horezu, Băile Govora, Păușești-Otăsău, Bălcești, Nicolae Bălcescu, Vlădești, Bunești, Perișani, Voineasa, Drăgășani. |
| APAVIL, environmental balance (via ANPM) | https://anmap.gov.ro/documents/29243/49073707/raport%20la%20bilant.pdf | 2026-12-10 | usable | Râmnicu Vâlcea: „98% din sursa de suprafata pr. Lotru—Ac. Bradisor”; describes the Olănești drain at Vlădești. |
| DSP Vâlcea, county report 2024 | https://www.aspjvalcea.ro/pdf/rapoarte-calitate-apa/RAPORT-JUDETEAN-APA-POTABILA-2024.pdf | 2026-12-10 | partial | Only 3 zones named (Bărbătești, Glăvile, Glăvile Olteanca); county split „sursa de suprafata pentru 4 ZAP si sursa subterana pentru 1 ZAP” of the 5 large zones. |
| Olt county master plan, cap. II | https://www.cjolt.ro/pozearticole/documente/9458.pdf | 2026-12-10 | partial | „apa bruta ... 100% din volumul total de apa captata” is groundwater (county-level); a table of capture fronts per agglomeration (Caracal 64 boreholes, Slatina 118, etc.). |

## What this means for RO41

- The five county **DSP drinking-water reports** are the region's register: each non-compliant supply zone is listed with its source, which gives commune-level evidence for most of Olt, Gorj and Mehedinți.
- Vâlcea is the weak county: its DSP report names only 3 zones, so only the county strategy and APAVIL's balance could type a fifth of it.


