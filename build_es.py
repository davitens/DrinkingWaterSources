"""Spain, municipality by municipality, from SINAC (Sistema de Información Nacional de Aguas de Consumo, Ministerio
de Sanidad), public citizen pages.

    python build_es.py fetch [province ...]   # download pages to data/raw/es_sinac/cache
    python build_es.py parse                  # write data/places_es_communes.csv

For each municipality SINAC lists its distribution networks. Each network page gives the population of the
municipality it serves and its intakes by type with a count, e.g. "Río/Embalse/Canal (1)", "Pozo Entubado (29)".
Counts are intakes, not volumes, so they are not used as weights: a network takes one category when all its intakes
are of that kind, and "Mixed" otherwise. A municipality takes the category that serves more than half of its supplied
population, and "Mixed" otherwise.
"""
import re
import sys
import time
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / "data" / "raw" / "es_sinac" / "cache"
BASE = "https://sinac.sanidad.gob.es/CiudadanoWeb/ciudadano"
DELAY = 0.4                        # seconds between requests
CCAA = range(1, 20)
GROUND = ("pozo", "sondeo", "manantial", "galer", "subterr", "fuente", "mina")
SURFACE = ("río", "rio", "embalse", "canal", "lago", "superfic", "arroyo", "acequia", "presa", "azud")
SEA = ("mar", "desal")


class Fetcher:
    def __init__(self):
        self.s = requests.Session()
        self.s.headers["User-Agent"] = "research data collection (drinking-water sources by municipality)"
        self.s.get(f"{BASE}/informacionAbastecimientoActionEntrada.do", timeout=60)

    def post(self, path, data, cache):
        if cache.exists():
            return cache.read_text(encoding="utf-8")
        for attempt in range(4):
            try:
                time.sleep(DELAY)
                r = self.s.post(f"{BASE}/{path}", data=data, timeout=90)
                r.raise_for_status()
                r.encoding = r.encoding or "utf-8"
                cache.write_text(r.text, encoding="utf-8")
                return r.text
            except requests.RequestException as e:
                print("retry", path, data, e, flush=True)
                time.sleep(10 * (attempt + 1))
        return ""


def options(html):
    return [(v, re.sub(r"\s+", " ", t).strip()) for v, t in re.findall(r"<option value='(\d+)'>([^<]*)</option>", html)]


def fetch(only_provinces):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = Fetcher()
    for ca in CCAA:
        for prov, _ in options(f.post("cargarComboProvinciasAction.do", {"id": ca}, CACHE / f"prov_{ca}.html")):
            if only_provinces and prov not in only_provinces:
                continue
            munis = options(f.post("cargarComboMunicipiosAction.do", {"id": prov}, CACHE / f"munis_{prov}.html"))
            print(f"province {prov}: {len(munis)} municipalities", flush=True)
            for muni, name in munis:
                html = f.post("informacionRedes.do", {"codComunidad": ca, "codProvincia": prov, "codMunicipio": muni,
                                                      "method": "Buscar", "provinciaMapa": ""},
                              CACHE / f"redes_{muni}.html")
                for red in sorted(set(re.findall(r"eleccionRedDistribucion\((\d+)\)", html))):
                    f.post("informacionAbastecimientoActionDetalleRed.do",
                           {"codMunicipio": muni, "codProvincia": prov, "idRed": red, "denMunicipio": name},
                           CACHE / f"red_{muni}_{red}.html")


def kind(label):
    s = label.lower()
    if any(k in s for k in SEA):
        return "Desalinated seawater"
    if any(k in s for k in GROUND):
        return "Groundwater"
    if any(k in s for k in SURFACE):
        return "Surface water"
    return None


def parse_red(html):
    block = html.split("Origen del Agua", 1)[1].split("</fieldset>", 1)[0] if "Origen del Agua" in html else ""
    intakes = [(lab.strip(), int(n)) for lab, n in re.findall(r'literalMsg">([^<]+?)\s*\((\d+)\)</label>', block)]
    sup = html.split("Suministro", 1)[1].split("</table>", 1)[0] if "Suministro" in html else ""
    pop = 0
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", sup, flags=re.S):
        cells = [re.sub(r"<[^>]+>|\s+", " ", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S)]
        if len(cells) >= 2 and re.fullmatch(r"[\d.]+", cells[1]):
            pop += int(cells[1].replace(".", ""))
    gestor = re.search(r"Gestor</td>\s*<td>(.*?)</td>", html, flags=re.S)
    return intakes, pop, re.sub(r"\s+", " ", gestor.group(1)).strip() if gestor else ""


def parse():
    rows, unknown = [], set()
    for redes in sorted(CACHE.glob("redes_*.html")):
        muni = redes.stem.split("_")[1]
        weights, labels, gestores = {}, [], set()
        for red_file in sorted(CACHE.glob(f"red_{muni}_*.html")):
            intakes, pop, gestor = parse_red(red_file.read_text(encoding="utf-8"))
            kinds = {kind(lab) for lab, _ in intakes}
            unknown |= {lab for lab, _ in intakes if kind(lab) is None}
            kinds.discard(None)
            if not kinds:
                continue
            cat = kinds.pop() if len(kinds) == 1 else "Mixed"
            weights[cat] = weights.get(cat, 0) + max(pop, 1)
            labels += [f"{lab} ({n})" for lab, n in intakes]
            gestores.add(gestor)
        if not weights:
            cat = None
        else:
            top, w = max(weights.items(), key=lambda kv: kv[1])
            cat = top if w > 0.5 * sum(weights.values()) else "Mixed"
        rows.append({"country": "ES", "lau_id": f"{int(muni):05d}", "category": cat,
                     "population_by_category": "; ".join(f"{k}: {v}" for k, v in sorted(weights.items())),
                     "intakes": "; ".join(labels[:30]), "operator": "; ".join(sorted(g for g in gestores if g))[:300],
                     "year": 2026, "basis": "SINAC networks: intake types, weighted by population served",
                     "source_url": f"{BASE}/informacionAbastecimientoActionEntrada.do (municipality {muni})"})
    out = pd.DataFrame(rows)
    out.to_csv(ROOT / "data" / "places_es_communes.csv", index=False)
    print("municipalities:", len(out), "| typed:", out["category"].notna().sum())
    print(out["category"].value_counts(dropna=False).to_string())
    if unknown:
        print("intake labels not classified:", sorted(unknown))


if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        fetch(set(sys.argv[2:]))
    else:
        parse()
