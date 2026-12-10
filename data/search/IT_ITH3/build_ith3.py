#!/usr/bin/env python3
"""Build data/search/IT_ITH3.csv (Veneto, NUTS-2 ITH3) from utility-level evidence.

Every category here rests on a statement by the water utility that serves the
municipality (or by the ATO that regulates it). The lists of municipalities per
utility were copied from the same page or from the ATO/utility document, so a
statement is only applied to a municipality the utility says it serves.

Inputs (not committed): the pages cited in SOURCES below, opened in November 2026.
Output: data/search/IT_ITH3.csv, next to this script's parent directory.
"""
import csv
import re
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE.parent / "IT_ITH3.csv"

# --------------------------------------------------------------------------
# Evidence blocks. Each dict is one source statement.
# --------------------------------------------------------------------------
SOURCES = {
    "acque_veronesi": dict(
        name="Acque Veronesi S.c.a.r.l. (bilancio di sostenibilità, via Heraldo)",
        url="https://www.heraldo.it/2022/03/21/acque-sotterranee-rendere-visibile-linvisibile/",
        year="2022",
        cat="Groundwater",
        evidence=(
            "Acque Veronesi, which manages the integrated water service in 77 of the 98 municipalities of the "
            "province of Verona, draws its drinking water from deep aquifers and mountain springs: \"circa 69 "
            "milioni provengono da falde profonde potabili ... e 5 milioni da sorgenti\" (about 69 million m3 from "
            "potable deep aquifers and 5 million m3 from springs), with 205 wells and 154 springs. Its managing "
            "director states that springs cover only 5% of demand and \"nel resto della provincia utilizziamo "
            "l'acqua presente nelle falde sotterranee\" (in the rest of the province we use the water in the "
            "underground aquifers). Wells and springs are both groundwater."
        ),
        note=("utility-level: Acque Veronesi serves 77 of the 97 municipalities of the ATO Veronese (the other 20 "
              "are AGS); the municipality list is the ATO Veronese list minus the AGS area. Shares quoted are "
              "utility-wide (95% deep aquifer, 5% springs)."),
    ),
    "ags": dict(
        name="Azienda Gardesana Servizi S.p.A., Bilancio 2025",
        url="https://www.ags.vr.it/uploads/files/Bilancio2025.pdf",
        year="2025",
        cat="Groundwater",
        evidence=(
            "AGS supplies the 20 municipalities of the Veronese shore of Lake Garda. Its 2025 accounts give the "
            "source mix as \"Pozzi 83% / Sorgenti 8% / Lago 9%\": wells cover more than 80% of the volume, "
            "springs 8%, lake water 9%. Wells and springs are groundwater, so more than 50% of the supply is "
            "groundwater; the lake intakes (treated at Pontirola and Molinet) are the minority."
        ),
        note=("utility-level: shares are for the whole AGS area (24.4 million m3 in 2025), not for a single "
              "municipality; Torri del Benaco and Garda take lake water from the Pontirola/Molinet plants, so "
              "their local share is higher than 9%."),
    ),
    "viacqua": dict(
        name="Consiglio di Bacino Bacchiglione, gestore Viacqua S.p.A.",
        url="https://atobacchiglione.it/servizio-idrico-integrato/gestori/viacqua-s-p-a/",
        year="undated",
        cat="Groundwater",
        evidence=(
            "The ATO Bacchiglione describes Viacqua's supply in the province of Vicenza as coming from two kinds "
            "of source only: \"acqua di sorgente dalle zone montane dell'alto "
            "vicentino (zone di Recoaro, Schio, Posina, Laghi, Tonezza, Valli del Pasubio)\" and \"pozzi "
            "artesiani dal sistema multifalde dalla zona della media pianura vicentina\" (spring water from the "
            "upper Vicenza mountains and artesian wells in the multi-aquifer middle plain). Both are groundwater."
        ),
        note=("utility-level: the municipalities are those listed on the same ATO page (its header says 66 comuni; "
              "the list itself prints 67 names, two of them run together as 'Castegnero Nanto', which I read as "
              "the two comuni Castegnero and Nanto)."),
    ),
    "acquevenete_bacchiglione": dict(
        name="Consiglio di Bacino Bacchiglione, gestore Acquevenete S.p.A.",
        url="https://atobacchiglione.it/servizio-idrico-integrato/gestori/acquevenete-s-p-a/",
        year="undated",
        cat="Surface water",
        evidence=(
            "For the 55 municipalities of the former Centro Veneto Servizi area the ATO writes that supply comes "
            "mainly from three sources: \"dalle tre centrali situate sul fiume Adige, ubicate nei Comuni di "
            "Anguillara Veneta, Piacenza d'Adige e Vescovana\", the spring-fed Brenta gravel wells at Camazzole "
            "and the Almisano wellfield at Lonigo, and concludes: \"Trattandosi di acqua proveniente "
            "prevalentemente dall'Adige, necessita di importanti processi di potabilizzazione\" (as the water comes "
            "mainly from the Adige, it needs substantial treatment)."
        ),
        note=("utility-level: the statement covers Acquevenete's ex-CVS area (46 municipalities of Padova and 9 of "
              "Vicenza, listed on the page); springs and wells supply only a minor share there."),
    ),
    "acegas": dict(
        name="Consiglio di Bacino Bacchiglione, gestore AcegasApsAmga S.p.A.",
        url="https://atobacchiglione.it/servizio-idrico-integrato/gestori/acegasapsamga-s-p-a/",
        year="undated",
        cat="Groundwater",
        evidence=(
            "For its 12 municipalities (the city of Padova and the south-east of the province) the ATO writes: "
            "\"L'approvvigionamento idrico deriva principalmente da pozzi artesiani. La principale fonte ... è "
            "costituita da un insieme di falde idriche nella media pianura a nord della città di Vicenza. Esiste "
            "inoltre un esiguo apporto di acqua di fiume ... dalla Centrale di Boscochiaro in comune di Cavarzere "
            "(VE) che potabilizza l'acqua del fiume Adige\" (supply comes mainly from artesian wells; there is also "
            "a small contribution of Adige river water)."
        ),
        note=("utility-level: 12 municipalities listed on the page; the river share is described as small "
              "(\"esiguo\"), so groundwater is above 50%."),
    ),
    "chiampo": dict(
        name="Acque del Chiampo S.p.A., Acquedotto potabile",
        url="https://www.acquedelchiampospa.it/acquedotto-potabile/",
        year="2023",
        cat="Groundwater",
        evidence=(
            "\"Con 78 punti di prelievo dell'acqua, di cui 27 pozzi nell'area di fondovalle e 51 sorgenti "
            "nell'area montana, Acque del Chiampo S.p.A. ... garantisce il Servizio idrico potabile ai 10 Comuni "
            "che fanno parte dell'Ambito Territoriale Ottimale della Valle del Chiampo\" (78 intake points, 27 "
            "wells in the valley floor and 51 springs in the mountains, for the 10 municipalities of the ATO "
            "Valle del Chiampo). All intakes are wells or springs, i.e. groundwater."
        ),
        note=("utility-level: the 10 municipalities are the 13 of the ATO Valle del Chiampo minus the three served "
              "by Medio Chiampo (Montebello Vicentino, Zermeghedo, Gambellara), per the ATO page on the same site."),
    ),
    "etra": dict(
        name="ETRA S.p.A., Bilancio di sostenibilità e di esercizio 2024",
        url="https://www.etraspa.it/sites/etraspa.it/files/BS%20BE%202024_ETRA%20web%20%281%29.pdf",
        year="2024",
        cat="Groundwater",
        evidence=(
            "\"ETRA si impegna a soddisfare il fabbisogno idrico dei comuni serviti prelevando acqua da sorgenti e "
            "falde acquifere, senza dover ricorrere alla potabilizzazione di acque superficiali\" (ETRA supplies "
            "its municipalities from springs and aquifers, without treating surface water). The 2024 figures are "
            "77% of the water abstracted from aquifers and 23% from springs, with 173 intakes (111 wells and 62 "
            "springs). Both kinds are groundwater."
        ),
        note=("utility-level: 69 municipalities served (the 70 municipal shareholders minus Mussolente, where ETRA "
              "does not run the water service); the share of wells vs springs varies by area (springs in the "
              "mountain and foothill municipalities, wells in the plain)."),
    ),
    "ats": dict(
        name="Alto Trevigiano Servizi S.p.A., Bilancio di sostenibilità 2021",
        url="https://settimanadellasostenibilita.it/wp-content/uploads/2024/02/Bilancio-Sostenibilita-2021_ATS_Impaginato_rev05-HR.pdf",
        year="2021",
        cat="Groundwater",
        evidence=(
            "\"La Società attinge alla risorsa idrica da 184 fonti di prelievo: 65 sorgenti nell'area prealpina e "
            "119 pozzi che attingono da falde sotterranee in pianura. Della risorsa prelevata, il 69% proviene da "
            "falda o da fonti sotterranee interne, il 29% da sorgenti di montagna, mentre il 2% è acquistato "
            "all'ingrosso da altri gestori idrici\" (69% from aquifers, 29% from mountain springs, 2% bought in). "
            "Wells and springs are both groundwater."
        ),
        note=("utility-level: ATS serves the 'destra Piave' sub-area of the ATO Veneto Orientale; the rows are the "
              "51 municipalities printed in the list of its Carta del servizio (the text speaks of 52 soci). The 2% "
              "bought from other utilities is not split."),
    ),
    "sib": dict(
        name="Servizi Integrati Bellunesi S.p.A., L'acqua di rubinetto",
        url="https://www.sibspa.it/idrico/acqua-di-rubinetto-pura-e-controllata/",
        year="undated",
        cat="Groundwater",
        evidence=(
            "\"L'acqua della provincia di Belluno ... Proviene per il 95% da sorgente e il 37% delle sorgenti è in "
            "aree protette\" (5% of the water of the province of Belluno comes from springs, 37% of the springs "
            "lie in protected areas). Springs count as groundwater; the remaining 5% is spring-fed valley water "
            "and wells, also groundwater."
        ),
        note=("utility-level: SIB is the single operator of the ATO 'Alto Veneto' (Consiglio di Bacino Dolomiti "
              "Bellunesi), which covers 59 of the 60/61 municipalities of the province; the two units outside its "
              "list are not named in the documents I read, so the attribution of all 61 LAU units of the province "
              "is a caveat of this row."),
    ),
    "veritas": dict(
        name="Gruppo Veritas, Servizio idrico integrato e brochure 'Acqua Veritas'",
        url="https://www.gruppoveritas.it/cosa-facciamo/servizio-idrico-integrato",
        year="2021",
        cat="Groundwater",
        evidence=(
            "\"L'acqua potabile erogata da Veritas è per la maggior parte di falda, attinta da pozzi a una "
            "profondità che arriva a 300 metri. Solo una piccola parte è prelevata dai fiumi Adige, Sile e Livenza "
            "e potabilizzata negli impianti di Cavanella d'Adige, Ca' Solaro e Jesolo (Sile), Torre di Mosto "
            "(Livenza)\" (most of the water is groundwater from wells up to 300 m deep; only a small part comes "
            "from the Adige, Sile and Livenza rivers)."
        ),
        note=("utility-level: Veritas runs the water service in 29 municipalities of the metropolitan city of "
              "Venice and 7 of the province of Treviso. The utility's 2022 notice puts the river share at 13% and "
              "the groundwater share at 87% (https://www.gruppoveritas.it/news/stato-di-crisi-idrica-nel-veneto-la-regione-non-sprecate-lacqua-%C3%A8-un-bene-prezioso-nel-territorio-di). "
              "Its brochure 'Acqua Veritas' names the well fields of each group of municipalities (Mira/Miranese, "
              "eastern lagoon, Mogliano) and the river plants used at peak demand."),
    ),
    "piave": dict(
        name="Piave Servizi S.p.A., Bilancio di esercizio 2024",
        url="https://www.piaveservizi.eu/dam/jcr:b96c9bf3-be59-44f4-9401-94f9c3642adb/Bilancio%20di%20esercizio%202024.pdf",
        year="2024",
        cat="Groundwater",
        evidence=(
            "Piave Servizi lists three supply areas: the springs and wells of the Fadalto valley at Vittorio "
            "Veneto (\"un sistema integrato di sorgenti, gallerie filtranti e pozzi freatici\"), and two areas of "
            "artesian wells in the low plain (\"pozzi di Rai di San Polo e Tempio di Ormelle\" and \"la centrale "
            "di Lanzago di Silea\"), fed by \"il sistema multi-falda della bassa pianura veneta\". Springs and "
            "wells are both groundwater."
        ),
        note=("utility-level: only the municipalities named in the 2024 report are filled here (the sources it "
              "lists by name); the full list of the 39 municipal shareholders was not published in a readable "
              "form, so the other municipalities of Piave Servizi are left as 'no source found'."),
    ),
    "acquevenete_polesine": dict(
        name="acquevenete S.p.A., Dichiarazione non finanziaria 2022",
        url="https://www.osservatoriodnf.it/production/dashboard/pdf5/36.pdf",
        year="2022",
        cat="",
        evidence=(
            "\"L'approvvigionamento idrico avviene tramite: a) impianti che prelevano da fonte profonda o "
            "superficiale (falde dei colli Euganei, dei colli Berici, falda del fiume Brenta, fiume Po, fiume "
            "Adige); b) acquisto di acqua da terzi\". In 2022 the volumes were 30.8 million m3 (48%) from surface "
            "water (Adige 39%, Po 9%, springs under 1%), 21.8 million m3 (35%) from groundwater and 11.1 million "
            "m3 (17%) bought from other utilities, \"prodotta anch'essa principalmente a partire da acque "
            "sotterranee\". No single kind is above 50% of the utility total."
        ),
        note=("utility-level: acquevenete (born from the merger of Centro Veneto Servizi and Polesine Acque) runs "
              "the Polesine area, but this file does not verify that every Rovigo municipality is connected to its "
              "network, and the 48/35/17 split is for the whole company, not for the Polesine; left as needs check."),
    ),
    "mediochiampo": dict(
        name="Viveracqua, soci: Medio Chiampo",
        url="https://www.viveracqua.it/soci/",
        year="undated",
        cat="",
        evidence=(
            "\"Medio Chiampo è il gestore del servizio idrico integrato dei comuni di Montebello Vicentino, "
            "Zermeghedo e Gambellara ... L'acqua viene prelevata da 5 fonti di approvvigionamento\" (Medio Chiampo "
            "runs the water service in Montebello Vicentino, Zermeghedo and Gambellara and draws on 5 sources). "
            "The page does not say whether the sources are wells, springs or surface water."
        ),
        note="utility-level: the three municipalities are named, but the kind of source is not stated.",
    ),
}

# --------------------------------------------------------------------------
# Municipality lists copied from the sources above.
# --------------------------------------------------------------------------
AGS = """Affi, Bardolino, Brentino Belluno, Brenzone sul Garda, Caprino Veronese, Castelnuovo del Garda,
Cavaion Veronese, Costermano sul Garda, Dolcè, Ferrara di Monte Baldo, Garda, Lazise, Malcesine, Pastrengo,
Peschiera del Garda, Rivoli Veronese, Sant'Ambrogio di Valpolicella, Torri del Benaco, San Zeno di Montagna,
Valeggio sul Mincio"""

VERONA_ATO = """Affi, Albaredo d'Adige, Angiari, Arcole, Badia Calavena, Bardolino, Belfiore, Bevilacqua,
Bonavigo, Boschi Sant'Anna, Bosco Chiesanuova, Bovolone, Brentino Belluno, Brenzone sul Garda, Bussolengo,
Buttapietra, Caldiero, Caprino Veronese, Casaleone, Castel d'Azzano, Castelnuovo del Garda, Cavaion Veronese,
Cazzano di Tramigna, Cerea, Cerro Veronese, Cologna Veneta, Colognola ai Colli, Concamarise, Costermano sul
Garda, Dolcè, Erbè, Erbezzo, Ferrara di Monte Baldo, Fumane, Garda, Gazzo Veronese, Grezzana, Illasi, Isola
della Scala, Isola Rizza, Lavagno, Lazise, Legnago, Malcesine, Marano di Valpolicella, Mezzane di Sotto,
Minerbe, Montecchia di Crosara, Monteforte d'Alpone, Mozzecane, Negrar di Valpolicella, Nogara, Nogarole Rocca,
Oppeano, Palù, Pastrengo, Pescantina, Peschiera del Garda, Povegliano Veronese, Pressana, Rivoli Veronese,
Roncà, Ronco all'Adige, Roverchiara, Roveredo di Guà, Roverè Veronese, Salizzole, San Bonifacio, San Giovanni
Ilarione, San Giovanni Lupatoto, Sanguinetto, San Martino Buon Albergo, San Mauro di Saline, San Pietro di
Morubio, San Pietro in Cariano, Sant'Ambrogio di Valpolicella, Sant'Anna d'Alfaedo, San Zeno di Montagna, Selva
di Progno, Soave, Sommacampagna, Sona, Sorgà, Terrazzo, Torri del Benaco, Tregnago, Trevenzuolo, Valeggio sul
Mincio, Velo Veronese, Verona, Veronella, Vestenanova, Vigasio, Villa Bartolomea, Villafranca di Verona, Zevio,
Zimella"""

VIACQUA = """Albettone, Altavilla Vicentina, Arcugnano, Arsiero, Barbarano Mossano, Bolzano Vicentino, Breganze,
Bressanvido, Brogliano, Caldogno, Caltrano, Calvene, Camisano Vicentino, Carrè, Castegnero, Nanto,
Castelgomberto, Chiuppano, Cogollo del Cengio, Cornedo Vicentino, Costabissara, Creazzo, Dueville, Fara
Vicentino, Gambugliano, Grisignano di Zocco, Grumolo delle Abbadesse, Isola Vicentina, Laghi, Lastebasse,
Longare, Lugo di Vicenza, Malo, Marano Vicentino, Monte di Malo, Montecchio Precalcino, Montegalda,
Montegaldella, Monteviale, Monticello Conte Otto, Noventa Vicentina, Pedemonte, Piovene Rocchette, Posina,
Quinto Vicentino, Recoaro Terme, Salcedo, San Vito di Leguzzano, Sandrigo, Santorso, Sarcedo, Schio, Sossano,
Sovizzo, Thiene, Tonezza del Cimone, Torrebelvicino, Torri di Quartesolo, Trissino, Valdagno, Valdastico, Valli
del Pasubio, Velo d'Astico, Vicenza, Villaga, Villaverla, Zanè, Zugliano"""

ACQUEVENETE_BACCHIGLIONE = """Agna, Albignasego, Anguillara Veneta, Arquà Petrarca, Arre, Bagnoli di Sopra,
Baone, Barbona, Boara Pisani, Borgo Veneto, Bovolenta, Candiana, Cartura, Casale di Scodosia, Casalserugo,
Castelbaldo, Cinto Euganeo, Conselve, Due Carrare, Este, Granze, Lozzo Atestino, Maserà di Padova, Masi, Megliadino
San Vitale, Merlara, Monselice, Ospedaletto Euganeo, Pernumia, Piacenza d'Adige, Ponso, Ponte San Nicolò,
Pozzonovo, San Pietro Viminario, Sant'Elena, Sant'Urbano, Santa Caterina d'Este, Solesino, Stanghella, Terrassa
Padovana, Tribano, Urbana, Vescovana, Villa Estense, Vo', Montagnana, Agugliaro, Alonte, Asigliano Veneto,
Campiglia dei Berici, Orgiano, Pojana Maggiore, Sarego, Val Liona, Zovencedo"""

ACEGAS = """Abano Terme, Arzergrande, Brugine, Codevigo, Cona, Correzzola, Legnaro, Padova, Piove di Sacco,
Polverara, Pontelongo, Sant'Angelo di Piove di Sacco"""

CHIAMPO = """Altissimo, Crespadoro, Nogarole Vicentino, San Pietro Mussolino, Arzignano, Chiampo, Montorso
Vicentino, Montecchio Maggiore, Brendola, Lonigo"""

MEDIOCHIAMPO = """Montebello Vicentino, Zermeghedo, Gambellara"""

ETRA = """Asiago, Bassano del Grappa, Battaglia Terme, Borgoricco, Cadoneghe, Campo San Martino, Campodarsego,
Campodoro, Camposampiero, Carmignano di Brenta, Cartigliano, Cassola, Cervarese Santa Croce, Cittadella, Colceresa,
Curtarolo, Enego, Fontaniva, Foza, Galliera Veneta, Gallio, Galzignano Terme, Gazzo, Grantorto, Limena, Loreggia,
Lusiana Conco, Marostica, Massanzago, Mestrino, Montegrotto Terme, Nove, Noventa Padovana, Pianezze,
Piazzola sul Brenta, Piombino Dese, Pove del Grappa, Pozzoleone, Resana, Roana, Romano d'Ezzelino, Rosà, Rossano
Veneto, Rotzo, Rovolon, Rubano, Saccolongo, San Giorgio delle Pertiche, San Giorgio in Bosco, San Martino di
Lupari, San Pietro in Gu, Santa Giustina in Colle, Saonara, Schiavon, Selvazzano Dentro, Solagna, Teolo, Tezze sul
Brenta, Tombolo, Torreglia, Trebaseleghe, Valbrenta, Veggiano, Vigodarzere, Vigonza, Villa del Conte, Villafranca
Padovana, Villanova di Camposampiero"""

ATS = """Alano di Piave, Altivole, Arcade, Asolo, Borso del Grappa, Breda di Piave, Caerano di San Marco, Carbonera,
Castelcucco, Castelfranco Veneto, Castello di Godego, Cavaso del Tomba, Cison di Valmarino, Cornuda, Crocetta del
Montello, Farra di Soligo, Follina, Fonte, Giavera del Montello, Istrana, Loria, Maserada sul Piave, Maser, Miane,
Monfumo, Montebelluna, Moriago della Battaglia, Nervesa della Battaglia, Paese, Pederobba, Pieve del Grappa,
Pieve di Soligo, Ponzano Veneto, Possagno, Povegliano, Quero Vas, Refrontolo, Revine Lago, Riese Pio X, San
Zenone degli Ezzelini, Segusino, Sernaglia della Battaglia, Spresiano, Tarzo, Trevignano, Treviso, Valdobbiadene,
Vedelago, Vidor, Villorba, Volpago del Montello"""

SIB = """Agordo, Alano di Piave, Alleghe, Alpago, Arsiè, Auronzo di Cadore, Belluno, Borca di Cadore, Borgo
Valbelluna, Calalzo di Cadore, Canale d'Agordo, Cencenighe Agordino, Cesiomaggiore, Chies d'Alpago, Cibiana di
Cadore, Colle Santa Lucia, Comelico Superiore, Cortina d'Ampezzo, Danta di Cadore, Domegge di Cadore, Falcade,
Feltre, Fonzaso, Gosaldo, La Valle Agordina, Lamon, Limana, Livinallongo del Col di Lana, Longarone, Lorenzago di
Cadore, Lozzo di Cadore, Ospitale di Cadore, Pedavena, Perarolo di Cadore, Pieve di Cadore, Ponte nelle Alpi,
Quero Vas, Rivamonte Agordino, Rocca Pietore, San Gregorio nelle Alpi, San Nicolò di Comelico, San Pietro di
Cadore, San Tomaso Agordino, San Vito di Cadore, Santa Giustina, Santo Stefano di Cadore, Sedico, Selva di
Cadore, Seren del Grappa, Sospirolo, Soverzene, Sovramonte, Taibon Agordino, Tambre, Val di Zoldo, Vallada
Agordina, Valle di Cadore, Vigo di Cadore, Vodo di Cadore, Voltago Agordino, Zoppè di Cadore"""

# Veritas: the brochure gives the water source area by area. Only the municipalities
# named in the brochure (and in the "Venezia e Mogliano" page) are listed here.
VERITAS = """Venezia, Cavallino-Treporti, Campagna Lupia, Campolongo Maggiore, Camponogara, Dolo, Fiesso
d'Artico, Fossò, Martellago, Mira, Mirano, Noale, Pianiga, Salzano, Santa Maria di Sala, Scorzè, Spinea, Stra,
Vigonovo, Caorle, Ceggia, Cessalto, Fossalta di Piave, Eraclea, Jesolo, Musile di Piave, Noventa di Piave, San
Donà di Piave, Torre di Mosto, Zenson di Piave, Mogliano Veneto, Morgano, Preganziol, Quinto di Treviso, Zero
Branco, Chioggia"""

# Piave Servizi: municipalities named in the 2024 report as served by its own sources.
PIAVE = """Vittorio Veneto, Conegliano, Cordignano, San Pietro di Feletto, Susegana, Santa Lucia di Piave,
Cimadolmo, Ormelle, San Polo di Piave, Silea, Carbonera, Fregona"""

LTA = """San Michele al Tagliamento, Portogruaro, San Stino di Livenza, Concordia Sagittaria, Fossalta di
Portogruaro, Annone Veneto, Pramaggiore, Cinto Caomaggiore, Gruaro, Teglio Veneto, Meduna di Livenza, Caorle"""


def split(s):
    return [x.strip().strip(".") for x in re.split(r",", s) if x.strip()]


def norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.lower().replace("'", " ").replace("-", " ")
    s = re.sub(r"\b(di|del|della|dei|degli|delle|sul|sulla|in|al|alla)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def main():
    import pandas as pd

    muns = pd.read_csv(BASE / "municipalities.csv", dtype={"LAU_ID": str})
    by_norm = {}
    for _, r in muns.iterrows():
        by_norm.setdefault(norm(r.LAU_NAME), []).append(r.LAU_ID)

    assign = {}
    problems = []

    def put(key, names, note_override=None):
        for n in names:
            ids = by_norm.get(norm(n))
            if not ids:
                problems.append((key, n))
                continue
            for i in ids:
                assign.setdefault(i, key)

    aqs = set(split(AGS))
    for n in aqs:
        ids = by_norm.get(norm(n))
        if not ids:
            problems.append(("ags", n))
        for i in ids or []:
            assign.setdefault(i, "ags")

    verona = set(split(VERONA_ATO))
    put("acque_veronesi", [n for n in verona if n not in aqs])
    put("viacqua", split(VIACQUA))
    put("acquevenete_bacchiglione", split(ACQUEVENETE_BACCHIGLIONE))
    put("acegas", split(ACEGAS))
    put("chiampo", split(CHIAMPO))
    put("mediochiampo", split(MEDIOCHIAMPO))
    put("etra", split(ETRA))
    put("ats", split(ATS))
    put("veritas", split(VERITAS))
    put("sib", split(SIB))
    put("piave", split(PIAVE))
    put("lta", split(LTA))

    # Polesine: acquevenete runs the area; no per-municipality statement was found.
    for _, r in muns[muns.LAU_ID.str[:3] == "029"].iterrows():
        assign.setdefault(r.LAU_ID, "acquevenete_polesine")

    if problems:
        print("UNMATCHED NAMES:")
        for k, n in problems:
            print("  ", k, "|", n)

    rows = []
    for _, r in muns.sort_values("POP_2021", ascending=False, na_position="last").iterrows():
        key = assign.get(r.LAU_ID)
        pop = "" if pd.isna(r.POP_2021) else int(r.POP_2021)
        row = dict(country="IT", lau_id=r.LAU_ID, municipality=r.LAU_NAME, population=pop,
                   current_category="", current_value_type="", found_category="", confidence="",
                   evidence="", source_name="", source_url="", year="", status="", notes="")
        if key is None:
            row["status"] = "no source found"
            row["notes"] = "not searched (time box)"
        elif key == "lta":
            row["status"] = "no source found"
            row["source_name"] = "Livenza Tagliamento Acque (comuni soci)"
            row["source_url"] = "https://www.lta.it/comuni-soci-1"
            row["notes"] = ("Served by LTA (listed among its 41 municipal shareholders), but the utility's page on "
                            "the origin of its water could not be read, so no category is recorded.")
        elif key in ("mediochiampo", "acquevenete_polesine"):
            s = SOURCES[key]
            row.update(found_category="", confidence="low", evidence=s["evidence"], source_name=s["name"],
                       source_url=s["url"], year=s["year"], status="needs check", notes=s["note"])
        else:
            s = SOURCES[key]
            row.update(found_category=s["cat"], confidence="low", evidence=s["evidence"], source_name=s["name"],
                       source_url=s["url"], year=s["year"], status="found", notes=s["note"])
        rows.append(row)

    cols = ["country", "lau_id", "municipality", "population", "current_category", "current_value_type",
            "found_category", "confidence", "evidence", "source_name", "source_url", "year", "status", "notes"]
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()
        w.writerows(rows)
    print("wrote", OUT, len(rows), "rows")
    import collections
    print(collections.Counter(r["status"] for r in rows))
    print(collections.Counter(r["found_category"] for r in rows))


if __name__ == "__main__":
    main()
