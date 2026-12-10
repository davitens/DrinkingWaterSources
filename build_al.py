"""Albania, bashki by bashki, from the municipality-by-municipality web search in data/municipality_source_search.csv.

    python build_al.py

Albania publishes no source-type split (no register, no statistics by bashki), so the only values are utility, regulator
or local-news statements found by searching each of the 61 bashki. A bashki is kept only if the search marked it
"found" with a category; "needs check" rows (a single spring named in a news story, a tariff sheet, a project page) and
"no source found" rows stay grey. The search's confidence and notes go into the evidence column.

Output: data/places_al_communes.csv (value_type original: a statement about that bashki's own supply)
"""
from pathlib import Path

import geopandas as gpd
import pandas as pd

ROOT = Path(__file__).resolve().parent
SEARCH = ROOT / "data" / "municipality_source_search.csv"
LAU = ROOT / "data" / "raw" / "gisco_lau" / "LAU_RG_01M_2021_4326.shp"


def main():
    t = pd.read_csv(SEARCH, dtype=str)
    t = t[(t["country"] == "AL") & (t["status"] == "found") & t["found_category"].notna() & t["source_url"].notna()]
    lau = gpd.read_file(LAU, where="CNTR_CODE='AL'", ignore_geometry=True)[["LAU_ID", "LAU_NAME"]]
    t = t.merge(lau, left_on="lau_id", right_on="LAU_ID", how="left")
    print("not matched to a GISCO unit:", t.loc[t["LAU_ID"].isna(), "municipality"].tolist())
    t = t[t["LAU_ID"].notna()]
    out = pd.DataFrame({
        "country": "AL", "lau_id": t["LAU_ID"], "name": t["LAU_NAME"], "category": t["found_category"],
        "evidence": t["evidence"] + " (search confidence: " + t["confidence"] + ")"
                    + t["notes"].fillna("").map(lambda n: f" Note: {n}" if n else ""),
        "year": t["year"].where(t["year"] != "undated", ""), "basis": t["source_name"],
        "source_url": t["source_url"], "value_type": "original", "averaging": "",
    })
    out.to_csv(ROOT / "data" / "places_al_communes.csv", index=False)
    print(out[["lau_id", "name", "category", "year"]].to_string(index=False))


if __name__ == "__main__":
    main()
