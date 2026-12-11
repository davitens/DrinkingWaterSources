#!/usr/bin/env python3
"""Crawl the Tirol water-right register through its open-data plant list.

Tirol is the one Austrian province whose water-right register can be enumerated
by municipality. The TIRIS open-data dataset "Wasserinformationen"
(https://data-tiris.opendata.arcgis.com/datasets/tiris::wasserinformationen-1,
ArcGIS item 53e25c3afab14981a73f05428fc2c6dc) publishes every water-right plant
of the province as a point with

    ANL_ID          the plant id used by the WIS public extract
    ANL_NAME        the plant name
    ANL_TYPE        Quelle / Grundwasseranlage / Fließgewässeranlage / …
    ANL_SUBTYPE     Quellart, Grundwasserentnahme, Versickerung, Einleitung, …
    GEMNR           the municipality code (the GISCO LAU_ID)
    URL_WABU        the public WIS extract URL of the plant

so the plant extracts that the other provinces only serve by id can here be
found by municipality code.

Every public extract
https://wis.tirol.gv.at/wisSrvPublic/wis/wbo_wb_auszug.aspx?ANL_ID=<id>&TYPE=S
shows its whole water-right case ("Teil von" and the "Baum" list of plants),
and the PDF export of an extract
`wbo_wb_auszug_pdf.aspx?ATTR=Y&TREE=Y&…` prints every plant of the case with its
"Name" and "Typ".

The script therefore

 1. downloads the open-data plant list,
 2. for every municipality to work (the open rows of AT.csv, or --municipalities)
    reads the extracts of the municipality's "Trink- oder Nutzwasserbauwerk"
    plants (reservoirs, shafts, collection chambers) to learn the names of the
    water-right cases that serve it,
 3. reads the PDF export of the cases named after the municipality itself.

Output (never committed): /tmp/opencode/tiris_plants.json and
/tmp/opencode/tiris_cases.json. Pages are cached in /tmp/opencode/tiris_cache.

Usage:
    python tirol_crawl.py                    # all open Tirol rows of AT.csv
    python tirol_crawl.py --limit 20         # try 20 first
    python tirol_crawl.py --municipalities 70367:Wattens,70301:Absam
"""
import argparse
import collections
import csv
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
AT_CSV = os.path.join(HERE, "..", "AT.csv")
CACHE = "/tmp/opencode/tiris_cache"
PLANTS = "/tmp/opencode/tiris_plants.json"
OUT = "/tmp/opencode/tiris_cases.json"
FS = ("https://services3.arcgis.com/hG7UfxX49PQ8XkXh/arcgis/rest/services/"
      "Wasserinformationen/FeatureServer/0/query")
FIELDS = "ANL_ID,ANL_NAME,ANL_TYPE,ANL_SUBTYPE,GEMNR,URL_WABU"
BASE = "https://wis.tirol.gv.at/wisSrvPublic/wis/wbo_wb_auszug.aspx?ANL_ID=%s&TYPE=S"
PDF = ("https://wis.tirol.gv.at/wisSrvPublic/wis/wbo_wb_auszug_pdf.aspx"
       "?ATTR=Y&TREE=Y&PICTURE=N&ANL_ID=%s&TYPE=S&GIS=WWW_GIS_URL")
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/124.0 Safari/537.36")


def download_plants():
    """All water-right points of Tirol, 2,000 per request."""
    if os.path.exists(PLANTS) and os.path.getsize(PLANTS) > 1000000:
        return json.load(open(PLANTS))
    out, offset = {}, 0
    while True:
        q = dict(where="1=1", outFields=FIELDS, returnGeometry="false",
                 resultOffset=offset, resultRecordCount=2000, f="json",
                 orderByFields="OBJECTID")
        req = urllib.request.Request(FS + "?" + urllib.parse.urlencode(q),
                                     headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=120) as fh:
            d = json.loads(fh.read().decode("utf-8", "replace"))
        fs = d.get("features", [])
        for f in fs:
            a = f["attributes"]
            out[a["ANL_ID"]] = a
        offset += len(fs)
        print("  %d plants" % len(out), flush=True)
        if not fs or not d.get("exceededTransferLimit"):
            break
        time.sleep(0.3)
    json.dump(out, open(PLANTS, "w"), ensure_ascii=False)
    return out


def fetch(url, name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return open(path, "rb").read()
    for k in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=90) as fh:
                data = fh.read()
            if len(data) < 500:
                raise ValueError("short page")
            open(path, "wb").write(data)
            return data
        except Exception as exc:  # noqa: BLE001
            print("  retry %s (%s): %s" % (url, k + 1, exc), file=sys.stderr)
            time.sleep(1 + 2 * k)
    return b""


def text_lines(page):
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", page)
    t = re.sub(r"(?i)<br\s*/?>", "\n", t)
    t = re.sub(r"(?i)</t[dh]>", "\n", t)
    t = re.sub(r"(?i)</tr>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t).replace("\xa0", " ")
    return [ln.strip() for ln in t.split("\n") if ln.strip()]


def field(ls, label):
    for i, ln in enumerate(ls):
        if ln.rstrip(":").strip().lower() == label.lower():
            for nxt in ls[i + 1:i + 4]:
                if nxt and not nxt.endswith(":"):
                    return nxt
    return ""


def read_case(anl_id):
    """(parent case of the selected plant, the case's plant names)."""
    raw = fetch(BASE % anl_id, anl_id + ".html")
    if not raw:
        return None, None
    page = raw.decode("utf-8", "replace")
    ls = text_lines(page)
    if any("nicht in der Kategorie" in l for l in ls):
        return None, None
    part = field(ls, "Teil von")
    try:
        i = ls.index("Baum:")
        tree = ls[i + 1:i + 400]
    except ValueError:
        tree = []
    return part, tree


def parse_pdf(anl_id):
    """[(name, anl_id, typ)] of every plant in the case's PDF export."""
    raw = fetch(PDF % anl_id, anl_id + ".pdf")
    if not raw or not raw.startswith(b"%PDF"):
        return []
    path = os.path.join(CACHE, anl_id + ".pdf")
    txt = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True,
                         text=True).stdout
    out, name, pid, typ = [], None, None, None

    def flush():
        if name:
            out.append((name, pid or "", typ or ""))

    for ln in txt.split("\n"):
        m = re.match(r"^\s*Name:\s+(.*\S)\s*$", ln)
        if m:
            flush()
            name, pid, typ = m.group(1), None, None
            continue
        m = re.match(r"^\s*ID/lfd\. Nr\.:\s+(\S+)", ln)
        if m and name and not pid:
            pid = m.group(1)
            continue
        m = re.match(r"^\s*Typ:\s+(.*\S)\s*$", ln)
        if m and name and not typ:
            typ = m.group(1).strip()
    flush()
    return out


def name_regex(name):
    """Regex for the municipality name; also accepts the short form without
    "am/ an der/ im …" and both St./Sankt spellings."""
    def tok(t):
        if t.lower().rstrip(".") in ("st", "sankt"):
            return r"(?:St\.?|Sankt)"
        return re.escape(t)
    full = r"\s+".join(tok(t) for t in name.split())
    base = re.split(r"\s+(?:an der|am|im|ob der|bei|in|an|ob|unter|vor)\s+", name)[0]
    if base != name:
        alt = r"\s+".join(tok(t) for t in base.split())
        return re.compile(r"(?<![A-Za-zÄÖÜäöüß])(?:" + full + "|" + alt
                          + r")(?![A-Za-zÄÖÜäöüß])", re.I)
    return re.compile(r"(?<![A-Za-zÄÖÜäöüß])" + full + r"(?![A-Za-zÄÖÜäöüß])", re.I)


# intake types in the register
GW = re.compile(r"(?i)^Quelle\b|Grundwasseranlage - Grundwasserentnahme")
SW = re.compile(r"(?i)^Fließgewässeranlage - Entnahme|Seewasser|^Speicher")
# plants that are not intakes of the supply: abandoned, unused, emergency,
# protection zones, sampling points
SKIP = re.compile(r"(?i)^(aufgelassen|ungenutzt|ehemalig|nicht mehr)|Ersatz|"
                  r"Reserve|Notversorgung|Schöpfprobe|^Probe|Mess|"
                  r"^(Schutzgebiet|Schongebiet|Wasserschongebiet)|"
                  r"Ww\. Beschränkung")
GW_NAME = re.compile(r"(?i)quelle|quellen|brunnen|bründl|brünndl|bergwässer|"
                     r"tiefbrunnen|grundwasser")


def classify(plants, fs):
    g, s, unknown, ignored = [], [], [], []
    for name, pid, typ in plants:
        t = typ or (fs.get(pid, {}) or {}).get("ANL_TYPE", "")
        sub = (fs.get(pid, {}) or {}).get("ANL_SUBTYPE", "")
        full = (t + " - " + sub) if t and sub and sub not in t else t
        if SKIP.search(name) or SKIP.search(full):
            ignored.append((name, full))
            continue
        if GW.match(full):
            g.append((name, full))
        elif SW.match(full):
            s.append((name, full))
        elif GW_NAME.search(name):
            g.append((name, full or "name only"))
        else:
            unknown.append((name, full))
    return g, s, unknown, ignored


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--municipalities", default="")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--offset", type=int, default=0)
    args = ap.parse_args()

    plants = download_plants()
    by_gem = collections.defaultdict(list)
    for a in plants.values():
        by_gem[a["GEMNR"]].append(a)

    todo = []
    if args.municipalities:
        for spec in args.municipalities.split(","):
            gem, name = spec.split(":", 1)
            todo.append((gem, name))
    else:
        for r in csv.DictReader(open(AT_CSV)):
            if r["status"] == "no source found" and r["lau_id"].startswith("7"):
                todo.append((r["lau_id"], r["municipality"]))
    todo = todo[args.offset:]
    if args.limit:
        todo = todo[:args.limit]

    store = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for gem, muni in todo:
        feats = [a for a in by_gem.get(gem, [])
                 if a["ANL_TYPE"] == "Trink- oder Nutzwasserbauwerk"]
        feats.sort(key=lambda a: (0 if a["ANL_SUBTYPE"] in
                                  ("Quellsammelbehälter", "Behälter") else 1,
                                  a["ANL_NAME"] or ""))
        rx = name_regex(muni)
        cases = {}
        for a in feats[:14]:
            part, tree = read_case(a["ANL_ID"])
            if not tree:
                continue
            case = re.sub(r"\s+", " ", (tree[0] if tree else part) or "").strip()
            if case and case not in cases:
                cases[case] = a["ANL_ID"]
        mine = {c: p for c, p in cases.items()
                if rx.search(c) and re.search(r"(?i)\bWVA\b|Wasserversorg", c)}
        rec = dict(gem=gem, muni=muni, cases=cases, mine=mine, results={})
        for case, aid in mine.items():
            g, s, unk, ign = classify(parse_pdf(aid), plants)
            rec["results"][case] = dict(
                anl_id=aid, total=len(parse_pdf(aid)),
                gw=[n for n, _ in g], gw_typ=[t for _, t in g],
                sw=[n for n, _ in s], sw_typ=[t for _, t in s],
                unknown=[n for n, _ in unk], ignored=[n for n, _ in ign])
        store[gem] = rec
        verdict = "-"
        gs = [(k, len(v["gw"]), len(v["sw"])) for k, v in rec["results"].items()]
        if gs:
            verdict = "G" if all(s == 0 and g > 0 for _, g, s in gs) else (
                "S" if all(g == 0 and s > 0 for _, g, s in gs) else "?")
        print("%s %s %-28s cases=%d mine=%d %s %s" % (
            "OK" if verdict == "G" else "  ", gem, muni, len(cases), len(mine),
            verdict, gs), flush=True)
        json.dump(store, open(OUT, "w"), ensure_ascii=False, indent=1)
    json.dump(store, open(OUT, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
