"""England (and the English-side Welsh zones), water resource zone by zone.

    python build_gb.py

Zones: Environment Agency Water Resource Zones (data.gov.uk, polygons supplied by the water companies). The zone is
the area within which all resources can be shared, so a zone's sources supply the whole zone. The zone's category
comes from its company's Water Resources Management Plan 2024 (WRMP24) or related company documents, recorded in
ZONES with the evidence and URL. Zones with no evidence yet stay blank (grey on the map).

Output: data/places_gb_zones.gpkg (zone polygons with category, evidence, URL).
"""
from pathlib import Path

import geopandas as gpd
import pandas as pd

ROOT = Path(__file__).resolve().parent
WRZ = ROOT / "data" / "raw" / "gb_wrz" / "Water_Resource_Zones.gpkg"
WRZ_URL = "https://ckan.publishing.service.gov.uk/dataset/water-resource-zones168"

TW = "https://www.thameswater.co.uk/media-library/piapsyzm/overview.pdf"
UU = ("https://corporate.unitedutilities.com/globalassets/z_corporate-site/about-us-pdfs/wrmp24-final/"
      "final-wrmp-2025-customer-summary.pdf")
YW = "https://www.yorkshirewater.com/media/d4hlq32q/yorkshire-water-final-wrmp24-non-technical-summary-public.pdf"
AW_FND = ("https://anglianwater.co.uk/siteassets/household/corporate/wrmp24/wrmp24--wrz-reports/"
          "wrmp24-wrz-summary-area-3-fenland-supporting-document.pdf")
AW_RTS = ("https://www.anglianwater.co.uk/siteassets/household/about-us/wrmp/march-2024-update/"
          "v2rdwrmp-wrz-summary-rts-supporting-document.pdf")
AW_EXS = ("https://prod-swd.anglianwater.co.uk/siteassets/household/about-us/wrmp/march-2024-update/"
          "v2rdwrmp-wrz-summary-exs-supporting-document.pdf")
AW_NOR = ("https://anglianwater.co.uk/siteassets/household/corporate/wrmp24/wrmp24--wrz-reports/"
          "wrmp24-wrz-summary-area-4-norfolk-supporting-document.pdf")

SVT = ("https://www.severntrent.com/content/dam/wrmp24-documents-and-data-tables-st/"
       "final-WRMP24-Appendix-A-Water-Need.pdf")
SWS = "https://www.southernwater.co.uk/media/yqdpzbtm/annex-08_supply_forecast.pdf"
NW = "https://www.nwg.co.uk/globalassets/corporate/reports/nw-final-wrmp19.pdf"
ESW = "https://www.nwg.co.uk/globalassets/wrmp/nwg/october-24/esw/wrmp_customer_summary_esw_final_v3.pdf"
SSW = "https://www.south-staffs-water.co.uk/environment/managing-water-resources/where-our-water-comes-from"
WXW = "https://cms.corporate.wessexwater.co.uk/media/l4tnvky3/wrmp24-non-technical-summary.pdf"
BRW = "https://www.bristolwater.co.uk/where-your-water-comes-from"
SWW_DR = ("https://southwestwater.co.uk/siteassets/documents/about-us/wrmp/revised-wrmp/"
          "sww-dwrmp24-appendix-9-lessons-from-2022-drought.pdf")
SWW_SF = ("https://www.southwestwater.co.uk/siteassets/documents/about-us/wrmp/revised-wrmp/"
          "sww-dwrmp24-appendix-1-supply-forecast.pdf")
SES = "https://www.dwi.gov.uk/ses-water"
PRT = "https://www.portsmouthwater.co.uk/?p=15934"
BGS = "https://www.bgs.ac.uk/groundwater/water-resources/groundwater-resources-in-the-uk/"
DCW = "https://www.dwrcymru.com/en/our-services/water/water-resources/draft-water-resources-management-plan-2024"
HDD = "https://www.hdcymru.co.uk/content/dam/dwrmp-hd/HDdWRMP24-Appendix-A-Supply-How-Much-Water-We-Have.pdf"
AW_DP = ("https://prod-swd.anglianwater.co.uk/siteassets/household/corporate/drought-plan/"
         "aws-draft-drought-plan-2027--appendix-1-wrzs.pdf")

# RZCode: (category, evidence, URL). Severn Trent and Southern Water rows were read from the PDF text
# (data/raw/gb_wrmp); the others come from search results and are not yet checked against the page text.
ZONES = {
    "TWSLND": ("Surface water", "Mainly River Thames and River Lee, stored in reservoirs; groundwater about a fifth",
               TW),
    "TWSHNY": ("Groundwater", "All water comes from groundwater", TW),
    "TWSSWA": ("Groundwater", "Slough, Wycombe and Aylesbury: all groundwater", TW),
    "TWSGLF": ("Mixed", "Some water drawn directly from the River Wey, other supplies from groundwater", TW),
    "UUXSTG": ("Surface water", "Large system of river sources and reservoirs linked by aqueducts", UU),
    "UUXCRL": ("Surface water", "Supply from river sources and one reservoir", UU),
    "UUXNED": ("Groundwater", "Mainly from groundwater sources, small import from Northumbrian Water", UU),
    "YWSGRD": ("Surface water", "Reservoirs, rivers (about 30%) and groundwater (about 25%)", YW),
    "YWSEST": ("Surface water", "River source supported by springs", YW),
    "AWSFND": ("Mixed", "Norfolk Chalk groundwater and a surface abstraction from the River Nar", AW_FND),
    "AWSRTS": ("Surface water", "Mainly surface water from the Great Ouse, small groundwater contribution", AW_RTS),
    "AWSEXS": ("Mixed", "Essex Chalk groundwater with Ardleigh Reservoir", AW_EXS),
    "AWSNAY": ("Groundwater", "Supplied from Norfolk Chalk groundwater alone", AW_NOR),
    # Severn Trent WRMP24 Appendix A, Table A2.1 (zone type). Conjunctive zones have both kinds; no share given.
    **{k: ("Groundwater", "Table A2.1: Groundwater Only", SVT) for k in
       ("SVTSTF", "SVTBCS", "SVTMDY", "SVTKSL", "SVTWAW", "SVTRYN")},
    "SVTSGD": ("Mixed", "Table A2.1: Conjunctive Use, both groundwater and surface water supplies", SVT),
    "SVTNTT": ("Mixed", "Table A2.1: groundwater with surface water imports from Strategic Grid", SVT),
    "SVTSHN": ("Mixed", "Table A2.1: both groundwater and surface water supplies", SVT),
    "SVTWVH": ("Mixed", "Table A2.1: both groundwater and surface water supplies", SVT),
    "SVTFAS": ("Mixed", "Table A2.1: both groundwater and surface water supplies", SVT),
    "SVTNST": ("Mixed", "Table A2.1: both groundwater and surface water supplies", SVT),
    "SVTNWK": ("Mixed", "Table A2.1: groundwater with imports from the Nottinghamshire zone", SVT),
    "SVTCHS": ("Mixed", "Table A2.1: surface water and groundwater supplies", SVT),
    # Southern Water WRMP24 Annex 8: Tables 2.2-2.4 (sources per zone) and 2.6 (surface-water models per zone)
    **{k: ("Groundwater", "Tables 2.2-2.3 list only borehole sources; no surface-water model in Table 2.6", SWS)
       for k in ("SWSHKC", "SWSHAD", "SWSHRU", "SWSHWN", "SWSSBR", "SWSSWR")},
    "SWSHSW": ("Surface water", "Table 2.2: HSW source River Test", SWS),
    "SWSHSE": ("Mixed", "Table 2.2: conjunctive DO for Itchen surface water, groundwater and Twyford", SWS),
    "SWSSNT": ("Mixed", "Table 2.3: Arun and Pulborough groundwater, Pulborough surface water, Weir Wood", SWS),
    "SWSKMW": ("Mixed", "Table 2.4: Chalk boreholes and the River Medway Scheme", SWS),
    "SWSSHT": ("Mixed", "Table 2.4: Darwell and Powdermill reservoirs and groundwater", SWS),
    "SWSIOW": ("Mixed", "Table 2.6: Medina and Eastern Yar flow series; groundwater sources", SWS),
    # Round 2: company statements found by web search (wording from the search result, not yet checked on the page)
    "NWLKLD": ("Surface water", "Kielder zone predominantly served by surface water sources", NW),
    "NWLBWF": ("Groundwater", "Berwick: all of the supplies come from underground water sources", NW),
    "ESWESX": ("Surface water", "Local rivers (Chelmer, Blackwater, Stour, Roman River) supporting winter storage reservoirs",
               ESW),
    "SSWSSW": ("Surface water", "About 60% from Blithfield Reservoir and the River Severn, 40% from groundwater", SSW),
    "WXWWSX": ("Mixed", "Mixture of groundwater from aquifers and surface water reservoirs; no split given", WXW),
    "BWXBRS": ("Surface water", "About 10% from groundwater; River Severn and Mendip reservoirs supply the rest", BRW),
    "TWSSWX": ("Groundwater", "Mainly groundwater (60%) from the upper Kennet Valley and the Cotswolds; Farmoor reservoir",
               TW),
    "TWSKNV": ("Mixed", "Some water pumped directly from the River Kennet, other supplies from groundwater", TW),
    "SWWBNM": ("Surface water", "No strategic reservoir; most abstraction from the Hampshire Stour and Avon rivers", SWW_DR),
    "SWWCLF": ("Surface water", "Supplies limited by reservoir storage (Colliford reservoir and others)", SWW_SF),
    "SWWRDF": ("Surface water", "Supplies limited by reservoir storage (Roadford reservoir)", SWW_SF),
    "SWWWMB": ("Mixed", "Wimbleball reservoir operated conjunctively with groundwater sources", SWW_SF),
    "SESSES": ("Groundwater", "84% groundwater (chalk and greensand); River Eden into Bough Beech reservoir", SES),
    "PWSPRT": ("Groundwater", "60% boreholes and wells, 30% groundwater springs, 10% River Itchen", PRT),
    "CAMCAM": ("Groundwater", "Groundwater share of public supply 100% (Cambridge Water)", BGS),
    "DCWSEW": ("Surface water", "Most water from impounding reservoirs, significant volumes from the River Wye in SE Wales",
               DCW),
    "HDDWRX": ("Surface water", "River abstraction and raw-water reservoirs with a small groundwater source", HDD),
    "AWSLNB": ("Groundwater", "Supplied entirely from the confined Lincolnshire Limestone aquifer", AW_DP),
    "AWSLNE": ("Groundwater", "Lincs Chalk groundwater, about 75% groundwater and 25% surface water", AW_DP),
    "AWSLNN": ("Groundwater", "Supplied from the Sherwood Sandstone aquifer, 100% groundwater", AW_DP),
    "AWSSUE": ("Mixed", "Suffolk and Essex Chalk groundwater with River Gipping water pumped into Alton Water", AW_DP),
}
NON_POTABLE = {"UUXBAR"}           # Barepot: river water for industry, not drinking water


def main():
    g = gpd.read_file(WRZ)
    g["RZCode"] = g["RZCode"].str.strip()
    g = g[~g["RZCode"].isin(NON_POTABLE)].to_crs(4326)
    z = pd.DataFrame([{"RZCode": k, "category": v[0], "evidence": v[1], "source_url": v[2]}
                      for k, v in ZONES.items()])
    out = g[["RZCode", "COMPANY", "WRZ_NAME", "geometry"]].merge(z, on="RZCode", how="left")
    out["country"] = "GB"
    out["basis"] = "WRMP24 / company documents, qualitative or share; not yet verified against page text"
    out["zones_url"] = WRZ_URL
    out.to_file(ROOT / "data" / "places_gb_zones.gpkg", layer="zones", driver="GPKG")
    print("zones:", len(out), "| with category:", out["category"].notna().sum())
    missing = set(ZONES) - set(g["RZCode"])
    if missing:
        print("codes not in the zone file:", sorted(missing))


if __name__ == "__main__":
    main()
