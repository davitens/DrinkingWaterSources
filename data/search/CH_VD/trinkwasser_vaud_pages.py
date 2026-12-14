#!/usr/bin/env python3
"""Region-wide pass on the *current* trinkwasser.ch supplier pages (new URL scheme).

    curl -sL https://trinkwasser.ch/karte -o /tmp/opencode/chvd/karte.html
    python data/search/CH_VD/trinkwasser_vaud_pages.py

Since the 2026 redesign the map page no longer embeds the yearly readings: `var regions = [...]` only
gives name/lat/long/tooltip (1,154 areas), and the tooltip links
`https://trinkwasser.ch/de/versorger/<supplier-id>/<supplier-slug>/<reading-id>/<area-slug>`.
The shares are on that page in a Chart.js pie:

    labels: [ "Quellwasser (80%)", "Zugekauft (20%)" ], data: [ 80, 20, ]

This script places every area on the Vaud LAU polygons, opens each area page once and writes
`trinkwasser_areas_pages.csv` (one row per area with the shares, the wording and the URL).
`trinkwasser_vaud.py` does the same for the old embedded JSON and no longer works.

Reading rules (BRIEF.md, applied by hand in build_csv.py): spring + ground water count as Groundwater,
lake water as Surface water; a kind above 50 % wins; ``Zugekauft`` is the share bought from another
utility and says nothing about its origin.
"""
import json
import re
import sys
import time
from pathlib import Path

import geopandas as gpd
import pandas as pd
import requests

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RAW = Path("/tmp/opencode/chvd/karte.html")
LAU = ROOT.parent / "data" / "raw" / "gisco_lau" / "LAU_RG_01M_2021_4326.shp"
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/131.0.0.0 Safari/537.36")
OUT = HERE / "trinkwasser_areas_pages.csv"


def areas():
    t = RAW.read_text(encoding="utf-8")
    regs = json.JSONDecoder().raw_decode(t[t.find("var regions = ") + len("var regions = "):])[0]
    rows = []
    for r in regs:
        m = re.search(r'href="(/de/versorger/[^"]+)"', r["tooltip"]["de"])
        if m and r.get("lat") is not None:
            rows.append(dict(name=r["name"], lat=r["lat"], lon=r["long"],
                             url="https://trinkwasser.ch" + m.group(1)))
    return pd.DataFrame(rows)


def strip(t):
    t = re.sub(r"<script.*?</script>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&nbsp;", " ").replace("&amp;", "&").replace("&quot;", '"').replace("&#039;", "'")
    return re.sub(r"\s+", " ", t).strip()


def parse(html):
    lab = re.search(r"labels:\s*\[(.*?)\],", html, re.S)
    val = re.search(r"data:\s*\[(.*?)\],", html, re.S)
    year = re.search(r"Messwerte\s+(\d{4})", html)
    txt = strip(html)
    i = txt.find("Einzugsgebiet")
    return dict(labels=" | ".join(re.findall(r'"([^"]+)"', lab.group(1))) if lab else "",
                values=" ".join(re.findall(r"[0-9.]+", val.group(1))) if val else "",
                year=year.group(1) if year else "",
                area_text=txt[i + 13:i + 13 + 900] if i >= 0 else "")


def main():
    a = areas()
    m = pd.read_csv(HERE / "municipalities.csv", dtype={"lau_id": str})
    lau = gpd.read_file(LAU)
    lau = lau[lau["LAU_ID"].isin(m["lau_id"])][["LAU_ID", "geometry"]]
    pts = gpd.GeoDataFrame(a, geometry=gpd.points_from_xy(a["lon"], a["lat"]), crs=4326)
    j = gpd.sjoin(pts, lau, predicate="within", how="inner").drop(columns=["index_right", "geometry"])
    print(f"{len(a)} areas with a link, {len(j)} inside a Vaud LAU unit, {j['LAU_ID'].nunique()} communes")
    web = requests.Session()
    web.headers["User-Agent"] = UA
    out = []
    for url in sorted(j["url"].unique()):
        r = web.get(url, timeout=60)
        p = parse(r.text)
        for _, row in j[j["url"] == url].iterrows():
            out.append(dict(lau_id=row["LAU_ID"], area=row["name"], url=url, http=r.status_code, **p))
        print(f"{r.status_code} {url} :: {p['labels']}")
        time.sleep(0.4)
    pd.DataFrame(out).to_csv(OUT, index=False)
    print(f"wrote {OUT.relative_to(ROOT.parent)}")


if __name__ == "__main__":
    sys.exit(main())
