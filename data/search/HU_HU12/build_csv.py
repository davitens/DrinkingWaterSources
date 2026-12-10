#!/usr/bin/env python3
"""Write data/search/HU_HU12.csv (Pest county, NUTS HU12) from the sources below.

Inputs (not committed, download them yourself):
  * VGT3 2-1/b "Felszín alatti ivóvízbázisok" (register of groundwater drinking-water bases)
    https://vizeink.hu/wp-content/uploads/2022/10/VGT3/mellekletek/2_1_melleklet_ivovizbazisok.xlsx
    -> the operating base of each settlement and its water-type code
       (P = parti szűrés / bank filtration, R = rétegvíz, T = talajvíz, K = karszt, E = egyéb hasadékos)
  * Fővárosi Vízművek service area + "Vízátadás esetében társaságunk mindig parti szűrésű vizet ad át"
    https://www.vizmuvek.hu/hu/tarsasagunk/tarsasagunk/szolgaltatasaink/szolgaltatasi-teruletunk
  * DMRV Zrt. vízbázis pages (Pap-sziget names the 16 settlements the right-bank network serves)
    https://www.dmrvzrt.hu/hu/pap-szigeti-vizbazis , https://www.dmrvzrt.hu/hu/vizbazis-vedelem
  * ÉDV Zrt.: "Dunaharaszti ... a Fővárosi Vízművektől átvett partiszűrésű vízzel"
    https://edv.hu/szolgaltatasaink/vizellatas

Run:  python data/search/HU_HU12/build_csv.py [path/to/2_1_melleklet_ivovizbazisok.xlsx]
"""
import sys

import pandas as pd

XLSX = sys.argv[1] if len(sys.argv) > 1 else "/tmp/opencode/vgt3_ivovizbazisok.xlsx"
HERE = "data/search/HU_HU12"
OUT = "data/search/HU_HU12.csv"

VGT3_URL = ("https://vizeink.hu/wp-content/uploads/2022/10/VGT3/mellekletek/"
            "2_1_melleklet_ivovizbazisok.xlsx")
FV_URL = ("https://www.vizmuvek.hu/hu/tarsasagunk/tarsasagunk/szolgaltatasaink/"
          "szolgaltatasi-teruletunk")
DMRV_PAP_URL = "https://www.dmrvzrt.hu/hu/pap-szigeti-vizbazis"
DMRV_PROT_URL = "https://www.dmrvzrt.hu/hu/vizbazis-vedelem"
EDV_URL = "https://edv.hu/szolgaltatasaink/vizellatas"

TYPE_EN = {
    "P": "parti szűrés / bank filtration",
    "R": "rétegvíz / confined (deep) groundwater",
    "T": "talajvíz / shallow groundwater",
    "K": "karsztvíz / karst water",
    "E": "egyéb, hasadékos / other fissured rock",
}
TYPE_CAT = {"P": "Bank filtration", "R": "Groundwater", "T": "Groundwater",
            "K": "Groundwater", "E": "Groundwater"}

# Municipalities where both the utility's and the municipality's pages were opened and
# nothing on the source kind was found.
CHECKED_NOTHING = {
    "Fót": ("Fót is listed in DMRV's service area (üzletszabályzat, Annex 32) and DMRV's Göd "
            "and Gödöllő base pages describe only protection zones, not the settlements "
            "served; the town's own site gives the supplier and the water tariff, not the "
            "origin.",
            "https://www.dmrvzrt.hu/hu/vizbazis-vedelem", "DMRV Duna Menti Regionális Vízmű Zrt."),
    "Veresegyház": ("Veresegyház is in DMRV's service area (üzletszabályzat, Annex 32); the "
                    "town's news and its environmental report name DMRV and the Gödöllő-area "
                    "supply system but give no source type.",
                    "https://www.dmrvzrt.hu/hu/vizbazis-vedelem", "DMRV Duna Menti Regionális Vízmű Zrt."),
    "Törökbálint": ("ÉTV Kft. serves the town and publishes network data and the amount of "
                    "water produced and taken over, but not the kind of water; ÉTV's own "
                    "Érd bases are rétegvíz and it also buys bank-filtered water, so the "
                    "town's mix cannot be read from the page.",
                    "https://www.erdivizmuvek.hu/ivoviz-szolgaltatas",
                    "Érd és Térsége Víziközmű Kft. (ÉTV)"),
}

# FV serves these Pest municipalities (its own service area; Budapest is not in this file).
FV_SERVED = ["Biatorbágy", "Budakeszi", "Budaörs", "Szigetszentmiklós",
             "Százhalombatta", "Tököl"]

# DMRV Duna Jobbparti regional network: settlements named on the Pap-sziget base page.
DMRV_SERVED = ["Pomáz", "Csobánka", "Pilisvörösvár", "Pilisszentkereszt",
               "Pilisszentlászló", "Budakalász", "Üröm", "Pilisszántó",
               "Pilisborosjenő", "Solymár", "Pilisszentiván", "Piliscsaba", "Tinnye"]


def main():
    m = pd.read_csv(f"{HERE}/municipalities.csv", dtype={"LAU_ID": str})

    b = pd.read_excel(XLSX, sheet_name="2-1-b FAV vízbázisok", header=1)
    b.columns = [c.strip() for c in b.columns]
    b["type"] = b["Vízbázis típuskódja"].astype(str).str.split().str[0]
    b["prod"] = pd.to_numeric(b["Vízbázis védendő termelése (m3/nap)"], errors="coerce")
    b = b[b["Település"].isin(set(m.LAU_NAME))]
    op = b[b["Vízbázis státusza"].str.startswith("üzemelő", na=False)]
    # settlements whose operating bases are not all of one kind are held back
    mixed = {n for n, d in op.groupby("Település") if d["type"].nunique() > 1}

    rows = []
    for _, r in m.iterrows():
        name, lau, pop = r.LAU_NAME, r.LAU_ID, int(r.POP_2021)
        row = dict(country="HU", lau_id=lau, municipality=name, population=pop,
                   current_category="", current_value_type="", found_category="",
                   confidence="", evidence="", source_name="", source_url="",
                   year="", status="no source found", notes="",
                   water_body="", water_body_lat="", water_body_lon="")

        own = op[op["Település"] == name]
        if (len(own) and name in DMRV_SERVED
                and own["type"].iloc[0] not in ("P",) and own["type"].iloc[0] in TYPE_CAT):
            t = own["type"].iloc[0]
            row.update(status="needs check", found_category="", confidence="",
                       evidence=(f"Two sources of different kinds are documented for {name}. "
                                 f"The VGT3 register lists its own operating base "
                                 f"'{own['Vízbázis név'].iloc[0]}' with water-type code {t} "
                                 f"({TYPE_EN[t]}), {own['prod'].iloc[0]:,.0f} m3/day; DMRV's "
                                 f"Pap-sziget page names {name} among the 16 settlements in "
                                 f"which the bank-filtered right-bank regional network "
                                 f"'részt vesz' (takes part). Neither source gives a share."),
                       source_name=("VGT3 2-1/b + DMRV Pap-sziget base page"),
                       source_url="https://www.dmrvzrt.hu/hu/pap-szigeti-vizbazis",
                       year="2022/undated",
                       notes=("Conflicting kinds: own karst base in the VGT3 register and "
                              "bank-filtered regional water from DMRV; shares not published. "
                              "VGT3 row: " + VGT3_URL))
        elif len(own) and name not in mixed and own["type"].iloc[0] not in TYPE_CAT:
            row.update(status="needs check",
                       evidence=(f"The VGT3 register lists the operating base "
                                 f"'{own['Vízbázis név'].iloc[0]}' at {name}, but its type "
                                 f"field reads '{own['Vízbázis típuskódja'].iloc[0]}' with no "
                                 f"water-type code (only the capacity code), so the source "
                                 f"kind is not given."),
                       source_name=("VGT3 (3rd river basin management plan), Annex 2-1/b "
                                    "groundwater drinking-water bases"),
                       source_url=VGT3_URL, year="2022",
                       notes="Register row without a vízadó típusa code.")
        elif len(own) and name not in mixed:
            t = own["type"].iloc[0]
            bases = "; ".join(own["Vízbázis név"].astype(str).tolist()[:3])
            more = "" if len(own) <= 3 else f" (+{len(own) - 3} more)"
            prods = " and ".join(f"{p:,.0f}" for p in own["prod"].dropna())
            row.update(
                found_category=TYPE_CAT[t], confidence="medium",
                evidence=(f"The VGT3 register of drinking-water bases lists "
                          f"{len(own)} operating base{'s' if len(own) > 1 else ''} for "
                          f"{name} — {bases}{more} — with "
                          f"water-type code {t} ({TYPE_EN[t]}); protected production of the "
                          f"base(s): {prods} m3/day. No base of another water type is "
                          f"listed as operating at the settlement."),
                source_name="VGT3 (3rd river basin management plan), Annex 2-1/b groundwater drinking-water bases",
                source_url=VGT3_URL, year="2022", status="found",
                notes=("region-wide: VGT3 2-1/b ivóvízbázisok; category read from the "
                       "register's vízadó típusa code; base-level register of the supply's "
                       "wells, not metered delivery."))
        elif name in mixed:
            d = op[op["Település"] == name]
            parts = "; ".join(f"{t['Vízbázis név']} ({t['type']}, {t['prod']:,.0f} m3/day)"
                              for _, t in d.iterrows())
            row.update(found_category="", confidence="",
                       status="needs check",
                       evidence=(f"The VGT3 register lists bases of several water types for "
                                 f"{name}: {parts}. The register gives protected production, "
                                 f"not delivered volume, and the largest base here is a "
                                 f"regional well field that also supplies Budapest, so no "
                                 f"kind can be shown to supply more than 50% of the town."),
                       source_name="VGT3 (3rd river basin management plan), Annex 2-1/b groundwater drinking-water bases",
                       source_url=VGT3_URL, year="2022",
                       notes=("Mixed intake types at the settlement; shares of delivered water "
                              "not published. Needs the operator's own split (Fővárosi Vízművek "
                              "/ local utility)."))
        elif name in FV_SERVED:
            row.update(
                found_category="Bank filtration", confidence="low",
                evidence=(f"Fővárosi Vízművek lists {name} among the settlements of its own "
                          f"drinking-water service area, and states 'Vízátadás esetében "
                          f"társaságunk mindig parti szűrésű vizet ad át' (when handing water "
                          f"over we always supply bank-filtered water); its wells are '756 "
                          f"víztermelő kút: Szentendrei-sziget, Csepel-sziget, a Duna bal "
                          f"partja, Ercsi, Dunabogdány' and Budapest's supply is 'teljes "
                          f"egészében a parti szűrésű ... kutakra épül'."),
                source_name="Fővárosi Vízművek Zrt.", source_url=FV_URL, year="2026",
                status="found",
                notes=("utility-level: the operator's service area and its statement that its "
                       "water is bank-filtered; no settlement-level share published. Service "
                       "area list also in the 2026 üzletszabályzat, Annex 18."))
        elif name in DMRV_SERVED:
            row.update(
                found_category="Bank filtration", confidence="low",
                evidence=("DMRV's Szentendre Pap-sziget base page says the base 'I. osztályú "
                          "partiszűrésű ivóvizet szolgáltat, és más vízbázisokkal együtt a jobb "
                          "parti regionális vízellátó hálózaton keresztül ... települések "
                          "vízellátásában vesz részt', naming " + name + " among the 16 "
                          "settlements; DMRV adds that 'Víztermelésünk jelentősebb hányada a "
                          "Duna jobb- és bal partján található partiszűrésű vízbázisokról ... "
                          "történik'."),
                source_name="DMRV Duna Menti Regionális Vízmű Zrt.",
                source_url=DMRV_PAP_URL, year="undated", status="found",
                notes=("utility-level: the settlement is named as served by the right-bank "
                       "regional network, whose base here is bank-filtered; the base "
                       "'részt vesz' (takes part in) the supply, no per-settlement share. "
                       "DMRV majority statement: " + DMRV_PROT_URL))
        elif name == "Dunaharaszti":
            row.update(
                found_category="Bank filtration", confidence="medium",
                evidence=("The operator ÉDV Zrt. states: 'Dunaharaszti — A település "
                          "vízellátása a Fővárosi Vízművektől átvett partiszűrésű vízzel "
                          "történik' (the town's supply is bank-filtered water taken over "
                          "from Fővárosi Vízművek)."),
                source_name="ÉDV Zrt. (Északdunántúli Vízmű)", source_url=EDV_URL,
                year="undated", status="found",
                notes=("settlement-level statement by the operator; the water is bought from "
                       "Fővárosi Vízművek, which supplies bank-filtered water. The page loaded "
                       "on 2026-12-10; a later request to edv.hu timed out."))
        elif name == "Pilisjászfalu":
            row.update(
                found_category="Bank filtration", confidence="low",
                evidence=("DMRV states for its whole service area: 'Víztermelésünk jelentősebb "
                          "hányada a Duna jobb- és bal partján található partiszűrésű "
                          "vízbázisokról, kisebb része karsztvíz-, rétegvíz- és "
                          "talajvízbázisokról történik.' Pilisjászfalu is listed in DMRV's "
                          "service area (üzletszabályzat, Annex 32)."),
                source_name="DMRV Duna Menti Regionális Vízmű Zrt.",
                source_url=DMRV_PROT_URL, year="undated", status="found",
                notes=("utility-level: DMRV's own majority statement applied to a settlement "
                       "it serves; no settlement-level data."))
        elif name in CHECKED_NOTHING:
            note, url, sname = CHECKED_NOTHING[name]
            row.update(source_name=sname, source_url=url, year="undated",
                       evidence=("No statement of the water's origin was found for "
                                 f"{name}. " + note),
                       notes="checked, nothing usable")
        else:
            row["notes"] = "not searched (time box)"

        rows.append(row)

    out = pd.DataFrame(rows)
    out.to_csv(OUT, index=False)
    print(f"wrote {OUT}: {len(out)} rows")
    print(out.status.value_counts().to_dict())
    print(out.found_category.value_counts().to_dict())
    print(f"sourced population: {out.loc[out.status == 'found', 'population'].sum() / out.population.sum() * 100:.1f}%")


if __name__ == "__main__":
    main()
