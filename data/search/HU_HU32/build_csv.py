#!/usr/bin/env python3
"""Write data/search/HU_HU32.csv (Észak-Alföld, NUTS HU32) from the sources below.

Inputs (not committed, download them yourself):
  * VGT3 2-1-b "Felszín alatti ivóvízbázisok" (register of groundwater drinking-water bases)
    https://vizeink.hu/wp-content/uploads/2022/10/VGT3/mellekletek/2_1_melleklet_ivovizbazisok.xlsx
    -> the operating base of each settlement and its water-type code
       (P = parti szűrés / bank filtration, R = rétegvíz, T = talajvíz, K = karszt, E = egyéb hasadékos)
  * VGT3 2-1-a "Felszíni ivóvízbázisok" (same workbook) -> the surface-water bases at Szolnok and
    Balmazújváros.
  * Nyírségvíz Zrt. — "Ellátott települések" (92 settlements with drinking-water service) and
    "Ivóvíz-szolgáltatás" ("a helyben kitermelt vízből (rétegvíz)")
    https://nyirsegviz.hu/ellatott-telepulesek , https://nyirsegviz.hu/ivoviz-szolgaltatas
  * TRV Zrt. — "Szolnoki Felszíni Vízmű" page (names the 7 further settlements the surface-water
    plant supplies)
    https://trvzrt.hu/szolnoki-felszini-vizmu/ (read in the Wayback copy: the live site answers 403)

Run:  python data/search/HU_HU32/build_csv.py [path/to/2_1_melleklet_ivovizbazisok.xlsx]
"""
import re
import sys

import pandas as pd

XLSX = sys.argv[1] if len(sys.argv) > 1 else "/tmp/opencode/vgt3_ivovizbazisok.xlsx"
HERE = "data/search/HU_HU32"
OUT = "data/search/HU_HU32.csv"

VGT3_URL = ("https://vizeink.hu/wp-content/uploads/2022/10/VGT3/mellekletek/"
            "2_1_melleklet_ivovizbazisok.xlsx")
VGT3_NAME = "VGT3 (3rd river basin management plan), Annex 2-1/b groundwater drinking-water bases"
VGT3_A_NAME = "VGT3 (3rd river basin management plan), Annex 2-1/a surface-water drinking-water bases"
NYV_URL = "https://nyirsegviz.hu/ellattott-telepulesek"  # see NYV_LIST_URL below
NYV_LIST_URL = "https://nyirsegviz.hu/ellatott-telepulesek"
NYV_SRC_URL = "https://nyirsegviz.hu/ivoviz-szolgaltatas"
TRV_URL = "https://trvzrt.hu/szolnoki-felszini-vizmu/"

TYPE_EN = {
    "P": "parti szűrés / bank filtration",
    "R": "rétegvíz / confined (deep) groundwater",
    "T": "talajvíz / shallow groundwater",
    "K": "karsztvíz / karst water",
    "E": "egyéb, hasadékos / other fissured rock",
}
TYPE_CAT = {"P": "Bank filtration", "R": "Groundwater", "T": "Groundwater",
            "K": "Groundwater", "E": "Groundwater"}

# --- Nyírségvíz Zrt.: the 91 settlements of its drinking-water service area that are LAU units
# (the table on https://nyirsegviz.hu/ellatott-telepulesek lists 92 lines; "Nyíregyháza - Oros" is
# a city part of Nyíregyháza, not a separate LAU unit).
NYV_SERVED = set("""Ajak Anarcs Apagy Balkány Balsa Bátorliget Berkesz Besenyőd Beszterec Biri
Bököny Buj Csenger Demecser Döge Dombrád Encsencs Érpatak Fényeslitke Gávavencsellő Gégény
Geszteréd Gyulaháza Hodász Ibrány Jármi Kállósemjén Kálmánháza Kántorjánosi Kék Kékcse Kemecse
Kisvárda Kótaj Levelek Lövőpetri Magy Mátészalka Nagycserkesz Nagyhalász Nagykálló Napkor
Nyírbátor Nyírbéltek Nyírbogdány Nyírcsaholy Nyírcsászári Nyírderzs Nyíregyháza Nyírgyulaj
Nyíribrony Nyírkáta Nyírlövő Nyírmeggyes Nyírpazony Nyírpilis Nyírtass Nyírtelek Nyírtét
Nyírtura Nyírvasvári Ófehértó Ömböly Ópályi Pap Paszab Pátroha Penészlek Piricse Rakamaz
Ramocsaháza Rétközberencs Sényő Szabolcs Szabolcsbáka Szabolcsveresmart Székely Terem Timár
Tiszabercel Tiszadada Tiszadob Tiszaeszlár Tiszakanyár Tiszalök Tiszanagyfalu Tiszarád
Tiszatelek Újdombrád Újfehértó Vasmegyer""".split())

NYV_QUOTE = ("A társaság munkavállalói a természet értékeire építve, korszerű technológiákkal és "
             "folyamatos fejlesztésekkel biztosítják, hogy a helyben kitermelt vízből (rétegvíz) "
             "kifogástalan minőségű, egészséges ivóvíz váljon.")
NYV_QUOTE_EN = ("the company ensures that 'the water produced locally (rétegvíz / confined deep "
                "groundwater) becomes drinking water of faultless quality'")

# --- TRV Zrt., Szolnoki Felszíni Vízmű: the settlements the surface-water plant supplies
TRV_SERVED = ["Szolnok", "Tószeg", "Zagyvarékas", "Újszász", "Szászberek", "Rákóczifalva",
              "Rákócziújfalu", "Szajol"]
TRV_QUOTE = ("A Szolnoki Felszíni Vízmű jelenleg Szolnokot és további 7 települést (Tószeg, "
             "Zagyvarékas, Újszász, Szászberek, Rákóczifalva, Rákócziújfalu, Szajol) lát el "
             "ivóvízzel, az összes fogyasztási hely meghaladja a 45 ezret.")

# --- settlements that have no operating base of their own but whose water comes from a base whose
# own name lists them (the register files the base under the first settlement).
BASE_NAME_LINK = {
    "Balkány": "Szakoly",
    "Esztár": "Pocsaj",
    "Furta": "Zsáka",
    "Gávavencsellő": "Nyírtelek",
    "Magosliget": "Uszka",
    "Nyíregyháza": "Ibrány",          # 4 bases: Ibrány, Kótaj, Nyírtelek, Paszab
    "Panyola": "Kérsemjén",
    "Szerep": "Sárrétudvari",
    "Tiszagyulaháza": "Újtikos",
}

# --- settlements with an operating base but no water-type code at all, where no other source
# names the kind: needs check.
NO_TYPE = {"Jászkisér", "Nagykörű", "Tiszasüly"}

# --- pages opened on 2026-12-10 that say nothing about the source kind
CHECKED = {
    "Hajdúhadház": (
        "https://www.hajduhadhaz.hu/",
        "Hajdúhadház Város website",
        "the register lists the town's own base as 'Hajdúhadház, Hajdúhadház-Fényes telep vm.' "
        "with the status 'üzemen kívül leállóban' (shut down), so the town is supplied from "
        "another works, and no page found says which one or what kind of water it produces"),
    "Kunszentmárton": (
        "https://kunszentmarton.hu/",
        "Kunszentmárton Város website",
        "the register lists both of the town's own bases as 'tartalék' (reserve) — the "
        "'Tiszazugi Regionális Vízellátó Rendszer' bases — so the town is supplied from the "
        "regional system, and neither the register nor the town's website says what share of it "
        "the reserve bases would cover"),
}


def main():
    m = pd.read_csv(f"{HERE}/municipalities.csv", dtype={"LAU_ID": str})

    b = pd.read_excel(XLSX, sheet_name="2-1-b FAV vízbázisok", header=1)
    b.columns = [c.strip() for c in b.columns]
    b["type"] = b["Vízbázis típuskódja"].astype(str).str.split().str[0]
    b["prod"] = pd.to_numeric(b["Vízbázis védendő termelése (m3/nap)"], errors="coerce")
    op = b[b["Vízbázis státusza"].astype(str).str.startswith("üzemelő", na=False)]
    dead = b[~b["Vízbázis státusza"].astype(str).str.startswith("üzemelő", na=False)]

    rows = []
    a_sheet = pd.read_excel(XLSX, sheet_name="2-1-a FEV vízbázisok", header=1)
    a_sheet.columns = [c.strip() for c in a_sheet.columns]

    for _, r in m.iterrows():
        name, lau, pop = r.LAU_NAME, r.LAU_ID, int(r.POP_2021)
        row = dict(country="HU", lau_id=lau, municipality=name, population=pop,
                   current_category="", current_value_type="", found_category="",
                   confidence="", evidence="", source_name="", source_url="",
                   year="", status="no source found", notes="",
                   water_body="", water_body_lat="", water_body_lon="")
        own = op[op["Település"] == name]
        typed = own[own["type"].isin(TYPE_CAT)]

        if name in TRV_SERVED:
            row.update(
                found_category="Surface water", confidence="medium", status="found",
                evidence=("TRV Zrt.'s page for the Szolnoki Felszíni Vízmű (the surface-water "
                          "works of Szolnok) states: '" + TRV_QUOTE + "' — the Szolnoki "
                          "Surface-water Works currently supplies Szolnok and seven further "
                          "settlements (Tószeg, Zagyvarékas, Újszász, Szászberek, Rákóczifalva, "
                          "Rákócziújfalu, Szajol) with drinking water, more than 45,000 "
                          "consumption points. The same page describes the works: the Tisa "
                          "intake ('mederpilléres vízkivételi mű') and, built after the 2000 "
                          "cyanide pollution, 'az Alcsi-Holt-Tiszán egy új vízkivételi mű' "
                          "(a new intake on the Alcsi-Holt-Tisza)."),
                source_name="TRV Zrt. (Tiszamenti Regionális Vízművek)", source_url=TRV_URL,
                year="undated", water_body="Tisza (Szolnok); Alcsi-Holt-Tisza",
                notes=("settlement-level: the operator names the settlement as supplied by its "
                       "surface-water works. The VGT3 register lists only small local "
                       "groundwater bases here (public taps / one small works), which the "
                       "surface-water plant's 45,000+ consumption points far outweigh. Read in "
                       "the Wayback Machine copy (2025-11-14); the live site answers HTTP 403 "
                       "to automated requests. No coordinates published."))
        elif name == "Debrecen":
            row.update(
                found_category="Groundwater", confidence="high", status="found",
                evidence=("Debreceni Vízmű Zrt. states for the town's own network: 'Debrecennek "
                          "az Alföld jelentős területére jellemzően rétegvíz bázisra alapul a "
                          "vízellátása' (Debrecen's supply is based on a confined-groundwater "
                          "base, as is typical of a large part of the Great Plain) and 'A három "
                          "telepen átlagosan 26.000 m3 vizet emelünk ki naponta a kutakból, a "
                          "KFCS Felszínivíz Tisztítóműtől 11.000 m3-t veszünk át naponta' — "
                          "26,000 m3/day is lifted from the wells and 11,000 m3/day is taken "
                          "over from the Keleti-főcsatorna surface-water plant, so about 70% of "
                          "the town's water is confined groundwater."),
                source_name="Debreceni Vízmű Zrt.",
                source_url="https://www.debreceni-vizmu.hu/szolgaltatasok/ivovizszolgaltatas",
                year="undated",
                notes=("settlement-level: the operator gives the daily volumes of Debrecen's "
                       "three waterworks; groundwater is above 50%, so the town is not Mixed. "
                       "Two of the three plants mix treated rétegvíz with water from the "
                       "Keleti-főcsatorna Felszínivíz Tisztítómű."))
        elif name == "Balmazújváros":
            ar = a_sheet[a_sheet["Település"] == name]
            row.update(
                status="needs check",
                evidence=("Two kinds are documented for Balmazújváros: the VGT3 surface-water "
                          "annex (2-1-a) lists the operating base '"
                          + str(ar["Vízbázis név"].iloc[0]) + "' on the Keleti-főcsatorna "
                          "(treatment category " + str(ar["Kezelési kategória"].iloc[0])
                          + "), while the groundwater annex (2-1-b) lists the town's own works "
                          "'Balmazújváros vm.' with water-type code R (rétegvíz) and protected "
                          "production 5,000 m3/day. Neither annex gives a share of the "
                          "delivered water."),
                source_name=VGT3_A_NAME, source_url=VGT3_URL, year="2022",
                notes=("Both a surface-water base (Keleti-főcsatorna, 48+340 fkm) and a 5,000 "
                       "m3/day confined-groundwater works are registered as operating; no "
                       "operator statement of the split found."))
        elif len(own) and len(typed) < len(own):
            # the settlement has at least one operating base without a water-type code
            parts = "; ".join(f"{t['Vízbázis név']} ({t['Vízbázis típuskódja']})"
                              for _, t in own.iterrows())
            if len(typed) == 0:
                ev = (f"The VGT3 register lists the operating base(s) of {name} — {parts} — "
                      f"with the type field '{own['Vízbázis típuskódja'].iloc[0]}', which "
                      f"carries only the capacity code (Q1/Q2/Q3) and no vízadó típusa, so "
                      f"the register does not say what kind of water the settlement uses.")
                nt = "Register row without a vízadó típusa code."
            else:
                ev = (f"The VGT3 register lists several operating bases at {name}: {parts}. "
                      f"At least one of them carries no vízadó típusa code, and the register "
                      f"gives protected production rather than delivered volume, so no kind "
                      f"can be shown to be above 50% of the settlement's supply.")
                nt = ("Mixed/uncoded intake types at the settlement; shares of delivered water "
                      "not published.")
            row.update(status="needs check", evidence=ev, source_name=VGT3_NAME,
                       source_url=VGT3_URL, year="2022", notes=nt)
        elif len(typed) and typed["type"].nunique() == 1:
            t = typed["type"].iloc[0]
            bases = "; ".join(typed["Vízbázis név"].astype(str).tolist()[:3])
            more = "" if len(typed) <= 3 else f" (+{len(typed) - 3} more)"
            prods = ", ".join(f"{p:,.0f}" for p in typed["prod"].dropna())
            row.update(
                found_category=TYPE_CAT[t], confidence="medium", status="found",
                evidence=(f"The VGT3 register of drinking-water bases lists {len(typed)} "
                          f"operating base{'s' if len(typed) > 1 else ''} for {name} — {bases}"
                          f"{more} — with water-type code {t} ({TYPE_EN[t]}); protected "
                          f"production of the base(s): {prods} m3/day. No base of another "
                          f"water type is listed as operating at the settlement."),
                source_name=VGT3_NAME, source_url=VGT3_URL, year="2022",
                notes=("region-wide: VGT3 2-1/b ivóvízbázisok; category read from the register's "
                       "vízadó típusa code; base-level register of the supply's wells, not "
                       "metered delivery."))
        elif len(typed) and set(typed["type"]) <= {"R", "T", "K", "E"}:
            parts = "; ".join(f"{t['Vízbázis név']} ({t['type']}, {t['prod']:,.0f} m3/day)"
                              for _, t in typed.iterrows())
            row.update(
                found_category="Groundwater", confidence="medium", status="found",
                evidence=(f"The VGT3 register lists bases of two groundwater kinds at {name}: "
                          f"{parts}. Every operating base at the settlement is a groundwater "
                          f"kind (rétegvíz / talajvíz / karszt / egyéb hasadékos), so no "
                          f"surface water is abstracted for the settlement's supply."),
                source_name=VGT3_NAME, source_url=VGT3_URL, year="2022",
                notes=("region-wide: VGT3 2-1/b ivóvízbázisok; both kinds are groundwater, so "
                       "the split between them does not change the category. Base-level "
                       "register, not metered delivery."))
        elif name in BASE_NAME_LINK:
            host = BASE_NAME_LINK[name]
            if name == "Nyíregyháza":
                src = op[op["Vízbázis név"].astype(str).str.contains(name, regex=False)]
                parts = "; ".join(f"{t['Vízbázis név']} ({t['type']}, {t['prod']:,.0f} m3/day)"
                                  for _, t in src.iterrows())
                row.update(
                    found_category="Groundwater", confidence="low", status="found",
                    evidence=(f"Nyíregyháza has no base of its own in the VGT3 register, but "
                              f"four operating bases elsewhere carry the town's name: {parts}. "
                              f"All four are type R (rétegvíz / confined deep groundwater). "
                              f"Nyírségvíz Zrt., which lists Nyíregyháza among the settlements "
                              f"of its drinking-water service area, states that the water is "
                              f"produced 'helyben kitermelt vízből (rétegvíz)' — from locally "
                              f"produced confined groundwater."),
                    source_name="Nyírségvíz Zrt.", source_url=NYV_SRC_URL, year="undated",
                    notes=("utility-level: the operator's service-area list and its own "
                           "statement about rétegvíz, plus the four register bases named after "
                           "the town; no metered split per settlement. Register rows: "
                           + VGT3_URL))
            else:
                src = op[(op["Település"] == host)
                         & op["Vízbázis név"].astype(str).str.contains(name, regex=False)]
                t = src["type"].iloc[0]
                prod = src["prod"].iloc[0]
                row.update(
                    found_category=TYPE_CAT[t], confidence="low", status="found",
                    evidence=(f"{name} has no base of its own in the VGT3 register, but the "
                              f"register lists an operating base at {host} whose own name "
                              f"includes {name} — '{src['Vízbázis név'].iloc[0]}' — with "
                              f"water-type code {t} ({TYPE_EN[t]}) and protected production "
                              f"{prod:,.0f} m3/day. No other base names {name}."),
                    source_name=VGT3_NAME, source_url=VGT3_URL, year="2022",
                    notes=(f"low confidence: the register files the base under {host} and gives "
                           f"no settlement-level delivery, but the base's own name lists "
                           f"{name}. Category from the register's vízadó típusa code."))
        elif name in NYV_SERVED:
            row.update(
                found_category="Groundwater", confidence="low", status="found",
                evidence=("Nyírségvíz Zrt. lists " + name + " among the settlements of its "
                          "drinking-water service area, and states on its Ivóvíz-szolgáltatás "
                          "page: '" + NYV_QUOTE + "' — " + NYV_QUOTE_EN + " (rétegvíz = "
                          "confined deep groundwater). The register lists no operating base of "
                          "the settlement's own."),
                source_name="Nyírségvíz Zrt.", source_url=NYV_SRC_URL, year="undated",
                notes=("utility-level: the operator's service-area list ("
                       + NYV_LIST_URL + ") and its own statement that the water is produced "
                       "from rétegvíz; no settlement-level share published."))
        elif name in CHECKED:
            url, what, note = CHECKED[name]
            row.update(
                source_name=what, source_url=url, year="2026",
                evidence=(f"No statement of the water's origin was found for {name}: " + note
                          + "."),
                notes="checked, nothing usable")
        else:
            row["notes"] = "not searched (time box)"

        rows.append(row)

    out = pd.DataFrame(rows)
    out.to_csv(OUT, index=False)
    print(f"wrote {OUT}: {len(out)} rows")
    print(out.status.value_counts().to_dict())
    print(out.found_category.value_counts().to_dict())
    print(out.confidence.value_counts().to_dict())
    print(f"sourced population: "
          f"{out.loc[out.status == 'found', 'population'].sum() / out.population.sum() * 100:.1f}%")


if __name__ == "__main__":
    main()
