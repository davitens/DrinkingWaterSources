# Manuscript (Scientific Data, Data Descriptor)

Draft of the data paper for the dataset in this repository. Every number, figure and table is regenerated from the
data, so the paper can be updated as coverage grows.

```bash
python build_map.py                       # refresh data/places_communes.gpkg and data/coverage.csv first
python manuscript/make_manuscript.py      # figures, tables, numbers.json, manuscript.tex and manuscript.pdf
```

| File | What it is |
|---|---|
| `manuscript_template.tex` | The text. **Edit this one**; numbers are written as `<<name>>` and filled from `numbers.json` |
| `manuscript.tex`, `manuscript.pdf` | Generated; do not edit by hand |
| `make_manuscript.py` | Recomputes provenance per 1 km cell with the map's precedence, draws the figures, writes the tables |
| `numbers.json` | Every number used in the text, with the commit it was computed from |
| `figures/` | Fig. 1 workflow, 2 provenance map, 3 coverage per country, 4 category map (Data Overview), 5 comparison with Eurostat, 6 search outcome; PDF for submission, PNG for viewing |
| `tables/` | Table rows (`inputs.tex`, `averages.tex`) and the CSVs behind Figs. 3 and 5 |

Text marked in red (`\todo{…}`) needs the authors: affiliations, the Zenodo DOI, literature in the background, author
contributions, funding, the code licence and two source URLs.

When a new source table is added under `data/`, add its file name to `FILE_CLASS` (or `ZONE_CLASS`) in
`make_manuscript.py`, and a row to `INPUTS` if it gives original values; the script stops and says so if a table is
unknown.

Journal rules followed: title of at most 110 characters without colons, abstract of at most 170 words without
findings, no results outside the one-figure Data Overview, at most eight figures, sans-serif figure text.
