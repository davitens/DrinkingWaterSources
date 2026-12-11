#!/usr/bin/env python3
"""Turn the crawled WIS Tirol water-right cases into evidence for build_at.py.

Reads /tmp/opencode/tiris_cases.json (written by tirol_crawl.py) and
data/search/AT.csv, and proposes one row per Tirol municipality whose own water
supply case in the register consists of springs and/or groundwater wells only:

* the case must be named after the municipality itself ("WVA <municipality>",
  "Gemeinde-WVA …"), so that a hamlet's or a private hotel's case cannot type
  the municipality;
* every intake plant of the case must be a spring ("Quelle …") or a groundwater
  well ("Grundwasseranlage - Grundwasserentnahme …"); abandoned, unused and
  emergency plants are skipped, and a case that names a river, lake or reservoir
  intake stays unresolved.

Municipalities that already have a row are left alone. The result is written to
AT/tirol_evidence.py (imported by build_at.py) and printed as a summary.

Run: python tirol_rows.py [--write] [--min-pop N]
"""
import argparse
import collections
import csv
import json
import re
import os

HERE = os.path.dirname(os.path.abspath(__file__))
AT_CSV = os.path.join(HERE, "..", "AT.csv")
CASES = "/tmp/opencode/tiris_cases_d.json"
CASES_B = "/tmp/opencode/tiris_cases_d2.json"
OUT = os.path.join(HERE, "tirol_evidence.py")
SRC = "Amt der Tiroler Landesregierung, Wasserbuch (WIS Tirol), plant list from TIRIS open data"
YEAR = "2026"


# A case named after the municipality can still be a private or a sectoral plant
# (a farm cooperative, an industrial park, a hotel, a snowmaking reservoir). Those
# must not type the municipality.
BAD_CASE = re.compile(r"(?i)Agrargemeinschaft|Gewerbepark|Camping|Hotel|Gasthaus|"
                      r"Gasthof|Bergstation|Seilbahn|Beschneiung|Betriebsanlage|"
                      r"Swarovski|Kläranlage|Schule|Hof\b|Alpe\b|Hütte")


# plants that are not intakes of the supply: protection zones, monitoring and
# sampling points, abandoned or deleted records
NOT_INTAKE = re.compile(r"(?i)^(Schutzgebiet|Schongebiet|Wasserschongebiet|Ww\. "
                        r"Beschränkung|gelöscht|aufgelassen|ungenutzt|Schöpfprobe|"
                        r"Messstelle|Probe)")


def intake_pairs(v):
    """(name, type) of the intake plants of one case, protection zones and
    abandoned/monitoring records removed."""
    out = []
    seen = set()
    for n, t in zip(v["gw"], v["gw_typ"]):
        if NOT_INTAKE.search(n) or NOT_INTAKE.search(t):
            continue
        if n in seen:
            continue
        seen.add(n)
        out.append((n, t))
    return out


ROOT = re.compile(r"\((\d+/\d+\s+[^()]*)\)\s*$")


def case_root(case):
    """The water-right case of a parent chain: "HB Höpperg (2/651 WVA Haiming)"
    -> "2/651 WVA Haiming"."""
    m = ROOT.search(case)
    return m.group(1).strip() if m else case


def quote_list(names, limit=4):
    names = [n for n in names if n]
    shown = names[:limit]
    txt = ", ".join('"%s"' % n for n in shown)
    if len(names) > limit:
        txt += " and %d more" % (len(names) - limit)
    return txt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--min-pop", type=int, default=0)
    args = ap.parse_args()

    store = {}
    for path in (CASES, CASES_B):
        if os.path.exists(path):
            store.update(json.load(open(path)))
    rows = {r["lau_id"]: r for r in csv.DictReader(open(AT_CSV))}

    proposed, unresolved = [], []
    for gem, rec in sorted(store.items()):
        row = rows.get(gem)
        if not row or row["status"] != "no source found":
            continue
        if args.min_pop and int(float(row["population"] or 0)) < args.min_pop:
            continue
        results = rec.get("results") or {}
        if not results:
            unresolved.append((row["municipality"], "no supply case found"))
            continue
        gw, sw, cases, kinds = [], [], [], {}
        for case, v in sorted(results.items(), key=lambda kv: -len(kv[1]["gw"])):
            if BAD_CASE.search(case) or BAD_CASE.search(case_root(case)):
                continue
            pairs = intake_pairs(v)
            if not pairs and not v["sw"]:
                continue
            cases.append(case)
            for n, t in pairs:
                gw.append(n)
                kinds[t] = kinds.get(t, 0) + 1
            sw += v["sw"]
        if not gw and not sw:
            unresolved.append((row["municipality"], "case lists no intake plant"))
            continue
        if sw:
            unresolved.append((row["municipality"],
                               "case names a surface-water intake: " + "; ".join(sw[:3])))
            continue
        main_case = max((kv for kv in results.items() if not BAD_CASE.search(kv[0])),
                        key=lambda kv: len(kv[1]["gw"]))
        case, v = main_case
        case = case_root(case)
        typ_kinds = sorted({t.split(" - ")[0] for t in kinds if t and t != "name only"})
        others = [c for c in cases if c != case]
        ev = ('WIS Tirol public water-right extract of the case "%s": its supply plants are %s'
              % (case, quote_list(gw)))
        ev += ("; the register types them %s."
               % (" / ".join('"%s"' % t for t in typ_kinds) if typ_kinds
                  else "as springs and groundwater wells"))
        ev += (" No well field, river, lake or reservoir intake appears in the case.")
        note = ("The water-right record of the municipality's own water supply plant (case "
                '"%s"); springs and groundwater wells both count as groundwater. The register '
                "lists the plant's permitted intakes, not how much of the municipal demand each "
                "covers, and separate cases (hamlets, cooperatives, private hotels) are not "
                "counted, so the row is `medium`." % case)
        if others:
            note += (" The municipality's further cases %s list springs or wells as well and are "
                     "included in the count." % ", ".join('"%s"' % c for c in others))
        note += (" Plant types read from the same case's PDF export: %s"
                 % ("https://wis.tirol.gv.at/wisSrvPublic/wis/wbo_wb_auszug_pdf.aspx"
                    "?ATTR=Y&TREE=Y&PICTURE=N&ANL_ID=%s&TYPE=S&GIS=WWW_GIS_URL" % v["anl_id"]))
        proposed.append(dict(
            muni=row["municipality"], lau_id=gem, cat="Groundwater", conf="medium",
            ev=ev, note=note,
            url="https://wis.tirol.gv.at/wisSrvPublic/wis/wbo_wb_auszug.aspx?ANL_ID=%s&TYPE=S"
                % v["anl_id"],
            case=case, n=len(gw)))

    print("municipalities crawled:", len(store))
    print("proposed rows:", len(proposed),
          "(%.0f people)" % sum(int(float(rows[p["lau_id"]]["population"] or 0))
                                for p in proposed))
    print("unresolved:", len(unresolved))
    for m, why in unresolved[:15]:
        print("   %-30s %s" % (m, why))
    for p in proposed[:10]:
        print("   %-28s %-34s %s" % (p["muni"], p["case"], p["n"]))

    if args.write:
        with open(OUT, "w") as fh:
            fh.write('"""WIS Tirol water-right evidence, generated by tirol_rows.py - do not edit.\n\n'
                     'One row per Tirol municipality whose own water supply case in the public\n'
                     'water-right register of Tirol consists of springs and/or groundwater wells.\n'
                     'The plant id of each case comes from the TIRIS open data "Wasserinformationen".\n"""\n\n')
            fh.write('YEAR = "%s"\nSRC = "%s"\n\n' % (YEAR, SRC))
            fh.write("ROWS = [\n")
            for p in proposed:
                fh.write("    dict(muni=%r, lau_id=%r, cat=%r, conf=%r, ev=%r, "
                         "note=%r, url=%r),\n"
                         % (p["muni"], p["lau_id"], p["cat"], p["conf"], p["ev"],
                            p["note"], p["url"]))
            fh.write("]\n")
        print("written", OUT)


if __name__ == "__main__":
    main()
