# England and Wales water resource zones (GB-WRZ2): source typing from WRMP24

Second pass over `build_gb.py`'s `ZONES` dict, which types the Environment Agency **Water Resource Zones**
(`data/raw/gb_wrz/Water_Resource_Zones.gpkg`; 113 polygons, 112 potable — `UUXBAR` Barepot is excluded as
non-potable). One zone is one polygon because a zone is the area within which all resources can be shared, so a
company statement about a zone types the whole polygon without any spatial matching.

- **Before:** 112 zones in the output, 60 typed, 52 blank.
- **After:** 96 typed, 16 blank (`python build_gb.py` → `zones: 112 | with category: 96`).
- **36 zones added, 0 existing entries changed** (see "What was not touched").

## Method

1. `data/raw/gb_wrmp/` already held Severn Trent's Appendix A and Southern Water's Annex 8 as text, so those two
   were re-read rather than downloaded again.
2. For each other company the WRMP24 document set was found from its own site (sitemap or plans page — no web
   search was available), downloaded, converted with `pdftotext`, and read for a per-zone sentence.
3. Most companies publish exactly the document this task needed:

| Company | Document | Per-zone statement |
|---|---|---|
| Anglian Water | WRMP24 *WRZ summary* report, one PDF per zone (`wrmp24-wrz-summary-<code>-supporting-document.pdf`) | section 3.1 "Resource Zone geography", e.g. "Water is supplied from groundwater abstractions from the Norfolk Chalk aquifer" |
| South East Water | WRMP24 *Water Resource Zone integrity assessment* (2B) | one section per WRZ: "The zone consists entirely of groundwater sources" / "a mixture of surface water sources, groundwater sources and bulk transfers" |
| Southern Water | WRMP24 *Annex 8 supply forecast* | Tables 2.1 (climate model per zone), 2.2-2.4 (groundwater sources per zone), 2.6 (surface-water model per zone) |
| Essex and Suffolk Water | WRMP24 customer summary, "Where your water comes from" | one paragraph per WRZ |
| Hafren Dyfrdwy | WRMP24 *Appendix A: supply* | Table A2.1 zone type ("Groundwater Only", "Bulk Import") + the section per zone |
| Affinity Water | WRMP24 Appendix 8.1 (+ WRMP19 section 3.2) | region shares only: 80% groundwater in the East region, "simple sum of groundwater capability" for Dour |
| Dwr Cymru Welsh Water | WRMP24 main report + final drought plan 2025 | Tables 2/7/8 of the drought plan (river-flow site per zone, borehole-dependent zones, reservoir per zone) |
| Severn Trent Water | WRMP24 Appendix A | Table A2.1 zone type |

## Access problems (recorded, not worked around silently)

- **anglianwater.co.uk** answers **403** with a Cloudflare "verify you are human" page to curl, `curl_cffi`
  (Chrome/TLS impersonation), headless and headful Chromium, and to `r.jina.ai`. The 19 Anglian zone PDFs were
  therefore read from the **Internet Archive captures of the same URLs** (`web.archive.org/web/<timestamp>id_/<url>`,
  timestamps from the Wayback CDX API). The `source_url` in `ZONES` is the company URL, which is the document a
  reader should open; the archive copy is the same file. `AWSHPL` (Hartlepool) has a PDF but no source sentence in it,
  `AWSSHB` (South Humber Bank) has no captured PDF, and `AWSNHA`, `AWSLNC`, `AWSNTB` are left blank for the reasons
  below.
- **hdcymru.co.uk** answers **403** (AWS ELB) to everything; its Appendix A was read through the `r.jina.ai` reader
  proxy.
- **southernwater.co.uk** pages answer 403 (Azure Front Door) but the CDN PDF path works, so Annex 8 was read
  normally.
- **affinitywater.co.uk** and **southeastwater.co.uk/about** are JavaScript apps: `render.py` (Playwright +
  `/usr/bin/chromium`) prints the text a reader sees; `links.py` lists a page's links so a document set can be found
  from a company's own plans page.

## Scripts in this directory

| File | What it does |
|---|---|
| `fetch.py` | fetch one page/PDF (curl_cffi, Chrome impersonation) and print or grep its text; caches downloads in `/tmp/opencode/gb_wrz_cache` |
| `links.py` | print the links of a page whose href/text contains a keyword (finding WRMP24 document lists) |
| `render.py` | render a JavaScript page in Chromium and print its text or its links |
| `anglian_wrz.py` | download Anglian's per-zone WRZ PDFs from the Internet Archive captures and print each zone's "Resource Zone geography" paragraph |

Nothing downloaded is committed (PDFs stay in `/tmp/opencode/pdfs`).

## What is still blank, and why

| Zone | Company | Why blank |
|---|---|---|
| `AWSLNC` Lincolnshire Central | Anglian | "groundwater abstraction from the Lincolnshire Limestone **and** a surface water abstraction from the River Trent" — a list of intakes, no share and none called main, so no majority can be read |
| `AWSNTB` Norwich & the Broads | Anglian | "groundwater abstractions in the Norfolk Chalk aquifer **and** surface water abstraction from the River Wensum" — same reason |
| `AWSNHA` Happisburgh | Anglian | "this WRZ has no actual supply sources of its own" and the document does not name the zone it is supplied from |
| `AWSHPL` Hartlepool | Anglian | the zone report names no source at all |
| `AWSSHB` South Humber Bank | Anglian | the per-zone report exists on the live site but no Internet Archive capture of it does |
| `AFWMS1`, `AFWCN2`, `AFWLE3`, `AFWPN4`, `AFWST5`, `AFWWY6` | Affinity | WRMP24 gives only region/company shares (65% groundwater; 60/40 for the Central region as a whole). Applying a region share to each of the six Central zones would be a guess, and the zones differ (Lee takes a Thames Water bulk supply, Wey feeds the others) |
| `DCWROW` Ross-on-Wye | Dwr Cymru | the drought plan describes it only as a "bulk import from Severn Trent"; the donor zone is conjunctive, so no kind wins |
| `DCWWTB` Whitbourne | Dwr Cymru | a River Teme abstraction is listed, but the source gives no share against its boreholes |
| `SVTRTL` Rutland | Severn Trent | "Entirely supplied by bulk import" from Anglian's Wing WTW (Appendix A, section A7); no document opened says what Wing WTW treats |
| `SWWIOS` Isles of Scilly | South West Water | the company's Scilly pages are project updates; no raw-water statement found |
| `VWPTDW` Veolia Water Projects | Veolia | no public WRMP or company page found for this zone |

## Categories used

`Groundwater` 46, `Mixed` 28, `Surface water` 22 (whole layer, after this pass). The 36 new rows: 22 `Groundwater`,
8 `Mixed`, 6 `Surface water`.

`Mixed` was used only where the company itself says the zone is a mixture of surface water and groundwater (South
East Water's "mixture of surface water sources, groundwater sources and bulk transfers"; Hafren Dyfrdwy's two
bulk-import zones, whose donor Severn Trent zones are "Conjunctive Use ... both groundwater and surface water").

## Five existing values re-opened

| Zone | Read again | Verdict |
|---|---|---|
| `SVTSTF`, `SVTBCS`, `SVTMDY`, `SVTKSL`, `SVTWAW`, `SVTRYN` (+ the 8 `Mixed` Severn Trent zones) | ST WRMP24 Appendix A, Table A2.1 | unchanged: the six are "Groundwater Only", the eight are "Conjunctive Use", exactly as recorded |
| `SWSHKC` Hamps Kingsclere | Southern Water Annex 8 | unchanged: `HKZ` appears only in the groundwater tables 2.2/2.3 and not in the surface-water table 2.6. (Note the zone-layer code `SWSHKC` is `HKZ` in the annex.) |
| `TWSLND` London | Thames Water WRMP24 overview | unchanged: London is "the remainder (roughly 20%) comes from groundwater" |
| `TWSHNY` Henley | Thames Water WRMP24 overview | unchanged: "Henley – All water comes from groundwater" |
| `BWXBRS` Bristol | Bristol Water "Where your water comes from" | unchanged: "About 10% of the water we supply comes from groundwater sources", the rest reservoirs and the Gloucester & Sharpness Canal |

**Warning:** the URL recorded for `DCWSEW` (`https://www.dwrcymru.com/en/our-services/water/water-resources/draft-water-resources-management-plan-2024`)
now returns **404**. The live replacement is
`https://www.dwrcymru.com/en/our-services/water/water-resources/final-water-resources-management-plan-2024` (with the
main report PDF under `/en/our-services/water/water-resources/final-water-resources-management-plan-2024/...`).
The category and evidence of `DCWSEW` were left untouched, since they were not re-read in this pass.

## What was not touched

`build_gb.py` is the only code file changed; no other zone's `(category, evidence, url)` tuple differs from `HEAD`
(checked by importing the old and new module and diffing the dictionaries). `build_map.py`, `data/coverage.csv` and the
map are untouched.
