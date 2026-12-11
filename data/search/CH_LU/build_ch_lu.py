#!/usr/bin/env python3
"""Build data/search/CH_LU.csv (Kanton Luzern, CH-LU).

Run from anywhere:  python3 data/search/CH_LU/build_ch_lu.py

Inputs
  - data/search/CH_LU/municipalities.csv   (spatial join, build_municipalities.py)
  - data/places_ch_communes.csv            (existing trinkwasser.ch values, not re-researched)

Rules applied (CONTRIBUTING.md / BRIEF.md):
  - every `found` row has an opened URL and a quote;
  - spring water counts as groundwater; a kind above 50 % wins;
  - utility-level rows carry confidence low/medium and "utility-level" in notes;
  - the 30 municipalities that already have a trinkwasser.ch value are not re-researched:
    current_category/current_value_type record that value and the row stays out of the
    merge (status `no source found`, explained in notes).
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
SEARCH = BASE.parent
ROOT = SEARCH.parent.parent
OUT = SEARCH / "CH_LU.csv"

# --- findings -------------------------------------------------------------------------
# key = LAU_ID; value = dict with found_category/status, confidence, evidence, source_name,
# source_url, year, notes.
F = {}

TW = "trinkwasser.ch (SVGW) — aquaregio ag, supply area {}"
TW_NOTE = ("The utility publishes its 2026 reading on trinkwasser.ch and buys all of its water from the "
           "regional supplier aquaregio ag (aquaregio.ch: 'Die aquaregio AG ist ein regionaler Primärversorger, "
           "der seine Verbundgemeinden mit Trink- und Brauchwasser versorgt'). ")

F["CH1103"] = dict(  # Sursee
    found_category="Groundwater", confidence="high",
    evidence="Wasserversorgung Sursee on trinkwasser.ch: “Im Jahr 2026 hat die Wasserversorgung Sursee Ihr "
             "Wasser zu 95 % aus den Grundwasserpumpwerken Zellguet, Zellfeld und Hofstetterfeld bezogen. Rund "
             "5 % stammten aus Quellen im Tannberg.” (95 % from groundwater pump works, about 5 % from springs.)",
    source_name=TW.format("Sursee"),
    source_url="https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3793/sursee", year="2026",
    notes=TW_NOTE + "Groundwater and springs are both groundwater, 100 % together.")
F["CH1099"] = dict(  # Schenkon
    found_category="Groundwater", confidence="high",
    evidence="Wasserversorgung Schenkon on trinkwasser.ch: “Im Jahr 2026 hat die Wasserversorgung Schenkon Ihr "
             "Wasser zu 95 % aus den Grundwasserpumpwerken Zellguet, Zellfeld und Hofstetterfeld bezogen. Rund "
             "5 % stammten aus Quellen im Tannberg.”",
    source_name=TW.format("Schenkon"),
    source_url="https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3794/schenkon", year="2026",
    notes=TW_NOTE + "Groundwater and springs are both groundwater, 100 % together.")
F["CH1095"] = dict(  # Oberkirch
    found_category="Groundwater", confidence="high",
    evidence="Wasserversorgung Oberkirch on trinkwasser.ch: “Im Jahr 2026 hat die Wasserversorgung Oberkirch Ihr "
             "Wasser zu 76% von der Wasserversorgung Emmen (Grundwasser) und 7% von der Wasserversorgung Sursee "
             "(Grundwasser) bezogen. Rund 17% stammten aus Quellen in Oberkirch.”",
    source_name=TW.format("Oberkirch"),
    source_url="https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3795/oberkirch", year="2026",
    notes=TW_NOTE + "76 % + 7 % groundwater and 17 % springs: 100 % groundwater.")
F["CH1094"] = dict(  # Nottwil
    found_category="Groundwater", confidence="high",
    evidence="Wasserversorgung Nottwil on trinkwasser.ch, two pressure zones: “Im Jahr 2026 hat die "
             "Wasserversorgung Nottwil Ihr Wasser für die Hochzone zu 33% von der Wasserversorgung Emmen "
             "(Grundwasser) und 67% von Grundwasserpumpwerken aus Nottwil bezogen.” and for the low zone “zu 99% "
             "von der Wasserversorgung Emmen (Grundwasser) … Rund 1% stammten aus Quellen in Nottwil.”",
    source_name=TW.format("Nottwil (Hochzone and Tiefzone)"),
    source_url="https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3796/nottwil-hochzone", year="2026",
    notes=TW_NOTE + "Both zones are groundwater plus springs (springs count as groundwater). Second zone: "
                    "https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3797/nottwil-tiefzone")
F["CH1088"] = dict(  # Hildisrieden
    found_category="Groundwater", confidence="medium",
    evidence="Wasserversorgung Hildisrieden on trinkwasser.ch: “Im Jahr 2026 hat die Wasserversorgung "
             "Hildisrieden Ihr Wasser zu 52% von der Wasserversorgung Neudorf (Grundwasser) und 48% von der "
             "Wasserversorgung Sempach (aufbereitetes Seewasser) bezogen.”",
    source_name=TW.format("Hildisrieden"),
    source_url="https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3824/hildisrieden", year="2026",
    notes=TW_NOTE + "Groundwater 52 %, treated lake water 48 %: a narrow majority, hence medium confidence.")
F["CH1102"] = dict(  # Sempach
    found_category="Surface water", confidence="high",
    evidence="Wasserversorgung Sempach on trinkwasser.ch: “Seit der Gründung des Trinkwasserverbunds aquaregio "
             "ag bezieht die Wasserversorgung Sempach das Trink- und Brauchwasser vollumfänglich von diesem "
             "Verbund und bestehet aus 100 % aufbereitetem Seewasser.”",
    source_name=TW.format("Sempach"),
    source_url="https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3822/sempach", year="2026",
    notes=TW_NOTE + "The page says 'Seewasser' (lake water) without naming the lake; water_body left blank "
                    "because the source does not name it.")
F["CH1084"] = dict(  # Eich
    found_category="Surface water", confidence="high",
    evidence="Wasserversorgung Eich on trinkwasser.ch: “Seit der Gründung des Trinkwasserverbunds aquaregio ag "
             "bezieht die Wasserversorgung Eich das Trink- und Brauchwasser vollumfänglich von diesem Verbund "
             "und bestehet aus 100 % aufbereitetem Seewasser.”",
    source_name=TW.format("Eich"),
    source_url="https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3823/eich", year="2026",
    notes=TW_NOTE + "Lake water, but the page does not name the lake; water_body left blank.")

F["CH1052"] = dict(  # Buchrain
    found_category="Groundwater", confidence="high",
    evidence="Wasserversorgung Buchrain Genossenschaft, “Unser Wasser”: “Wir beziehen das Trinkwasser über 5 "
             "Messschächte von der Wasserversorgung Ebikon. Diese gewinnt es aus dem Grundwasser im Schiltwald "
             "auf dem Gemeindegebiet Buchrain.” (The water comes from Ebikon's works, which draw groundwater in "
             "the Schiltwald.)",
    source_name="Wasserversorgung Buchrain Genossenschaft (WVBG) — Unser Wasser",
    source_url="https://www.wasser-buchrain.ch/unser-wasser", year="2026",
    notes="Own utility; the same page publishes the 2026 drinking-water quality values (7,000 people supplied).")
F["CH1053"] = dict(  # Dierikon
    found_category="Groundwater", confidence="low",
    evidence="trinkwasser.ch supply area of Gemeinde Ebikon, “Einzugsgebiet: Adligenswil, Buchrain, Dierikon, "
             "Ebikon” (PLZ 6030, 6033, 6036): the utility reports “Grundwasser (100%)”.",
    source_name="trinkwasser.ch (SVGW) — Gemeinde Ebikon, supply area Adligenswil/Buchrain/Dierikon/Ebikon",
    source_url="https://trinkwasser.ch/de/versorger/1083/gemeinde-ebikon/624/adligenswil-buchrain-dierikon-ebikon",
    year="2026",
    notes="utility-level: the area (and its postcode list) covers Dierikon, which has no own supply statement; "
          "the municipality may also have local sources, which the page does not describe.")
F["CH1033"] = dict(  # Inwil
    found_category="Groundwater", confidence="low",
    evidence="Gemeinde Inwil, “Informationen zum Trinkwasser – Wasserversorgungsgenossenschaft Inwil.Dorf”: "
             "“Das Trinkwasser der WVG INWIL.DORF wird aus dem Grundwasserstrom im Gebiet Schiltwald "
             "gewonnen.” (The Inwil-Dorf cooperative draws its water from the Schiltwald groundwater body.)",
    source_name="Wasserversorgungsgenossenschaft Inwil-Dorf (Gemeinde Inwil)",
    source_url="https://www.inwil.ch/Portrait/Wasserversorgung", year="2025",
    notes="utility-level: covers the Inwil-Dorf cooperative; the page also lists a second cooperative "
          "(Wasserversorgungsgenossenschaft Reussboden) for another part of the municipality, whose origin is "
          "not stated.")
F["CH1128"] = dict(  # Ettiswil
    found_category="Groundwater", confidence="high",
    evidence="Gemeinde Ettiswil, Wasserversorgung Ettiswil: “Zusammensetzung Trinkwasser: 85% Grundwasser | "
             "15% Quellwasser” (composition of the drinking water: 85 % groundwater, 15 % spring water).",
    source_name="Wasserversorgung Ettiswil (Gemeinde Ettiswil)",
    source_url="https://ettiswil.ch/infrastruktur-sicherheit/wasserversorgung-ettiswil/", year="2026",
    notes="Own utility; spring water counts as groundwater, so 100 % groundwater.")
F["CH1004"] = dict(  # Flühli
    found_category="Groundwater", confidence="low",
    evidence="Wasserversorgung Flühli-Dorf, “Information über die Qualität des Trinkwassers”: “Die "
             "Wasserversorgung Flühl-Dorf bezieht das Wasser ausschliesslich aus eigenen Quellen von den "
             "Gebieten Schlund, Schwändili und Seuschachen.” (Water comes exclusively from its own springs.)",
    source_name="Wasserversorgung Flühli-Dorf (Gemeinde Flühli)",
    source_url="https://fluehli.ch/files/Files/Dokumente/Merkblatt_Wasserversorgung_Fluehli-Dorf_Information_Qualitaet.pdf",
    year="2024",
    notes="utility-level: covers the Flühli-Dorf supply; the Sörenberg cooperative (WV Sörenberg) supplies the "
          "other part of the municipality and its notice names no origin. See also "
          "https://fluehli.ch/politik-verwaltung/abteilung/wasserversorgung/ (page lists both utilities).")
F["CH1151"] = dict(  # Willisau
    found_category="Groundwater", confidence="high",
    evidence="Stadt Willisau, “Information zum Trinkwasser in Willisau” (2026): “Wasserverhältnis: Quellenwasser "
             "ca. 15 %, Grundwasser ca. 85 %” (water mix: about 15 % spring water, about 85 % groundwater).",
    source_name="Stadt Willisau — Information zum Trinkwasser 2026",
    source_url="https://willisau.ch/files/Files/Bilder/Inhalt/Leben_Wohnen/Wasserversorgung/Information_zum_Trinkwasser_in_Willisau_Homepageversion_2026.pdf",
    year="2026",
    notes="The municipality's annual drinking-water notice (sample of 19 October 2026); spring water counts as "
          "groundwater.")

# --- needs check ----------------------------------------------------------------------
F["CH1059"] = dict(  # Kriens
    status="needs check",
    evidence="Stadt Kriens, “Wissenswertes zum Wasser in Kriens”: “Das Trinkwasser stammt zu rund 40% aus "
             "Quellwasser der Rodel-, Schwand- und Stampfeliquellen und 60% von der ewl Luzern, das sich aus "
             "Quellwasser vom Pilatus, Grundwasser vom Tal der Kleinen Emme sowie aus dem Vierwaldstättersee "
             "zusammensetzt.” The 60 % bought from ewl is a spring/groundwater/lake mix whose shares are not "
             "given, so no kind can be shown above 50 %.",
    source_name="Stadt Kriens — Wasserinformationen",
    source_url="https://www.stadt-kriens.ch/stadtbuero/dienstleistungen/wasserinformation--trinkwasserqulitaet--wasserhaerte.page/660",
    year="undated", notes="Own springs 40 %, ewl Luzern 60 % (mixed); needs ewl's own split.")
F["CH1081"] = dict(  # Beromünster
    status="needs check",
    evidence="aquaregio ag publishes one supply area per Ortsteil on trinkwasser.ch: Beromünster “zu 24% von "
             "der Wasserversorgung Neudorf (Grundwasser), 23% von der Wasserversorgung Sempach (aufbereitetes "
             "Seewasser), 34% Quellwasserpumpwerk Beromünster und 19% Grundwasserpumpwerk Beromünster”; Gunzwil "
             "“100 % aufbereitetem Seewasser”; Neudorf “100% von Grundwasserpumpwerken aus Neudorf”; "
             "Schwarzenbach “100% von der Wasserversorgung Mosen”. No population or volume weights are given for "
             "the four parts, so the municipality's overall majority cannot be shown.",
    source_name="trinkwasser.ch (SVGW) — aquaregio ag, supply areas of Beromünster",
    source_url="https://trinkwasser.ch/de/versorger/809/aquaregio-ag/3827/beromuenster", year="2026",
    notes="utility-level: four zones with very different origins (Gunzwil 100 % lake water, Neudorf 100 % "
          "groundwater, Schwarzenbach from Mosen, town 77 % groundwater); weights unknown. Other areas: "
          "…/3828/gunzwil, …/3826/neudorf, …/3829/schwarzenbach")
F["CH1040"] = dict(  # Rothenburg
    status="needs check",
    evidence="Korporation Rothenburg on trinkwasser.ch: the residential/trade/industrial zone reports “Grundwasser "
             "(100%)”, the agricultural zone reports “Quellwasser (25%) / Grundwasser (25%) / Seewasser (25%) / "
             "Zugekauft (50%)”. The share of the population in each zone is not published, so the municipality as "
             "a whole cannot be typed.",
    source_name="trinkwasser.ch (SVGW) — Korporation Rothenburg, supply areas",
    source_url="https://trinkwasser.ch/de/versorger/665/korporation-rothenburg/3524/rothenburg-wohngebiet-gewerbe-und-industriegebiet",
    year="2026",
    notes="Two zones; the village zone is groundwater, the agricultural zone is mixed with 50 % bought-in water "
          "of unknown origin. Agricultural zone: https://trinkwasser.ch/de/versorger/665/korporation-rothenburg/3523/rothenburg-landwirtschaftszone")
F["CH1051"] = dict(  # Adligenswil
    status="needs check",
    evidence="Two statements disagree: Genossenschaft Wasserversorgung Adligenswil reports on trinkwasser.ch "
             "“Quellwasser (20%) / Grundwasser (40%) / Seewasser (40%)” (plus a 99 % bought-in entry), while "
             "Gemeinde Ebikon's area “Adligenswil, Buchrain, Dierikon, Ebikon” reports “Grundwasser (100%)”. "
             "Neither says how much of the village each utility supplies.",
    source_name="trinkwasser.ch (SVGW) — Genossenschaft Wasserversorgung Adligenswil",
    source_url="https://trinkwasser.ch/de/versorger/753/genossenschaft-wasserversorgung-adligenswil/3970/adligenswil",
    year="2026", notes="Own cooperative (20/40/40, internally inconsistent bought-in value) and Ebikon's "
                       "100 % groundwater area; no shares for the municipality as a whole.")
F["CH1140"] = dict(  # Reiden
    status="needs check",
    evidence="Gemeinde Reiden publishes the annual “Trinkwasserqualität Langnau-Richenthal 2026”: it gives the "
             "sample points (“Wasserentnahme: Brunnen Schulhaus” for Langnau, “Hafner, Reckenberg” for "
             "Richenthal) and the chemical values, but names no kind of water and no share.",
    source_name="Gemeinde Reiden — Trinkwasserqualität Langnau-Richenthal 2026",
    source_url="https://www.reiden.ch/public/upload/assets/7016/Trinkwasserqualit%C3%A4t%20Langnau-Richenthal%202026.pdf",
    year="2026", notes="Quality sheet only; the third Ortsteil (Reiden) is not covered by this sheet.")

# --- rows that are already in data/places_ch_communes.csv (trinkwasser.ch) --------------
EXISTING_NOTE = ("Not re-researched: already has an original trinkwasser.ch value in data/places_ch_communes.csv "
                 "(see current_category/current_value_type).")

LAKE_IDS = {"CH9157", "CH9163", "CH9173", "CH9176", "CH9180"}


def main():
    m = pd.read_csv(BASE / "municipalities.csv", dtype={"lau_id": str})
    old = pd.read_csv(ROOT / "data" / "places_ch_communes.csv", dtype=str)
    old = old[old["country"] == "CH"]
    old = old.set_index("lau_id")

    rows = []
    for r in m.itertuples():
        row = dict(country="CH", lau_id=r.lau_id, municipality=r.name, population=int(r.population),
                   current_category="", current_value_type="", found_category="", confidence="",
                   evidence="", source_name="", source_url="", year="", status="no source found",
                   notes="", water_body="", water_body_lat="", water_body_lon="")
        if r.lau_id in LAKE_IDS or r.is_lake_area == 1:
            row["notes"] = ("Lake LAU unit (no political municipality, population 0); kept so the file covers the "
                            "LAU list exactly.")
        elif r.lau_id in old.index:
            o = old.loc[r.lau_id]
            row["current_category"] = o["category"]
            row["current_value_type"] = o["value_type"]
            row["notes"] = EXISTING_NOTE
        elif r.lau_id in F:
            f = F[r.lau_id]
            row["status"] = f.get("status", "found")
            row["found_category"] = f.get("found_category", "")
            row["confidence"] = f.get("confidence", "")
            row["evidence"] = f["evidence"]
            row["source_name"] = f["source_name"]
            row["source_url"] = f["source_url"]
            row["year"] = f["year"]
            row["notes"] = f["notes"]
        else:
            row["notes"] = "not searched (time box)"
        rows.append(row)

    out = pd.DataFrame(rows)
    cols = ["country", "lau_id", "municipality", "population", "current_category", "current_value_type",
            "found_category", "confidence", "evidence", "source_name", "source_url", "year", "status", "notes",
            "water_body", "water_body_lat", "water_body_lon"]
    out = out[cols]
    out.to_csv(OUT, index=False)
    print(out["status"].value_counts().to_string())
    print("rows:", len(out), "| found:", (out.status == "found").sum())
    print("found population:", out.loc[out.status == "found", "population"].sum(),
          "of", out.population.sum())


if __name__ == "__main__":
    main()
