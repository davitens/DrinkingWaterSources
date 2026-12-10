#!/usr/bin/env python3
"""Assemble data/search/CH_TG.csv (Kanton Thurgau, CH-TG).

    python data/search/CH_TG/build_csv.py

Input: data/search/CH_TG/municipalities.csv (built by build_municipalities.py) and
data/places_ch_communes.csv (the 514 existing trinkwasser.ch originals).

Rules applied:
- a municipality that already has a trinkwasser.ch original keeps it: the row records
  current_category/current_value_type and is NOT re-researched (status no source found);
- researched rows carry found_category, confidence, a quote and the URL that was opened;
- every other municipality stays `no source found` with notes "not searched (time box)".
"""
import csv
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / "data/search/CH_TG.csv"
HEADER = ["country", "lau_id", "municipality", "population", "current_category", "current_value_type",
          "found_category", "confidence", "evidence", "source_name", "source_url", "year", "status",
          "notes", "water_body", "water_body_lat", "water_body_lon"]

TRINKWASSER = "trinkwasser.ch (SVGW)"
TW_URL = "https://www.trinkwasser.ch/karte"

# lau_id -> row fields for the researched municipalities
FOUND = {
    # ---- lake water, own municipal statement -------------------------------------------
    "CH4671": dict(
        cat="Surface water", conf="high", year="2025",
        ev=("Energie Kreuzlingen's drinking-water information for 2025 gives the origin as "
            "\"Herkunft des Wassers 100 % aufbereitetes Wasser aus dem Bodensee. Lieferung durch den "
            "Zweckverband Wasserversorgung der Region Kreuzlingen\" (100% treated water from Lake "
            "Constance, delivered by the WRK joint board), 23,407 supplied inhabitants."),
        name="Energie Kreuzlingen — Trinkwasser-Information 2025",
        url="https://www.energiekreuzlingen.ch/application/files/3217/7148/5028/Trinkwasser-Information-2025_Energie-Kreuzlingen.pdf",
        notes=("own municipal utility, whole city. The supply area is missing from "
               "data/places_ch_communes.csv because the supplier entry declares the water as 100% "
               "bought in and build_ch.py drops areas with a bought-in share of 50% or more."),
        body="Bodensee (Seewasserwerk Kreuzlingen)"),
    "CH4696": dict(
        cat="Surface water", conf="high", year="2025",
        ev=("The commune's Trinkwasser-Information 2025 states \"Herkunft des Wassers 100% Wasser aus "
            "dem Bodensee, über Seewasserwerk Kreuzlingen\" (100% water from Lake Constance via the "
            "Kreuzlingen lake water works); 5,761 supplied inhabitants including Gottlieben."),
        name="Politische Gemeinde Tägerwilen — Trinkwasser-Information 2025",
        url="https://www.taegerwilen.ch/public/upload/assets/3116/2025.10.30%20Trinkwasser%20Info%20Bev%C3%B6lkerung.pdf?fp=1",
        notes=("own communal utility, whole commune; it also delivers to Gottlieben. The 2021 and 2020 "
               "sheets still gave 96% lake water + 4% springs in Tägerwilen, so the 100% is new."),
        body="Bodensee (Seewasserwerk Kreuzlingen)"),
    "CH4651": dict(
        cat="Surface water", conf="high", year="2024",
        ev=("Gottlieben publishes the joint Trinkwasser-Information of the Tägerwilen and Gottlieben "
            "supply: \"Herkunft des Wassers 100% Wasser aus dem Bodensee, über Seewasserwerk "
            "Kreuzlingen\", 5,640 supplied inhabitants including Gottlieben."),
        name="Gemeinde Gottlieben — Trinkwasser-Information 2024",
        url="https://www.gottlieben.ch/service/aktuelles/aus-der-gemeindekanzlei.html/11/news/979",
        notes="own communal page, whole commune; the water comes from the Tägerwilen works.",
        body="Bodensee (Seewasserwerk Kreuzlingen)"),
    "CH4681": dict(
        cat="Surface water", conf="high", year="2025",
        ev=("The commune's Trinkwasserqualität 2025 gives \"Herkunft des Wassers 100% aufbereitetes "
            "Wasser aus dem Bodensee, Lieferung durch den Zweckverband Gruppenwasserversorgung "
            "Thurgauer Oberland\" (treated Lake Constance water from the Thurgauer Oberland group), "
            "≈1,580 supplied inhabitants."),
        name="Politische Gemeinde Langrickenbach — Trinkwasserqualität 2025",
        url="https://www.langrickenbach.ch/public/upload/assets/1024/Wasserqualit%C3%A4t_2025.pdf?fp=1",
        notes=("own communal utility, whole commune; the same sheet names hamlets of Birwinken, Erlen "
               "and Sommeri in its supply area (those communes are not typed from it)."),
        body="Bodensee (Seewasserwerk Kesswil)"),
    "CH4831": dict(
        cat="Surface water", conf="low", year="undated",
        ev=("The Zweckverband Wasserversorgung Region Kreuzlingen (WRK) states \"Die WRK ist ein "
            "Zweckverband und betreibt in Kreuzlingen ein eigenes Seewasserwerk. Das Wasser wird aus "
            "dem Bodensee entnommen und naturnah aufbereitet\" and names Müllheim's neighbour "
            "Wigoltingen / the other member communes it supplies."),
        name="Wasserversorgung Region Kreuzlingen (WRK)",
        url="https://www.wasserversorgung-region-kreuzlingen.ch/wasser",
        notes="placeholder — replaced below", body="Bodensee (Seewasserwerk Kreuzlingen)"),
}

# lake/bulk supplier rows: one statement, several municipalities
WRK_EV = ("The Zweckverband Wasserversorgung Region Kreuzlingen (WRK) writes \"Die WRK ist ein "
          "Zweckverband und betreibt in Kreuzlingen ein eigenes Seewasserwerk. Das Wasser wird aus dem "
          "Bodensee entnommen und naturnah aufbereitet\" (a joint board running its own lake water works "
          "in Kreuzlingen; the water is taken from Lake Constance) and lists the commune among its 15 "
          "members, which it supplies over its 50 km network. No other intake is named.")
WRK_NOTES = ("utility-level: the WRK is the bulk supplier and the commune is one of its 15 named "
             "members; the delivered share is not measured per commune. The commune's own annual "
             "Trinkwasser-Information was not opened (municipal site unreachable from this machine).")
for lid in ["CH4646", "CH4691", "CH4891", "CH4666", "CH4951", "CH4643", "CH4851", "CH4901",
            "CH4701", "CH4846"]:
    FOUND[lid] = dict(cat="Surface water", conf="low", year="undated", ev=WRK_EV,
                      name="Wasserversorgung Region Kreuzlingen (WRK)",
                      url="https://www.wasserversorgung-region-kreuzlingen.ch/wasser",
                      notes=WRK_NOTES, body="Bodensee (Seewasserwerk Kreuzlingen)")
del FOUND["CH4831"]

# ---- groundwater, own municipal statements ---------------------------------------------
FOUND.update({
    "CH4571": dict(
        cat="Groundwater", conf="high", year="2025",
        ev=("The commune's Information zum Trinkwasser 2025 ends with \"Herkunft des Wassers 100 % aus "
            "Grundwasserstrom der Thur\" (100% from the Thur groundwater stream), fed by the Thuracker "
            "groundwater pumping works."),
        name="Politische Gemeinde Gachnang — Information zum Trinkwasser 2025",
        url="https://www.gachnang.ch/public/upload/assets/2758/Information%20zum%20Trinkwasser%202025.pdf?fp=1",
        notes=("own communal utility. The commune page adds that the Erzenholz area is supplied by "
               "Thurplus (Frauenfeld)."),
        body=""),
    "CH4506": dict(
        cat="Groundwater", conf="high", year="2024",
        ev=("The drinking-water information of the Sulgen supply, published in the official municipal "
            "notices, says \"Herkunft des Wassers: 100 % Thur-Grundwasser GWPW Auholz Sulgen\" (100% "
            "Thur groundwater from the Auholz pumping works)."),
        name="Politische Gemeinde Sulgen — Information zum Trinkwasser 2024",
        url="https://gewerbe-aachthurland.ch/wp-content/uploads/2024/09/Gemeindemitteilungen-September-2024.pdf",
        notes=("own communal utility, published as the official TBDV notice in the Neuer Anzeiger of "
               "27 September 2024. The same notice names Erlen and Bürglen-Leimbach as delivery "
               "communes."),
        body=""),
    "CH4476": dict(
        cat="Groundwater", conf="medium", year="2024",
        ev=("Sulgen's drinking-water information lists \"Wasserlieferung an: Politische Gemeinde Erlen\" "
            "with 3,412 supplied inhabitants in Erlen and gives the origin as \"100 % Thur-Grundwasser "
            "GWPW Auholz Sulgen\"."),
        name="Politische Gemeinde Sulgen — Information zum Trinkwasser 2024",
        url="https://gewerbe-aachthurland.ch/wp-content/uploads/2024/09/Gemeindemitteilungen-September-2024.pdf",
        notes=("supplier-level: Sulgen's notice names Erlen as a delivery commune (3,412 of Erlen's "
               "3,779 inhabitants); Erlen's own information sheet was not opened."),
        body=""),
    "CH4911": dict(
        cat="Groundwater", conf="low", year="2025",
        ev=("Bürglen's 2025 drinking-water information gives the origin per village: \"Bürglen/Istighofen "
            "69% des Trinkwassers aus der WV Bürglen (GWPW Auwald), 11% … aus den Quellen "
            "Heiligenschlächt (Schönenberg), 20% … aus der WV Weinfelden (GWPW Schachen)\", "
            "\"Opfershofen 100% … aus der WV Berg (Reservoir Hüttliberg)\", \"Leimbach 100% … aus der WV "
            "Sulgen (Reservoir Buchenberg)\"."),
        name="Politische Gemeinde Bürglen — Informationen zum Trinkwasser 2025",
        url="https://www.buerglen-tg.ch/public/upload/assets/2473/10_Gemeindemitteilungen%20Oktober.pdf?fp=1759304375352",
        notes=("own communal utility, but the four villages differ: Bürglen/Istighofen and Leimbach "
               "drink groundwater (springs count as groundwater), while Opfershofen is fed lake water "
               "from the WV Berg (a WRK member). No population split is published, so the category is "
               "the far larger groundwater part and the confidence is low."),
        body=""),
    "CH4864": dict(
        cat="Surface water", conf="high", year="undated",
        ev=("The Technische Betriebe of Steckborn write \"Unser Trinkwasser wird gewonnen aus "
            "durchschnittlich 55 Prozent Seewasser und 45 Prozent Quellwasser\" (on average 55% lake "
            "water and 45% spring water), from its own lake water works and spring catchments."),
        name="Stadt Steckborn — Technische Betriebe, Wasserwerk",
        url="https://www.steckborn.ch/aemter/24179",
        notes=("own communal utility, whole town. steckborn.ch does not answer this machine (connection "
               "timeout); the page was read through the text reader r.jina.ai on 2026-12-10. The 2024 "
               "annual report gives 56.45% spring / 43.55% lake for that year, i.e. the majority "
               "fluctuates year to year — the long-run figure of the utility is used."),
        body="Bodensee (Untersee, Seewasserwerk Steckborn)"),
    "CH4421": dict(
        cat="Groundwater", conf="high", year="2025",
        ev=("The commune's water page says \"Das Wasser stammt vom eigenen Grundwasserpumpwerk "
            "Langergeten. Das Horner Trinkwasser wird aus eigenen Grundwasservorräten gewonnen\" (the "
            "water comes from the commune's own Langergeten groundwater pumping works)."),
        name="Gemeinde Horn — Wasserversorgung",
        url="https://www.horn.ch/dienstleistungen/32810",
        notes=("own communal utility, whole commune. horn.ch does not answer this machine (connection "
               "timeout); the page was read through the text reader r.jina.ai on 2026-12-10."),
        body=""),
    "CH4941": dict(
        cat="Groundwater", conf="medium", year="undated",
        ev=("The commune writes \"Das Trinkwasser in Märstetten stammt grösstenteils aus dem "
            "Thur-Grundwasser-Strom. Ein leistungsstarkes Grundwasser-Pumpwerk fördert bis zu 18'000 "
            "Liter Trinkwasser pro Minute\" (mostly from the Thur groundwater stream, pumped by a "
            "groundwater works)."),
        name="Gemeinde Märstetten — Trinkwasserversorgung",
        url="https://www.maerstetten.ch/verwaltung/abteilungen/technische-gemeindewerke/trinkwasserversorgung.html/201",
        notes=("\"grösstenteils\" (mostly) counts as a majority, hence medium rather than high; no "
               "share is given. Own communal utility, whole commune."),
        body=""),
    "CH4561": dict(
        cat="Groundwater", conf="high", year="undated",
        ev=("The commune writes \"Unser Trink- und Brauchwasser ist eine Mischung von Quell- und "
            "Grundwasser\" and \"Je ausgiebiger unsere Quellen Wasser liefern, desto weniger Grundwasser "
            "muss vom Wasserwerk Frauenfeld zugekauft werden\" — springs, own groundwater and bought "
            "Thur groundwater, i.e. groundwater only."),
        name="Gemeinde Felben-Wellhausen — Ver- und Entsorgung, Wasser",
        url="https://www.felben-wellhausen.ch/verwaltung/ver-und-entsorgung-.html/55",
        notes=("own communal utility, whole commune. Both kinds it names (spring and groundwater, plus "
               "Frauenfeld's Thur groundwater) belong to the Groundwater category."),
        body=""),
    "CH4751": dict(
        cat="Groundwater", conf="high", year="2026",
        ev=("The commune's water-quality notice states \"Das Rickenbacher Trinkwasser ist von "
            "ausgezeichneter Qualität und besteht aus 100% Grundwasser\" (100% groundwater)."),
        name="Politische Gemeinde Rickenbach — Information zur Wasserqualität",
        url="https://www.rickenbach-tg.ch/gemeinde/aktuelles/amtliche-publikationen-archiv/information-zur-wasserqualitaet-in-rickenbach.html",
        notes=("own commune (Rickenbach TG, Wilenstrasse 41, 9532); not to be confused with Rickenbach "
               "ZH or Rickenbach LU."),
        body=""),
    "CH4711": dict(
        cat="Groundwater", conf="high", year="undated",
        ev=("The commune's water page: \"Die Wasserversorgung … liefert im Ortsteil Affeltrangen "
            "unbehandeltes Grundwasser von der Regionalwasserversorgung Mittelthurgau-Süd … aus dem "
            "Grundwasserstrom des Thurtals sowie Grundwasser aus dem Lauchetal\"; in Buch and Märwil "
            "additionally spring water, and Zezikon is supplied by the RVM only."),
        name="Gemeinde Affeltrangen — Wasserversorgung",
        url="https://www.affeltrangen.ch/versorgung-entsorgung/wasser.html/55",
        notes=("own communal utility, whole commune; every intake it names is groundwater or a spring, "
               "so the category does not depend on the (unpublished) mix."),
        body=""),
    "CH4786": dict(
        cat="Groundwater", conf="high", year="2023",
        ev=("The commune's budget message lists its water gain: \"Mit den Grundwasserpumpwerken in der "
            "Thurau, Rossrüti und Waldhof Wilen, dem Quellwasserpumpwerk Freudenau, dem Quellwasser "
            "Reservoir Boxloo und Waldhof Wilen, sowie dem Stufenpumpwerk Bronschhofen (RVM-Süd) stehen "
            "leistungsfähige Wassergewinnungs-Anlagen zur Verfügung\" — wells, springs and the RVM-Süd "
            "Thur groundwater, no surface water."),
        name="Politische Gemeinde Wilen — Botschaft zur Gemeindeversammlung 2023",
        url="https://www.wilen.ch/_docn/4297865/Botschaft_zur_Gemeindeversammlung_2023.pdf",
        notes=("own commune; the same page gives the 2022 split of its Waldhof works (19,259 m³ spring, "
               "175,925 m³ groundwater). wilen.ch does not answer this machine (connection timeout); "
               "the PDF was read through the text reader r.jina.ai on 2026-12-10."),
        body=""),
    "CH4776": dict(
        cat="Groundwater", conf="high", year="2025",
        ev=("Tobel-Tägerschen's Information zur Trinkwasserqualität 2025: \"Herkunft des Wassers: ca. "
            "60% Grundwasser, ca. 40% Quellwasser\", from the two spring catchments WK-Tobel and "
            "Staatsdomäne plus two RVM-Süd connections."),
        name="Gemeinde Tobel-Tägerschen — Information zur Trinkwasserqualität 2025",
        url="https://www.tobel-taegerschen.ch/userdata/gemeinde/Aktuelles/2025-gemeinde-tobel-taegerschen-information-zur-trinkwasserqualitaet.pdf",
        notes=("own communal utility, whole commune. Both kinds it names count as Groundwater; the "
               "sheet also says it supplies Isenegg (Affeltrangen) and Anet (Bettwiesen)."),
        body=""),
    "CH4511": dict(
        cat="Groundwater", conf="low", year="2020",
        ev=("The Sitter report states \"Die Grundwasserfassung 'Vogelsang' ist für die Wasserkorporation "
            "Zihlschlacht-Riet-Wilen das wichtigste Standbein (3/4 der Wasserversorgung)\" — three "
            "quarters of the supply of the corporation that serves Zihlschlacht, Riet and Wilen comes "
            "from one groundwater catchment."),
        name="Sitterbericht — Trink- und Brauchwassernutzung (Kantone AR/AI/SG/TG)",
        url="https://diesitter.ch/wp-content/uploads/2023/08/06_Trink-_und_Brauchwasser_lang_01.pdf",
        notes=("corporation-level: the Wasserkorporation Zihlschlacht-Riet-Wilen serves the villages "
               "Zihlschlacht, Riet and Wilen of the commune, not necessarily all of it; the report also "
               "notes the Sitter infiltrates into the groundwater at high water, which is why the "
               "hardness drops."),
        body=""),
})

# rows searched but without a usable category statement
NEEDS_CHECK = {
    "CH4411": dict(
        ev=("Egnach is served by several utilities: its own groundwater works (\"Ersatz des "
            "Grundwasser- und Stufenpumpwerkes Oberwiese\", Budget 2025), EW Romanshorn for the Dorfteil "
            "Egnach (100% lake water), Arbon Energie as a partner commune (lake water), and the page "
            "also links Regio Energie Amriswil, the Wasserkorporation Muolen and the BHW group."),
        name="Gemeinde Egnach — Wasserversorgung / Budget 2025",
        url="https://www.egnach.ch/wasserversorgung",
        year="2025",
        notes=("needs check: at least five suppliers with different origins (own groundwater works, lake "
               "water from Romanshorn and Arbon) and no published share. Egnach's hardness range "
               "16-36 °fH in the cantonal sheet matches a mixed commune.")),
    "CH4641": dict(
        ev=("The Gruppenwasserversorgung Thurgauer Oberland, \"von der die Gemeinden Altnau, Güttingen "
            "und Langrickenbach Wasser beziehen\", takes its water from the Seewasserwerk Kesswil; "
            "Altnau's own tariff sheet was not reachable."),
        name="St. Galler Tagblatt — In Altnau, Güttingen und Langrickenbach wird der Wasserhahn zugedreht",
        url="https://www.tagblatt.ch/ostschweiz/kreuzlingen/in-altnau-guettingen-und-langrickenbach-wird-das-wasser-knapp-ld.1042169",
        year="2018",
        notes=("needs check: the group and its lake water works are named, but altnau.ch (which carries "
               "the commune's own \"100% Bodenseewasser\" statement) does not answer this machine and "
               "the newspaper article does not state the type for Altnau itself.")),
    "CH4656": dict(
        ev=("Güttingen's notices are issued jointly with \"Gruppenwasserversorgung Thurgauer Oberland, "
            "Gemeinde Güttingen, Gemeinde Altnau, Gemeinde Langrickenbach\"; the group's water comes "
            "from the Seewasserwerk Kesswil (Langrickenbach's sheet: 100% Lake Constance water)."),
        name="Gemeinde Güttingen — amtliche Mitteilung",
        url="https://www.guettingen.ch/verwaltung/aktuelles-amtliche-mitteilungen/detail.html/109/news/1990",
        year="2026",
        notes=("needs check: membership in the lake-water group is documented, but no Güttingen "
               "statement of origin was opened (the group's own site was not found).")),
    "CH4591": dict(
        ev=("The commune writes \"Unsere Wasserversorgung erfolgt über das Pumpwasserwerk Lützelmurg\" "
            "(our supply comes from the Lützelmurg pumping works); an Aadorf river-correction report "
            "calls the same works the \"Grundwasserpumpwerk\" of the Dorfgemeinde Matzingen."),
        name="Gemeinde Matzingen — Entwarnung zur Trinkwasserqualität",
        url="https://www.matzingen.ch/politik-verwaltung/aktuelles/allgemein.html/207/news/2918",
        year="2026",
        notes=("needs check: the intake is named and a second official document calls it a groundwater "
               "works, but neither says explicitly that all the delivered water is groundwater. "
               "Thurplus also delivers to Matzingen (Thur groundwater).")),
    "CH4801": dict(
        ev=("The cantonal water-supply plan lists a lake water works \"Berlingen\" with a concession of "
            "1,800 m³/day (20 h operation); Berlingen has no trinkwasser.ch reading."),
        name="Kanton Thurgau — Koordinierte Trinkwasserversorgungsplanung, Technischer Bericht",
        url="https://umwelt.tg.ch/public/upload/assets/77304/20190304_KWVP_Technischer_Bericht.pdf?fp=4",
        year="2018",
        notes=("needs check: the plant is named after the commune, but no page was opened that says the "
               "commune is supplied from it, and the plant also feeds neighbours. Naming a plant is not "
               "a supply statement.")),
}

# searched, nothing usable
NO_SOURCE = {
    "CH4841": ("searched: the commune's water page, the cantonal water-hardness sheet and the "
               "water-supply groups; no page was found that names Pfyn's intake or its kind."),
    "CH4831": ("searched: the commune's Wasserversorgung page names a contact and opening hours only; the "
               "Thurgauer Zeitung report of 5 June 2013 (\"Die Gemeinde Müllheim bezieht ihr Trinkwasser "
               "aus dem Grundwasser. Das Pumpwerk liegt direkt am Thurdamm\") is behind a Cloudflare check "
               "and could not be opened, so it is not cited here."),
}


def main():
    munis = pd.read_csv(HERE / "municipalities.csv", dtype={"lau_id": str})
    places = pd.read_csv(ROOT / "data/places_ch_communes.csv", dtype={"lau_id": str})
    places = places.set_index("lau_id")

    rows = []
    for _, m in munis.iterrows():
        lid, name = m["lau_id"], m["lau_name"]
        pop = int(m["population"]) if pd.notna(m["population"]) else ""
        row = dict(country="CH", lau_id=lid, municipality=name, population=pop,
                   current_category="", current_value_type="", found_category="", confidence="",
                   evidence="", source_name="", source_url="", year="", status="no source found",
                   notes="", water_body="", water_body_lat="", water_body_lon="")

        if lid in places.index:
            p = places.loc[lid]
            row["current_category"] = p["category"]
            row["current_value_type"] = p["value_type"]
            row["source_name"] = TRINKWASSER
            row["source_url"] = TW_URL
            row["year"] = int(p["year"]) if pd.notna(p["year"]) else "undated"
            row["notes"] = ("already has a trinkwasser.ch original in data/places_ch_communes.csv "
                            f"(recorded in current_category/current_value_type, reading {row['year']}); "
                            "not re-researched here. The deep supplier link stored there is given in that "
                            "file; this row cites the working map page.")
            rows.append(row)
            continue

        if lid == "CH9329":
            row["notes"] = ("lake area: a GISCO LAU unit (Lake Constance surface) without inhabitants "
                            "and without a water supply of its own")
            rows.append(row)
            continue

        if lid in FOUND:
            f = FOUND[lid]
            row.update(found_category=f["cat"], confidence=f["conf"], evidence=f["ev"],
                       source_name=f["name"], source_url=f["url"], year=f["year"], status="found",
                       notes=f["notes"], water_body=f.get("body", ""))
        elif lid in NEEDS_CHECK:
            f = NEEDS_CHECK[lid]
            row.update(evidence=f["ev"], source_name=f["name"], source_url=f["url"],
                       year=f["year"], status="needs check", notes=f["notes"])
        elif lid in NO_SOURCE:
            row["notes"] = NO_SOURCE[lid]
        else:
            row["notes"] = "not searched (time box)"
        rows.append(row)

    out = pd.DataFrame(rows, columns=HEADER)
    out.to_csv(OUT, index=False, quoting=csv.QUOTE_MINIMAL)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(out)} rows")
    print(out["status"].value_counts().to_string())
    found = out[out["status"] == "found"]
    print(f"found population {found['population'].sum():,.0f} of {out['population'].sum():,.0f} "
          f"({100 * found['population'].sum() / out['population'].sum():.1f}%)")
    cur = out[out["current_category"].notna() & (out["current_category"] != "")]
    total = found["population"].sum() + cur["population"].sum()
    print(f"found + existing originals: {total:,.0f} "
          f"({100 * total / out['population'].sum():.1f}%)")


if __name__ == "__main__":
    main()
