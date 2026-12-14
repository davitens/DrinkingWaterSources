#!/usr/bin/env python3
"""Build data/search/CH_ZH.csv (Kanton Zürich, CH-ZH) from the LAU list and the
curated findings below.

Run from anywhere:  python3 data/search/CH_ZH/build_ch_zh.py
The municipality list comes from build_municipalities.py (spatial join, 164 LAU
units: 162 political municipalities + 2 lake areas).

Rules applied (CONTRIBUTING.md / BRIEF.md):
  - every `found` row has an opened URL and a quote;
  - group utilities are applied only to the municipalities their own page names
    as members/contract municipalities, with confidence low/medium and
    "utility-level" in notes;
  - a kind above 50 % wins; "hauptsächlich"/"grösstenteils"/"praktisch rein"
    count as a majority;
  - the 82 municipalities that already carry a trinkwasser.ch value keep it in
    current_category/current_value_type, and the row is now filled as `found`
    from the supplier's current trinkwasser.ch page (the URL recorded by the old
    pipeline returns 404 since the site redesign). Values therefore stay
    comparable: the recomputed category agrees with the recorded one for 77 of
    the 80 where both exist, and the three differences are explained in notes.

The second block of evidence is `trinkwasser_zh.csv`, one row per municipality,
produced from the supplier readings embedded in the trinkwasser.ch map page
(`var regions = [...]`, saved raw at data/raw/ch_trinkwasser/karte.html) and from
the pages of each supplier (https://trinkwasser.ch/de/versorger/<id>/<slug>).
Column meanings: spring + ground + lake are the shares of the origin stated by
the supplier, `bought` the share of the volume bought from another utility. A
zone whose stated origin covers less than half of its volume, or whose shares
are inconsistent (they sum to far more than 100 %), is not counted. Spring and
ground water count as Groundwater, lake water as Surface water; the zones of a
municipality that disagree make it Mixed. One dominant supplier per municipality
(most zones, then newest year, then name match) is used; a neighbouring utility
whose network point falls inside the municipality by accident is excluded.
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
SEARCH = BASE.parent
ROOT = SEARCH.parent.parent
OUT = SEARCH / "CH_ZH.csv"

# --- findings for the 80 municipalities without a trinkwasser.ch value -----------------
# key = LAU_ID; value = dict with found_category, confidence, evidence, source_name,
# source_url, year, notes.  A row with only status=needs check has no category.
F = {}

GWL = "https://www.lattenbuck.ch/wasserqualitaet/trinkwasser-der-gwl.html"
GWL_NOTE = ("utility-level: GWL (Gruppenwasserversorgung Lattenbuck) buys/stores the water for Bassersdorf, "
            "Wangen-Brüttisellen, Dietlikon, Illnau-Effretikon, Lindau, Nürensdorf and Wallisellen; the partner "
            "municipalities distribute it. Member list: https://www.lattenbuck.ch/ueber-uns.html")
GWL_EV = ("GWL, the joint water utility of the partner municipalities: “Das Quellwasser wird fast vollumfänglich "
          "in Nürensdorf und Effretikon verbraucht. In allen anderen Partnergemeinden gelangt praktisch reines "
          "Grundwasser zu den Konsumenten.” Its volumes are 3,585,907 m3 from groundwater works and 96,916 m3 "
          "from springs, so spring and groundwater together (both Groundwater) dominate.")
for name, lid in [("Bassersdorf", "CH0052"), ("Wangen-Brüttisellen", "CH0200"),
                  ("Dietlikon", "CH0054"), ("Lindau", "CH0176"), ("Nürensdorf", "CH0064")]:
    F[lid] = dict(found_category="Groundwater", confidence="medium", evidence=GWL_EV,
                  source_name="Gruppenwasserversorgung Lattenbuck (GWL)",
                  source_url=GWL, year="undated", notes=GWL_NOTE)

GWF = "https://gwf-wasser.ch/wasser/"
GWF_NOTE = ("utility-level: GWF (Gruppenwasserversorgung Furttal) supplies the Furttal municipalities through two "
            "pressure zones; the municipality distributes the water. Zone assignment from the GWF page.")
GWF_CH = ("GWF, Gruppenwasserversorgung Furttal: “Die «Zone Chrästel» wird hauptsächlich mit Grundwasser aus dem "
          "Grundwasserpumpwerk Adlikon versorgt (in bezugsstarken Monaten zusätzlich auch mit Seewasser). "
          "Gemeinden: Boppelsen Buchs Dällikon Dänikon Dielsdorf Hüttikon Otelfingen.”")
GWF_IB = ("GWF, Gruppenwasserversorgung Furttal: “Die «Zone Ibig» wird mit Fremdwasser aus der GVG "
          "(Gruppenwasserversorgung Vororte und Glattal) versorgt. (Grösstenteils Zürich Seewasser der "
          "Wasserversorgung Zürich und ein kleiner Teil aus Winterthur) Gemeinden: Dielsdorf Niederglatt "
          "Niederhasli Oberglatt Regensdorf Rümlang Steinmaur Neerach.”")
for lid in ["CH0082", "CH0083", "CH0084", "CH0085", "CH0087", "CH0094"]:   # Zone Chrästel
    F[lid] = dict(found_category="Groundwater", confidence="medium", evidence=GWF_CH,
                  source_name="Gruppenwasserversorgung Furttal (GWF)",
                  source_url=GWF, year="2025", notes=GWF_NOTE + " Zone Chrästel.")
for lid in ["CH0088", "CH0089", "CH0090", "CH0092", "CH0097", "CH0101"]:  # Zone Ibig
    F[lid] = dict(found_category="Surface water", confidence="medium", evidence=GWF_IB,
                  source_name="Gruppenwasserversorgung Furttal (GWF)",
                  source_url=GWF, year="2025", notes=GWF_NOTE + " Zone Ibig (mostly Lake Zürich water).")
F["CH0086"] = dict(status="needs check",
                   evidence="GWF lists Dielsdorf in both pressure zones: Zone Chrästel (groundwater, and lake water "
                            "in peak months) and Zone Ibig (mostly Lake Zürich water). No share for either zone is "
                            "given, so no kind can be shown above 50 %.",
                   source_name="Gruppenwasserversorgung Furttal (GWF)", source_url=GWF, year="2025",
                   notes="utility-level: municipality split between two GWF zones; shares unknown.")

HTRK = "https://www.htrk.ch/"
HTRK_EV = ("Wasserversorgung HTRK: “Eigene Quellen im Bibertal stellen seither die Versorgung mit Trinkwasser "
           "sicher.” The utility was founded by the contract municipalities Horgen, Thalwil, Rüschlikon and "
           "Kilchberg and delivers about two million m3 of spring water a year to them.")
HTRK_NOTE = ("utility-level: HTRK is the spring-water utility of the four contract municipalities; it may be "
             "supplemented by local sources, which the page does not quantify.")
for lid in ["CH0141", "CH0139"]:   # Thalwil, Rüschlikon
    F[lid] = dict(found_category="Groundwater", confidence="low", evidence=HTRK_EV,
                  source_name="Wasserversorgung HTRK", source_url=HTRK, year="undated", notes=HTRK_NOTE)

F["CH0191"] = dict(found_category="Groundwater", confidence="high",
                   evidence="Genossenschaft Wasserversorgung Dübendorf: “Mischwasser: bestehend aus ca. 0,5 % "
                            "Quellwasser, ca. 59,5 % Grundwasser und ca. 40 % Seewasser.” Spring and groundwater "
                            "are both groundwater, 60 % together.",
                   source_name="Genossenschaft Wasserversorgung Dübendorf",
                   source_url="https://www.wvd.ch/faq/", year="undated",
                   notes="Municipal utility; explicit shares. Lake Zürich water is 40 %.")
F["CH0121"] = dict(status="needs check",
                   evidence="Stadtwerke Wetzikon: “Die Zusammensetzung des Wassers ist im Versorgungsgebiet der "
                            "Stadtwerke Wetzikon zonenabhängig.” In wet periods the low zone gets mainly spring and "
                            "groundwater, in long dry periods mainly treated lake water; no shares are given.",
                   source_name="Stadtwerke Wetzikon",
                   source_url="https://www.wetzikon.ch/stadtwerke/wasser/Ihr-lokaler-Wasserversorger/Wasser.php?navid=229987229987",
                   year="undated", notes="Two zones with different, seasonally changing mixes; no percentage.")
F["CH0066"] = dict(found_category="Mixed", confidence="medium",
                   evidence="Energie Opfikon, “Das Opfiker Trinkwasser”: “Unser Trinkwasserversorgung ist ein "
                            "Mischwassersystem. Ca. 55% werden von der Gruppenwasserversorgung Vororte und Glattal "
                            "bezogen, dieses Wasser stammt zum grössten Teil aus dem Zürichsee. Ca. 45% werden aus "
                            "den eigenen Quellen Pfändwiesen, Pünten und der Stollenfassung Opfikon gefasst.”",
                   source_name="Energie Opfikon AG",
                   source_url="https://www.energieopfikon.ch/broschuere-opfiker-wasser", year="2009",
                   notes="utility-level: explicit 55/45 mix, but part of the 55 % group water is not lake water; "
                         "the brochure (data as of 31.12.2008) calls the system a Mischwassersystem, so no kind is "
                         "shown above 50 %.")
F["CH0199"] = dict(found_category="Groundwater", confidence="high",
                   evidence="Gemeinde Volketswil: “Das in die Haushaltungen gelieferte Wasser besteht zu "
                            "durchschnittlich 85 % Grundwasser und 15 % Seewasser (vom Zürichsee).”",
                   source_name="Gemeinde Volketswil, Tiefbau und Werke",
                   source_url="https://www.volketswil.ch/verwaltung/abteilungen/tiefbau-und-werke/wasserversorgung.html/206",
                   year="undated", notes="Municipal utility; explicit average shares.")
F["CH0296"] = dict(found_category="Groundwater", confidence="high",
                   evidence="Stadt Illnau-Effretikon, Wasserherkunft: “75 % Grundwasser 25 % Quellwasser 0 % "
                            "Seewasser”. Spring water is groundwater too, so 100 % groundwater.",
                   source_name="Stadt Illnau-Effretikon, Wasserversorgung",
                   source_url="https://www.ilef.ch/verwaltungaz/24641", year="2020",
                   notes="Municipal utility; explicit shares (page dated 15 September 2020).")
F["CH0197"] = dict(found_category="Surface water", confidence="high",
                   evidence="Gemeinde Schwerzenbach, Wasserversorgung: “Das in Schwerzenbach abgegebene Wasser "
                            "besteht aus 95% Seewasser vom Zürichsee (Wasserversorgung Zürich) und zu 5% "
                            "Grundwasser aus Volketswil” (Stand 2022).",
                   source_name="Gemeinde Schwerzenbach",
                   source_url="http://www.schwerzenbach.ch/dienstleistungen/umwelt-und-bauen/wasserqualitaet/",
                   year="2022", notes="Municipal utility; explicit shares.")
F["CH0298"] = dict(found_category="Groundwater", confidence="medium",
                   evidence="Wasserversorgung Wiesendangen: “Das Wasser stammt grösstenteils aus eigenen Quellen "
                            "und eigenem Grundwasser.” Springs and groundwater are both groundwater.",
                   source_name="Gemeinde Wiesendangen, Wasserversorgung",
                   source_url="https://www.wiesendangen.ch/dienstleistungen/28296", year="undated",
                   notes="Municipal utility; “grösstenteils” is a majority statement, no percentage.")
F["CH0141"] = dict(status="needs check",
                   evidence="Wasserversorgung Thalwil: “Obere Zone: grösstenteils sogenanntes ‘Rothenthurmer "
                            "Wasser’, ergänzt mit Seewasser. Untere Zone: grösstenteils Seewasser, ergänzt mit "
                            "Quellwasser Rengg.” Both a spring-water and a lake-water majority exist, but no share "
                            "for the whole municipality is given.",
                   source_name="Wasserversorgung Thalwil",
                   source_url="https://www.thalwil.ch/versorgung/3042", year="undated",
                   notes="Two zones with opposite majorities; no municipality-wide share, so no category. The "
                         "trinkwasser.ch page of the Gemeinde Thalwil publishes spring 59 % / lake 41 % for both "
                         "zones, which contradicts its own zone description, so it is not used.")

F["CH0153"] = dict(found_category="Surface water", confidence="high",
                   evidence="Wasserversorgung Hombrechtikon / Feldbach, “Herkunft des Trinkwassers”: “20% des "
                            "Trinkwassers stammen aus Quellen des Goldingertals, 15% aus Grundwasservorkommen bei "
                            "Ottikon, 65% aus dem Zürichsee.”",
                   source_name="trinkwasser.ch (SVGW)",
                   source_url="https://trinkwasser.ch/de/versorger/662/wasserversorgung-hombrechtikon-feldbach",
                   year=2025,
                   notes="Region-wide trinkwasser.ch reading published by the Wasserversorgung Hombrechtikon / "
                         "Feldbach. Explicit shares: 65 % lake water, so Surface water; both zones publish the same "
                         "split. Resolves the earlier `needs check` row (GWVZO lake-water option only). water body: "
                         "Zürichsee.")

# Municipalities checked but with no usable source statement (top of the file + time box).
NEEDS = {
    "CH0062": ("GVG (Gruppenwasserversorgung Vororte und Glattal) names Kloten in its “Gruppe Kloten”, but the "
               "GVG page states no source kind; the city/utility pages could not be loaded during the search.",
               "https://www.gruppenwasser-gvg.ch/", "GVG"),
    "CH0155": ("Männedorf operates both the Goldinger spring water and a lake-water works (“Seewasserwerk … "
               "Aufbereitung vom Zürichseewasser bis zum Trinkwasser”), so both kinds are used, but the page with "
               "the composition (“Versorgungsplan”) could not be loaded.",
               "https://www.maennedorf.ch/wasserversorgung", "Gemeinde Männedorf"),
    "CH0250": ("Urdorf's works department names “Grundwasserpumpwerke und Reservoire” that it operates and "
               "supervises, but the page does not say that groundwater is the delivered source (abstraction is "
               "not supply).",
               "https://www.urdorf.ch/abteilungen/17744", "Gemeinde Urdorf"),
    "CH0120": ("Wald is a shareholder of GWVZO with a lake-water option of 2,500 m3/day (5.13 % of the options), "
               "but the rest of its supply and any shares are not stated.",
               "https://gwvzo.ch/gwvzo/verteilgebiet/", "GWVZO"),
    "CH0193": ("Fällanden is named in GVG's “Gruppe Oberes Glattal”, but GVG states no source kind and the "
               "municipal page had no source statement.",
               "https://www.gruppenwasser-gvg.ch/", "GVG"),
}
for lid, (ev, url, src) in NEEDS.items():
    F[lid] = dict(status="needs check", evidence=ev, source_name=src, source_url=url, year="undated",
                  notes="A supply link is named but the source kind/share is not stated; no category assigned.")

NOT_REACHED = {  # top-20 checks that did not load / found nothing
    "CH0161": "Zollikon municipal site timed out during the search (no page opened); not searched (time box).",
    "CH0136": "Langnau am Albis: only the works contact page was reachable; no source statement; not searched "
              "(time box).",
    "CH0227": "Seuzach municipal site timed out during the search; not searched (time box).",
}

COLS = ["country", "lau_id", "municipality", "population", "current_category", "current_value_type",
        "found_category", "confidence", "evidence", "source_name", "source_url", "year", "status", "notes",
        "water_body", "water_body_lat", "water_body_lon"]


def trinkwasser_rows():
    """One row per municipality from data/search/CH_ZH/trinkwasser_zh.csv (see the module docstring)."""
    t = pd.read_csv(BASE / "trinkwasser_zh.csv", dtype=str).fillna("")
    return t.set_index("lau_id")


def main():
    m = pd.read_csv(BASE / "municipalities.csv", dtype={"lau_id": str})
    old = pd.read_csv(ROOT / "data/places_ch_communes.csv", dtype=str).fillna("")
    old = old.set_index("lau_id")
    tw = trinkwasser_rows()
    rows = []
    for _, r in m.iterrows():
        lid, name, pop = r["lau_id"], r["name"], int(r["population"])
        row = dict(country="CH", lau_id=lid, municipality=name, population=pop,
                   current_category="", current_value_type="", found_category="", confidence="",
                   evidence="", source_name="", source_url="", year="", status="", notes="",
                   water_body="", water_body_lat="", water_body_lon="")
        if lid in old.index:   # the value the existing pipeline already carries
            row.update(current_category=old.loc[lid, "category"],
                       current_value_type=old.loc[lid, "value_type"])
        if r["is_lake_area"]:
            row.update(status="no source found",
                       notes="LAU lake area (not a political municipality); no drinking-water supply of its own.")
        elif lid in F:
            f = F[lid]
            row.update(found_category=f.get("found_category", ""), confidence=f.get("confidence", ""),
                       evidence=f["evidence"], source_name=f["source_name"], source_url=f["source_url"],
                       year=f["year"], status=f.get("status", "found"), notes=f.get("notes", ""))
        elif lid in tw.index:   # the trinkwasser.ch pass (data/search/CH_ZH/trinkwasser_zh.csv)
            t = tw.loc[lid]
            row.update(found_category=t["found_category"], confidence=t["confidence"],
                       evidence=t["evidence"], source_name=t["source_name"], source_url=t["source_url"],
                       year=t["year"], status="found", notes=t["notes"],
                       water_body=t.get("water_body", ""))
        elif lid in old.index:
            row.update(status="no source found",
                       notes=("Not re-researched: already has an original trinkwasser.ch value in "
                              "data/places_ch_communes.csv (see current_category/current_value_type). The supplier "
                              "URL recorded there now returns 404, so no URL is repeated here."))
        else:
            row.update(status="no source found",
                       notes=NOT_REACHED.get(lid, "not searched (time box)"))
        rows.append(row)
    out = pd.DataFrame(rows, columns=COLS)
    out.to_csv(OUT, index=False)
    print(f"{len(out)} rows -> {OUT}")
    print(out.status.value_counts().to_string())
    print(out[out.status == "found"].found_category.value_counts().to_string())
    found = out[out.status == "found"]
    print(f"sourced population in this file: {found.population.sum():,} / {out.population.sum():,} "
          f"({found.population.sum() / out.population.sum():.0%})")


if __name__ == "__main__":
    main()
