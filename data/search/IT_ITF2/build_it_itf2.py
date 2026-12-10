#!/usr/bin/env python3
"""Build data/search/IT_ITF2.csv (Molise) from the evidence groups collected by hand.

    python data/search/IT_ITF2/build_it_itf2.py

Every group below is a statement taken from a page opened during the search; the
per-comune lists were transcribed from those pages. The URL of each group is the
page or PDF that carries the list.

Sources
  BROCHURE  Molise Acque, H2O vol. 2 (2010) - scheme-by-scheme description, with the
            lists "I comuni molisani serviti sono" / "I comuni serviti sono".
  STRUTTURE https://www.moliseacque.com/le-strutture - 2025 list of abstraction works:
            each spring or well field and the aqueduct it feeds.
  BULLETIN  Autorita di Bacino Distrettuale dell'Appennino Meridionale, Osservatorio
            permanente sugli utilizzi idrici, 6 October 2026 - one table per Molise
            scheme with a "COMUNI IMPATTATI" list.
  GAZZETTA  La Gazzetta del Mezzogiorno, 30 September 2024 - reproduces Molise Acque's
            urgent notice to the 41 comuni of the province of Campobasso supplied from
            the Matese springs.
  ISNEWS    isNews, 4 December 2026 - Molise Acque notice naming 12 comuni fed by the
            Molisano Sinistro.
  EGAM      EGAM, Piano d'Ambito, Relazione aggiornamento 2021 - who supplies Conca Casale.
"""
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
OUT = BASE.parent / "IT_ITF2.csv"

BROCHURE = "https://www.moliseacque.com/wp-content/uploads/2021/02/Molise-Acque-2.pdf"
STRUTTURE = "https://www.moliseacque.com/le-strutture"
BULLETIN = ("https://www.distrettoappenninomeridionale.it/wp-content/uploads/2026//10/OP/"
            "Osservatorio_2026_10_06_rev_2PC.pdf")
GAZZETTA = ("https://lagazzettadelmezzogiorno.it/news/foggia/1546415/molise-crisi-idrica-si-"
            "aggrava-verso-razionamento-acqua-in-10-comuni-del-foggiano.html")
ISNEWS = ("https://www.isnews.it/2026/12/04/lavori-sullacquedotto-molisano-sinistro-lunedi-"
          "acqua-a-singhiozzo-in-dodici-comuni")
EGAM = ("https://www.egam.it/wp-content/uploads/2023/10/"
        "0_PIANO-D-AMBITO-RELAZIONE-AGGIORNAMENTO-2021_compressed.pdf")

UTIL = "utility-level: "

# --------------------------------------------------------------------------- groups
# name -> (category, confidence, evidence, source_name, url, year, status, notes)

ROWS = {}

# 1. Campate-Forme aqueduct: "I comuni molisani serviti sono" (10 names)
for n in ["Castel San Vincenzo", "Colli a Volturno", "Filignano", "Montaquila", "Pizzone",
          "Pozzilli", "Rocchetta a Volturno", "Scapoli", "Sesto Campano", "Venafro"]:
    ROWS[n] = (
        "Groundwater", "medium",
        "Molise Acque's brochure lists this comune among the ten Molise comuni served by the "
        "Campate-Forme aqueduct, which \"utilizza le sorgenti Campate e Forme e l'acqua emunta "
        "dai pozzi di Venafro\" (it uses the Campate and Forme springs and water pumped from the "
        "Venafro wells) - springs and a well field only, no surface intake. The utility's 2025 "
        "list of abstraction works again gives \"Campate, Le Forme, Pozzi Venafro (Acquedotto "
        "Campate Forme)\".",
        "ASR Molise Acque, H2O vol. 2 (2010)", BROCHURE, "2010", "found",
        UTIL + "the comune appears in the brochure's list \"I comuni molisani serviti sono\" for "
        "the Campate-Forme aqueduct; the category comes from the aqueduct's sources (springs and "
        "the Venafro well field), not from a measurement for the comune.",
    )

# 2. Alto Molise aqueduct: comuni supplied in 2000
for n in ["Agnone", "Belmonte del Sannio", "Castelverrino", "Pietrabbondante",
          "Poggio Sannita", "Vastogirardi"]:
    ROWS[n] = (
        "Groundwater", "medium",
        "The Molise Acque brochure names this comune among those supplied in 2000 by the Alto "
        "Molise aqueduct, which \"utilizza le sorgenti di Capo d'Acqua, Sant'Angelo di "
        "Vastogirardi, Fonte del Trocco di Belmonte del Sannio, Pezzella di Agnone e di "
        "Sant'Erasmo\" - springs only. The utility's 2025 page lists the same spring groups as "
        "the sources of the \"Acquedotto Alto Molise\".",
        "ASR Molise Acque, H2O vol. 2 (2010)", BROCHURE, "2010", "found",
        UTIL + "the comune is named in the brochure as a user of the Alto Molise aqueduct (2000 "
        "consumption table); the category comes from the aqueduct's springs, not from a "
        "measurement for the comune.",
    )

# 3. Bojano: its own aqueduct on the Biferno springs
ROWS["Bojano"] = (
    "Groundwater", "medium",
    "The brochure says Bojano's aqueduct \"si serve delle acque di Santa Maria dei Rivoli - "
    "Maiella, sorgenti del fiume Biferno\", the water being taken from drainage galleries at the "
    "springs (Rio Freddo, Santa Maria dei Rivoli, Pietrecadute) in the comune of Bojano. Spring "
    "water, not river water downstream.",
    "ASR Molise Acque, H2O vol. 2 (2010)", BROCHURE, "2010", "found",
    UTIL + "the brochure describes the comune's own aqueduct and its intake; it is a spring "
    "capture in the comune itself.",
)

# 4. Iseretta aqueduct: three comuni "attualmente serviti"
for n in ["Guardiaregia", "Campochiaro", "San Polo Matese"]:
    ROWS[n] = (
        "Groundwater", "medium",
        "The brochure names this comune among the three \"attualmente serviti\" by the Iseretta "
        "aqueduct, which \"utilizza le acque del gruppo sorgentizio Iseretta nel versante "
        "settentrionale di Monte Mutria, in territorio di Guardiaregia\" - a spring group, which "
        "counts as groundwater. The same comuni also appear in the list of those served by the "
        "Biferno-spring Molisano Destro.",
        "ASR Molise Acque, H2O vol. 2 (2010)", BROCHURE, "2010", "found",
        UTIL + "the comune is named as one of the three served by the Iseretta aqueduct; both "
        "the Iseretta and the Molisano Destro schemes named for it are spring-fed.",
    )

# 5. Molisano Destro: the 41 comuni of the province of Campobasso in Molise Acque's notice
DESTRO_41 = [
    "Casacalenda", "Provvidenti", "Bonefro", "Santa Croce di Magliano", "San Giuliano di Puglia",
    "Colletorto", "Montorio nei Frentani", "Montelongo", "Rotello", "Larino", "Baranello",
    "Bojano", "Busso", "Campodipietra", "Campolieto", "Castellino del Biferno", "Cercemaggiore",
    "Cercepiccola", "Ferrazzano", "Gildone", "Jelsi", "Macchia Valfortore", "Matrice",
    "Mirabello Sannitico", "Monacilioni", "Montagano", "Morrone del Sannio", "Oratino",
    "Petrella Tifernina", "Pietracatella", "Riccia", "Ripabottoni", "Ripalimosani",
    "Sant'Elia a Pianisi", "San Giovanni in Galdo", "San Giuliano del Sannio", "Sepino", "Toro",
    "Vinchiaturo", "Gambatesa", "Tufara",
]
DESTRO_41_TEXT = (
    "Molise Acque's urgent notice of 30 September 2024 to the mayors of the 41 comuni of the "
    "province of Campobasso, reported by the press, lists this comune among those it supplies "
    "from the Matese springs (\"sorgenti del Matese\"); those springs feed the Acquedotto "
    "Molisano Destro, whose intakes the utility lists as \"Gruppo Biferno (Acquedotto Molisano "
    "Destro ...)\" and \"Tammaro\", i.e. springs and well fields."
)
for n in DESTRO_41:
    ROWS[n] = (
        "Groundwater", "medium", DESTRO_41_TEXT,
        "La Gazzetta del Mezzogiorno, reporting Molise Acque's notice of 30 September 2024",
        GAZZETTA, "2024", "found",
        UTIL + "the comune is named in Molise Acque's own list of the 41 comuni it supplies from "
        "the Matese/Biferno springs; the category comes from the aqueduct's sources, not from a "
        "measurement for the comune.",
    )

# 6. Biferno spring in the October 2026 district bulletin (comuni not in the 2024 notice)
BULLETIN_BIFERNO = ["Guardialfiera", "Petacciato", "Montenero di Bisaccia",
                    "San Giacomo degli Schiavoni"]
for n in BULLETIN_BIFERNO:
    ROWS[n] = (
        "Groundwater", "medium",
        "The district water observatory's bulletin of 6 October 2026, from Molise Acque's data, "
        "lists this comune among the \"COMUNI IMPATTATI\" by \"SORGENTE BIFERNO (acquedotto "
        "molisano destro ed acquedotto molisano centrale)\"; every source the bulletin gives for "
        "the scheme is a spring or a well field (Biferno springs, Sepino springs, Pietrecadute "
        "well field).",
        "Autorita di Bacino Distrettuale dell'Appennino Meridionale, Osservatorio sulle utilizzazioni "
        "idriche (6 October 2026)", BULLETIN, "2026", "found",
        UTIL + "the comune appears in the bulletin's list of comuni affected by the Biferno "
        "spring, which feeds the Molisano Destro and Molisano Centrale schemes.",
    )

# 7. Molisano Sinistro: 30 comuni in the October 2026 bulletin
SINISTRO = [
    "Carovilli", "Chiauci", "Sessano del Molise", "Pesche", "Carpinone",
    "Pettoranello del Molise", "Castelpetroso", "Santa Maria del Molise", "Macchiagodena",
    "Cantalupo nel Sannio", "Roccamandolfi", "San Massimo", "Spinete", "Colle d'Anchise",
    "Sant'Elena Sannita", "Frosolone", "Molise", "Torella del Sannio", "Castropignano",
    "Casalciprano", "Bagnoli del Trigno", "Duronia", "Pietracupa", "Fossalto", "Salcito",
    "Trivento", "Sant'Angelo Limosano", "Limosano", "San Biase",
]
SINISTRO_TEXT = (
    "The district water observatory's bulletin of 6 October 2026 gives this comune in the "
    "\"COMUNI IMPATTATI\" list of the Acquedotto Molisano Sinistro, whose sources the same table "
    "gives as \"SORGENTE S. ONOFRIO, SORGENTE SAN MAURO, POZZI PINCIO, POZZI SESSANO DEL M., "
    "POZZI SANTA MARIA DEL MOLISE\" - springs and well fields only. Molise Acque's own list of "
    "works classes these intakes as \"fonte sorgivo localizzato\" and \"pozzi\"."
)
for n in SINISTRO:
    ROWS[n] = (
        "Groundwater", "medium", SINISTRO_TEXT,
        "Autorita di Bacino Distrettuale dell'Appennino Meridionale, Osservatorio sulle utilizzazioni "
        "idriche (6 October 2026)", BULLETIN, "2026", "found",
        UTIL + "the comune is named in the bulletin as affected by the Molisano Sinistro, whose "
        "sources are the Trigno-side springs and wells; no per-comune measurement exists.",
    )

# 8. Molisano Sinistro: the 12 comuni in Molise Acque's notice of 4 December 2026
for n in ["Lucito", "Roccavivara", "Civitacampomarano", "Castelmauro", "Acquaviva Collecroce",
          "San Felice del Molise", "Montefalcone nel Sannio", "Palata"]:
    ROWS[n] = (
        "Groundwater", "medium",
        "Molise Acque's notice of 4 December 2026, reported by isNews, names this comune among "
        "the twelve whose supply is cut when a main of the \"schema acquedottistico Molisano "
        "Sinistro\" is repaired; the acqueduct draws on the Trigno-side springs of Sant'Onofrio, "
        "San Mauro and Santa Maria del Molise and on the Pincio, Sessano and Colle dell'Orso well "
        "fields.",
        "isNews, reporting Molise Acque's notice of 4 December 2026", ISNEWS, "2026", "found",
        UTIL + "the comune is named in Molise Acque's list of comuni fed by the Molisano Sinistro; "
        "the category comes from the scheme's springs and well fields.",
    )

# 9. Basso Molise: the seven comuni of the 2010 brochure - conflicting later statement
for n in ["Campomarino", "Guglionesi", "Larino", "Portocannone", "San Martino in Pensilis",
          "Termoli", "Ururi"]:
    ROWS[n] = (
        "", "low",
        "Molise Acque's brochure names this comune among the seven served by the Acquedotto "
        "Basso Molise, which \"si avvale delle acque potabilizzate dall'impianto collocato appena "
        "a valle della diga di ponte Liscione\" (surface water treated below the Liscione dam). "
        "The scheme is being replaced by the Acquedotto Molisano Centrale, fed by the Biferno "
        "springs, and the district bulletin of October 2026 states that \"anche il Basso Molise e "
        "alimentato quasi completamente dalle sorgenti del Matese\".",
        "ASR Molise Acque, H2O vol. 2 (2010); Autorita di Bacino, Osservatorio (6 October 2026)",
        BROCHURE, "2010", "needs check",
        "needs check: two official statements point to different kinds - reservoir water in the "
        "2010 brochure (surface) and Matese spring water in the October 2026 bulletin "
        "(groundwater); no share is published. " + UTIL + "the comune is named in the 2010 list "
        "\"I comuni serviti sono\" of the Basso Molise aqueduct.",
    )

# 10. Local aqueduct fed by a named spring (spring/well field named for the comune's own scheme)
LOCAL_SPRING = {
    "Busso": ("Santa Maria in Valle", "Busso"),
    "Cerro al Volturno": ("Fonte Acquara", "Cerro al Volturno"),
    "Miranda": ("La Noce", "Miranda"),
    "Montenero Val Cocchiara": ("Tasseta", "Montenero Val Cocchiara"),
    "Pescopennataro": ("Fonte degli Angeli", "Pescopennataro"),
    "Rionero Sannitico": ("Sant'Angelo, Fonte Viva", "Rionero Sannitico"),
}
for n, (spring, aq) in LOCAL_SPRING.items():
    ROWS[n] = (
        "Groundwater", "medium",
        "Molise Acque's list of abstraction works gives the intake that feeds this comune's own "
        "aqueduct: \"%s (Acquedotto di %s)\", under the heading that says the region's supply "
        "\"e sostenuta da captazioni di sorgenti e pozzi\" (springs and well fields). The intake "
        "is a spring, which counts as groundwater." % (spring, aq),
        "ASR Molise Acque, Le strutture (list of abstraction works)", STRUTTURE, "undated",
        "found",
        UTIL + "the utility's own list names the spring that feeds the comune's local aqueduct.",
    )

# 11. Local aqueduct listed by name only - type not stated for the single intake
for n in ["Capracotta", "Castel del Giudice", "Castelpizzuto", "Forlì del Sannio", "Fornelli",
          "Isernia", "Longano", "Macchia d'Isernia", "Monteroduni", "Roccasicura",
          "Sant'Agapito", "Sant'Angelo del Pesco", "San Pietro Avellana", "Acquaviva d'Isernia"]:
    ROWS[n] = (
        "Groundwater", "low",
        "Molise Acque's list of the regional \"acquedotti locali\" includes an aqueduct named "
        "after this comune (e.g. \"Acquedotto di Isernia\", \"Acquedotto di Capracotta\"), and the "
        "same page states that the region's supply \"e sostenuta da captazioni di sorgenti e "
        "pozzi\", adding that over 100 further springs and wells feed municipal aqueducts. The "
        "list does not give the type of this comune's intake individually.",
        "ASR Molise Acque, Le strutture (list of abstraction works)", STRUTTURE, "undated",
        "found",
        UTIL + "the comune's local aqueduct is named by the utility but its intake type is not "
        "given for the individual work; the category is the utility's general statement that all "
        "its schemes are fed by springs and wells.",
    )

# 12. Conca Casale - served by a Lazio operator
ROWS["Conca Casale"] = (
    "", "low",
    "The Molise Piano d'Ambito states that outside ASR Molise Acque \"Acea ATO 5, che opera "
    "prevalentemente nella provincia di Frosinone e fornisce l'acqua al Comune di Conca Casale\" "
    "- the comune buys its water from the Lazio operator. The plan does not say what kind of "
    "water Acea ATO 5 delivers there.",
    "EGAM, Piano d'Ambito del Servizio Idrico Integrato, Relazione (aggiornamento 2021)", EGAM,
    "2021", "needs check",
    "needs check: the supplier is named, the type of the water is not documented.",
)

# 13. Comuni with no statement found inside the time box
UNTAGGED = ["Montecilfone", "Mafalda", "Tavenna", "Montemitro", "Castelbottaccio",
            "Civitanova del Sannio", "Pescolanciano"]
for n in UNTAGGED:
    ROWS[n] = ("", "", "", "", "", "", "no source found", "not searched (time box)")

# ------------------------------------------------------------------------- overrides
# Comuni that appear both in the Molisano Destro list and in a scheme of their own:
# keep the more specific statement, naming the other one in the notes.
def override(name, cat, conf, ev, sname, url, year, status, notes):
    ROWS[name] = (cat, conf, ev, sname, url, year, status, notes)

override(
    "Campobasso", "Groundwater", "medium",
    "The Molise Acque brochure says the Acquedotto Molisano Destro, fed from the Biferno springs "
    "at Rio Freddo and Santa Maria dei Rivoli and from the Tammaro springs at Sepino, is the "
    "regional capital's supply: \"Circa il 60% delle risorse idriche dell'acquedotto alimenta il "
    "comune di Campobasso, che pertanto condiziona l'alimentazione degli altri comuni del "
    "sistema\" (about 60% of the aqueduct's water goes to Campobasso).",
    "ASR Molise Acque, H2O vol. 2 (2010)", BROCHURE, "2010", "found",
    UTIL + "the brochure names the comune as the main user of the spring-fed Molisano Destro.",
)
override(
    "Bojano", "Groundwater", "medium",
    "The brochure says Bojano's aqueduct \"si serve delle acque di Santa Maria dei Rivoli - "
    "Maiella, sorgenti del fiume Biferno\", the water being taken from drainage galleries at the "
    "springs (Rio Freddo, Santa Maria dei Rivoli, Pietrecadute) in the comune of Bojano. Spring "
    "water, not river water downstream.",
    "ASR Molise Acque, H2O vol. 2 (2010)", BROCHURE, "2010", "found",
    UTIL + "the brochure describes the comune's own aqueduct and its spring intake; Bojano is "
    "also in Molise Acque's list of the 41 comuni supplied from the Matese springs, so both "
    "statements point to groundwater.",
)
for n in ["Guardiaregia", "Campochiaro", "San Polo Matese"]:
    override(
        n, "Groundwater", "medium",
        "The brochure names this comune among the three \"attualmente serviti\" by the Iseretta "
        "aqueduct, which \"utilizza le acque del gruppo sorgentizio Iseretta nel versante "
        "settentrionale di Monte Mutria, in territorio di Guardiaregia\" - a spring group, which "
        "counts as groundwater. The same comune also appears in Molise Acque's list of the 41 "
        "comuni supplied from the Matese/Biferno springs.",
        "ASR Molise Acque, H2O vol. 2 (2010)", BROCHURE, "2010", "found",
        UTIL + "the comune is named as served by the Iseretta spring aqueduct; both that scheme "
        "and the Molisano Destro are spring-fed.",
    )
override(
    "Busso", "Groundwater", "medium",
    "Molise Acque's list of abstraction works gives the intakes that feed this comune's local "
    "aqueduct: \"Santa Maria in Valle, Acqua Alta (Acquedotto di Busso)\", under the heading that "
    "says the region's supply \"e sostenuta da captazioni di sorgenti e pozzi\". The comune is "
    "also in the list of the 41 supplied from the Matese springs.",
    "ASR Molise Acque, Le strutture (list of abstraction works)", STRUTTURE, "undated", "found",
    UTIL + "the utility's own list names the two springs that feed the comune's local aqueduct.",
)
override(
    "Rotello", "Groundwater", "medium",
    "Molise Acque's urgent notice of 30 September 2024, reported by the press, lists this comune "
    "among the 41 of the province of Campobasso supplied from the Matese springs, which feed the "
    "Acquedotto Molisano Destro. The utility's list of works gives \"Fontanile (Acquedotto di "
    "Rotello)\" as the spring of the comune's local aqueduct as well.",
    "La Gazzetta del Mezzogiorno, reporting Molise Acque's notice of 30 September 2024",
    GAZZETTA, "2024", "found",
    UTIL + "the comune is named in Molise Acque's list of comuni supplied from the Matese "
    "springs; its own local aqueduct is spring-fed too.",
)



def main():
    muns = list(csv.DictReader(open(BASE / "municipalities.csv", encoding="utf-8")))
    muns.sort(key=lambda r: -float(r["POP_2021"] or 0))
    written = set()
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["country", "lau_id", "municipality", "population", "current_category",
                    "current_value_type", "found_category", "confidence", "evidence",
                    "source_name", "source_url", "year", "status", "notes"])
        for r in muns:
            name = r["LAU_NAME"]
            if name not in ROWS:
                ROWS[name] = ("", "", "", "", "", "", "no source found",
                              "not searched (time box)")
                print("unassigned ->", name)
            cat, conf, ev, sname, url, year, status, notes = ROWS[name]
            written.add(name)
            w.writerow(["IT", r["LAU_ID"], name, int(float(r["POP_2021"])), "", "", cat, conf,
                        ev, sname, url, year, status, notes])
    print("rows", len(written), "of", len(muns))
    extra = set(ROWS) - {r["LAU_NAME"] for r in muns}
    if extra:
        print("WARNING names not in the LAU list:", sorted(extra))


if __name__ == "__main__":
    main()
