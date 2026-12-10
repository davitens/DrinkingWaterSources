"""Figures, tables and numbers for the ESSD manuscript, from the current state of the repository.

    python manuscript/make_manuscript.py          # figures + numbers + manuscript.tex (+ manuscript.pdf if xelatex)
    python manuscript/make_manuscript.py --no-pdf

Run build_map.py first (it writes data/places_communes.gpkg and data/coverage.csv); this script re-reads the same tables
with the same precedence and records, for every 1 km cell, how its value was obtained (provenance class), so that the
population and area shares are counted exactly as on the map.

Inputs: the tables read by build_map.py, data/search/*.csv, data/eurostat_national_average.csv.
Outputs (manuscript/): figures/f01..f06 (.pdf, .png), numbers.json, tables/*, short_summary.txt, manuscript.tex (from
manuscript_template.tex) and manuscript.pdf, built with the Copernicus class for ESSD (manuscript/copernicus/).
Text that is not a number lives in manuscript_template.tex; placeholders are written <<name>>.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch, Patch
from rasterio import features
from rasterio.transform import from_origin

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
import build_map as bm  # noqa: E402

FIG = HERE / "figures"
TAB = HERE / "tables"

# provenance classes, in drawing order (sourced first, then averages, then fallback)
CLASSES = {
    1: ("Supply register", "#1b3a5c"),
    2: ("Utility or municipal statement", "#3f7cac"),
    3: ("Abstraction statistics", "#7fb7be"),
    4: ("Regional average", "#e2b86b"),
    5: ("National average", "#f1e2bd"),
    6: ("Eurostat national fallback", "#c97b63"),
}
NO_DATA = "#e4e1db"
ORIGINAL = (1, 2, 3)

# file name -> provenance class; zone layers below
FILE_CLASS = {
    "places_fr_communes.csv": 1, "places_es_communes.csv": 1, "places_ch_communes.csv": 1,
    "places_no_communes.csv": 1, "places_fi_communes.csv": 1, "places_ie_communes.csv": 1,
    "places_search_communes.csv": 2, "places_cities_communes.csv": 2, "places_de_communes.csv": 2,
    "places_de_withdrawal_communes.csv": 3, "places_pl_withdrawal_communes.csv": 3,
    "places_it_average_communes.csv": 4, "places_cat_average_communes.csv": 4, "places_ie_average_communes.csv": 4,
    "places_regional_average_communes.csv": 4, "places_national_average_communes.csv": 5,
}
ZONE_CLASS = {"places_dk_zones.gpkg": 1, "places_gb_zones.gpkg": 1, "places_nl_zones.gpkg": 1,
              "places_ba_search_zones.gpkg": 2, "places_me_search_zones.gpkg": 2}

# one row per input dataset of original values (Table 1); the count column is computed
INPUTS = [
    ("FR", "SISE-Eaux, Ministère de la Santé", "Distribution unit, linked to communes", "Supply register",
     "places_fr_communes.csv"),
    ("ES", "SINAC, Ministerio de Sanidad", "Distribution network", "Supply register (intake types)",
     "places_es_communes.csv"),
    ("CH", "trinkwasser.ch (SVGW)", "Supplier, placed in municipality", "Supply register (shares)",
     "places_ch_communes.csv"),
    ("NO", "SSB KOSTRA table 11786", "Municipality", "Supply register (residents by source)",
     "places_no_communes.csv"),
    ("FI", "SYKE VEETI", "Utility, linked to municipality", "Supply register (intakes, trade)",
     "places_fi_communes.csv"),
    ("IE", "EPA SAFER 2024", "Supply scheme", "Supply register (scheme source)", "places_ie_communes.csv"),
    ("NL", "RIVM Drinkwaterbronnen", "Supply area", "Supply register (zones)", "places_nl_zones.gpkg"),
    ("DK", "Supply areas (Schullehner 2022) + GEUS Jupiter", "Supply area", "Supply register (zones)",
     "places_dk_zones.gpkg"),
    ("GB", "EA water resource zones + company WRMP24", "Water resource zone", "Utility plans (zones)",
     "places_gb_zones.gpkg"),
    ("DE", "Regionaldatenbank 32211-01-02-4", "District (Kreis)", "Abstraction statistics",
     "places_de_withdrawal_communes.csv"),
    ("PL", "GUS Bank Danych Lokalnych P3928", "Gmina", "Abstraction statistics", "places_pl_withdrawal_communes.csv"),
    ("DE", "Utility statements, 80 large cities", "Municipality", "Utility statement", "places_de_communes.csv"),
    ("17 countries", "Municipality-by-municipality search (this work)", "Municipality or zone",
     "Utility, municipal or regulator statement", "places_search_communes.csv"),
    ("20 countries", "City utility statements", "Municipality", "Utility statement", "places_cities_communes.csv"),
]

NAMES = {"AL": "Albania", "AT": "Austria", "BA": "Bosnia and Herzegovina", "BE": "Belgium", "BG": "Bulgaria",
         "CH": "Switzerland", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany", "DK": "Denmark", "EE": "Estonia",
         "ES": "Spain", "FI": "Finland", "FR": "France", "GB": "United Kingdom", "GR": "Greece", "HR": "Croatia",
         "HU": "Hungary", "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LI": "Liechtenstein", "LT": "Lithuania",
         "LU": "Luxembourg", "LV": "Latvia", "ME": "Montenegro", "MK": "North Macedonia", "MT": "Malta",
         "NL": "Netherlands", "NO": "Norway", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia",
         "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia", "XK": "Kosovo"}


def style():
    plt.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
        "font.size": 7, "axes.titlesize": 8, "axes.labelsize": 7, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
        "legend.fontsize": 6.5, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6, "legend.frameon": False, "savefig.dpi": 400,
        "savefig.bbox": "tight", "pdf.fonttype": 42, "figure.facecolor": "white"})


def save(fig, name):
    FIG.mkdir(parents=True, exist_ok=True)
    for ext in ("pdf", "png"):
        fig.savefig(FIG / f"{name}.{ext}")
    plt.close(fig)


def letter(ax, s, x=-0.02, y=1.02):
    ax.text(x, y, s, transform=ax.transAxes, fontsize=9, fontweight="bold", ha="right", va="bottom")


# ---------------------------------------------------------------- tables with the map's precedence, plus a class

def load_tables():
    rank = lambda f: 4 if "national_average" in f.name else 3 if "average" in f.name else 2 if "withdrawal" in f.name \
        else 1 if "cities" in f.name else 0
    files = sorted((ROOT / "data").glob("places_*_communes.csv"), key=lambda f: (rank(f), f.name))
    t = pd.concat([pd.read_csv(f, dtype={"lau_id": str}).assign(file=f.name) for f in files], ignore_index=True)
    t = t[t["category"].notna()]
    t["value_type"] = t["value_type"].fillna("original")
    t["GISCO_ID"] = t["country"].replace({"GR": "EL"}) + "_" + t["lau_id"]
    t = t.drop_duplicates("GISCO_ID")
    unknown = set(t["file"]) - set(FILE_CLASS)
    if unknown:
        raise SystemExit(f"add these files to FILE_CLASS: {sorted(unknown)}")
    t["cls"] = t["file"].map(FILE_CLASS)
    return t


def grid():
    """Provenance class, category, country and population on the map's 1 km grid."""
    t = load_tables()
    bm.fetch_lau()
    lau = gpd.read_file(bm.LAU)
    g = lau.merge(t, on="GISCO_ID", how="left")
    eu = pd.read_csv(ROOT / "data" / "eurostat_national_average.csv").set_index("country")
    zone_files = sorted((ROOT / "data").glob("places_*_zones.gpkg"))
    zones = pd.concat([gpd.read_file(f).assign(file=f.name) for f in zone_files], ignore_index=True)
    zones["cls"] = zones["file"].map(ZONE_CLASS)
    zone_c = set(zones["country"])
    cc = g["CNTR_CODE"].replace({"EL": "GR"})
    gap = g["category"].isna() & cc.isin(eu.index) & ~cc.isin(zone_c)
    g.loc[gap, "category"] = cc[gap].map(eu["category"]).to_numpy()
    g.loc[gap, "cls"] = 6
    keep = g[g["category"].notna()]

    shape = (round((bm.BOX[3] - bm.BOX[1]) / bm.RES), round((bm.BOX[2] - bm.BOX[0]) / bm.RES))
    tr = from_origin(bm.BOX[0], bm.BOX[3], bm.RES, bm.RES)
    ne = gpd.read_file(bm.NE).dissolve("iso_a2")
    ne = ne[ne.index.isin(bm.EUROPE)]
    in_lau = set(lau["CNTR_CODE"].replace({"EL": "GR"}))
    codes = {k: i + 1 for i, k in enumerate(bm.COLOR)}
    ras = lambda pairs: features.rasterize(pairs, out_shape=shape, transform=tr, fill=0, dtype="uint8")

    iso = sorted(bm.EUROPE)
    iso_code = {k: i + 1 for i, k in enumerate(iso)}
    country = ras((geom, iso_code[k]) for k, geom in zip(ne.index, ne.geometry))
    lau_c = ras((geom, iso_code[c]) for geom, c in zip(lau.geometry, lau["CNTR_CODE"].replace({"EL": "GR"}))
                if c in iso_code)
    country = np.where(lau_c > 0, lau_c, country)
    land = ras((geom, 1) for geom in ne[~ne.index.isin(in_lau)].geometry) | ras((geom, 1) for geom in lau.geometry)

    cat = ras((geom, codes[c]) for geom, c in zip(keep.geometry, keep["category"]))
    cls = ras((geom, int(c)) for geom, c in zip(keep.geometry, keep["cls"]))
    land |= ras((geom, 1) for geom in zones.geometry)
    z = zones[zones["category"].notna()]
    zcat = ras((geom, codes[c]) for geom, c in zip(z.geometry, z["category"]))
    zcls = ras((geom, int(c)) for geom, c in zip(z.geometry, z["cls"]))
    empty = cat == 0
    cat = np.where(empty, zcat, cat)
    cls = np.where(empty, zcls, cls)
    out_c = ne[ne.index.isin(eu.index) & ~ne.index.isin(bm.OUT_OF_SCOPE)
               & (~ne.index.isin(in_lau) | ne.index.isin(zone_c))]
    ecat = ras((geom, codes[eu.loc[k, "category"]]) for k, geom in zip(out_c.index, out_c.geometry))
    efill = (cat == 0) & (ecat > 0) & (land == 1)
    cat = np.where(efill, ecat, cat)
    cls = np.where(efill, 6, cls)
    outside = ras((geom, 1) for geom in ne[ne.index.isin(bm.OUT_OF_SCOPE)].geometry)
    scope = (land == 1) & (outside == 0)
    pop = bm.read_pop(shape)
    lat = bm.BOX[3] - (np.arange(shape[0]) + 0.5) * bm.RES
    area = np.repeat(np.cos(np.radians(lat))[:, None], shape[1], axis=1) * (bm.RES * 111.32) ** 2  # km²
    return dict(cat=cat, cls=cls, country=country, iso=iso, scope=scope, land=land, pop=pop, area=area,
                codes=codes, g=g, t=t, zones=zones, tr=tr, shape=shape)


# ---------------------------------------------------------------- figures

def fig_workflow():
    fig, ax = plt.subplots(figsize=(7.2, 2.5))
    ax.set_axis_off()
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 34)
    boxes = [
        (1, 20, 17, 11, "Municipality list\nGISCO LAU 2021\n(98,000 units)", "#eef3f7"),
        (21, 20, 17, 11, "Leads first\n≥5 candidate datasets\nchecked per country", "#eef3f7"),
        (41, 20, 17, 11, "Region-wide pass\nsupply registers read\nby script", CLASSES[1][1]),
        (61, 20, 17, 11, "Operator and bulk\nsupplier statements\n(served lists)", CLASSES[2][1]),
        (81, 20, 18, 11, "Search unit by unit\nlargest first,\nto ~80% of people", CLASSES[2][1]),
        (21, 2, 17, 11, "Category rules\n>50% wins; 'mainly' =\nmajority; else Mixed", "#eef3f7"),
        (41, 2, 17, 11, "Precedence\nregister > statement >\nabstraction > average", "#eef3f7"),
        (61, 2, 17, 11, "Labelled averages\nregional, national,\nthen Eurostat", CLASSES[4][1]),
        (81, 2, 18, 11, "Checks\nschema validator, URL\nre-reading, statistics", "#eef3f7"),
    ]
    for x, y, w, h, s, c in boxes:
        dark = c in (CLASSES[1][1],)
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.2", fc=c, ec="#7d93a6",
                                    lw=0.6))
        ax.text(x + w / 2, y + h / 2, s, ha="center", va="center", fontsize=6.5, color="white" if dark else "black")
    arrow = dict(arrowstyle="-|>", lw=0.7, color="#333333", mutation_scale=7)
    for x0, x1 in [(18, 21), (38, 41), (58, 61), (78, 81)]:
        ax.annotate("", xy=(x1 - 0.3, 25.5), xytext=(x0 + 0.3, 25.5), arrowprops=arrow)
    for x0, x1 in [(38, 41), (58, 61), (78, 81)]:
        ax.annotate("", xy=(x1 - 0.3, 7.5), xytext=(x0 + 0.3, 7.5), arrowprops=arrow)
    ax.plot([90, 90, 29.5], [19.6, 16.5, 16.5], color="#333333", lw=0.7)
    ax.annotate("", xy=(29.5, 13.4), xytext=(29.5, 16.6), arrowprops=arrow)
    ax.text(1, 9, "Every value carries\nits evidence (quote,\nshares or intake\ncounts) and the URL\nit was read from.",
            fontsize=6.5, va="center", ha="left", style="italic", color="#333333")
    save(fig, "f01")


def raster_map(img, legend_handles, name, title=None):
    fig, ax = plt.subplots(figsize=(7.2, 7.0))
    ne = gpd.read_file(bm.NE).dissolve("iso_a2")
    ne = ne[ne.index.isin(bm.EUROPE)]
    ax.imshow(img, extent=(bm.BOX[0], bm.BOX[2], bm.BOX[1], bm.BOX[3]), interpolation="nearest", origin="upper")
    ne.boundary.plot(ax=ax, color="#7a7a7a", linewidth=0.25)
    ax.set_xlim(bm.BOX[0], bm.BOX[2])
    ax.set_ylim(bm.BOX[1], bm.BOX[3])
    ax.set_aspect(1.6)
    ax.set_axis_off()
    ax.legend(handles=legend_handles, loc="upper left", fontsize=7, handlelength=1.2, handleheight=1.0,
              frameon=True, facecolor="white", edgecolor="none", framealpha=1)
    ax.text(0.99, -0.005, "Belarus, Moldova and Ukraine: outside the dataset's scope (white).\n"
            "Administrative boundaries: © EuroGeographics; country outlines: Natural Earth.",
            transform=ax.transAxes, ha="right", va="top", fontsize=6, color="#555555", linespacing=1.4)
    if title:
        ax.set_title(title, loc="left")
    save(fig, name)


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.uint8)


def fig_provenance(d):
    img = np.full(d["shape"] + (3,), 255, np.uint8)
    img[d["scope"]] = rgb(NO_DATA)
    for k, (_, col) in CLASSES.items():
        img[(d["cls"] == k) & (d["land"] == 1)] = rgb(col)
    handles = [Patch(fc=col, ec="none", label=lab) for lab, col in CLASSES.values()]
    handles.append(Patch(fc=NO_DATA, ec="none", label="No value"))
    raster_map(img, handles, "f02")


def fig_categories(d):
    img = np.full(d["shape"] + (3,), 255, np.uint8)
    img[d["scope"]] = rgb(NO_DATA)
    for name, code in d["codes"].items():
        img[(d["cat"] == code) & d["scope"]] = bm.COLOR[name]
    pale = np.isin(d["cls"], (4, 5, 6)) & (d["cat"] > 0)
    img[pale] = (img[pale] * 0.45 + 140).astype(np.uint8)
    present = [k for k, c in d["codes"].items() if (d["cat"] == c).any()]
    handles = [Patch(fc=np.array(bm.COLOR[k]) / 255, ec="none", label=k) for k in present]
    handles.append(Patch(fc="white", ec="none", label="Paler: labelled average"))
    handles.append(Patch(fc=NO_DATA, ec="none", label="No value"))
    raster_map(img, handles, "f04")


def shares_by_country(d):
    s = d["scope"]
    rows = []
    for i, k in enumerate(d["iso"], start=1):
        m = s & (d["country"] == i)
        if not m.any() or k in bm.OUT_OF_SCOPE:
            continue
        p, a = d["pop"][m], d["area"][m]
        c = d["cls"][m]
        row = {"country": k, "population": p.sum(), "area": a.sum()}
        for j in CLASSES:
            row[f"pop_{j}"] = p[c == j].sum() / p.sum() if p.sum() else 0
            row[f"area_{j}"] = a[c == j].sum() / a.sum()
        rows.append(row)
    return pd.DataFrame(rows).set_index("country")


def fig_coverage(sh):
    sh = sh[sh["population"] > 0].copy()
    sh["orig"] = sum(sh[f"pop_{j}"] for j in ORIGINAL)
    sh = sh.sort_values(["orig", "population"], ascending=[True, True])
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 6.2), sharey=True, gridspec_kw={"wspace": 0.08})
    y = np.arange(len(sh))
    for ax, kind, lab in [(axes[0], "pop", "Share of population (GHS-POP 2020)"), (axes[1], "area", "Share of area")]:
        left = np.zeros(len(sh))
        for j, (name, col) in CLASSES.items():
            v = sh[f"{kind}_{j}"].to_numpy()
            ax.barh(y, v, left=left, color=col, height=0.75, label=name, lw=0)
            left += v
        ax.barh(y, 1 - left, left=left, color=NO_DATA, height=0.75, label="No value", lw=0)
        ax.set_xlim(0, 1)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
        ax.set_xticklabels(["0", "25%", "50%", "75%", "100%"])
        ax.set_xlabel(lab)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels([NAMES.get(k, k) for k in sh.index])
    axes[0].set_ylim(-0.6, len(sh) - 0.4)
    letter(axes[0], "a", x=-0.3)
    letter(axes[1], "b")
    axes[0].legend(loc="upper center", bbox_to_anchor=(1.04, -0.07), ncol=4, fontsize=6.5)
    save(fig, "f03")


def fig_validation(d):
    """Groundwater share of the population in units with an original value vs Eurostat's groundwater share of
    abstraction for public supply."""
    eu = pd.read_csv(ROOT / "data" / "eurostat_national_average.csv")
    eu["eu_gw"] = eu["evidence"].str.extract(r"fresh groundwater \((\d+)%\)")[0].astype(float) / 100
    eu = eu.set_index("country")["eu_gw"].dropna()
    s = d["scope"]
    gw, sw, bf, mx, ds = (d["codes"][k] for k in ("Groundwater", "Surface water", "Bank filtration", "Mixed",
                                                    "Desalinated seawater"))
    rows = []
    for i, k in enumerate(d["iso"], start=1):
        m = s & (d["country"] == i)
        if k not in eu.index or not m.any():
            continue
        o = m & np.isin(d["cls"], ORIGINAL)
        cover = d["pop"][o].sum() / d["pop"][m].sum()
        typed = o & np.isin(d["cat"], (gw, sw, bf))
        if cover < 0.4 or d["pop"][typed].sum() == 0:
            continue
        ours = d["pop"][typed & (d["cat"] == gw)].sum() / d["pop"][typed].sum()
        rows.append({"country": k, "ours": ours, "eurostat": eu[k], "cover": cover})
    v = pd.DataFrame(rows).set_index("country")
    fig, ax = plt.subplots(figsize=(3.5, 3.3))
    ax.plot([0, 1], [0, 1], color="#999999", lw=0.6, ls="--", zorder=0, label="1:1 line")
    sc = ax.scatter(v["eurostat"], v["ours"], s=12 + 60 * v["cover"], c=CLASSES[2][1], alpha=0.85, lw=0)
    # labels to the right of their point, pushed apart vertically where they would overlap
    placed = []
    for k, r in v.sort_values(["ours", "eurostat"], ascending=False).iterrows():
        x, y = r["eurostat"] + 0.025, r["ours"]
        while any(abs(x - px) < 0.08 and abs(y - py) < 0.035 for px, py in placed):
            y -= 0.035
        placed.append((x, y))
        ax.annotate(k, (r["eurostat"], r["ours"]), xytext=(x, y), fontsize=6, va="center",
                    arrowprops=dict(arrowstyle="-", lw=0.3, color="#777777") if abs(y - r["ours"]) > 0.02 else None)
    ax.set_xlim(-0.03, 1.03)
    ax.set_ylim(-0.03, 1.03)
    ax.set_xlabel("Eurostat: groundwater share of abstraction\nfor public water supply")
    ax.set_ylabel("This dataset: share of population in units\nwith an original value typed Groundwater")
    for c in (0.5, 1.0):
        ax.scatter([], [], s=12 + 60 * c, c=CLASSES[2][1], alpha=0.85, lw=0, label=f"{c:.0%} with original value")
    ax.legend(loc="lower right", fontsize=6, handletextpad=0.3)
    save(fig, "f05")
    r = np.corrcoef(v["eurostat"], v["ours"])[0, 1] if len(v) > 2 else float("nan")
    mad = float((v["ours"] - v["eurostat"]).abs().mean())
    return v, r, mad


def load_search():
    fs = [f for f in sorted((ROOT / "data" / "search").glob("[A-Z][A-Z]*.csv")) if "lau_2021" not in f.name]
    return pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False).assign(file=f.name) for f in fs],
                     ignore_index=True)


def fig_search(s):
    s = s.copy()
    s["not_searched"] = s["notes"].str.contains("not searched", case=False)
    s["state"] = np.where(s["status"].eq("found"), "found",
                          np.where(s["status"].eq("needs check"), "needs check",
                                   np.where(s["not_searched"], "not searched (time box)", "no source found")))
    order = ["found", "needs check", "no source found", "not searched (time box)"]
    colors = {"found": CLASSES[2][1], "needs check": "#a9cce3", "no source found": "#c9c5bd",
              "not searched (time box)": "#ecebe6"}
    ct = s.groupby(["country", "state"]).size().unstack(fill_value=0).reindex(columns=order, fill_value=0)
    ct = ct.loc[ct.sum(axis=1).sort_values().index]
    f = s[s["status"].eq("found")]
    conf = f.groupby(["country", "confidence"]).size().unstack(fill_value=0).reindex(
        columns=["high", "medium", "low"], fill_value=0).reindex(ct.index, fill_value=0)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9), sharey=True, gridspec_kw={"wspace": 0.25})
    y = np.arange(len(ct))
    left = np.zeros(len(ct))
    share = ct.div(ct.sum(axis=1), axis=0)
    for c in order:
        axes[0].barh(y, share[c], left=left, color=colors[c], label=c, height=0.75, lw=0)
        left += share[c].to_numpy()
    for yi, n in zip(y, ct.sum(axis=1)):
        axes[0].text(1.01, yi, f"n = {n:,}", va="center", fontsize=6)
    tot = conf.sum(axis=1).replace(0, np.nan)
    left = np.zeros(len(conf))
    for c, col in zip(["high", "medium", "low"], ["#1b3a5c", "#3f7cac", "#a9cce3"]):
        v = (conf[c] / tot).fillna(0).to_numpy()
        axes[1].barh(y, v, left=left, color=col, label=c, height=0.75, lw=0)
        left += v
    axes[0].set_yticks(y)
    axes[0].set_yticklabels([NAMES.get(k, k) for k in ct.index])
    axes[0].set_xlabel("Share of municipalities or search units")
    axes[0].set_xlim(0, 1)
    axes[0].set_xticks([0, 0.5, 1])
    axes[0].set_xticklabels(["0", "50%", "100%"])
    axes[1].set_xlabel("Confidence of 'found' rows")
    axes[1].set_xlim(0, 1)
    axes[1].set_xticks([0, 0.5, 1])
    axes[1].set_xticklabels(["0", "50%", "100%"])
    for ax in axes:
        ax.tick_params(axis="y", length=0)
    axes[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2, fontsize=6)
    axes[1].legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=3, fontsize=6, title="confidence",
                   title_fontsize=6)
    letter(axes[0], "a", x=-0.28)
    letter(axes[1], "b")
    save(fig, "f06")
    return ct, conf


# ---------------------------------------------------------------- tables and numbers

def tex_escape(s):
    return (str(s).replace("\\", "\\textbackslash{}").replace("&", "\\&").replace("%", "\\%").replace("_", "\\_")
            .replace("#", "\\#").replace("$", "\\$"))


def table_inputs(d):
    t, zones = d["t"], d["zones"]
    lines = []
    for cc, src, unit, kind, f in INPUTS:
        n = int((zones["file"] == f).sum()) if f.endswith(".gpkg") else int(((t["file"] == f) & t["category"].notna()).sum())
        lines.append(f"{tex_escape(cc)} & {tex_escape(src)} & {tex_escape(unit)} & {tex_escape(kind)} & {n:,} \\\\")
    TAB.mkdir(parents=True, exist_ok=True)
    (TAB / "inputs.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


def table_averages():
    t = pd.read_csv(ROOT / "data" / "places_national_average_communes.csv", dtype=str)
    rows = t.drop_duplicates("country")[["country", "category", "year", "basis"]]
    year = lambda y: "undated" if pd.isna(y) or y in ("", "nan") else str(y).removesuffix(".0")
    lines = [f"{tex_escape(NAMES.get(r.country, r.country))} & {tex_escape(r.category)} & {year(r.year)} & "
             f"{tex_escape(r.basis)} \\\\" for r in rows.itertuples()]
    (TAB / "averages.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


def numbers(d, sh, v, r, mad, s, ct):
    sc, pop, area = d["scope"], d["pop"], d["area"]
    P, A = pop[sc].sum(), area[sc].sum()
    cls = d["cls"]
    n = {}
    n["pop_total_m"] = f"{P / 1e6:,.0f}"
    n["area_total_mkm2"] = f"{A / 1e6:.2f}"
    for j in CLASSES:
        n[f"pop_cls{j}"] = f"{pop[sc & (cls == j)].sum() / P:.1%}".replace("%", "\\%")
        n[f"area_cls{j}"] = f"{area[sc & (cls == j)].sum() / A:.1%}".replace("%", "\\%")
    o = sc & np.isin(cls, ORIGINAL)
    n["pop_original"] = f"{pop[o].sum() / P:.1%}".replace("%", "\\%")
    n["area_original"] = f"{area[o].sum() / A:.1%}".replace("%", "\\%")
    av = sc & np.isin(cls, (4, 5))
    n["pop_average"] = f"{pop[av].sum() / P:.1%}".replace("%", "\\%")
    n["pop_any"] = f"{pop[sc & (cls > 0)].sum() / P:.1%}".replace("%", "\\%")
    n["area_any"] = f"{area[sc & (cls > 0)].sum() / A:.1%}".replace("%", "\\%")
    g = d["g"]
    n["lau_total"] = f"{len(g):,}"
    n["lau_typed"] = f"{int(g['category'].notna().sum()):,}"
    n["lau_original"] = f"{int((g['cls'].isin(ORIGINAL)).sum()):,}"
    n["lau_average"] = f"{int(g['cls'].isin((4, 5)).sum()):,}"
    n["lau_eurostat"] = f"{int((g['cls'] == 6).sum()):,}"
    n["zones_total"] = f"{len(d['zones']):,}"
    n["countries_scope"] = str(len(sh))
    n["countries_original"] = str(int((sum(sh[f"pop_{j}"] for j in ORIGINAL) > 0.005).sum()))
    n["countries_half"] = str(int((sum(sh[f"pop_{j}"] for j in ORIGINAL) >= 0.5).sum()))
    n["val_countries"] = str(len(v))
    n["val_r"] = f"{r:.2f}"
    n["val_mad"] = f"{mad * 100:.0f}"
    n["search_rows"] = f"{len(s):,}"
    n["search_files"] = str(s["file"].nunique())
    n["search_countries"] = str(s["country"].nunique())
    n["search_found"] = f"{int((s['status'] == 'found').sum()):,}"
    n["search_needs"] = f"{int((s['status'] == 'needs check').sum()):,}"
    n["search_nosource"] = f"{int((s['status'] == 'no source found').sum()):,}"
    f = s[s["status"] == "found"]
    for c in ("high", "medium", "low"):
        n[f"search_conf_{c}"] = f"{int((f['confidence'] == c).sum()):,}"
    n["search_urls"] = f"{f['source_url'].nunique():,}"
    n["search_domains"] = f"{f['source_url'].str.extract(r'https?://([^/]+)')[0].nunique():,}"
    rp = pd.read_csv(ROOT / "data" / "region_pass.csv") if (ROOT / "data" / "region_pass.csv").exists() else []
    n["region_pass"] = f"{len(rp):,}"
    es = pd.read_csv(ROOT / "data" / "places_es_communes.csv", dtype=str)
    n["es_typed"] = f"{int(es['category'].notna().sum()):,}"
    n["es_total"] = f"{len(es):,}"
    n["es_operator"] = f"{int(es['operator_rule'].fillna('').ne('').sum()):,}"
    leads = list((ROOT / "data" / "search").glob("*/leads.md"))
    n["leads_countries"] = str(len(leads))
    n["date"] = pd.Timestamp.today().strftime("%d %B %Y")
    n["commit"] = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True,
                                 text=True).stdout.strip()
    (HERE / "numbers.json").write_text(json.dumps(n, indent=1, ensure_ascii=False), encoding="utf-8")
    return n


def fill(n):
    n = dict(n, table_inputs=(TAB / "inputs.tex").read_text(encoding="utf-8").rstrip(),
             table_averages=(TAB / "averages.tex").read_text(encoding="utf-8").rstrip())
    tpl = (HERE / "manuscript_template.tex").read_text(encoding="utf-8")
    missing = sorted(set(re.findall(r"<<(\w+)>>", tpl)) - set(n))
    if missing:
        raise SystemExit(f"placeholders without a value: {missing}")
    out = re.sub(r"<<(\w+)>>", lambda m: n[m.group(1)], tpl)
    (HERE / "manuscript.tex").write_text(out, encoding="utf-8")


SHORT_SUMMARY = (
    "We list, for nearly every municipality in Europe, whether its drinking water comes mainly from groundwater, "
    "rivers and lakes, or the sea, with the official page each value was read from. National supply registers and "
    "statements by water utilities give a value for <<pop_original>> of Europeans; the rest carry a labelled national "
    "or regional average. The data help studies of pollution exposure and drought risk.")


def short_summary(n):
    text = re.sub(r"<<(\w+)>>", lambda m: n[m.group(1)].replace("\\%", "%"), SHORT_SUMMARY)
    if len(text) > 500:
        raise SystemExit(f"short summary is {len(text)} characters; ESSD allows 500")
    (HERE / "short_summary.txt").write_text(text + "\n", encoding="utf-8")


def pdf():
    cop = HERE / "copernicus"
    if not (cop / "copernicus.cls").exists():
        print("manuscript/copernicus/copernicus.cls missing: download the Copernicus LaTeX package (README.md); no PDF")
        return
    env = dict(os.environ, TEXINPUTS=f"{cop}//:", BSTINPUTS=f"{cop}//:")
    run = lambda *cmd: subprocess.run(cmd, cwd=HERE, env=env, capture_output=True, text=True)
    steps = [("pdflatex", "-interaction=nonstopmode", "manuscript.tex"), ("bibtex", "manuscript"),
             ("pdflatex", "-interaction=nonstopmode", "manuscript.tex"),
             ("pdflatex", "-interaction=nonstopmode", "manuscript.tex")]
    for cmd in steps:
        r = run(*cmd)
    if not (HERE / "manuscript.pdf").exists() or "Fatal error" in r.stdout or "Emergency stop" in r.stdout:
        print(r.stdout[-3000:])
        raise SystemExit("pdflatex failed")
    undefined = sorted(set(re.findall(r"(?:Citation|Reference) `([^']+)' .*undefined", r.stdout)))
    if undefined:
        print("undefined references:", undefined)
    for ext in ("aux", "log", "out", "bbl", "blg"):
        (HERE / f"manuscript.{ext}").unlink(missing_ok=True)
    print("written:", HERE / "manuscript.pdf")


def main():
    style()
    d = grid()
    fig_workflow()
    fig_provenance(d)
    fig_categories(d)
    sh = shares_by_country(d)
    fig_coverage(sh)
    v, r, mad = fig_validation(d)
    s = load_search()
    ct, _ = fig_search(s)
    table_inputs(d)
    table_averages()
    sh.round(4).to_csv(TAB / "coverage_by_country.csv")
    v.round(3).to_csv(TAB / "validation_eurostat.csv")
    n = numbers(d, sh, v, r, mad, s, ct)
    print(json.dumps(n, indent=1, ensure_ascii=False))
    fill(n)
    short_summary(n)
    if "--no-pdf" not in sys.argv:
        pdf()


if __name__ == "__main__":
    main()
