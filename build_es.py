"""Spain, municipality by municipality, from SINAC (Sistema de Información Nacional de Aguas de Consumo, Ministerio
de Sanidad), public citizen pages.

    python build_es.py fetch [province ...]   # download pages to data/raw/es_sinac/cache
    python build_es.py parse                  # write data/places_es_communes.csv

For each municipality SINAC lists its distribution networks. Each network page gives the population of the
municipality it serves and its intakes by type with a count, e.g. "Río/Embalse/Canal (1)", "Pozo Entubado (29)".
Counts are intakes, not volumes, so they are not used as weights: a network takes one category when all its intakes
are of that kind. A network with intakes of several kinds (or of an unknown kind) is not "Mixed": having both kinds
says nothing about which is above 50% (CONTRIBUTING.md, "How to read the source's words"). Such a network is resolved
only by its operator's own published majority statement (OPERATOR_MAJORITY), and only when the network has an intake
of that kind (OPERATOR_MEMBERS when SINAC does not name the operator: by its published member list); otherwise it
stays unresolved. A municipality takes the category that serves more than half of its
supplied population (unresolved networks count in the total), and no value otherwise.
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


# Operator statements for networks with several kinds of intake (bulk-supplier rule, CONTRIBUTING.md). Key: text in the
# SINAC "Gestor" field. Each entry was read on the cited page; utility-level, so low confidence.
OPERATOR_MAJORITY = {
    "CANAL DE ISABEL II": (
        "Surface water", 2021,
        "Canal de Isabel II: the 13 reservoirs on the Lozoya, Jarama-Sorbe, Guadalix, Manzanares, Guadarrama-Aulencia "
        "and Alberche, 'de donde procede más del 90 % del agua suministrada a la red'; groundwater is support in droughts",
        "https://gestiona3.madrid.org/bvirtual/BVCM050506.pdf"),
    "AIGÜES DE BARCELONA": (
        "Surface water", 2023,
        "Aigües de Barcelona: 'en un año normal, el 95% del consumo de agua suministrada en Barcelona y su área "
        "metropolitana está vinculado a los recursos convencionales (un 74% agua superficial y un 21% agua "
        "subterránea) y solo un 5% al agua desalinizada'; in the 2023 drought 19% surface, 23% groundwater, 33% "
        "desalinated, 25% regenerated",
        "https://www.aiguesdebarcelona.cat/documents/42802/481302/Memoria-Explotacion-AB-2023.pdf"),
    "EMASESA": (
        "Surface water", 2025,
        "EMASESA: 'Recogemos el agua de lluvia en los más de 2.280 km² de superficie de las cuencas receptoras "
        "repartidas entre los 6 embalses de los que disponemos' (101.05 hm³ captured in 2025); it supplies Sevilla "
        "and the 11 municipalities listed at https://www.emasesa.com/conocenos/sobre-emasesa/poblaciones-abastecidas/",
        "https://www.emasesa.com/gestion-del-agua/ciclo-integral-del-agua/captacion/"),
    "EMASAGRA": (
        "Surface water", 2026,
        "Emasagra (Granada): 'Los embalses de Canales y Quéntar constituyen las principales fuentes de captación de "
        "agua para la ciudad de Granada y su área metropolitana', while 'el acuífero de la Vega de Granada "
        "constituye el reservorio de emergencia para casos de sequía' — an emergency reserve, so not counted; the "
        "page adds that this guarantees supply 'a toda el área servida por Emasagra' (read 2026-12-10)",
        "https://www.emasagra.es/captacion"),
    "AQUAVALL": (
        "Surface water", 2026,
        "Aquavall (Valladolid): 'En la ciudad de Valladolid la captación de agua se obtiene del canal de Castilla y "
        "del canal del Duero ambas por gravedad. Con tomas alternativas en el rio Pisuerga y en el rio Duero'; the "
        "Canal de Castilla plant 'produce el 70% del agua que se consume en Valladolid' and the San Isidro plant on "
        "the Canal del Duero 'produce el 30% restante' (read 2026-12-10)",
        "https://aquavall.es/captacion/"),
    "SERVICIOS DE LA COMARCA DE PAMPLONA": (
        "Surface water", 2024,
        "Servicios de la Comarca de Pamplona (SCPSA, the Mancomunidad's operator): 'La procedencia del agua en el año "
        "2024 fue un 40,4% desde la Estación de Tratamiento de Agua Potable (ETAP) de Urtasun (11.702.599 m3), un "
        "28,8% desde la ETAP Egillor (8.315.530 m3) y 30,8% desde la ETAP Tiebas (8.858.624 m3)' — Urtasun treats the "
        "Eugi reservoir (río Arga) and Tiebas the Itoiz reservoir/Canal de Navarra, so 71,2% surface; Egillor treats "
        "the Arteta spring, a groundwater source. The Mancomunidad's 'De dónde viene el agua' page names the same "
        "three sources (https://www.mcp.es/agua/ciclo-integral/de-donde-viene-el-agua)",
        "https://www.mcp.es/agua/noticias/en-2024-se-produjeron-28876753-m3-agua-la-cantidad-mas-baja-del-siglo"),
    "EMASA": (
        "Surface water", 2023,
        "EMASA (Málaga): 'un 84,20% [del caudal utilizado en 2023] GUADALHORCE', 'CASASOLA 4,65%', 'LIMONERO "
        "1,34%', 'RECURSOS PROPIOS (POZOS Y RÍOS) 9,71%' — the Guadalhorce reservoirs (Guadalteba, Casasola, "
        "Guadalhorce, Conde de Guadalhorce) are surface water, so ~90% of the water EMASA puts into its network is "
        "surface (Estado de Información No Financiera 2023, pp. 29-31)",
        "https://www.emasa.es/wp-content/uploads/2024/06/Estado-de-Informacion-No-Financiera-2023-EMASA.pdf"),
    "EMUASA": (
        "Surface water", 2024,
        "EMUASA (Aguas de Murcia): 'La Mancomunidad de Canales del Taibilla suministra anualmente un 75% de la "
        "producción total' (dosier 'Captación y producción de agua', also on https://www.emuasa.es/captacion) and "
        "'El abastecimiento de agua potable a la población corresponde en un 25 % al agua del Trasvase Tajo-Segura, "
        "captada … y tratada a través de la ETAP La Contraparada'; the MCT's own 2024 report splits its water as "
        "'El 45,2% procedente de la desalación de agua del mar, el 34,6% del Trasvase Tajo-Segura y el 20,2% del río "
        "Taibilla', so 75% × 54,8% + 25% ≈ 66% comes from rivers and transfers (surface water)",
        "https://www.emuasa.es/documents/771023/771946/6+CAPTACI%C3%93N+Y+PRODUCCI%C3%93N+DE+AGUA.pdf/5a026cec-1fe1-1887-9698-7032a1babeeb"),
    "EMALSA": (
        "Desalinated seawater", 2024,
        "EMALSA (Las Palmas de Gran Canaria): 'Más del 85% del agua que se consume en la ciudad procede de este "
        "sistema' [la desalación], and, on its other page, 'Más del 85% del agua que se consume en Las Palmas de Gran "
        "Canaria procede del mar. En algunas zonas, ese porcentaje alcanza el 100%' "
        "(https://emalsa.es/emalsa-permite-abastecer-a-mas-de-400-000-personas-con-unos-27-000-millones-de-litros-al-ano/); "
        "the remaining 15% is groundwater",
        "https://emalsa.es/la-desalacion-la-fabrica-de-agua-que-sostiene-a-las-palmas-de-gran-canaria/"),
    "EMPRESA PROVINCIAL DE AGUAS DE CÓRDOBA": (
        "Surface water", 2026,
        "Aguas de Córdoba (Emproacsa): 'El agua llega a los municipios de la provincia a través de tres sistemas de "
        "abastecimiento y distribución: Norte (embalses de Sierra Boyera, Puente Nuevo y La Colada), Oriental "
        "(embalse de Martín Gonzalo) y Sur (embalse de Iznájar y manantiales de La Hoz y Fuente Alhama)' and 'El agua "
        "es captada de cuatro embalses y dos manantiales'; its four plants treat reservoir water for 72.364, 5.846, "
        "42.500 and 251.700 inhabitants, the springs being a complement of the Iznájar system",
        "https://aguasdecordoba.es/la-empresa/servicios/abastecimiento-en-alta/"),
}

# Operators whose SINAC "Gestor" text does not name them (Bizkaia networks show "EKUIS…"): applied by the municipalities
# the operator lists as its members. Key -> (INE codes, rule as in OPERATOR_MAJORITY).
OPERATOR_MEMBERS = {
    "ENS D'ABASTAMENT D'AIGUA TER-LLOBREGAT": (
        set("""08001 08003 08005 08009 08013 08019 08023 08025 08029 08030 08031 08032 08033 08041 08042 08043 08046
        08051 08054 08063 08066 08068 08069 08072 08074 08075 08076 08086 08088 08091 08094 08096 08102 08105 08106
        08107 08108 08114 08115 08118 08119 08121 08123 08124 08125 08126 08135 08136 08145 08148 08153 08155 08156
        08157 08158 08159 08161 08162 08164 08165 08167 08169 08172 08174 08180 08181 08184 08187 08196 08197 08198
        08205 08206 08208 08209 08214 08219 08222 08227 08230 08231 08234 08238 08240 08245 08248 08249 08252 08256
        08260 08263 08264 08267 08270 08273 08279 08281 08282 08288 08292 08296 08304 08305 08307 08902 08904 08905
        17023 25167""".split()),
        ("Surface water", 2023,
         "ATL (Ens d'Abastament d'Aigua Ter-Llobregat): its 2023 environmental declaration accounts for the water it "
         "captures as 'Riu Ter 95,40 hm3 … 42,89%', 'Riu Llobregat 46,34 hm3 … 20,83%', 'Mar Mediterrani 75,42 hm3 "
         "… 33,91%' and 'Altres 5,26 hm3 … 2,36%' — 63,72% from the Ter and Llobregat rivers, so surface water is the "
         "majority even in a drought year with the desalination plants at full output (share: "
         "https://www.atl.cat/declaracio-ambiental-2023_48880.pdf); applied to the municipalities "
         "the Sindicatura de Comptes lists as receiving ATL water in 2022 (annex 6.3, 'Cabals distribuïts per "
         "municipi': 110 municipalities, of which 109 are listed here — Barcelona, Montcada i Reixac, Montgat and "
         "Santa Coloma de Gramenet come under 'AMB Àmbit Agbar'; the joint 'Lloret-Tossa' supply point and the "
         "industrial 'Martorelles-Cobega' point are left out)",
         "https://www.sindicatura.cat/documents/36414/85841/2025_12_ca.pdf")),
    "CONSORCIO DE AGUAS BILBAO BIZKAIA": (
        set("""48001 48002 48004 48006 48007 48011 48012 48013 48014 48015 48016 48017 48018 48020 48021 48023 48024
        48025 48026 48027 48028 48029 48030 48031 48032 48033 48035 48036 48037 48038 48040 48041 48042 48043 48044 48045
        48046 48047 48048 48049 48050 48052 48053 48054 48055 48056 48057 48059 48060 48061 48062 48063 48065 48066 48067
        48068 48069 48070 48071 48073 48074 48076 48077 48078 48080 48081 48082 48083 48084 48085 48086 48087 48088 48089
        48090 48091 48092 48093 48094 48095 48096 48097 48901 48902 48903 48904 48905 48906 48907 48908 48909 48910 48911
        48912 48913 48914 48915""".split()),
        ("Surface water", 2022,
         "Consorcio de Aguas Bilbao Bizkaia: the Ullibarri-Gamboa and Santa Engracia reservoirs (Zadorra system) "
         "'almacenan el 90% del agua que el Consorcio de Aguas distribuye' (101.99 hm³ captured in 2022); applied to the "
         "97 member municipalities listed under 'Los siguientes municipios forman parte del CABB' at "
         "https://www.consorciodeaguas.eus/quienes-somos/el-consorcio/ (Usansolo, created in 2022, is not a LAU 2021 unit)",
         "https://www.consorciodeaguas.eus/gestion-del-agua/embalses/")),
}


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


def operator_rule(gestor, kinds, lau_id):
    for key, rule in OPERATOR_MAJORITY.items():
        if key in gestor.upper() and rule[0] in kinds:
            return key, rule
    for key, (members, rule) in OPERATOR_MEMBERS.items():
        if lau_id in members and rule[0] in kinds:
            return key, rule
    return None, None


def parse():
    rows, unknown = [], set()
    files = {}
    for red_file in CACHE.glob("red_*.html"):
        files.setdefault(red_file.stem.split("_")[1], []).append(red_file)
    for redes in sorted(CACHE.glob("redes_*.html")):
        muni = redes.stem.split("_")[1]
        weights, labels, gestores, rules, total = {}, [], set(), {}, 0
        for red_file in sorted(files.get(muni, [])):
            intakes, pop, gestor = parse_red(red_file.read_text(encoding="utf-8"))
            if not intakes:
                continue
            kinds = {kind(lab) for lab, _ in intakes}
            unknown |= {lab for lab, _ in intakes if kind(lab) is None}
            total += max(pop, 1)
            labels += [f"{lab} ({n})" for lab, n in intakes]
            gestores.add(gestor)
            if len(kinds) == 1 and None not in kinds:
                cat = kinds.pop()
            else:
                key, rule = operator_rule(gestor, kinds, f"{int(muni):05d}")
                if not rule:
                    weights["unresolved"] = weights.get("unresolved", 0) + max(pop, 1)
                    continue
                cat, rules[key] = rule[0], rule
            weights[cat] = weights.get(cat, 0) + max(pop, 1)
        typed = {k: v for k, v in weights.items() if k != "unresolved"}
        cat = None
        if typed:
            top, w = max(typed.items(), key=lambda kv: kv[1])
            cat = top if w > 0.5 * total else None
        basis = "SINAC networks: intake types, weighted by population served"
        if rules:
            basis += "; networks with several kinds resolved by the operator's statement: " + " | ".join(
                f"{r[2]} ({r[3]}, {r[1]})" for r in rules.values())
        rows.append({"country": "ES", "lau_id": f"{int(muni):05d}", "category": cat,
                     "population_by_category": "; ".join(f"{k}: {v}" for k, v in sorted(weights.items())),
                     "intakes": "; ".join(labels[:30]), "operator": "; ".join(sorted(g for g in gestores if g))[:300],
                     "year": 2026, "basis": basis,
                     "source_url": f"{BASE}/informacionAbastecimientoActionEntrada.do (municipality {muni})",
                     "operator_rule": "; ".join(rules)})
    out = pd.DataFrame(rows)
    out.to_csv(ROOT / "data" / "places_es_communes.csv", index=False)
    print("municipalities:", len(out), "| typed:", out["category"].notna().sum(),
          "| typed through an operator statement:", (out["operator_rule"] != "").sum())
    print(out["category"].value_counts(dropna=False).to_string())
    if unknown:
        print("intake labels not classified:", sorted(unknown))


if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        fetch(set(sys.argv[2:]))
    else:
        parse()
