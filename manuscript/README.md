# Manuscript (Earth System Science Data, data description paper)

Draft of the data paper for the dataset in this repository, in the ESSD manuscript format (Copernicus LaTeX class,
one column, line numbers, numbered sections, figures near their first mention, author-year references). Every number,
figure and table is regenerated from the data, so the paper can be updated as coverage grows.

```bash
python build_map.py                       # refresh data/places_communes.gpkg and data/coverage.csv first
python manuscript/make_manuscript.py      # figures, tables, numbers.json, short summary, manuscript.tex and .pdf
```

The PDF needs the Copernicus LaTeX package (`copernicus.cls`, `copernicus.bst`, `copernicus.cfg`, `pdfscreen*.sty`)
in `manuscript/copernicus/`. It is not in the repository (Copernicus copyright): download
`Copernicus_LaTeX_Package.zip` from https://www.earth-system-science-data.net/submission.html#templates and unzip it
there. Without it the script writes everything except the PDF. It compiles with pdflatex and BibTeX.

| File | What it is |
|---|---|
| `manuscript_template.tex` | The text. **Edit this one**; numbers are written as `<<name>>` and filled from `numbers.json` |
| `references.bib` | References (copernicus.bst); data sets carry "[data set]" as ESSD asks |
| `manuscript.tex`, `manuscript.pdf` | Generated; do not edit by hand |
| `short_summary.txt` | The 500-character non-technical summary for the ESSD upload form (generated, checked for length) |
| `make_manuscript.py` | Recomputes provenance per 1 km cell with the map's precedence, draws the figures, writes the tables |
| `numbers.json` | Every number used in the text, with the commit it was computed from |
| `figures/f01`–`f06` | Workflow, provenance map, coverage per country, category map, comparison with Eurostat, search outcome; PDF and PNG (400 dpi) |
| `tables/` | Table rows (`inputs.tex`, `averages.tex`) and the CSVs behind Figs. 3 and 5 |

Text marked in red (`\todo{…}`) needs the authors: affiliations and full addresses, the dataset DOI (it must be in the
abstract for the final paper), its licence (ESSD asks for CC BY 4.0 or similar), literature in the introduction, the
models used by the search agents, author contributions, funding, a code DOI and licence, and two source URLs.

When a new source table is added under `data/`, add its file name to `FILE_CLASS` (or `ZONE_CLASS`) in
`make_manuscript.py`, and a row to `INPUTS` if it gives original values; the script stops and says so if a table is
unknown.

ESSD rules followed: numbered sections; abstract without citations except the dataset; code and data availability
section; conclusions; author contribution and competing interests sections; AI use stated in the Methods and the
acknowledgements; figure legends inside the figures; map credits (EuroGeographics, Natural Earth) on the maps; colours
chosen to stay distinct for common colour vision deficiencies.
