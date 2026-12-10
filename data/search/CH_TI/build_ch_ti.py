#!/usr/bin/env python3
"""Write data/search/CH_TI.csv from the evidence collected by hand (see CH_TI_README.md).

    python data/search/CH_TI/build_ch_ti.py

Every `found` / `needs check` row carries the page that was opened for that comune (the URL in
`source_url` was fetched and its wording quoted in `evidence`). Rows for comuni that already have a
trinkwasser.ch value in data/places_ch_communes.csv only record that existing value
(`current_category` / `current_value_type`) and are not re-researched.

The municipality list (lau_id, name, population) comes from CH_TI/municipalities.csv, built by
CH_TI/build_municipalities.py.
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
OUT = BASE.parent / "CH_TI.csv"
COLS = ["country", "lau_id", "municipality", "population", "current_category", "current_value_type",
        "found_category", "confidence", "evidence", "source_name", "source_url", "year", "status",
        "notes", "water_body", "water_body_lat", "water_body_lon"]

# name -> (found_category, confidence, evidence, source_name, source_url, year, status, notes)
F = {}

F["Ascona"] = ("Groundwater", "high",
    "In 2025 Ascona produced about 1,400,000 m3 of drinking water, of which about 850,000 m3 from 8 "
    "springs in the Mulino del Brumo area and 550,000 m3 from 2 groundwater wells in the Boscioredo "
    "area — 61% spring water and 39% groundwater, no surface water "
    "[«850'000mc di acqua da sorgente e di 550'000mc si acqua di falda»].",
    "Comune di Ascona — Azienda Acqua Potabile",
    "https://www.ascona.ch/Azienda-Acqua-Potabile", "2025", "found",
    "Own figures for the comune's water utility (8 springs, 2 wells). Springs count as groundwater.")

F["Capriasca"] = ("Groundwater", "high",
    "The commune's water service distributes 650,000 m3 a year: «60% di essa è costituita da acqua di "
    "sorgente e l'altro 40% da acqua di falda» — 60% spring water and 40% groundwater, from 60 springs "
    "along the Bigorio–Caval Drossa–Monte Bar ridge and one capture well at Dosso di Taverne (Sigirino). "
    "No surface water.",
    "Comune di Capriasca — Servizio approvvigionamento idrico",
    "https://www.capriasca.ch/AAP", "undated", "found",
    "Shares given by the utility itself (60/40); both kinds are groundwater, so the category is unchanged.")

F["Gordola"] = ("Groundwater", "high",
    "The Gordola water utility works 12 springs in the Carcale valley and supplies the whole municipality "
    "plus the airport area in Locarno: «Tutta l'acqua erogata proviene dalle sorgenti» (all the water "
    "supplied comes from the springs). Annual output about 450,000 m3.",
    "Comune di Gordola — Azienda Acqua Potabile",
    "https://www.gordola.ch/Approvvigionamento-idrico-3b232300", "undated", "found",
    "Springs only, stated by the utility.")

F["Cevio"] = ("Groundwater", "high",
    "«L'acqua erogata è esclusivamente di provenienza sorgiva» (the water supplied comes exclusively from "
    "springs); the main source is the Chial spring in Valle Bavona, minimum 3,180 l/min, maximum "
    "6,790 l/min. The networks of Bignasco, Cavergno and Cevio were joined in 2012.",
    "Comune di Cevio — Azienda Acqua Potabile",
    "https://cevio.ch/istituzionali/azienda-acqua-potabile/", "undated", "found",
    "Explicit 'exclusively spring' statement for the whole comune.")

F["Airolo"] = ("Groundwater", "medium",
    "«L'azienda comunale di Airolo (ACA) fornisce acqua potabile di ottima qualità ai cittadini del comune "
    "di Airolo grazie a numerose sorgenti di propria proprietà» (the municipal utility supplies Airolo "
    "thanks to numerous springs of its own) and runs the aqueducts of Airolo-Valle, Madrano, Nante, "
    "Fontana, Brugnasco, Albinasca and the Gotthard pass.",
    "Comune di Airolo — Azienda Comunale Airolo (ACA)",
    "https://www.comuneairolo.ch/azienda-acqua-potabile/", "undated", "found",
    "Springs are the only kind named; no share published, hence medium (no other source is mentioned).")

F["Faido"] = ("Groundwater", "high",
    "«L'acqua erogata nella rete di distribuzione soddisfa i requisiti legali di potabilità ed è "
    "esclusivamente di provenienza sorgiva» (the water delivered in the network comes exclusively from "
    "springs). The same page also writes that water is taken from two systems, springs and water pumped "
    "from water tables — both are groundwater.",
    "Comune di Faido — Servizio approvvigionamento idrico",
    "https://www.faido.ch/Acqua-e-elettricita", "undated", "found",
    "Faido runs the aqueducts of Rossura-Tengia, Chiggiogna-Lavorgo, Calonico, Chironico, Campello, "
    "Calpiogna, Faido, Mairengo, Molare, Osco, Cavagnago, Anzonico and Sobrio.")

F["Lumino"] = ("Groundwater", "medium",
    "The municipal aqueduct is fed by the Tariee, Albero Grosso and Alme springs plus the overflow of the "
    "Consorzio Brogoldone aqueduct; the intake from the stream («presa riale») is kept only as a reserve. "
    "Four springs (Gaggio, Viga, Gerbone, Parrocchia) are not mentioned here — see notes.",
    "Comune di Lumino — Azienda acqua potabile",
    "https://www.lumino.ch/Azienda-acqua-potabile-d8581900", "undated", "found",
    "Springs are the working sources per the comune's own account; the stream intake is a reserve only "
    "and is not counted. Medium because the page is a history of the works, not a share table.")

F["Mergoscia"] = ("Groundwater", "medium",
    "Mergoscia has two aqueducts: 'zona paese', fed by springs at Fontai, Monda and Fontanedo into the "
    "Perdel and Revera reservoirs, and 'zona monti', which «raccoglie 5 sorgenti in località Corte Nuovo» "
    "(collects 5 springs at Corte Nuovo).",
    "Comune di Mergoscia — Servizio approvvigionamento idrico",
    "http://www.comune-mergoscia.ch/Servizio-approvvigionamento-idrico-43c1f900", "undated", "found",
    "Springs only; no share table, hence medium.")

F["Canobbio"] = ("Groundwater", "high",
    "Canobbio's water is supplied by AIL and, per the commune, «proviene dalla falda freatica ca. 75% e da "
    "sorgenti ca. 25% (le percentuali possono oscillare)» — about 75% from the water table and 25% from "
    "springs.",
    "Comune di Canobbio — Azienda Acqua Potabile",
    "https://canobbio.ch/il-comune/tematiche/edilizia/azienda-acqua-potabile/", "undated", "found",
    "Share given by the commune for the water it receives; both kinds are groundwater.")

F["Aranno"] = ("Groundwater", "high",
    "«L'acqua distribuita proviene perlopiù da sorgenti proprie, da sorgenti di proprietà del CAIM, ed "
    "anche, in minima parte, da acqua captata dal sottosuolo fornitaci dalle AIL» — the water comes "
    "mostly from its own springs and from CAIM's springs, and to a very small extent from underground "
    "water supplied by AIL.",
    "Comune di Aranno — Servizio approvvigionamento idrico",
    "https://www.aranno.ch/Azienda-Acqua-potabile-6c106700", "undated", "found",
    "'Perlopiù' (mostly) is a majority statement; every kind named is groundwater.")

F["Vacallo"] = ("Groundwater", "high",
    "«L'Azienda comunale attinge dalla falda dai pozzi in zona 'Prà Grand' e dalla sorgenti in 'Valle "
    "della Crotta' nell'ambito del Consorzio Piazzoo» — the municipal utility draws from the Prà Grand "
    "wells and the Valle della Crotta springs. AGE's 2025 label attachment names the same Prà Grand wells "
    "(Pozzo Vecchio, Pozzo Nuovo) as the source of Vacallo's lower network.",
    "Comune di Vacallo — SIBM / AGE SA",
    "https://www.vacallo.ch/Servizio-approvvigionamento-idrico-SIBM-cfe30a00", "2025", "found",
    "Wells plus springs, both groundwater. AGE attachment for the same wells: "
    "https://www.cca-lab.ch/wp-content/uploads/2025/04/2025-Vacallo-Allegato-etichettatura.pdf")

F["Balerna"] = ("Groundwater", "medium",
    "AGE's 2025 label attachment for the Prà Tiro well field: «Questa falda alimenta, in maniera totale "
    "oppure parziale e in quantità variabili i comuni di Balerna, Chiasso e Novazzano» — this aquifer "
    "supplies Balerna wholly or partly. It is a groundwater well field; AGE publishes no share.",
    "AGE SA — Etichettatura 2025 (Pozzo del Prà Tiro)",
    "https://www.cca-lab.ch/wp-content/uploads/2025/04/2025-Pra-Tiro-Allegato-etichettatura.pdf", "2025",
    "found",
    "utility-level: AGE/SIBM supplies the Basso Mendrisiotto; the source named for Balerna is a well "
    "field. No share, so medium.")

F["Chiasso"] = ("Groundwater", "medium",
    "AGE's 2025 labels name two sources that reach Chiasso: the Rovagina spring, which «alimenta, in "
    "maniera totale oppure parziale e in quantità variabili i comuni di Chiasso, Morbio Inferiore e "
    "Novazzano», and the Prà Tiro well field, which supplies Balerna, Chiasso and Novazzano. Both are "
    "groundwater; no share is published.",
    "AGE SA — Etichettatura 2025 (Sorgente Rovagina, Pozzo del Prà Tiro)",
    "https://www.cca-lab.ch/wp-content/uploads/2025/04/2025-Rovagina-Allegato-etichettatura.pdf", "2025",
    "found",
    "utility-level: AGE/SIBM. Two groundwater sources named for the comune, no surface water named; "
    "medium because neither the shares nor the complete source list are published.")

F["Morbio Inferiore"] = ("Groundwater", "medium",
    "AGE's 2025 label attachment for the Rovagina spring (Muggio valley): «Questa sorgente alimenta, in "
    "maniera totale oppure parziale e in quantità variabili i comuni di Chiasso, Morbio Inferiore e "
    "Novazzano.» Its water is treated at the San Giorgio filters in Morbio Inferiore.",
    "AGE SA — Etichettatura 2025 (Sorgente Rovagina)",
    "https://www.cca-lab.ch/wp-content/uploads/2025/04/2025-Rovagina-Allegato-etichettatura.pdf", "2025",
    "found",
    "utility-level: AGE/SIBM; spring water (groundwater). No share published, hence medium.")

F["Castel San Pietro"] = ("Groundwater", "high",
    "«L'acqua distribuita a Castel San Pietro proviene da: sorgente Valle della Crotta; Pozzi di Vernora; "
    "Sorgenti del Paolaccio di Mendrisio (acqua di soccorso e per il Monte Generoso); Serbatoio Croce di "
    "Balerna (acqua di soccorso); Serbatoio Colle degli Ulivi di Coldrerio (acqua di soccorso)» — springs "
    "and wells for the supply, the rest emergency water.",
    "Comune di Castel San Pietro — Servizio acqua potabile",
    "https://www.castelsanpietro.ch/Acqua-potabile-24f96100", "undated", "found",
    "Springs and wells only; the emergency sources (rescue water from Balerna and Coldrerio) are not "
    "counted. Since 2024 the service is run by the Aziende Industriali di Mendrisio, the commune remains "
    "the owner.")

F["Manno"] = ("Groundwater", "high",
    "«Un terzo circa dell'acqua erogata proviene dai pozzi di captazione esistenti sul piano, in "
    "territorio di Manno e di Bioggio (acqua di falda); i restanti due terzi provengono dalle sorgenti di "
    "proprietà del Comune» — about a third from the plain wells, two thirds from the commune's springs.",
    "Comune di Manno — Ufficio tecnico",
    "https://www.manno.ch/manno/Amministrazione/Ufficio-tecnico/Acqua-potabile.html", "undated", "found",
    "AIL runs the network, the commune owns it and states the shares; both kinds are groundwater.")

F["Cadempino"] = ("Groundwater", "high",
    "AIL's water label for Cadempino (Etichettatura 2026) gives the origin as «acqua di falda» "
    "(groundwater) only.",
    "AIL SA — Etichettatura 2026, Cadempino",
    "https://www.cca-lab.ch/wp-content/uploads/2026/06/28.-Etichettatura-Cadempino-2.pdf", "2026", "found",
    "Label of the utility (AIL SA, Lugano) for this comune; groundwater only.")

F["Arogno"] = ("Groundwater", "high",
    "AIL's water label for Arogno (Etichettatura 2026) gives the origin as «acqua di sorgente» "
    "(spring water) only.",
    "AIL SA — Etichettatura 2026, Arogno",
    "https://www.cca-lab.ch/wp-content/uploads/2026/06/26.-Etichettatura-Arogno-2.pdf", "2026", "found",
    "Label of the utility (AIL SA) for this comune; spring water only, i.e. groundwater.")

F["Pura"] = ("Groundwater", "medium",
    "AIL's water label for Pura (Etichettatura 2026) gives the origin as «miscela di acque di sorgenti e "
    "falda» — a mixture of spring water and groundwater; both kinds are groundwater.",
    "AIL SA — Etichettatura 2026, Pura",
    "https://www.cca-lab.ch/wp-content/uploads/2026/06/32.-Etichettatura-Pura-2.pdf", "2026", "found",
    "No share between the two kinds, but both are groundwater, so the category is unaffected. The "
    "commune's own page lists AIL reports (some 2018-2022 reports were for water bought from Caslano).")

F["Vernate"] = ("Groundwater", "medium",
    "«L'acqua distribuita proviene perlopiù dalle sorgenti di proprietà del CAIM e da sorgenti proprie. In "
    "caso di siccità l'acqua viene fornita sempre dal CAIM, ma captata dai pozzi di falda di proprietà "
    "delle AIL» — mostly CAIM and own springs; in drought the CAIM water comes from AIL's groundwater "
    "wells. Vernate has 7 springs of its own (Piazzana, Sparavera, Ronco di Sara, St. Maria).",
    "Comune di Vernate — Servizio acqua potabile (SAI)",
    "https://www.vernate.ch/servizi/azienda-acqua-potabile/", "undated", "found",
    "'Perlopiù' (mostly) is a majority statement; springs and the drought wells are all groundwater.")

F["Bioggio"] = ("Groundwater", "high",
    "«L'acqua distribuita proviene perlopiù da sorgenti proprie, da sorgenti di proprietà del CAIM, ed "
    "anche, in minima parte, da acqua captata dal sottosuolo fornitaci dalle AIL» — mostly its own "
    "springs and CAIM's springs, and to a very small extent underground water supplied by AIL. Bioggio "
    "counts 4 springs of its own (Gaggio, Viga, Gerbone, Parrocchia) and 8 reservoirs.",
    "Comune di Bioggio — Servizio approvvigionamento idrico",
    "https://www.bioggio.ch/Servizio-approvvigionamento-idrico?vis=2", "undated", "found",
    "'Perlopiù' (mostly) is a majority statement; every kind named is groundwater.")

F["Locarno"] = ("Groundwater", "medium",
    "The cantonal committee report on the subsidy for the new Morettina wells (30.10.2025) says LEA "
    "«subentra così all'ex Azienda acqua potabile di Locarno, occupandosi della produzione e distribuzione "
    "dell'acqua potabile ai Comuni di Locarno, Losone e Muralto», that its present wells «captano l'acqua "
    "dallo strato superiore della falda freatica» (draw water from the upper phreatic aquifer) and that "
    "they are «l'indispensabile fonte di approvvigionamento» of the Locarnese.",
    "Repubblica e Cantone Ticino — Rapporto 8617 R (Locarnese Ente Acqua, pozzi della Morettina)",
    "https://www4.ti.ch/fileadmin/POTERI/GC/allegati/rapporti/29491_8617%20R.pdf", "2025", "found",
    "utility-level: LEA produces and distributes the water of Locarno, Losone and Muralto. Its works, per "
    "LEA's 2024 annual report, are the Morettina wells and the Remo/Cusorina spring group "
    "(https://lea-ti.ch/media/1k3jgcd5/rendiconto-esercizio-2024.pdf); no lake or river intake, no share "
    "published, hence medium.")

F["Losone"] = ("Groundwater", "medium",
    "Losone's municipal message no. 055 (12.09.2023) on the mandate to LEA names, among the main "
    "weaknesses of the urban sector that includes Losone, «Assoluta dipendenza dai pozzi di captazione "
    "alla Morettina» (absolute dependence on the Morettina capture wells); the cantonal report 8617 R adds "
    "that those wells draw from the phreatic aquifer and that LEA supplies Locarno, Losone and Muralto.",
    "Comune di Losone — Messaggio municipale no. 055 (mandato di prestazione a LEA)",
    "https://www.losone.ch/MM-no-055-Mandato-di-prestazione-concessione-a-Locarnese-Ente-Acqua-LEA-per-la-"
    "gestione-totale-del-Servizio-di-approvvigionamento-e-distribuzione-dell-acqua-potabile-a-Losone-"
    "fdff9f00", "2023", "found",
    "utility-level: covers Losone except the frazione of Arcegno, which keeps its own small aqueduct "
    "(fed by the Remo and Cusorina springs).")

F["Muralto"] = ("Groundwater", "medium",
    "The cantonal report 8617 R (30.10.2025) states that LEA «si occupa della produzione e distribuzione "
    "dell'acqua potabile ai Comuni di Locarno, Losone e Muralto» and that its Morettina wells, "
    "«l'indispensabile fonte di approvvigionamento», «captano l'acqua dallo strato superiore della falda "
    "freatica».",
    "Repubblica e Cantone Ticino — Rapporto 8617 R (Locarnese Ente Acqua, pozzi della Morettina)",
    "https://www4.ti.ch/fileadmin/POTERI/GC/allegati/rapporti/29491_8617%20R.pdf", "2025", "found",
    "utility-level: Muralto is supplied by LEA (Morettina wells plus the Remo/Cusorina springs); no share "
    "published and no surface water named, hence medium.")

F["Stabio"] = ("Groundwater", "high",
    "AMS's quality page gives the origin as «Pozzo Santa Margherita (acqua di falda)», and its network "
    "page states «L'acqua erogata a Stabio è prelevata dalla falda presso il pozzo Santa Margherita», a "
    "well about 15 m deep; the Savoy well is kept as an emergency well and the two San Pietro springs are "
    "«non più in servizio».",
    "Azienda Comunale di Stabio (AMS) — Sezione acqua",
    "https://amstabio.ch/acqua/qualita", "2026", "found",
    "Own label of the municipal utility: one well field in the Stabio plain, no surface water. Network "
    "page: https://amstabio.ch/acqua/rete-distribuzione")

F["Mendrisio"] = ("Groundwater", "medium",
    "The Corriere del Ticino (22.07.2026), quoting AIM's director Giampaolo Pontarolo, reports that "
    "Mendrisio is supplied by «i pozzi in località Prati Maggi» and by the Paolaccio springs above "
    "Salorino, which feed the Monte Generoso side up to the summit, and that «una sola sorgente "
    "approvvigiona i quartieri di Arzo, Tremona e Besazio».",
    "Corriere del Ticino — «Da dove arriva l'acqua del Mendrisiotto?» (AIM Mendrisio)",
    "https://www.cdt.ch/news/ticino/da-dove-arriva-lacqua-del-mendrisiotto-un-labirinto-sotto-i-piedi-434759",
    "2026", "found",
    "utility-level: AIM Mendrisio. The article lists only wells and springs and gives no share, hence "
    "medium.")

F["Coldrerio"] = ("Groundwater", "medium",
    "The commune states «L'acqua erogata proviene dai pozzi di captazione ubicati in zona Manicomio "
    "garantendo il 40% del fabbisogno giornaliero, il restante 60% del volume d'acqua è fornito dal "
    "Consorzio Acquedotto Regionale del Mendrisiotto (CARM)»; the Corriere del Ticino (22.07.2026) reports "
    "that the water reaching Coldrerio today comes from Novazzano — which mixes its own captured water "
    "with water bought from Chiasso — and from Stabio, supplied by the Santa Margherita groundwater well.",
    "Comune di Coldrerio — Servizio Acqua Potabile",
    "https://www.coldrerio.ch/Servizio-Acqua-Potabile-276d8a00", "undated", "found",
    "40% own wells plus consortium water from Novazzano and Stabio, all groundwater (Novazzano's own water "
    "is largely from the three Topione wells, per its row in this file; Chiasso's is the Rovagina spring "
    "and the Prà Tiro well field). The kind of the 60% rests on the 2026 newspaper account "
    "(https://www.cdt.ch/news/ticino/da-dove-arriva-lacqua-del-mendrisiotto-un-labirinto-sotto-i-piedi-434759), "
    "hence medium.")

F["Caslano"] = ("Groundwater", "medium",
    "The cantonal supply plan for the Malcantone (PCAI-MAL, final report of May 2011) divides the region "
    "into four supply areas and states that the Basso Malcantone area — «Caslano, Magliaso, Ponte Tresa e "
    "Pura» — «fa capo alla falda del delta della Magliasina (Golf)», i.e. draws on the Magliasina delta "
    "aquifer.",
    "Cantone Ticino / Regione Malcantone — PCAI Malcantone, rapporto conclusivo 2011",
    "https://bioggio.ch/MM-2012-05-concernente-la-costituzione-del-Consorzio-per-la-realizzazione-e-la-"
    "gestione-delle-opere-di-interesse-regionale-d-approvvigionamento-idrico-per-i-Comuni-di-Agno-Alto-"
    "Malcantone-Aranno-Bedigliora-Bioggio-Cademario-Croglio-Curio-Mi-6ac6ec00?i", "2011", "found",
    "comprensorio-level: the base source of the Basso Malcantone supply area, not a share; no later origin "
    "statement was found for Caslano. The report is published with Bioggio's municipal message 2012-05.")

F["Tenero-Contra"] = ("Groundwater", "high",
    "The cantonal report 8611 R (30.10.2025) states that the Valle dei Mulini springs «rappresentano "
    "un'importante fonte di approvvigionamento di acqua sorgiva, in particolare per la rete di "
    "distribuzione della zona alta di Tenero-Contra» and that in wet periods they are «complementare al "
    "pompaggio di acqua di falda dai pozzi di captazione intercomunali Alle Brere», which normally serve "
    "the lower areas.",
    "Repubblica e Cantone Ticino — Rapporto 8611 R (Tenero-Contra, sorgenti Valle dei Mulini)",
    "https://www4.ti.ch/fileadmin/POTERI/GC/allegati/rapporti/29488_8611%20R.pdf", "2025", "found",
    "Both supply zones described: springs for the upper network and groundwater wells (Brere) for the "
    "lower one; no surface water is named, so no share is needed for the category.")

F["Melano"] = ("Groundwater", "low",
    "The municipal message of Val Mara no. 9-26 (29.10.2026) states «L'approvvigionamento idrico di Val "
    "Mara si fonda sul pozzo di captazione di Sovaglia, sulle sorgenti di Rovio e Melano e, finché resterà "
    "disponibile, sul pozzo di Maroggia» — the merged comune's supply rests on the Sovaglia well, the Rovio "
    "and Melano springs and the Maroggia well.",
    "Comune di Val Mara — Messaggio municipale no. 9-26 (convenzione ARM)",
    "https://www.valmara.ch/MM-09-26-Approvazione-convenzione-Acquedotto-Regionale-del-Mendrisiotto-"
    "3406ac00?MasterId=g1_229&i=1&vis=3", "2026", "found",
    "utility-level: the statement covers the whole merged comune Val Mara, which since 2022 covers the LAU "
    "units Melano, Rovio and Maroggia; low because it is not a statement per quartiere and the LAU unit "
    "predates the merger. Wells and springs only.")

F["Rovio"] = F["Melano"]
F["Maroggia"] = F["Melano"]

F["Paradiso"] = ("Mixed", "low",
    "The commune's own brochure gives the 2009 production as «Sorgenti di Gardate e Canedo 623'070 mc», "
    "«Sorgenti di Molago 57'093 mc», «Acqua pompata dal lago (San Martino): 792'302 mc» and 95'969 mc "
    "bought from AIL — about half lake water and half spring water; the commune's water page confirms that the lake station ran from 1965 and has just been replaced by a new plant at San Martino, alongside the older catchments of springs and 'filtering meadows' on the Cassarate's left bank in Sonvico, Villa Luganese and Cadro.",
    "Comune di Paradiso — «Guida per conoscere meglio il nostro Comune», capitolo Acquedotto",
    "http://www.paradiso.ch/pdf/pubblicazioni/opuscoloParadiso.pdf", "2009", "found",
    "Shares from the commune's own volumes: lake 50.5%, springs 43.3%, AIL 6.2% — no kind clearly above "
    "half, hence Mixed; low because the volumes are 2009 and the lake plant was replaced in 2024 "
    "(https://www.hfs-aqua.ch/it/post/messa-inservizio-dell-impianto-provvisorio-a-paradiso).")

F["Breggia"] = ("Groundwater", "high",
    "The commune's water service lists its sources: «l'acquedotto di Breggia attualmente fa capo alle "
    "seguenti sorgenti e/o fonti, tutte di natura carsica» — the Rovagina and Piazzöö springs for Morbio "
    "Superiore and Sagno, the Valle della Crotta spring for Bruzella and Caneggio, the Senegia spring for "
    "Cabbio and Muggio, the Mattarello spring for San Giovanni di Tür, and AIM's water for Roncapiano and "
    "Scudellate. Its 2026 drought circular repeats that the commune «dipende in larga misura da fonti "
    "sorgive».",
    "Comune di Breggia — Servizio approvvigionamento idrico",
    "https://www.comunebreggia.ch/Acqua-Potabile", "2026", "found",
    "Karst springs only, plus AIM (Mendrisio) water for the two highest hamlets; no surface water named. "
    "Drought circular: https://www.comunebreggia.ch/Circolare-informativa-SAI-sulle-situazioni-di-crisi-19b5fc00")

F["Sant'Antonino"] = ("Groundwater", "high",
    "The municipal utility states: «Le fonti di approvvigionamento dell'acquedotto comunale sono 2; la "
    "principale fonte, che assicura circa il 95% di acqua potabile, è il pompaggio della falda in zona "
    "Boschetti … In appoggio al pozzo, vi sono le captazioni sorgive, le quali assicurano circa il 5% di "
    "acqua» — about 95% from the Boschetti groundwater well and 5% from spring catchments.",
    "Comune di Sant'Antonino — Azienda Acqua Potabile",
    "https://www.santonino.ch/ambiente-e-territorio/azienda-acqua-potabile", "2026", "found",
    "Own shares of the municipal utility (95% groundwater, 5% springs); both kinds are groundwater.")

# Water bodies for the rows whose category is not Groundwater (CONTRIBUTING.md, "Surface water").
WB = {"Paradiso": "Lago di Lugano (San Martino intake)"}

N = {}

N["Massagno"] = ("needs check",
    "AIL's water label for Massagno (Etichettatura 2026) gives the origin as «miscela di acque di "
    "sorgenti, falda, lago e fiume» — a mixture of spring, groundwater, lake and river water, with no "
    "share for any of them. AIL's network page describes 103 springs on Monte Tamaro (Cusello aqueduct), "
    "the Vedeggio water table covering «circa il 25% del fabbisogno complessivo dell'Acquedotto di "
    "Lugano» and Lake Ceresio as the «riserva strategica», still without a share.",
    "AIL SA — Etichettatura 2026, Massagno",
    "https://www.cca-lab.ch/wp-content/uploads/2026/06/25.-Etichettatura-Massagno-1.pdf", "2026",
    "Four kinds are named and AIL publishes no share, so no kind can be shown to be above 50%. The label "
    "PDF was re-opened and rendered on 2026-12-10 (image-only, no percentages); AIL's page: "
    "https://www.ail.ch/privati/acqua/informazioni/la-rete-di-distribuzione.html")

N["Morcote"] = ("needs check",
    "AIL's water label for Morcote (Etichettatura 2026) gives the origin as «miscela di acque di sorgenti, "
    "falda, lago e fiume» — four kinds, no share. The commune's 2024 sustainability report adds that the "
    "commune owns springs at Barbengo (Garaverio) whose water enters Lugano's network, and that «una parte "
    "di questa acqua viene ridistribuita a Morcote, mescolata con acqua proveniente da altre fonti della "
    "rete luganese».",
    "AIL SA — Etichettatura 2026, Morcote",
    "https://www.cca-lab.ch/wp-content/uploads/2026/06/30.-Etichettatura-Morcote-2.pdf", "2026",
    "Four kinds named, no share published: no majority can be shown. Sustainability report: "
    "https://www.morcote.ch/Primo-Rapporto-di-Sostenibilita-2024-5d6d5200")

N["Muzzano"] = ("needs check",
    "AIL's water label for Muzzano (Etichettatura 2026) gives the origin as «miscela di acque di sorgenti, "
    "falda, lago e fiume» — four kinds, no share. AIL's network page names its sources without a share: "
    "103 springs on Monte Tamaro, the Vedeggio water table (about 25% of the Lugano aqueduct's demand) and "
    "Lake Ceresio as the «riserva strategica».",
    "AIL SA — Etichettatura 2026, Muzzano",
    "https://www.cca-lab.ch/wp-content/uploads/2026/06/31.-Etichettatura-Muzzano-2.pdf", "2026",
    "Four kinds named, no share published: no majority can be shown. AIL's page: "
    "https://www.ail.ch/privati/acqua/informazioni/la-rete-di-distribuzione.html")

N["Melide"] = ("needs check",
    "«Il fabbisogno idrico comunale è garantito dalla sorgente denominata 'Colombaio' … e da un "
    "collegamento alla rete idrica delle AIL SA in territorio di Grancia» — the Colombaio spring (average "
    "7 l/s, minimum about 4 l/s) and a connection to AIL's network, which «garantisce un approvvigionamento "
    "di acqua pari a 14 l/s, necessari a sopperire alla ridotta produzione della SO Colombaio, soprattutto "
    "nel periodo estivo». No annual share.",
    "Comune di Melide — Servizio acqua potabile",
    "https://melide.ch/servizi/acqua-potabile.html", "undated",
    "A spring (groundwater) plus purchased AIL water whose origin is itself a four-kind mixture; the two "
    "capacities (7 l/s spring, 14 l/s AIL) are not annual volumes, so no kind can be shown to be above 50%.")

N["Vico Morcote"] = ("needs check",
    "«Il Servizio Acqua Potabile del Comune di Vico Morcote con le Sorgenti al Pizzora e Bottino e la "
    "Captazione a Lago, è in grado di garantire un approvvigionamento idrico a tutto il comprensorio "
    "comunale» — springs (Pizzora, Bottino) plus a lake intake, filtered through quartz sand. No share.",
    "Comune di Vico Morcote — Servizio di approvvigionamento idrico",
    "https://www.vicomorcote.ch/Servizio-di-approvvigionamento-idrico-8ecf0300", "undated",
    "Springs and a lake intake are both named without a share, so neither is shown to be above 50%. The "
    "commune sits in the PCAI della Collina d'Oro and its message 11/2020 records that it defended «la "
    "propria captazione a lago» "
    "(https://www.vicomorcote.ch/Messaggio-municipale-no-112020-accompagnante-la-richiesta-di-un-credito-di-"
    "progettazione-pari-a-CHF-40-00000-per-l-allestimento-del-progetto-esecutivo-per-la-sostituzione-della-"
    "condotta-AP-sul-lungolago-in-ossequio-al-PCAI-8367a700?i=1).")

N["Agno"] = ("needs check",
    "Agno's annual drinking-water information for 2024 gives the origin of all four distribution zones as "
    "«Acqua in rete» (network water) and names no kind; the cantonal PCAI-MAL report says the twelve-comune "
    "Malcantone consortium, Agno among them, must deliver «i quantitativi d'acqua che essi non sono in "
    "grado di coprire con le proprie sorgenti» (the volumes they cannot cover with their own springs).",
    "Comune di Agno — Qualità dell'acqua potabile 2024",
    "https://www.agno.ch/downdoc.php?id_doc=7504&lng=1&rif=7dc92ea03f", "2024",
    "The label names no source kind; own springs plus consortium water are named without a share, so no "
    "majority can be shown. Agno is in the Consorzio per l'approvvigionamento idrico del Malcantone "
    "(PCAI-MAL report: https://bioggio.ch/MM-2012-05-concernente-la-costituzione-del-Consorzio-per-la-"
    "realizzazione-e-la-gestione-delle-opere-di-interesse-regionale-d-approvvigionamento-idrico-per-i-Comuni-"
    "di-Agno-Alto-Malcantone-Aranno-Bedigliora-Bioggio-Cademario-Croglio-Curio-Mi-6ac6ec00?i).")

N["Riviera"] = ("needs check",
    "Riviera's municipal message no. 4/2017 states «L'approvvigionamento è diversificato e assicurato da "
    "captazioni a riale, sorgenti e pozzi in falda, con possibilità di aumentare l'approvvigionamento in "
    "particolare da falda» — stream intakes, springs and groundwater wells — and its table lists the "
    "Osogna stream intake with ultrafiltration (2016), three communal and one patriziale spring at "
    "Cresciano and the Iragna springs.",
    "Comune di Riviera — Messaggio municipale no. 4/2017",
    "https://www.comuneriviera.ch/Messaggio-Municipale-42017-Scioglimento-delle-aziende-comunali-acqua-"
    "potabile-di-Cresciano-Iragna-e-Lodrino-e-integrazione-del-servizio-di-distribuzione-dell-acqua-"
    "potabile-nella-gestione-ordinaria-del-nuovo-Comune-di-Rivierapdf-51347100?i=1", "2017",
    "Three kinds named without any share, so no majority can be shown; the document is scanned and was "
    "read by OCR.")

N["Orselina"] = ("needs check",
    "The cantonal report 8617 R (30.10.2025) says LEA supplies Locarno, Losone and Muralto, "
    "«approvvigionando anche in parte il Comune di Orselina» — Orselina is supplied only in part by LEA, "
    "whose water is wells and springs.",
    "Repubblica e Cantone Ticino — Rapporto 8617 R (Locarnese Ente Acqua, pozzi della Morettina)",
    "https://www4.ti.ch/fileadmin/POTERI/GC/allegati/rapporti/29491_8617%20R.pdf", "2025",
    "Only a part of Orselina's water comes from LEA; the remaining source is not documented, so the comune "
    "cannot be typed.")

# Comuni that already carry a trinkwasser.ch value in data/places_ch_communes.csv: recorded, not re-searched.
CURRENT = {
    "Lugano": ("Mixed", "original",
               "Already has a trinkwasser.ch value (Aziende Industriali di Lugano AIL, 2025: Mixed). Not "
               "re-searched; AIL's own 2026 labels for the Lugano quartieri give «miscela di acque di "
               "sorgenti, falda, lago e fiume», i.e. no majority either."),
    "Bellinzona": ("Mixed", "original",
                   "Already has a trinkwasser.ch value (Azienda Multiservizi Bellinzona, 2025: Mixed). Not "
                   "re-searched. Note for the merge: AMB's own per-zone labels say «Provenienza: Acqua "
                   "sorgiva e acqua di falda» (spring and groundwater), i.e. Groundwater, which conflicts "
                   "with the trinkwasser.ch Mixed value."),
    "Collina d'Oro": ("Groundwater", "original",
                      "Already has a trinkwasser.ch value (Comune di Collina d'Oro, 2025: Groundwater). "
                      "Not re-searched."),
    "Monteceneri": ("Groundwater", "original",
                    "Already has a trinkwasser.ch value (Servizio di approvvigionamento acqua potabile, "
                    "2025: Groundwater). Not re-searched."),
    "Novazzano": ("Groundwater", "original",
                  "Already has a trinkwasser.ch value (Azienda acqua potabile Novazzano, 2022: "
                  "Groundwater). Not re-searched; the commune's own page also says the demand is "
                  "«in gran parte garantito dai tre pozzi del Topione» (largely met by the three Topione "
                  "wells), consistent with Groundwater."),
    "Brissago": ("Groundwater", "original",
                 "Already has a trinkwasser.ch value (Servizio di approvvigionamento acqua potabile, "
                 "2025: Groundwater). Not re-searched; the commune's own page also says «L'acqua "
                 "distribuita è esclusivamente di origine sorgiva» (exclusively spring water), consistent."),
}

# Comuni whose water page was opened and states no origin (documented negative).
NOSRC = {
    "Minusio": "The Azienda Acqua Potabile page (https://www.minusio.ch/acap) describes the service, "
               "which runs the water infrastructure of Minusio and Brione sopra Minusio, but states no "
               "origin of the water.",
    "Biasca": "The comune's water page (biasca.ch, Ufficio tecnico / Azienda Acqua comunale) describes the "
              "service and its regulations but states no origin of the water.",
    "Gambarogno": "The comune's water page (gambarogno.ch, Servizio acqua potabile) was opened; it gives no "
                 "origin of the water in the served HTML.",
    "Arbedo-Castione": "The comune's 'Acqua Potabile' page (arbedocastione.ch) lists the service, "
                       "regulations, fees and the AMB emergency number, but no origin of the water.",
}

NOT_SEARCHED = ("not searched (time box)")


def main():
    m = pd.read_csv(BASE / "municipalities.csv", dtype={"lau_id": str})
    rows = []
    for _, r in m.iterrows():
        name = r["lau_name"]
        rec = dict.fromkeys(COLS, "")
        rec.update(country="CH", lau_id=r["lau_id"], municipality=name,
                   population=int(r["population"]))
        if name in CURRENT:
            cat, vt, note = CURRENT[name]
            rec.update(current_category=cat, current_value_type=vt, status="no source found",
                       notes="already covered by data/places_ch_communes.csv (trinkwasser.ch); not "
                             "re-researched in this pass. " + note)
        elif name in F:
            cat, conf, ev, src, url, year, status, notes = F[name]
            rec.update(found_category=cat, confidence=conf, evidence=ev, source_name=src,
                       source_url=url, year=year, status=status, notes=notes,
                       water_body=WB.get(name, ""))
        elif name in N:
            status, ev, src, url, year, notes = N[name]
            rec.update(found_category="", confidence="", evidence=ev, source_name=src,
                       source_url=url, year=year, status="needs check", notes=notes)
        elif name in NOSRC:
            rec.update(status="no source found", notes=NOSRC[name],
                       source_name="", source_url="", evidence="")
        else:
            rec.update(status="no source found", notes=NOT_SEARCHED)
        rows.append(rec)
    d = pd.DataFrame(rows, columns=COLS)
    d = d.sort_values("population", ascending=False, kind="stable")
    d.to_csv(OUT, index=False)
    print(f"wrote {OUT}: {len(d)} rows")
    print(d["status"].value_counts().to_string())
    pop = d["population"].sum()
    found_pop = d.loc[d.status == "found", "population"].sum()
    print(f"population {pop:,}; found {found_pop:,} ({found_pop / pop:.0%})")
    print(d.loc[d.status == "found", "found_category"].value_counts().to_string())


if __name__ == "__main__":
    main()
