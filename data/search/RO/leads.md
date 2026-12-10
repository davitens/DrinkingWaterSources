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

| DSP Vrancea, rapoarte județene calitatea apei (2013–2025) | https://www.dspvn.ro/index.php/informatii-utile/calitatea-apei-in-vrancea/ | 2026-12-10 | usable | The 2025 report gives the source of the six large supply zones ("apă de adâncime (foraje) 100%") and names the source of every zone with a non-compliance ("Sursa de apă: profunzime" / "de suprafață pârâul X"). Used for 46 Vrancea communes in `RO_RO22.csv`. |
| DSP Brăila, Calitatea apei potabile 2024 | https://dspbr.ro/wp-content/uploads/2020/07/Raport-al-calitatii-apei-potabile-2024.pdf | 2026-12-10 | usable | Source of the 3 large supply zones (Brăila and Gropeni: Danube surface water; Însurăței: drilled wells). Used for 3 rows in `RO_RO22.csv`. |
| DSP Buzău (dspbz.ro) public documents | https://www.dspbz.ro/documente_interes_public | 2026-12-10 | no source type | No county drinking-water report published; only a 2023 press release about one village. |
| DSP Constanța (dspct.ro) | https://dspct.ro/ | 2026-12-10 | no source type | Publishes the SNA and integrity reports and the activity report (a scanned 4-page PDF); no county drinking-water report with ZAP sources. |
| RAJA Constanța website | https://www.raja.ro/ | 2026-12-10 | unreachable | The host answers with a 54-byte placeholder ("It works here too!"); the Wayback snapshot of 2025-02-19 captured the same placeholder. No operator page, no served-locality or source list. |
| Apele Române, Planurile de management ale bazinelor 2022–2027 (Buzău-Ialomița, Siret, Dobrogea-Litoral) | https://rowater.ro/activitatea-institutiei/departamente/managementul-european-integrat-resurse-de-apa/planurile-de-management-ale-bazinelor-hidrografice/ | 2026-12-10 | wrong level | Water bodies and basin totals (Dobrogea-Litoral 2019: 16 surface and 247 groundwater drinking-water intakes; groundwater 102,403 vs surface 21,971 million m³). No per-locality supply. |
| INSP, "Calitatea apei potabile" national report 2023 (data.gov.ro) | https://data.gov.ro/dataset/36cc07b9-5c09-43d6-a11c-0f9b5fe20f92 | 2026-12-10 | no source type | Sheet `10_ZAP` lists 776 supply zones with the localities they cover and their population, but no source kind; the per-zone sheets are quality parameters only. Useful as a ZAP → locality key. |
| Compania de Apă S.A. Buzău (operator, Buzău county) | https://www.cabuzau.ro/servicii/alimentare-cu-apa/ | 2026-12-10 | partial | Names Buzău city's wells (64 boreholes, the Sursa Zahăr plant) and the Lipia deep-well front of the Apeduct scheme; no list of served communes with sources. |
| Aquaserv S.A. Tulcea (operator, Tulcea county) | https://aquaservtulcea.ro/servicii/alimentare-apa | 2026-12-10 | no source type | "Apa brută este captată din surse de suprafață și subterane" — both kinds, no share, no locality list. |
| ANRSC (water services regulator) | https://www.anrsc.ro/alimentare-cu-apa-si-canalizare/ | 2026-12-10 | no source type | Tariffs, legislation and performance reports; no register of supply sources. |

## What this means for the search

- No national per-commune register exists. County **master plans** and the county water operators' booklets are the
  usable leads; Botoșani and Vaslui are the weakest because their rural locality lists were not found.
- `RO_RO21.csv` uses the Bacău, APAVITAL, Neamț, Aquavas, Botoșani, DSP Suceava, ACET and DSP Bacău leads above.
- **The county public-health drinking-water report (DSP) is the cheapest per-county lead found so far.** Its template
  (a Ministry of Health form) asks for the source of every supply zone and, for each non-compliance, the source of the
  zone affected ("Sursa de apă: profunzime/suprafață"). Vrancea and Brăila were typed from it in `RO_RO22.csv`.
  Where a DSP publishes it (dspvn.ro, dspbr.ro), one PDF types most of a county; where it does not (Buzău,
  Constanța), the county stays empty. Worth checking each county's DSP site before any commune search.
- The INSP national ZAP table (data.gov.ro) is the best **ZAP → localities → population** key; it has no source
  column, but it pairs well with a DSP report that gives the source per ZAP.
