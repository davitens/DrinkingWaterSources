#!/usr/bin/env python3
"""Build data/search/AT.csv from the GISCO LAU 2021 list plus curated evidence.

Every evidence row is a statement that was read on the cited page or PDF.
Municipalities without a municipality- or utility-level statement stay
`no source found`; Austria's national groundwater average
(build_national_average.py) applies to them.

Run: python build_at.py
"""
import csv
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "AT.csv")
MUNI = os.path.join(HERE, "municipalities.csv")

HEADER = ["country", "lau_id", "municipality", "population", "current_category",
          "current_value_type", "found_category", "confidence", "evidence",
          "source_name", "source_url", "year", "status", "notes"]

ENAME = {}


def add(name, cat, conf, ev, src, url, year, note="", status="found"):
    ENAME[name] = dict(cat=cat, conf=conf, ev=ev, src=src, url=url, year=year,
                       note=note, status=status)


# ---------------------------------------------------------------------------
# 1. Cities/towns with a published utility statement on the origin of the water
# ---------------------------------------------------------------------------
add("Wien", "Groundwater", "high",
    "Wiener Wasser: \"Die Haushalte und zahlreichen Brunnen in Wien werden mit frischem "
    "Quellwasser aus den niederösterreichisch-steirischen Alpen versorgt.\" The two "
    "Hochquellleitungen tap karst springs (Rax/Schneeberg, Hochschwab); the city also "
    "operates groundwater works in the Lobau and at Moosbrunn.",
    "Wiener Wasser / Stadt Wien", "https://www.wien.gv.at/umwelt/wasser", "2026",
    "Springs count as groundwater; no surface-water intake.")

add("Graz", "Groundwater", "high",
    "Holding Graz: \"Das gewonnene Wasser ist zu 100% Grundwasser\"; it comes from the "
    "waterworks Andritz, Friesach and Feldkirchen and from the Hochschwab-Süd karst "
    "springs.",
    "Holding Graz - Graz Wasserwirtschaft",
    "https://www.holding-graz.at/de/wasser/information-gemaess-der-eu-trinkwasserrichtlinie",
    "2026", "Supplies Graz and some surrounding municipalities and associations.")

add("Linz", "Groundwater", "high",
    "LINZ AG: Linz tap water \"stammt zu 100 Prozent aus dem Grundwasserstrom der Donau "
    "sowie der Welser Heide\"; 27 wells feed the waterworks Scharlinz, Heilham, Plesching "
    "and Goldwörth.",
    "LINZ AG Wasser",
    "https://www.linz.at/medienservice/2025/files/PK20250320_Weltwassertag2025.pdf",
    "2025", "Supplies Linz and about 25 surrounding municipalities.")

add("Salzburg", "Groundwater", "high",
    "Salzburg AG: \"Zwei eigene Grundwasserwerke, fünf Quellen und insgesamt neun Speicher "
    "stellen die Wasserversorgung sicher\"; 90% of the city's water is delivered untreated "
    "from the groundwater works and the transport main.",
    "Salzburg AG", "https://www.salzburg-ag.at/trinkwasser", "undated",
    "Wells plus springs, both groundwater.")

add("Innsbruck", "Groundwater", "high",
    "IKB: Innsbruck's water comes from the Mühlauer Quelle, a karst spring reached after a "
    "ten-year underground passage; \"Rund 98 Prozent des Trinkwassers können ohne "
    "zusätzliche Aufbereitung direkt von der Quelle in die Haushalte der Stadt geleitet "
    "werden\".",
    "Innsbrucker Kommunalbetriebe (IKB)", "https://www.ikb.at/wasser", "undated",
    "Spring = groundwater; small additional wells.")

add("Klagenfurt am Wörthersee", "Groundwater", "high",
    "Stadtwerke Klagenfurt: \"Auch die STADTWERKE Klagenfurt gewinnen das Trinkwasser für "
    "unsere Landeshauptstadt aus den Grundwasservorkommen in der Umgebung.\"",
    "Stadtwerke Klagenfurt", "https://www.stw.at/wasser", "undated", "")

add("Villach", "Groundwater", "high",
    "Wasserwerk Villach: \"Rund 80 Prozent des Trinkwasservorkommens stammen aus dem "
    "Karststock des Villacher Hausbergs\" (Obere Fellach, Union- and Thomasquelle); the "
    "rest comes from the Urlaken well field and the St. Magdalen emergency well.",
    "Wasserwerk Villach",
    "https://villach.at/getmedia/505d2041-3f68-428e-a098-f85d74d7d0a0/Flyer_Trinkwasserinformation.pdf.aspx",
    "undated", "Karst springs plus wells; no surface water.")

add("St. Pölten", "Groundwater", "high",
    "Wasserwerk St. Pölten: \"Es ist ein reines Grundwasserwerk und besitzt zwei "
    "betriebseigene Brunnenfelder. Die Wasserentnahme erfolgt aus vier Betonschachtbrunnen "
    "und drei Großvertikalfilterbrunnen\", from the \"Ur-Traisen\" aquifer.",
    "Wasserwerk St. Pölten",
    "https://www.st-poelten.at/news/16351-beste-qualitaet-und-versorgung-beim-trinkwasser-garantiert",
    "undated", "Also supplies Pyhra, Gerersdorf and part of Karlstetten.")

add("Wels", "Groundwater", "high",
    "eww ag (Wels): up to 15 million litres of spring water per day are supplied "
    "\"quellfrisch und naturrein aus dem Almtal\" for more than 80,000 people; additional "
    "wells in the Welser Heide.",
    "eww ag (Energie AG Oberösterreich)", "http://www.eww.at/privat/wasser.html",
    "undated", "Spring water from the Almtal plus local groundwater.")

add("Steyr", "Groundwater", "medium",
    "Stadtbetriebe Steyr: the city supply was built on \"Brunnen im Wasserschutzgebiet "
    "Dietach\" and \"mehreren Hochquellen\"; the historic abstraction from the Enns was "
    "abandoned.",
    "Stadtbetriebe Steyr",
    "https://www.steyr.gv.at/Leben/Bauen_Wohnen/Wohnen_in_Steyr/Wasser", "undated",
    "Wells and springs, both groundwater.")

add("Baden", "Groundwater", "medium",
    "Stadtgemeinde Baden: the waterworks on the Badener Berg was built on a \"Pumpstation "
    "mit Brunnenreihe\" (1902) drawing from the Mitterndorfer Senke aquifer.",
    "Stadtgemeinde Baden",
    "https://www.baden.at/Unsere_Stadt/Umwelt/Wasserwerk/Geschichte", "undated", "")

add("Vöcklabruck", "Groundwater", "high",
    "Stadtgemeinde Vöcklabruck: the \"Versorgungsgebiet Diesenbachquelle\" \"wird "
    "ausschließlich von den Diesenbach-Quellen versorgt\", the rest of the town "
    "\"ausschließlich vom Tiefbrunnen Vöcklabruck\".",
    "Stadtgemeinde Vöcklabruck",
    "https://www.voecklabruck.at/Leben_in_Voecklabruck/Bauen/Infrastruktur/Wasserversorgung",
    "undated", "Springs plus a deep well; both groundwater.")

add("Dornbirn", "Groundwater", "high",
    "Stadt Dornbirn: \"50 % aus Mäder über den Trinkwasserverband Rheintal, 35 % aus den "
    "Quellen im Ebnitertal, 15 % aus dem Pumpwerk Klien\".",
    "Stadt Dornbirn", "https://www.dornbirn.at/leben-in-dornbirn/umwelt/wasser",
    "undated", "All three components are groundwater or spring water.")

add("Bregenz", "Groundwater", "high",
    "Landeshauptstadt Bregenz: \"95 % davon werden aus bis zu 30 m Tiefe unterhalb des "
    "Mehrerauerwaldes aus dem Grundwasserbegleitstrom der Bregenzerach entnommen. Die "
    "restlichen 5 % stammen von Quellen auf der Fluh.\"",
    "Landeshauptstadt Bregenz",
    "https://www.bregenz.gv.at/rathaus/news/bestes-trinkwasser", "undated",
    "Groundwater accompanying the river, not bank filtration of river water.")

add("Wiener Neustadt", "Groundwater", "high",
    "Wasserwerk Wiener Neustadt: \"Die Wasserversorgung der Stadt Wiener Neustadt erfolgt "
    "ausschließlich aus Grundwasser aus der sogenannten 'Mitterndorfer Senke'\"; 13 wells.",
    "Wiener Neustädter Stadtwerke (WNSKS)",
    "https://www.wiener-neustadt.at/de/service/wasserwerk", "undated", "")

add("Lochau", "Groundwater", "medium",
    "Lochau is supplied by Stadtwerke Bregenz: \"Die Stadtwerke Bregenz versorgen Haushalte "
    "und Unternehmen in der Landeshauptstadt Bregenz, Bregenz Fluh und Lochau\"; the water "
    "is 95% groundwater from the Bregenzer Ach groundwater stream, 5% springs on the Fluh.",
    "Stadtwerke Bregenz",
    "https://www.stadtwerke-bregenz.at/wasser-kanal-muell/wassergewinnung", "undated",
    "Utility-level attribution: Bregenz supplies Bregenz, Bregenz-Fluh and Lochau.")

add("Pyhra", "Groundwater", "medium",
    "St. Pölten supplies Pyhra, Gerersdorf and part of Karlstetten under a water-delivery "
    "agreement; the city waterworks is a pure groundwater works on the \"Ur-Traisen\".",
    "Wasserwerk St. Pölten",
    "https://www.st-poelten.at/gv-buergerservice/ueberblick/84-bauen-und-wohnen/93-bauen/8927-wasserversorgung-in-st-poelten",
    "undated", "Utility-level attribution (delivery agreement named on the city page).")

add("Gerersdorf", "Groundwater", "medium",
    "St. Pölten supplies Pyhra, Gerersdorf and part of Karlstetten under a water-delivery "
    "agreement; the city waterworks is a pure groundwater works on the \"Ur-Traisen\".",
    "Wasserwerk St. Pölten",
    "https://www.st-poelten.at/gv-buergerservice/ueberblick/84-bauen-und-wohnen/93-bauen/8927-wasserversorgung-in-st-poelten",
    "undated", "Utility-level attribution (delivery agreement named on the city page).")

add("Klosterneuburg", "Groundwater", "high",
    "Wasserversorgung Klosterneuburg: \"Aus sieben Brunnen ... fördert die "
    "Wasserversorgung Klosterneuburg 99 % des benötigten Wassers für Klosterneuburg. "
    "1 % des Wasserbedarfes wird aus dem Wasserleitungsnetz der EVN Wasser, sowie der "
    "Marktgemeinde St. Andrä Wördern gedeckt.\" The WIS Niederösterreich extract confirms "
    "groundwater from the municipal wells in the Kritzendorfer Au.",
    "Stadtgemeinde Klosterneuburg / WIS Niederösterreich",
    "https://www.klosterneuburg.at/Wasser", "undated",
    "99% own wells; the 1% (Weidlingbach, Scheiblingstein) comes from EVN.")

add("Krems an der Donau", "Groundwater", "high",
    "Stadt Krems: \"Rund 97 Prozent stammen aus Grundwasser, drei [Prozent ...]\"; the "
    "waterworks pumps from the Schlickendorf and Landersdorf well fields (WIS "
    "Niederösterreich: \"Entnahme von Grundwasser aus dem Brunnenfeld Schlickendorf\").",
    "Stadt Krems / NÖN", 
    "https://www.noen.at/krems/spar-appell-der-stadt-kremser-brauchen-an-spitzentagen-zwoelf-millionen-liter-wasser-a4447878",
    "undated", "97% groundwater; the remaining ~3% is spring water, also groundwater.")

add("Wolfsberg", "Groundwater", "medium",
    "Stadtwerke Wolfsberg: \"83 Quellen werden genützt, die im Schnitt 120 Sekundenliter "
    "liefern. 29 Hochbehälter stehen bereit\"; the water needs no chlorination.",
    "Stadtwerke Wolfsberg", 
    "https://unterkaerntner.at/politik/ueberregional/auf-die-wolfsberger-kommen-hoehere-gebuehren-z",
    "undated", "Springs only (Karst/Kluft groundwater).")

add("Mürzzuschlag", "Groundwater", "medium",
    "Stadtgemeinde Mürzzuschlag: \"57 Quellen, die wichtigsten sind die Kohlebenquellen "
    "und die Pretulquellen, sowie 8 Wasserbehälter sorgen für eine rund um die Uhr "
    "reibungslose Wasserversorgung\".",
    "Stadtgemeinde Mürzzuschlag",
    "https://www.muerzzuschlag.at/service/wasserversorgung", "undated",
    "Springs only.")

add("Lustenau", "Groundwater", "high",
    "Marktgemeinde Lustenau: \"Aber nicht nur, dass 100 Prozent des Trinkwassers aus dem "
    "eigenen Grundwasserfeld im Rheinvorland stammt, ist ein Privileg\".",
    "Marktgemeinde Lustenau",
    "https://www.lustenau.at/de/buergerservice/gemeindebetriebe/wasserwerk",
    "undated", "")

add("Freistadt", "Groundwater", "medium",
    "Stadtgemeinde Freistadt: \"Die Stadtgemeinde bezieht das Trinkwasser aus dem "
    "Quellgebiet im Norden der Stadt ... aus dem Brunnenfeld Galgenau im Süden des "
    "Versorgungsgebietes sowie aus einem Tiefbrunnen in der Zelletau.\"",
    "Stadtgemeinde Freistadt",
    "https://www.freistadt.at/de/Leben_in_Freistadt/Umwelt/Wasserqualitaet",
    "undated", "Springs plus wells, both groundwater.")

add("Höchst", "Groundwater", "medium",
    "Gemeinde Höchst: the water comes from the groundwater field in the Bruggerhorn - "
    "\"Schutz des Grundwasserfeldes Im Bruggerhorn, am Standort unserer "
    "Wasserversorgung\"; earlier the village drew from Schlag- und Schachtbrunnen.",
    "Gemeinde Höchst",
    "https://www.hoechst.at/Einrichtungen/Infrastruktur/Wasserwerk", "undated", "")

add("Hallein", "Groundwater", "medium",
    "Salzburger Nachrichten on the Tennengau: \"Hallein bezieht den Großteil aus den "
    "beiden Tiefbrunnen im Ortsteil Gamp und verfügt über eine Reserveversorgung in "
    "Rehhof und Quellen\"; the water is delivered untreated.",
    "Stadt Hallein / Salzburger Nachrichten",
    "https://www.sn.at/salzburg/chronik/trinkwasser-im-tennengau-woher-unser-trinkwasser-wirklich-kommt-art-660066",
    "undated", "Deep wells in Gamp; springs only as reserve.")

add("Kufstein", "Groundwater", "high",
    "Stadtwerke Kufstein: the town and parts of Ebbs and Langkampfen are supplied "
    "\"seit 1894 mit frischem Trinkwasser. Dieses stammt aus der Hofinger Quelle "
    "(Quellwasser) und dem Tiefbrunnen Fürhölzl (Grundwasser).\"",
    "Stadtwerke Kufstein GmbH", "https://stwk.at/wasser", "undated",
    "Spring plus deep well, both groundwater.")

add("Sieggraben", "Groundwater", "medium",    "Wasserverband Mittleres Burgenland: \"Die Quelle in Sieggraben wird mit einer "
    "Tagesförderung von 25 m3 in das Ortsnetz Sieggraben eingespeist\"; the association's "
    "other water comes from ten wells (Neckenmarkt, Lackendorf).",
    "Wasserverband Mittleres Burgenland", "https://www.wvmb.at/trinkwasser/herkunft",
    "undated", "Own local spring in the village network plus association well water.")

# ---------------------------------------------------------------------------
# 2. Wasserverband Grazerfeld Südost und Umland Graz (13 member municipalities)
# ---------------------------------------------------------------------------
GRAZ_VB = ["Raaba-Grambach", "Vasoldsberg", "Fernitz-Mellach", "Gössendorf",
           "Hart bei Graz", "Hausmannstätten", "Dobl-Zwaring", "Premstätten",
           "Wundschuh", "Feldkirchen bei Graz", "Seiersberg-Pirka",
           "Kalsdorf bei Graz", "Werndorf"]
for nm in GRAZ_VB:
    add(nm, "Groundwater", "low",
        "Wasserverband Grazerfeld Südost und Umland Graz, member municipality: the "
        "association's drinking water \"stammt aus Grundwasserfeldern\" - wells in the "
        "Grazer Feld gravel aquifer.",
        "Wasserverband Grazerfeld Südost und Umland Graz",
        "https://wasserverband.at/wasserqualitaet", "undated",
        "Utility-level attribution: association member, no municipality-specific share "
        "published.")

# ---------------------------------------------------------------------------
# 3. Wasserleitungsverband Nördliches Burgenland (65 member municipalities)
# ---------------------------------------------------------------------------
WLV_EV = ("Wasserleitungsverband Nördliches Burgenland: \"Der Wasserleitungsverband "
          "gewinnt das Trinkwasser zu 100% aus dem Grundwasser\" - 10 horizontal filter "
          "wells, 30 vertical filter wells, 3 shaft wells and 9 springs in the Leitha and "
          "Rosalia hills.")
WLV_URL = ("https://www.wasserleitungsverband.at/service-infos/"
           "information-gemaess-6-trinkwasserverordnung.html")
WLV_NOTE = ("Utility-level attribution: the municipality appears in the association's "
            "water-quality list of member municipalities; the association supplies 96% of "
            "the population of the districts Eisenstadt, Mattersburg and Neusiedl. Local "
            "wells may add a small share, so the share is not municipality-specific.")
WLV = ["Andau", "Antau", "Apetlon", "Bad Sauerbrunn", "Baumgarten",
       "Breitenbrunn am Neusiedler See", "Bruckneudorf", "Deutsch Jahrndorf",
       "Donnerskirchen", "Drassburg", "Edelstal", "Eisenstadt", "Forchtenstein",
       "Frauenkirchen", "Gattendorf", "Gols", "Großhöflein", "Halbturn", "Hirm",
       "Hornstein", "Illmitz", "Jois", "Kittsee", "Klingenbach", "Krensdorf",
       "Loipersbach im Burgenland", "Marz", "Mattersburg", "Mörbisch am See",
       "Müllendorf", "Neudorf", "Neudörfl", "Neufeld an der Leitha",
       "Neusiedl am See", "Nickelsdorf", "Oggau am Neusiedler See", "Oslip", "Pama",
       "Pamhagen", "Parndorf", "Podersdorf am See", "Potzneusiedl",
       "Pöttelsdorf", "Pöttsching", "Purbach am Neusiedler See",
       "Rohrbach bei Mattersburg", "Rust", "Schattendorf", "Schützen am Gebirge",
       "Siegendorf", "Sigleß", "Sankt Andrä am Zicksee",
       "Sankt Margarethen im Burgenland", "Steinbrunn", "Tadten",
       "Trausdorf an der Wulka", "Wallern im Burgenland", "Weiden am See", "Wiesen",
       "Wimpassing an der Leitha", "Winden am See", "Wulkaprodersdorf", "Zagersdorf",
       "Zemendorf-Stöttera", "Zillingtal", "Zurndorf"]
for nm in WLV:
    add(nm, "Groundwater", "low", WLV_EV,
        "Wasserleitungsverband Nördliches Burgenland", WLV_URL, "undated", WLV_NOTE)

# ---------------------------------------------------------------------------
# 3b. EVN Wasser (Niederösterreich) - per-district supply lists
# ---------------------------------------------------------------------------
EVN_EV = ("EVN Wasser supplies the municipality (listed under \"direkt versorgte "
          "Gemeinden - bis in den Haushalt\" / \"indirekt versorgte Gemeinden - bis zur "
          "Ortsgrenze\" in the EVN district list). EVN Wasser: \"Jährlich werden rund 32 "
          "Millionen m³ quellfrisches Trinkwasser aus 38 Brunnenfeldern mit 100 Brunnen "
          "gefördert\" - groundwater only.")
EVN_URL = "https://www.evn.at/home/wasser/informationen-trinkwasserverordnung"
EVN_NOTE = ("Utility-level attribution: EVN Wasser delivers to this municipality "
            "(district list in the regional press, EVN-sourced); EVN's own water comes "
            "from 38 well fields / 100 wells (groundwater). Municipal wells may add a "
            "share, so the municipal split is not published.")

for nm, kind, year in [
        # Bezirk Tulln
        ("Judenau-Baumgarten", "direkt", "2025"),
        ("Langenrohr", "direkt", "2025"),
        ("Michelhausen", "direkt", "2025"),
        ("Sieghartskirchen", "direkt", "2025"),
        ("Atzenbrugg", "indirekt", "2025"),
        ("Fels am Wagram", "indirekt", "2025"),
        ("Grafenwörth", "indirekt", "2025"),
        ("Großweikersdorf", "indirekt", "2025"),
        ("Königstetten", "indirekt", "2025"),
        ("Sankt Andrä-Wördern", "indirekt (Hintersdorf und Kirchbach)", "2025"),
        ("Würmla", "indirekt", "2025"),
        ("Zeiselmauer-Wolfpassing", "indirekt (Wolfpassing-Zeiselmauer)", "2025"),
        # Bezirk Waidhofen an der Thaya
        ("Gastern", "indirekt", "2025"),
        ("Groß-Siegharts", "indirekt", "2025"),
        ("Ludweis-Aigen", "indirekt", "2025"),
        ("Pfaffenschlag bei Waidhofen a.d.Thaya", "indirekt", "2025"),
        ("Vitis", "indirekt", "2025"),
        ("Windigsteig", "indirekt", "2025"),
        # Bezirk Gänserndorf - "mit EVN-Wasser vollversorgt"
        ("Aderklaa", "vollversorgt", "2020"),
        ("Andlersdorf", "vollversorgt", "2020"),
        ("Angern an der March", "vollversorgt", "2020"),
        ("Drösing", "vollversorgt", "2020"),
        ("Dürnkrut", "vollversorgt", "2020"),
        ("Ebenthal", "vollversorgt", "2020"),
        ("Glinzendorf", "vollversorgt", "2020"),
        ("Großhofen", "vollversorgt", "2020"),
        ("Hohenruppersdorf", "vollversorgt", "2020"),
        ("Jedenspeigen", "vollversorgt", "2020"),
        ("Lassee", "vollversorgt", "2020"),
        ("Leopoldsdorf im Marchfelde", "vollversorgt", "2020"),
        ("Markgrafneusiedl", "vollversorgt", "2020"),
        ("Obersiebenbrunn", "vollversorgt", "2020"),
        ("Palterndorf-Dobermannsdorf", "vollversorgt", "2020"),
        ("Parbasdorf", "vollversorgt", "2020"),
        ("Prottes", "vollversorgt", "2020"),
        ("Raasdorf", "vollversorgt", "2020"),
        ("Spannberg", "vollversorgt", "2020"),
        ("Strasshof an der Nordbahn", "vollversorgt", "2020"),
        ("Sulz im Weinviertel", "vollversorgt", "2020"),
        ("Untersiebenbrunn", "vollversorgt", "2020"),
        ("Velm-Götzendorf", "vollversorgt", "2020")]:
    add(nm, "Groundwater", "low", EVN_EV,
        "EVN Wasser GmbH (Niederösterreich)", EVN_URL, year,
        EVN_NOTE + f" District list: {kind}.")

# ---------------------------------------------------------------------------
# 3c. Wasserverband Leibnitzerfeld-Süd (5 member municipalities)
# ---------------------------------------------------------------------------
for nm in ["Ehrenhausen an der Weinstraße", "Gamlitz",
           "Leutschach an der Weinstraße", "Sankt Veit in der Südsteiermark",
           "Straß in Steiermark"]:
    add(nm, "Groundwater", "low",
        "Wasserverband Leibnitzerfeld-Süd, member municipality: \"Der Wasserverband "
        "Leibnitzerfeld-Süd bezieht sein Wasser aus drei Grundwasserbrunnen des Verbandes "
        "sowie aus Gemeindebrunnen\"; \"Grundwasser wird über Brunnen gewonnen\".",
        "Wasserverband Leibnitzerfeld-Süd", "https://lfsued.at/wasserverband/",
        "undated", "Utility-level attribution: member municipality; the association "
                   "supplies groundwater from three wells plus municipal wells.")

# ---------------------------------------------------------------------------
# 4. Wasserleitungsverband der Triestingtal- und Südbahngemeinden (29 members)
# ---------------------------------------------------------------------------
WLV_T_EV = ("Member of the Wasserleitungsverband der Triestingtal- und Südbahngemeinden "
            "(Verbandsgemeinde, listed by the association): \"Aus verschiedenen "
            "Brunnenanlagen in der Region wird Ihr Trinkwasser gewonnen, das zu 53 Prozent "
            "aus Grund- und zu 47 Prozent aus Quellwasser besteht.\"")
WLV_T_NOTE = ("Utility-level attribution: association member since the year given on the "
              "association's list; the 53% well / 47% spring split is for the whole "
              "association, not the single municipality. No surface water.")
for nm, since in [
        ("Bad Vöslau", "1929"), ("Hernstein", "1989"),
        ("Schönau an der Triesting", "1961"), ("Berndorf", "1929"),
        ("Hinterbrühl", "1929"), ("Sooß", "1957"), ("Blumau-Neurißhof", "1961"),
        ("Hirtenberg", "1956"), ("Tattendorf", "1961"),
        ("Breitenfurt bei Wien", "1929"), ("Kaltenleutgeben", "1936"),
        ("Teesdorf", "1961"), ("Enzesfeld-Lindabrunn", "1956"),
        ("Kottingbrunn", "1929"), ("Traiskirchen", "1929"),
        ("Furth an der Triesting", "1973"), ("Laxenburg", "1983"),
        ("Trumau", "1961"), ("Gaaden", "1993"), ("Leobersdorf", "1956"),
        ("Vösendorf", "1929"), ("Günselsdorf", "1961"),
        ("Oberwaltersdorf", "1961"), ("Weissenbach an der Triesting", "1929"),
        ("Guntramsdorf", "1929"), ("Pfaffstätten", "1983"),
        ("Wienerwald", "1991"), ("Hennersdorf", "1929"), ("Pottenstein", "1929")]:
    add(nm, "Groundwater", "medium", WLV_T_EV,
        "Wasserleitungsverband der Triestingtal- und Südbahngemeinden",
        "https://www.wlv-voeslau.at/ueber-uns/verband/verbands-vertragsgemeinden/",
        "undated", WLV_T_NOTE + f" Member since {since}.")

# municipalities that the association does not serve (ORF Burgenland) --------------
for nm in ["Mönchhof", "Stotzing", "Loretto", "Leithaprodersdorf"]:
    add(nm, "", "", "", "", "", "", status="no source found",
        note="Not supplied by the WLV Nördliches Burgenland (named as an exception by "
             "ORF Burgenland); no municipality-specific source of supply found.")

# ---------------------------------------------------------------------------
# 5. Second pass (2026-12-10): further utility and association statements
# ---------------------------------------------------------------------------
add("Amstetten", "Groundwater", "high",
    "Stadtwerke Amstetten: \"Voraussetzung für die Wasserversorgung sind einerseits drei "
    "regionale Trinkwasserfelder. Konkret das Werk Wasserring, die Doislau und das "
    "Wasserwerk Allersdorf. Etwa 85% des Gesamtwasserbedarfs werden aus diesen drei Werken "
    "gewonnen.\" The six works are \"vollautomatische Pumpwerkanlagen, die Quell- oder "
    "Grundwasser fördern\".",
    "Stadtwerke Amstetten GmbH",
    "https://stadtwerke.amstetten.at/versorgungssicherheit/wasser", "2026",
    "85% from three groundwater/spring works; both kinds are groundwater.")

add("Saalfelden am Steinernen Meer", "Groundwater", "high",
    "Wasserwerk Saalfelden: \"Die Trinkwasserversorgung der Stadtgemeinde Saalfelden ... "
    "bezieht das Wasser aus den Karstquellen des Steinernen Meeres. Es handelt sich dabei um "
    "die sogenannten 'Kalmbachquellen', 'Lärchbachquellen' und 'Öfenbachquellen'.\" The "
    "Friedlbrunn spring, added 1995-1997, is fed by a groundwater stream; 9 spring "
    "catchments.",
    "Stadtgemeinde Saalfelden", "https://www.saalfelden.at/Wasserwerk", "undated",
    "Karst springs plus one groundwater spring; no surface-water intake.")

add("Leoben", "Groundwater", "high",
    "Stadtwerke Leoben, Versorgung Wasser: the team runs the \"Wasserkreislauf\" \"von der "
    "Gewinnung des Grundwassers über die Versorgung in alle Ortsteile mit bestem "
    "Leitungswasser\"; the water is checked \"in den Brunneneinzugsgebieten\".",
    "Stadtwerke Leoben", "https://www.stadtwerke-leoben.at/wasserversorgung/", "2026",
    "Municipal supply from groundwater wells in the well catchment areas.")

add("Traun", "Groundwater", "medium",
    "Wasserwerk Traun: \"Vom Wasserwerk Traun werden drei Brunnen (Oedt, Traunau, Wagram) "
    "mit einer Gesamtförderleistung von 2.000.000 m³ pro Jahr betreut.\"",
    "Stadt Traun, Wasserwerk", "https://www.traun.at/Wasserwerk", "2025",
    "Three named wells; the page does not give the share of the supply they cover.")

add("Kapfenberg", "Groundwater", "medium",
    "Stadtwerke Kapfenberg: \"Die Brunnenanlagen Hafendorf und Schörgendorf decken zwei "
    "Drittel des Wasserbedarfs.\"",
    "Stadtwerke Kapfenberg GmbH",
    "https://www.stadtwerke-kapfenberg.at/wasser.html", "undated",
    "Two thirds from the Hafendorf and Schörgendorf wells; the remaining third is not named "
    "as surface water on the page.")

add("Bludenz", "Groundwater", "high",
    "Stadt Bludenz, Wasserwerk: \"Fast das gesamte Einzugsgebiet der Stadt Bludenz wird mit "
    "Wasser aus den Quellen am Muttersberg und der Furkla versorgt. 10% wird vom "
    "Grundwasserpumpwerk Brunnenfeld eingespeist.\"",
    "Stadt Bludenz", "https://www.bludenz.at/wasserwerk", "undated",
    "Springs plus 10% groundwater; no surface water. Four water cooperatives serve single "
    "parts of town.")

add("Hall in Tirol", "Groundwater", "high",
    "Hall AG: \"Die Hall AG versorgt rund 15.000 Menschen in Hall sowie in Teilen von Absam, "
    "Thaur und Mils\"; \"Nach einer rund 10-jährigen Reise durch das Gestein wird das "
    "naturbelassene Wasser im 950 Meter langen Trinkwasserstollen Halltal gefasst ... direkt "
    "im Wettersteinkalk\".",
    "HALLAG Kommunal GmbH",
    "https://www.hall.ag/de/Wasser/Wasserversorgung", "2026",
    "Karst spring water collected in the Halltal adit; also supplies parts of Absam, Thaur "
    "and Mils.")

add("Leibnitz", "Groundwater", "medium",
    "Leibnitzerfeld Wasserversorgung: \"Im Leibnitzer Feld wird das Wasser aus 12 Brunnen "
    "gewonnen\"; the drinking-water report for the Hochbehälter Leibnitz is \"gültig für alle "
    "nachstehenden Gemeinden: ... Leibnitz ...\", and the company supplies the \"Zentralraum "
    "Leibnitz: 5 Gemeinden ... bis zum Endverbraucher\".",
    "Leibnitzerfeld Wasserversorgung GmbH",
    "https://www.leibnitzerfeld.at/woher_kommt_das_wasser_leibnitz", "2026",
    "Utility-level attribution: the regional supplier delivers to the final consumer in the "
    "Zentralraum Leibnitz and its report covers Leibnitz; 12 wells in the Leibnitzer Feld.")

add("Judenburg", "Groundwater", "medium",
    "Stadtwerke Judenburg, Wasser: \"Unsere zertifizierten Wassermeister betreuen die "
    "Anlagen: 9 Quellen, 4 Hochbehälter, 2 Brunnenanlagen und 80 km Leitungen\".",
    "Stadtwerke Judenburg AG", "https://stadtwerke.co.at/versorgung/wasser/", "undated",
    "Nine springs and two well installations, both groundwater; no shares published.")

add("Langenlois", "Groundwater", "medium",
    "Städtisches Wasserwerk Langenlois: \"Hauptsächlich Grundwasser vom Grundbegleitstrom des "
    "Kampflusses, mittelhartes Wasser mit Eisen und Mangan versetzt, daher bedarf es einer "
    "Aufbereitung.\"",
    "Stadtgemeinde Langenlois",
    "https://www.langenlois.gv.at/Staedtisches_Wasserwerk", "2026",
    "\"Hauptsächlich\" = majority; groundwater beside the Kamp, not bank filtration of the "
    "river water.")

add("Bruck an der Mur", "Groundwater", "high",
    "Stadtgemeinde Bruck an der Mur, Wasser und Kanal: \"In Bruck stammt das Trinkwasser zu "
    "100 Prozent aus Grund- und Quellwasser. Der Wasserbetrieb betreibt heute elf "
    "Hochbehälter, drei Brunnen, 21 Quellen, rund 150 Kilometer Leitungsnetz und 321 "
    "Hydranten.\"",
    "Stadtgemeinde Bruck an der Mur",
    "https://www.bruckmur.at/wasser-und-kanal.html", "undated",
    "100% groundwater and spring water; 21 springs and 3 wells.")

add("Gmunden", "Groundwater", "high",
    "Stadtgemeinde Gmunden, Wasseruntersuchungsbericht: \"Das Gmundner Trinkwasser ... kommt "
    "aus dem Grundwasserbegleitstrom der Traun, aus dem Heiligen Bründl und aus dem "
    "Traunstein. Durch dessen gigantischen Kalkstock sickert es rund fünf Jahre lang, ehe es "
    "aus der Quelle Unterm Stein gefördert wird.\"",
    "Stadtgemeinde Gmunden",
    "https://www.gmunden.at/aktuell/wasseruntersuchungsbericht/", "2026",
    "Groundwater beside the Traun plus karst springs; no surface-water intake.")

add("Neunkirchen", "Groundwater", "high",
    "Stadtgemeinde Neunkirchen, Wasserwerk: \"Das Trinkwasser in Neunkirchen stammt aus der "
    "1. Wiener Hochquellenleitung (Wasserentnahme Stixenstein), zusätzlich kann für die Stadt "
    "Wasser über den Wasserleitungsverband Unteres Pitten- und Schwarzatal eingespeist "
    "werden.\"",
    "Stadtgemeinde Neunkirchen",
    "https://www.neunkirchen.gv.at/Leben/Bauen_und_Wohnen/Wasserbefund", "2025",
    "Spring water from the First Vienna Mountain Spring Main; the association water is also "
    "groundwater. Serves Neunkirchen, Peisching and Mollram.")

add("Völkermarkt", "Groundwater", "medium",
    "Städtisches Wasserwerk Völkermarkt: maintenance of the plants \"(Hochbehälter, "
    "Tiefbrunnen, Quellen, Druckverstärkungsanlagen,…)\"; the plant list gives \"Quellen: 5 "
    "Brunnen: 2 Hochbehälter: 8\".",
    "Stadtgemeinde Völkermarkt",
    "https://voelkermarkt.gv.at/unser-voelkermarkt/gemeindebetriebe", "undated",
    "Five springs and two deep wells, both groundwater; no shares published.")

# Wasserverband Südliches Burgenland (Oberwart) ------------------------------
WVSB_EV = ("Wasserverband Südliches Burgenland, member municipality: \"Unser Trinkwasser "
           "wird vom WVSB aus 20 Quellen und 25 Brunnen aus bis zu 300 Metern Tiefe "
           "gewonnen.\" The association runs the waterworks Pinkafeld, Oberwart, Kohfidisch "
           "and Güttenbach.")
WVSB_URL = "https://wvsb.at/unser-verband/"
WVSB_NOTE = ("Utility-level attribution: the municipality is listed under \"Vollversorgte "
             "Gemeinden\" on the association's page; springs and wells are both groundwater. "
             "No municipality-specific share published; local cooperations may add water.")
for nm in ["Badersdorf", "Bildein", "Deutsch Schützen-Eisenberg", "Eberau", "Güttenbach",
           "Jabing", "Kemeten", "Kohfidisch", "Mischendorf", "Moschendorf",
           "Oberdorf im Burgenland", "Oberwart", "Riedlingsdorf", "Rotenturm an der Pinka",
           "Schachendorf", "Schandorf", "Stadtschlaining", "Unterwart",
           "Weiden bei Rechnitz"]:
    add(nm, "Groundwater", "low", WVSB_EV,
        "Wasserverband Südliches Burgenland", WVSB_URL, "2026", WVSB_NOTE)
for nm in ["Bad Tatzmannsdorf", "Bernstein", "Großpetersdorf", "Mariasdorf",
           "Markt Neuhodis", "Neuberg im Burgenland", "Oberschützen", "Pinkafeld",
           "Rechnitz", "Strem", "Unterkohlstätten"]:
    add(nm, "", "", "", "", "", "", status="no source found",
        note="The Wasserverband Südliches Burgenland lists this municipality only under "
             "\"Teilversorgte Gemeinden\"; the share it covers is not published, so no "
             "municipality-level value.")

# Wasserverband Wasserversorgung Vulkanland (Fehring) ------------------------
WVL_EV = ("Wasserverband Wasserversorgung Vulkanland, member municipality: \"Die "
          "Wasseraufbringung erfolgt über 16 Brunnen in 9 Wassergewinnungsgebieten\", taken "
          "\"aus dem ergiebigen Porengrundwasservorkommen des Unteren Murtales\".")
WVL_URL = "https://wasserversorgung.at/anlagen/"
WVL_NOTE = ("Utility-level attribution: the association publishes the drinking-water report "
            "of this municipality's local network (https://wasserversorgung.at/"
            "wasserqualitaet/) and supplies it from its regional mains; no "
            "municipality-specific share published.")
for nm in ["Bad Gleichenberg", "Deutsch Goritz", "Halbenrain", "Klöch", "Mureck",
           "Sankt Anna am Aigen", "Straden", "Tieschen", "Gnas",
           "Sankt Peter am Ottersbach", "Hofstätten an der Raab", "Kirchberg an der Raab",
           "Nestelbach bei Graz", "Paldau", "Sankt Marein bei Graz",
           "St. Margarethen an der Raab", "Riegersburg", "Fehring", "Unterlamm",
           "Großwilfersdorf", "Ilz", "Ilztal", "Markt Hartmannsdorf",
           "Ottendorf an der Rittschein", "Pischelsdorf am Kulm", "Puch bei Weiz",
           "Sinabelkirchen", "Söchau", "Gersdorf an der Feistritz", "Hartl"]:
    add(nm, "Groundwater", "low", WVL_EV,
        "Wasserverband Wasserversorgung Vulkanland", WVL_URL, "2026", WVL_NOTE)


def norm(s):
    s = s.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        s = s.replace(a, b)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]", "", s)


NO_SOURCE_NOTE = ("No municipality-specific source found. Austria's public supply is "
                  "almost entirely ground and spring water (BMLUK); the national "
                  "groundwater average applies.")


def main():
    rows = list(csv.DictReader(open(MUNI)))
    byname = {}
    for r in rows:
        byname.setdefault(norm(r["LAU_NAME"]), []).append(r)

    unresolved = [n for n in ENAME if norm(n) not in byname
                  or len(byname[norm(n)]) != 1]
    if unresolved:
        print("UNRESOLVED NAMES:", unresolved, file=sys.stderr)

    out, used = [], set()
    for r in rows:
        cand = byname.get(norm(r["LAU_NAME"]), [])
        e = None
        if len(cand) == 1:
            for nm, v in ENAME.items():
                if norm(nm) == norm(r["LAU_NAME"]):
                    e = v
                    used.add(nm)
                    break
        if e is None:
            out.append(["AT", r["LAU_ID"], r["LAU_NAME"], r["POP_2021"], "", "",
                        "", "", "", "", "", "", "no source found", NO_SOURCE_NOTE])
            continue
        out.append(["AT", r["LAU_ID"], r["LAU_NAME"], r["POP_2021"], "", "",
                    e["cat"], e["conf"], e["ev"], e["src"], e["url"], e["year"],
                    e["status"], e["note"]])

    with open(OUT, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        w.writerows(out)

    unused = [n for n in ENAME if n not in used]
    if unused:
        print("UNUSED ENTRIES:", unused, file=sys.stderr)
    print("rows", len(out), "found", sum(1 for x in out if x[12] == "found"))


if __name__ == "__main__":
    main()
