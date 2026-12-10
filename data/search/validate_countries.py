#!/usr/bin/env python3
"""Read-only validation of the search files in data/search/.

    python data/search/validate_countries.py              # every <CC>.csv and <CC>_<REGION>.csv
    python data/search/validate_countries.py PT_PT11 MK   # only these

It does not modify any file. It checks schema, uniqueness, allowed values, that found rows have evidence and a URL,
that lau_id exists in the GISCO LAU 2021 list (lau_2021_list.csv) for countries that have LAU units, and, when a
municipality list was saved in <STEM>/municipalities.csv (or <CC>/municipalities.csv), that every listed unit has a row.
Exit code 1 if anything is wrong.
"""
import sys
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
COLS = [
    "country", "lau_id", "municipality", "population", "current_category",
    "current_value_type", "found_category", "confidence", "evidence",
    "source_name", "source_url", "year", "status", "notes",
]
CATEGORIES = {"", "Groundwater", "Surface water", "Mixed", "Bank filtration", "Desalinated seawater"}
STATUS = {"found", "needs check", "no source found"}
CONFIDENCE = {"", "high", "medium", "low"}

stems = sys.argv[1:] or sorted(p.stem for p in [*BASE.glob("??.csv"), *BASE.glob("??_*.csv")])
lau = pd.read_csv(BASE / "lau_2021_list.csv", dtype=str)
lau["CNTR_CODE"] = lau["CNTR_CODE"].replace({"EL": "GR"})
ok = True


def bad(msg, rows=None):
    global ok
    ok = False
    print("ERROR", msg)
    if rows is not None and len(rows):
        print(rows.head(10).to_string(index=False))


for stem in stems:
    path = BASE / f"{stem}.csv"
    print(f"\n=== {stem} ===")
    if not path.exists():
        bad(f"missing: {path}")
        continue
    d = pd.read_csv(path, dtype=str).fillna("")
    print(f"rows: {len(d)} | unique lau_id: {d['lau_id'].nunique() if 'lau_id' in d else 0}")

    if list(d.columns) != COLS:
        bad(f"header must be exactly: {','.join(COLS)}")
        continue
    cc = {"EL": "GR"}.get(stem[:2], stem[:2])   # Greek files may be named EL_..., rows use GR
    if set(d["country"].replace({"EL": "GR"})) != {cc}:
        bad(f"country column must be {cc} everywhere, found {sorted(set(d['country']))}")
    bad("duplicate lau_id", d[d["lau_id"].duplicated(keep=False)][["lau_id", "municipality"]]) \
        if d["lau_id"].duplicated().any() else None
    for col, allowed in [("found_category", CATEGORIES), ("status", STATUS), ("confidence", CONFIDENCE)]:
        print(f"\n{col}:\n" + d[col].replace("", "(blank)").value_counts().to_string())
        if not set(d[col]) <= allowed:
            bad(f"{col} has values outside {sorted(allowed)}: {sorted(set(d[col]) - allowed)}")

    f = d[d["status"] == "found"]
    miss = f[(f["source_url"] == "") | (f["evidence"] == "") | (f["found_category"] == "")]
    if len(miss):
        bad("found rows without category, evidence or URL", miss[["lau_id", "municipality"]])
    nohttp = d[(d["source_url"] != "") & ~d["source_url"].str.startswith("http")]
    if len(nohttp):
        bad("source_url must start with http", nohttp[["lau_id", "source_url"]])
    cat_not_found = d[(d["status"] != "found") & (d["found_category"] != "")]
    if len(cat_not_found):
        print(f"note: {len(cat_not_found)} rows have a category but status is not 'found' (ignored by the merge)")

    pop = pd.to_numeric(d["population"], errors="coerce").fillna(0)
    share = pop[d["status"] == "found"].sum() / pop.sum() if pop.sum() else float("nan")
    print("\nsourced population: no populations in the file" if share != share else
          f"\nsourced population (status found): {share:.0%} of the file's population (target about 80%)")

    known = set(lau.loc[lau["CNTR_CODE"] == cc, "LAU_ID"])
    if known:
        unknown = d[~d["lau_id"].isin(known)]
        if len(unknown):
            bad("lau_id not in lau_2021_list.csv (check leading zeros)", unknown[["lau_id", "municipality"]])

    lst = next((p for p in [BASE / stem / "municipalities.csv", BASE / cc / "municipalities.csv"] if p.exists()), None)
    if lst:
        m = pd.read_csv(lst, dtype=str).fillna("")
        idcol = next((c for c in ["lau_id", "LAU_ID"] if c in m.columns), m.columns[0])
        expected, actual = set(m[idcol]), set(d["lau_id"])
        print(f"\nlist {lst.relative_to(BASE)}: {len(expected)} | covered: {len(expected & actual)} "
              f"| missing: {len(expected - actual)} | extra: {len(actual - expected)}")
        if expected - actual and stem == lst.parent.name:
            bad(f"municipalities in the list without a row, first: {sorted(expected - actual)[:10]}")
    else:
        print(f"\n(no municipality list at {stem}/municipalities.csv)")

print("\nALL OK" if ok else "\nPROBLEMS FOUND")
sys.exit(0 if ok else 1)
