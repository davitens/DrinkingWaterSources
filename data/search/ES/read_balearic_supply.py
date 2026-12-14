"""Balearic Islands: the origin of the municipal water supply, per municipality and year.

The Direcció General de Recursos Hídrics (Govern de les Illes Balears) publishes, on its water portal, one workbook per
island with a row per municipality and year and the volume supplied from each origin in hm3:

    https://www.caib.es/sites/aigua/es/abastecimiento_distribucian_potabilizacian/
    Mallorca     archivopub.do?ctrl=MCRST259ZI474964&id=474964   (xlsx)
    Menorca      archivopub.do?ctrl=MCRST259ZI474965&id=474965   (ods)
    Eivissa      archivopub.do?ctrl=MCRST259ZI474990&id=474990   (ods)
    Formentera   archivopub.do?ctrl=MCRST259ZI474991&id=474991   (ods)

Columns: Subterránea, Desalinizada, Superficial, Potabilizada, Indiferenciada (Mallorca also has Indiferenciada before
Superficial). "Potabilizada" and "Indiferenciada" state no kind, so they count as unresolved in the denominator, like the
unresolved networks of SINAC. A kind above half of the volume supplied is the municipality's category.

The 2024 result is what build_es.py uses (BALEARIC_SUPPLY, only for the municipalities that were still blank); this script
prints the whole table so it can be re-checked after each yearly update.

    python data/search/ES/read_balearic_supply.py [path-to-downloaded-workbooks]

Read-only helper: it does not write any file. `pip install odfpy` is needed for the .ods islands.
"""
import sys
from pathlib import Path

import pandas as pd

FILES = {
    "mallorca": "https://www.caib.es/sites/aigua/archivopub.do?ctrl=MCRST259ZI474964&id=474964",
    "menorca": "https://www.caib.es/sites/aigua/archivopub.do?ctrl=MCRST259ZI474965&id=474965",
    "eivissa": "https://www.caib.es/sites/aigua/archivopub.do?ctrl=MCRST259ZI474990&id=474990",
    "formentera": "https://www.caib.es/sites/aigua/archivopub.do?ctrl=MCRST259ZI474991&id=474991",
}


def num(value):
    text = str(value).strip().replace(",", ".")
    if text in ("", "-", "nan", "None"):
        return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def read_island(path):
    """Rows of (municipality, year, origin volumes). The municipality name is written once per block, and in several
    islands it is split over two consecutive rows ("SANT ANTONI" / "DE PORTMANY"), so the fragments are joined."""
    frame = pd.read_excel(path, header=None)
    header = next(i for i in range(min(30, len(frame)))
                  if any(str(x).strip().upper().startswith("TÉRMINO") for x in frame.iloc[i].tolist()))
    column = next(j for j, v in enumerate(frame.iloc[header].tolist())
                  if str(v).strip().upper().startswith("TÉRMINO"))
    year_col = column + 1
    cols = {}
    for i in range(header, header + 3):
        for j, v in enumerate(frame.iloc[i].tolist()):
            label = str(v).strip().lower()
            for key, start in (("sub", "subterr"), ("des", "desalin"), ("surf", "superfic"),
                               ("pot", "potabilit"), ("ind", "indiferen"), ("tot", "total suministrado")):
                if label.startswith(start):
                    cols[key] = j
    rows, name, year_before = [], [], None
    for i in range(header + 2, len(frame)):
        row = frame.iloc[i]
        fragment = row[column]
        if isinstance(fragment, str) and fragment.strip():
            name.append(fragment.strip())
        try:
            year = int(float(row[year_col]))
        except (TypeError, ValueError):
            continue
        if year_before is not None and year < year_before:      # a new municipality block
            name = name[-1:]
        year_before = year
        rows.append(dict(municipality=" ".join(name), year=year,
                         sub=num(row[cols["sub"]]), des=num(row[cols["des"]]), surf=num(row[cols["surf"]]),
                         pot=num(row[cols["pot"]]) if "pot" in cols else 0.0,
                         ind=num(row[cols["ind"]]) if "ind" in cols else 0.0,
                         total=num(row[cols["tot"]]) if "tot" in cols else 0.0))
    return rows


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    for island in FILES:
        if folder is None:
            print(island, FILES[island])
            continue
        path = folder / f"{island}.ods"
        for row in read_island(path):
            if row["year"] != 2024:
                continue
            kind = ((row["surf"], "Surface water"), (row["des"], "Desalinated seawater"),
                    (row["sub"], "Groundwater"))
            denominator = row["sub"] + row["des"] + row["surf"] + row["pot"] + row["ind"]
            best = max(kind, key=lambda kv: kv[0])
            share = best[0] / denominator if denominator else 0.0
            print(f"{island:11s} {row['municipality']:30s} {best[1] if share > 0.5 else 'unresolved':22s} "
                  f"{share:6.1%}  (sub {row['sub']:.3f}, des {row['des']:.3f}, surf {row['surf']:.3f}, "
                  f"pot {row['pot']:.3f}, ind {row['ind']:.3f})")


if __name__ == "__main__":
    main()
