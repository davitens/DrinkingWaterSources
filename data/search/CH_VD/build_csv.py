#!/usr/bin/env python3
"""Assemble data/search/CH_VD.csv from the rows researched for the Canton de Vaud.

    python data/search/CH_VD/build_csv.py

Inputs
- `data/search/CH_VD/municipalities.csv`  the 316 LAU 2021 units inside the canton (build_municipalities.py)
- `data/places_ch_communes.csv`            the existing trinkwasser.ch originals (read-only)

Every row below was read on the live page named in `source_url` (see CH_VD/README for the checks). Rows that are not
in the table are written as `no source found` / `not searched (time box)`.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUT = ROOT / "data" / "search" / "CH_VD.csv"
COLS = ["country", "lau_id", "municipality", "population", "current_category", "current_value_type", "found_category",
        "confidence", "evidence", "source_name", "source_url", "year", "status", "notes"]

# ---------------------------------------------------------------------------------------------------------------
# Utility / commune statements
# ---------------------------------------------------------------------------------------------------------------
LAUSANNE = "https://www.lausanne.ch/vie-pratique/energies-et-eau/eau/qualite/reservoir-recherche.html"
SIGE_PDF = ("https://vevey.ch/sites/default/files/2026-05/23.03.2026_SIGE%C2%A0-%20Information%20qualit%C3%A9"
            "%20de%20l%27eau%20_0.pdf")
SIDERE = "https://sidere.ch/le-sidere"
SINYON = "https://www.sinyon.ch/nos-energies/eau/l-essentiel-sur-l-eau"

GROUPS = [
    dict(
        communes=["Lausanne", "Boussens", "Bussigny", "Chavannes-près-Renens", "Cheseaux-sur-Lausanne", "Crissier",
                  "Cugy (VD)", "Denges", "Echandens", "Ecublens (VD)", "Epalinges", "Etagnières", "Jouxtens-Mézery",
                  "Le Mont-sur-Lausanne", "Lonay", "Préverenges", "Prilly", "Renens (VD)", "Romanel-sur-Lausanne",
                  "Romanel-sur-Morges", "Saint-Sulpice (VD)"],
        category="Surface water", confidence="low",
        evidence=("The city's own list of the communes it supplies, and on the same page: \"La production d'eau provient "
                  "majoritairement du lac Léman ainsi que du lac de Bret et des sources\" (the water production comes "
                  "mainly from Lake Léman, plus Lac de Bret and springs). Lake Léman is a surface water body, so the "
                  "majority kind is surface water."),
        source_name="Ville de Lausanne / Services industriels (SiL, eauservice) — Qualité de l'eau chez vous",
        url=LAUSANNE, year="undated",
        notes="utility-level: Service de l'eau de Lausanne (SiL, marketed as eauservice) serves these communes; it "
              "also states that Bussigny, Boussens, Cheseaux-sur-Lausanne and Etagnières have been supplied "
              "exclusively with Lake Léman water since 12 March 2020. Lac de Bret and the ~120 spring catchments are "
              "the minority share; no percentage given for the group."),
    dict(
        communes=["Chardonne", "Corseaux", "Corsier-sur-Vevey", "Jongny", "La Tour-de-Peilz", "Montreux", "Vevey",
                  "Veytaux"],
        category="Groundwater", confidence="low",
        evidence=("\"L'eau alimentant le réseau principal de distribution provient de sources de montagne et du lac "
                  "Léman ... En moyenne sur les dix dernières années 82 % de l'eau injectée dans le réseau provient des "
                  "sources et 18 % du Lac Léman\" (82% of the water put into the network over the last ten years comes "
                  "from the springs, 18% from Lake Léman). Springs count as groundwater."),
        source_name="SIGE — Service intercommunal de gestion, Vevey: Information sur la qualité de l'eau distribuée en 2025",
        url=SIGE_PDF, year=2025,
        notes="utility-level: the SIGE supplies Chardonne, Corseaux, Corsier-sur-Vevey, Jongny, La Tour-de-Peilz, "
              "Montreux, Vevey and Veytaux (plus Port-Valais in Valais), as its member communes' own documents state. "
              "Montreux's Plan climat gives the same 82% springs / 18% lake for the commune."),
    dict(
        communes=["Allaman", "Bougy-Villars", "Bursinel", "Bursins", "Dully", "Féchy", "Gilly", "Luins",
                  "Mont-sur-Rolle", "Perroy", "Rolle", "Vinzel"],
        category="Surface water", confidence="low",
        evidence=("\"22 sources qui fournissent environ 45% de l'approvisionnement ... 1 station de filtration de l'eau "
                  "du lac Léman assurant 55 % de l'approvisionnement\" — 45% of the supply from 22 springs, 55% from "
                  "the Lake Léman filtration plant; lake water is therefore above 50%."),
        source_name="SIDERE — Service intercommunal de distribution d'eau potable de Rolle et environs",
        url=SIDERE, year="undated",
        notes="utility-level: the 12 member communes are named on the same page. Spring share (45%) is groundwater, "
              "lake share (55%) is surface water."),
    dict(
        communes=["Valeyres-sous-Montagny", "Montagny-près-Yverdon", "Treycovagnes", "Chamblon", "Ependes (VD)",
                  "Suscévaz", "Mathod", "Pomy", "Cuarny", "Villars-Epeney"],
        category="Groundwater", confidence="low",
        evidence=("\"58.3 % ACRG, eau de nappe phréatique des puits d'Onnens; 29.4 % SAGENORD, eau des sources du "
                  "Cossaux; 6% SEY, eau du lac de Neuchâtel; 5.9 % AIVB, eau de sources; 0.4% ARRIBRU, eau de sources\" "
                  "— about 94% groundwater (well field and springs), 6% lake."),
        source_name="Commune d'Ependes — Information qualité de l'eau 2025 (SAGENORD network)",
        url="https://ependesvd.ch/wp-content/uploads/2026/02/Information-qualite-eau-2025.pdf", year=2025,
        notes="utility-level: the notice says it is valid for the SAGENORD delivery points of these communes and for "
              "the AIAE la Menthue, ARRIBRU and ACRG networks. Only the SAGENORD communes are typed here; the "
              "associations' own communes are not, because their share differs."),
    dict(
        communes=["Arnex-sur-Nyon", "Borex", "Crans-près-Céligny", "Nyon", "Prangins", "Signy-Avenex"],
        category="Groundwater", confidence="low",
        evidence=("\"En 2025, les sources ont participé à hauteur de 56% de la consommation. Les apports de la SAPAN "
                  "ont représenté 28%, le solde provenant des nappes phréatiques\" — 56% springs + 16% water table "
                  "(groundwater) against 28% lake water (SAPAN)."),
        source_name="Services industriels de Nyon (SI Nyon) / SAPAN",
        url=SINYON, year=2025,
        notes="utility-level: the page names these communes as served by the SI Nyon network (parts of Duillier and "
              "Gingins are also supplied, but only some houses, so they are left out)."),
]

ROWS = [
    dict(commune="Yverdon-les-Bains", category="Groundwater", confidence="medium",
         evidence=("\"L'eau distribuée à Yverdon-les-Bains est captée par Yverdon Énergies et Sagenord aux 2 principaux "
                   "points ... Puits d'Onnens et Sources du Cossaux\" — the two main intake points are a well field in "
                   "the water table and springs, both groundwater."),
         source_name="Yverdon Énergies (Services industriels de la Ville d'Yverdon-les-Bains) — Eau",
         url="https://www.yverdon-energies.ch/eau/", year="undated",
         notes="The same page gives the treatment of each of the two points. Lake Neuchâtel water from the Bellerive "
               "station is a small complement (6% of the SAGENORD mix in the member communes' 2025 notices)."),
    dict(commune="Pully", category="Surface water", confidence="high",
         evidence=("\"provenance: ... eau achetée à la Ville de Lausanne: 91.16% ... sources du réseau de l'AIEJ: "
                   "7.36% ... eau achetée à la commune de Savigny: 1.48%\" — and the Lausanne water is \"eau provenant "
                   "principalement du lac Léman\" (mainly lake water)."),
         source_name="Ville de Pully — Circulaire qualité de l'eau de boisson 2025",
         url="https://www.pully.ch/media/b4cnwr2q/circulaire-qualit%C3%A9-eau-2025-et-relev%C3%A9s-compteurs-2026.pdf",
         year=2025, notes="Own shares for 2025; 1,535,121 m3 introduced into the network."),
    dict(commune="Morges", category="Groundwater", confidence="high",
         evidence=("\"L'eau potable de Morges parcourt plus de 14 km depuis sa source naturelle jusqu'à votre domicile, "
                   "sans traitement chimique ... La source se trouve dans la nappe phréatique du Morand, à Montricher\" "
                   "— the water comes from a well catchment in the Morand water table."),
         source_name="Ville de Morges — L'eau potable de Morges: une eau naturellement pure",
         url="https://www.morges.ch/vivre-a-morges/leau-potable-de-morges-une-eau-naturellement-pure-212936",
         year="undated",
         notes="The page describes a single resource (source du Morand in the water table at Montricher) for the town."),
    dict(commune="Lutry", category="Surface water", confidence="high",
         evidence=("\"Eau achetée à la ville de Lausanne : 100 %\" and the Lausanne water is \"essentiellement eau du "
                   "lac\" (essentially lake water), the town's water coming from Lake Léman, Lac de Bret and the "
                   "springs, \"principalement du lac Léman\"."),
         source_name="Services industriels de Lutry — Eau potable",
         url="https://www.lutry.ch/vivre-a-lutry/environnement-eau-et-energie/eau/eau-potable", year=2025,
         notes="100% bought from Lausanne (1,001,729 m3 in 2025)."),
    dict(commune="Aigle", category="Groundwater", confidence="high",
         evidence=("\"L'eau alimentant le réseau communal provient de Fontanney-Fontaines Claires ... La station de "
                   "pompage du Puits de la Melée ne nécessite aucune désinfection. La source de Fontanney ... la source "
                   "de Fontaines Claires\" — two springs and a well, all groundwater."),
         source_name="Commune d'Aigle — Qualité de l'eau potable du réseau communal", 
         url="https://www.aigle.ch/N411/qualite-de-l-eau-potable.html", year=2026,
         notes="The Melée network is the emergency back-up (\"En cas d'interruption ou besoin\")."),
    dict(commune="Bex", category="Groundwater", confidence="high",
         evidence=("\"L'eau potable fournie à la collectivité bellerine provient essentiellement de trois bassins "
                   "distincts\" fed by the spring catchments of la Joux Ronde, des Monts and de Lué Mou / la Benjamine; "
                   "\"L'eau est naturelle et ne nécessite aucun traitement\"."),
         source_name="Commune de Bex — Distribution de l'eau / Analyse de l'eau",
         url="http://www.bex.ch/N7578/distribution-de-l-eau.html", year=2026,
         notes="All three networks are gravity-fed spring catchments; no surface-water intake is named."),
    dict(commune="Aubonne", category="Groundwater", confidence="high",
         evidence=("\"La totalité de l'eau potable consommée provient des différentes sources captées sur les hauts de "
                   "la commune et sur le territoire communal de Montherod: Puits de la Reculannaz (3.7 %), Sources de "
                   "Plan (16.2 %), Sources de la Reculannaz (80.1 %)\"."),
         source_name="Commune d'Aubonne — Information sur la qualité de l'eau distribuée en 2025",
         url="https://www.aubonne.ch/fileadmin/documents/aubonne.ch/pdf/Services_industriels/2025_Qualit%C3%A9_de_l_eau.pdf",
         year=2025, notes="Own shares for 2025; the Aubonne network also supplies Montherod? No — Montherod has its own notice."),
    dict(commune="Montherod", category="Groundwater", confidence="high",
         evidence=("\"La totalité de l'eau potable consommée provient des différentes sources captées sur les hauts de "
                   "la commune et sur le territoire communal d'Aubonne: Sources de Montherod (61.6%), Sources de la "
                   "Reculannaz (38.4 %)\" — all springs, \"Aucune désinfection n'est nécessaire\"."),
         source_name="Commune d'Aubonne (services industriels) — Information sur la qualité de l'eau, réseau de Montherod 2025",
         url="https://www.aubonne.ch/fileadmin/documents/aubonne.ch/pdf/Services_industriels/2025_Qualit%C3%A9_de_l_eau_Montherod.pdf",
         year=2025, notes="Montherod buys its water from the Aubonne services industriels; the notice is issued for the "
                          "Montherod network."),
    dict(commune="Cheseaux-Noréaz", category="Groundwater", confidence="high",
         evidence=("\"Provenance: 58.3% ACRG, eau de nappe phréatique des puits d'Onnens; 29.4% SAGENORD, eau des sources "
                   "du Cossaux; 6% SEY, eau du lac de Neuchâtel; 5.9% AIVB, eau de sources; 0.4% ARRIBRU, eau de "
                   "sources\" — about 94% groundwater, 6% lake."),
         source_name="Commune de Cheseaux-Noréaz — Information qualité de l'eau potable 2025",
         url="https://cheseaux-noreaz.ch/fileadmin/user_upload/Images/Qualite_EauPotable_2025.pdf", year=2025,
         notes="Own shares for 2025; the same notice is valid for the delivery points of the AIAE la Menthue, ARRIBRU "
               "and ACRG networks."),
    dict(commune="Gland", category="Groundwater", confidence="high",
         evidence=("\"L'eau distribuée vient à 90 % de trois sources communales et d'un trop-plein de réservoir venant "
                   "d'un échange avec la commune de Begnins. Le 10% restant provient du lac (SAPAN).\""),
         source_name="Ville de Gland — Eau potable; fiche qualité de l'eau 2025",
         url="https://www.gland.ch/vivre-a-gland/vie-pratique/eau/eau-potable", year=2025,
         notes="The 2025 fiche gives the same split by volume: 96% springs (301,511 m3) and 4% lake (48,484 m3)."),
    dict(commune="Payerne", category="Groundwater", confidence="high",
         evidence=("\"Provenance: Eau de source => écoulement gravitaire, captages divers, 29%; Eau de nappe => "
                   "pompage, Corcelles (La Vernaz), 71%\" — springs and a pumped well field, i.e. groundwater only."),
         source_name="Ville de Payerne — Information sur votre eau de consommation",
         url="https://www.payerne.ch/infrastructures/information-sur-votre-eau-de-consommation", year=2025,
         notes="Own table for 2025; the Payerne network also supplies Fétigny (FR). payerne.ch did not answer direct "
               "requests from the search machine (connection timeout) but the page was read, table included."),
    dict(commune="Orbe", category="Groundwater", confidence="high",
         evidence=("\"L'eau potable alimentant le réseau communal provient de plusieurs sources : celle de la Tufière, "
                   "des EauxVives, de Montcherand et de Boven. Le puits de Saint-Germain et la station de pompage du "
                   "RIPO alimentent la partie basse de la ville\" — springs plus a well, all groundwater."),
         source_name="Ville d'Orbe — Bulletin d'information sur la qualité de l'eau 2024",
         url="https://orbe.ch/images/BULL_Infeau_2024.pdf", year=2024,
         notes="The bulletin also gives the share of each resource (0/24/49...% table)."),
    dict(commune="Ollon", category="Groundwater", confidence="medium",
         evidence=("\"La source du Poutet, située sur le versant ormonan du Chamossaire, constitue la principale "
                   "ressource en eau potable de la Commune\" — a spring, described as the commune's main resource; "
                   "the commune works with two springs."),
         source_name="Commune d'Ollon — Préavis municipal 2026/10, nouvelle désinfection de l'eau potable",
         url="https://www.ollon.ch/conseilcommunal/download.asp?d=692", year=2026,
         notes="'Main resource' wording, no percentage: the spring is groundwater. The second spring is not named "
               "in the préavis."),
]


# ---------------------------------------------------------------------------------------------------------------
# Second pass (2026-12-14): the intercommunal distributors and the communes that publish their own 2025/2026
# "information sur la qualité de l'eau" sheet. Every quote below was read on the page/PDF named in `url`.
# ---------------------------------------------------------------------------------------------------------------
SITSE_PDF = "https://sitse.ch/images/documents/circulaire_qualite_de_l_eau.pdf"
ACRG_EAU = "https://www.acrg.ch/2017/03/le-but-optionnel-eau.html"
VDM_PDF = ("https://cossonay.ch/documents/1-administration/9-eau-potable-et-epuration?download=3384:"
           "devoir-dinformation-a-la-population-vy-de-mauraz-2025")
VDJ_PDF = ("https://www.communeduchenit.ch/wp-content/uploads/2025/05/"
           "Tableau-dinformation-sur-les-eaux-potables-VDJ-2025.pdf")
AIAE_PDF = "https://www.bavois.ch/files/1770911987-bavois_formulaire-autocontrole-2025-4551.pdf"

GROUPS += [
    dict(
        communes=["Bogis-Bossey", "Chavannes-de-Bogis", "Chavannes-des-Bois", "Commugny", "Coppet", "Crassier",
                  "Founex", "Mies", "Tannay"],
        category="Surface water", confidence="low",
        evidence=("\"Les SITSE distribuent globalement par année 30 % d'eau en provenance des sources et 70 % d'eau "
                  "en provenance du lac. L'eau de source suffit pour alimenter le réseau durant l'hiver et l'eau du "
                  "lac est distribuée à 90 % pendant l'été\" — the annual split of the Terre Sainte network is 70 % "
                  "Lake Léman water and 30 % spring water."),
        source_name="Services industriels de Terre Sainte et Environs (SITSE) — Qualité de l'eau",
        url=SITSE_PDF, year="undated",
        notes="utility-level: the SITSE distribute drinking water to these nine communes (its own site lists them) "
              "and publish this annual 30 %/70 % split; the share swings with the season (spring water in winter, "
              "up to 90 % lake water in summer), so the lake is the annual majority. The document is undated; the "
              "same 30/70 split appears in the SITSE quality page https://sitse.ch/eau."),
    dict(
        communes=["Bonvillars", "Bullet", "Champagne", "Fiez", "Giez", "Grandevent", "Mauborget",
                  "Mutrux", "Novalles", "Onnens (VD)", "Provence", "Sainte-Croix", "Tévenon"],
        category="Groundwater", confidence="low",
        evidence=("\"L'eau potable est fournie par des sources locales et les réserves souterraines. Le pompage dans "
                  "le lac n'est autorisé que lorsque les autres ressources sont insuffisantes\" — the ACRG network is "
                  "fed by local springs and groundwater, with Lake Neuchâtel water only as a fallback; the "
                  "groundwater table of Onnens (14,000 l/min) is its main pumping resource."),
        source_name="ACRG — Association des communes de la région de Grandson, « Le but optionnel Eau »",
        url=ACRG_EAU, year="undated",
        notes="utility-level: the ACRG page names its member communes (Bonvillars, Bullet, Champagne, Concise, "
              "Corcelles-Concise, Fiez, Fontaines, Giez, Grandevent, Grandson, Mauborget, Mutrux, Novalles, Onnens, "
              "Provence, Sainte-Croix, Tévenon); Concise, Corcelles-près-Concise and Fontaines are left out here "
              "because the OFCO table gives them another distributor as well. Grandson is typed from its own 2025 "
              "sheet instead. Lake Neuchâtel water is a documented but minor complement."),
    dict(
        communes=["Chavannes-le-Veyron", "Cossonay", "Cuarnens", "Dizy", "Gollion", "La Chaux (Cossonay)",
                  "Lussery-Villars", "Senarclens"],
        category="Groundwater", confidence="low",
        evidence=("\"Qualité de l'eau potable en 2025 pour les Communes de Chavannes-le-Veyron, Cossonay, Cuarnens, "
                  "Dizy, Gollion, La Chaux, Lussery-Villars et Senarclens … Provenance: L'eau alimentant le réseau "
                  "communal provient des sources des Mousses … les sources de Vuichime … fournissent les appoints "
                  "nécessaires … nos puits de captage « En Fayet » peuvent en tout temps alimenter le réseau\" — "
                  "springs plus a water-table well, i.e. groundwater only."),
        source_name="Groupement Vy de Mauraz / Commune de Cossonay — Devoir d'information à la population 2025",
        url=VDM_PDF, year=2025,
        notes="utility-level: one 2025 notice issued for the eight communes of the Vy de Mauraz network; it names "
              "all of them in its title. No surface water at all on the network."),
    dict(
        communes=["Le Chenit", "L'Abbaye", "Le Lieu"],
        category="Groundwater", confidence="low",
        evidence=("\"Communes de L'Abbaye, du Chenit et du Lieu … Provenance: L'eau alimentant le réseau de "
                  "ValRégiEaux provient de sources et de puits\" — the Vallée de Joux network takes spring water "
                  "(Brassus, Bioux, Charbonnières) and water-table wells (Golisse, Lieu, Pont)."),
        source_name="ValRégiEaux — Information sur la qualité de l'eau en 2024 (Vallée de Joux)",
        url=VDJ_PDF, year=2024,
        notes="utility-level: ValRégiEaux is the joint utility of the three Vallée de Joux communes; the notice "
              "gives the provenance per village (eleven villages) and every one of them is a spring or a well."),
    dict(
        communes=["Echallens", "Bavois", "Bottens", "Fey", "Montilliez", "Oppens", "Oulens-sous-Echallens", "Pailly",
                  "Penthéréaz", "Saint-Barthélemy (VD)", "Villars-le-Terroir", "Vuarrens"],
        category="Groundwater", confidence="low",
        evidence=("\"Association Intercommunale d'Amenée d'eau Echallens et environs — Qualité de l'eau potable en "
                  "2025 – Commune de Bavois via Goumoens-le-Jux … Provenance: L'eau alimentant le réseau communal "
                  "provient de sources. En cas d'interruption ou besoin, la redondance est assurée via le réseau SEL "
                  "(Lausanne)\" — the network's own springs are the supply; Lausanne lake water is only the backup."),
        source_name="AIAE — Association intercommunale d'amenée d'eau Echallens et environs, information 2025",
        url=AIAE_PDF, year=2025,
        notes="utility-level: the AIAE issues one such 2025 notice per member commune (this one for Bavois, via "
              "Goumoens-le-Jux); the same template states the provenance as sources with the Lausanne network only "
              "as redundancy. The AIAE also buys Lake Léman water from the Service de l'eau de Lausanne and the "
              "share varies from year to year (its own 2025 sheet says so; the 2025 Bavois sheet calls the Lausanne "
              "supply \"très faible\"), so this is a majority call with confidence low. Chavornay is left out: the "
              "OFCO table gives it both the AIAE and the RIPO, and only its Corcelles network is AIAE."),
]

ROWS += [
    dict(commune="Moudon", category="Groundwater", confidence="high",
         evidence=("\"L'eau alimentant le réseau communal provient exclusivement du pompage à la Nappe de Plan-Dessous "
                   "(A l'exception de l'alimentation de fermes foraines via les sources 0,01%)\" — a water-table well "
                   "field supplies the commune."),
         source_name="Commune de Moudon — Information qualité eau potable 2025",
         url="https://www.moudon.ch/sites/default/files/documents/2025/08/Information%20qualit%C3%A9%20eau%20potable-JUI-2025.pdf",
         year=2025, notes="Own notice; the wells are sampled on 3 June 2025. Springs feed 0.01 % of the volume (remote "
                          "farms) and are the fallback in case of interruption."),
    dict(commune="Noville", category="Groundwater", confidence="high",
         evidence=("\"le réseau d'eau potable de notre commune est alimenté par trois sources: Source du Saxelles "
                   "(commune de Chessel), Source de la Tinière (commune de Villeneuve), Source des Lizettes (commune "
                   "de Roche)\" — three spring catchments, one of them karstic, feeding the Pissot reservoir."),
         source_name="Commune de Noville — Qualité de l'eau potable",
         url="https://www.noville.ch/qualite-de-l-eau-potable/", year=2025,
         notes="Own page of the commune; it owns the local network while the Pissot reservoir (Villeneuve) and the "
               "springs belong to the EPUDEHL network."),
    dict(commune="Romainmôtier-Envy", category="Groundwater", confidence="high",
         evidence=("\"L'eau alimentant le réseau communal provient des captages du Bois de Ban\" — spring catchments "
                   "in the Bois de Ban."),
         source_name="Commune de Romainmôtier-Envy — Réseau d'eau 2025",
         url="https://romainmotier.ch/wp-content/uploads/2025/01/reseau-eau-2025.pdf", year=2025,
         notes="Own 2025 notice; no surface water on the network."),
    dict(commune="Grandson", category="Groundwater", confidence="high",
         evidence=("\"Réseau haute-pression (inférieur): eau du réseau de l'Association des Communes de la Région de "
                   "Grandson (nappe phréatique d'Onnens). Réseau basse-pression (supérieur): eau des sources de "
                   "Novalles\" — a water-table well field and springs, i.e. groundwater on both networks."),
         source_name="Ville de Grandson — Fiche eau 2025",
         url="https://www.grandson.ch/wp-content/uploads/2026/01/Grandson_Fiche_eau_2025v2.pdf", year=2025,
         notes="Own 2025 fiche with the two networks described separately; both are groundwater."),
    dict(commune="Jorat-Mézières", category="Mixed", confidence="medium",
         evidence=("\"L'eau provient des réservoirs d'Echerins et de Montagne-du-Château qui sont alimentés par de "
                   "l'eau du lac Léman provenant de l'usine de Lutry, de l'eau du lac de Bret et de l'eau de "
                   "[sources]\" — two surface water bodies (Lake Léman, Lac de Bret) and spring water are blended, "
                   "and the notice publishes no share for either."),
         source_name="Commune de Jorat-Mézières — Information qualité de l'eau 2025",
         url="https://www.jorat-mezieres.ch/files/1771415731-info_qualite_eau_25_etat_02-26-23633.pdf", year=2025,
         notes="Own 2025 notice. No percentage is given, so the row is Mixed rather than one kind above 50 %; the "
               "commune's earlier drought experience (more Lausanne water) shows the blend moves."),
    dict(commune="Blonay", category="Groundwater", confidence="high",
         evidence=("\"La Commune de Blonay - Saint-Légier dispose de ses propres ressources en eau potable … Situé "
                   "principalement sur le massif des Pléiades, notre «château d'eau» permet de capter, extraire et "
                   "distribuer de l'eau de source traitée par des dispositifs de désinfection aux rayons ultraviolets"
                   "(UV)\" — spring water from the Pléiades; the Lausanne (Pays d'En Haut, Pont de Pierre) and SIGE "
                   "(Les Avants) springs are backup links."),
         source_name="Commune de Blonay – Saint-Légier — L'eau potable",
         url="https://www.blonay-saint-legier.ch/_rte/tour/14947", year="undated",
         notes="The commune of Blonay and Saint-Légier-La Chiésaz merged on 1 January 2022; the LAU 2021 list keeps "
               "the two former communes as separate rows, and both are supplied by this single network."),
    dict(commune="Saint-Légier-La Chiésaz", category="Groundwater", confidence="high",
         evidence=("\"La Commune de Blonay - Saint-Légier dispose de ses propres ressources en eau potable … notre "
                   "«château d'eau» permet de capter, extraire et distribuer de l'eau de source\" — the merged "
                   "commune's spring catchments on the Pléiades massif serve the former Saint-Légier network too."),
         source_name="Commune de Blonay – Saint-Légier — L'eau potable",
         url="https://www.blonay-saint-legier.ch/_rte/tour/14947", year="undated",
         notes="Same network as the Blonay row: the two LAU 2021 rows are one commune since 1 January 2022."),
    dict(commune="Vallorbe", category="Groundwater", confidence="high",
         evidence=("\"Le service des eaux assure la chaîne qualité, de notre source «La Gerlette» jusqu'au robinet. En "
                   "cas d'interruption ou de besoin, un approvisionnement en eau de secours sera assuré par "
                   "l'interconnexion au réseau de Ballaigues\" — one spring is the commune's resource."),
         source_name="Commune de Vallorbe — Service des eaux",
         url="https://www.vallorbe.ch/_rtr/amt_7402", year="undated",
         notes="Own page; the Ballaigues link is the emergency supply only."),
    dict(commune="Servion", category="Groundwater", confidence="medium",
         evidence=("\"L'eau alimentant le réseau de l'association provient des sources des Bois de Villars-Montet, de "
                   "Boulanjux, Tavanesse et le Puit d'Orgevaux situés sur le village de Servion ainsi que les sources "
                   "des Bois et des Prés du village des Cullayes\" — six spring/well resources; Lake Léman water from "
                   "the Lutry plant is a redundant supply."),
         source_name="AIESFE — Information qualité de l'eau 2025 (réseau Servion – Ferlens – Essertes)",
         url="https://www.oron.ch/data/dataimages/Upload/Info_qualite_eau_2025_AIESFE.pdf", year=2025,
         notes="utility-level: the AIESFE network is owned by Servion, Ferlens and Essertes; the six resources all "
               "lie on Servion and Les Cullayes. Lake Léman water (Lutry plant) is available as redundancy but no "
               "share is given."),
    dict(commune="Villeneuve (VD)", category="Groundwater", confidence="medium",
         evidence=("\"Herkunft und Aufbereitung des Wassers: Quellwasser (80%), Zugekauft (20%)\" — the commune's own "
                   "trinkwasser.ch entry for 2024 gives 80 % spring water and 20 % bought in; the spring share is "
                   "groundwater."),
         source_name="trinkwasser.ch (SVGW) — Commune de Villeneuve (VD), supply area Villeneuve",
         url="https://trinkwasser.ch/de/versorger/1082/commune-de-villeneuve-vd/1696/villeneuve", year=2024,
         notes="Own supplier entry of the commune; the 20 % bought in comes from the EPUDEHL network, which is fed by "
               "the Saxelles, Tinière and Lizettes springs (https://www.noville.ch/qualite-de-l-eau-potable/), so the "
               "groundwater share is in fact higher than 80 %."),
    dict(commune="Leysin", category="Groundwater", confidence="high",
         evidence=("\"Herkunft und Aufbereitung des Wassers: Quellwasser (100%)\" — the commune publishes 100 % spring "
                   "water for each of its three supply areas (source de Coussy-Loudze, source des Deux-Rochers, source "
                   "de Bryon), 2025 readings."),
         source_name="trinkwasser.ch (SVGW) — Commune de Leysin, supply area Source de Coussy-Loudze",
         url="https://trinkwasser.ch/de/versorger/1214/commune-de-leysin/3264/commune-de-leysin-source-de-coussy-loudze",
         year=2025, notes="Three areas, all 100 % Quellwasser in 2025: .../3265/commune-de-leysin-source-des-deux-rochers "
                          "and .../3266/commune-de-leysin-source-de-bryon."),
    dict(commune="Puidoux", category="Groundwater", confidence="high",
         evidence=("\"Herkunft und Aufbereitung des Wassers: Quellwasser (78%), Zugekauft (22%)\" for the Puidoux "
                   "sector, 2024; the Cremières sector is 99 % spring and the Buritaz sector 100 % bought in."),
         source_name="trinkwasser.ch (SVGW) — Service des eaux, Commune de Puidoux, supply area Puidoux",
         url="https://trinkwasser.ch/de/versorger/1125/service-des-eaux-commune-de-puidoux/2260/commune-de-puidoux-secteur-puidoux",
         year=2024, notes="Two of the three sectors are spring-fed (78 % and 99 %); the small Buritaz sector buys all "
                          "its water. Spring water is the majority of the commune's supply."),
    dict(commune="Yvorne", category="Groundwater", confidence="high",
         evidence=("\"Herkunft und Aufbereitung des Wassers: Quellwasser (100%)\" for the Village network, 2024; the "
                   "Versvey network is 92 % spring / 8 % groundwater and the Vers la Ryt / Plan d'Essert network 100 % "
                   "spring."),
         source_name="trinkwasser.ch (SVGW) — Service de l'eau d'Yvorne, supply area Réseau Village",
         url="https://trinkwasser.ch/de/versorger/1207/service-de-leau-dyvorne/2045/commune-dyvorne-reseau-village",
         year=2024, notes="Three networks, all spring or spring+groundwater; no surface water."),
    dict(commune="Chéserex", category="Groundwater", confidence="medium",
         evidence=("\"Herkunft und Aufbereitung des Wassers: Quellwasser (68%), Seewasser (32%)\" — the SIECGE "
                   "(Chéserex–Grens–Eysins) supply area that serves the commune is 68 % spring water."),
         source_name="trinkwasser.ch (SVGW) — Services industriels de Nyon, supply area SIECGE",
         url="https://trinkwasser.ch/de/versorger/971/services-industriels-de-nyon/2781/siecge", year=2024,
         notes="utility-level: the reading is for the whole SIECGE network (Chéserex, Grens, Eysins); the spring "
               "share is groundwater, the 32 % lake share is surface water."),
    dict(commune="Etoy", category="Groundwater", confidence="high",
         evidence=("\"L'eau alimentant le réseau communal provient de: Nappe phréatique de Chanivaz (située à l'ouest "
                   "de Buchillon) … Nappe phréatique de la Vosettaz … Source Jotterand (située au nord-ouest de "
                   "Lavigny)\" — two water-table well fields and a spring."),
         source_name="Commune d'Etoy — 2025, information qualité de l'eau",
         url="https://www.etoy.ch/N1716/2025-information-qualite-de-l-eau.html", year=2025,
         notes="Own 2025 notice; the Chanivaz well field is shared with Buchillon through an intercommunal pumping "
               "station."),
    dict(commune="Froideville", category="Groundwater", confidence="high",
         evidence=("\"L'eau alimentant le réseau communal provient d'une part des captages des sources «Sur "
                   "Etagnières», des sources «Du Chalet», et d'autre part du pompage du Rossy (eau de nappe)\" — with "
                   "the 2025 table splitting it into 46 % spring water and the rest from the Rossy water-table "
                   "pump; the Lausanne network only tops up."),
         source_name="Commune de Froideville — Information qualité de l'eau (devoir d'information)",
         url="https://www.froideville.ch/_doc/6683984", year=2025,
         notes="Own notice; both kinds are groundwater (springs and a water-table well)."),
    dict(commune="Begnins", category="Groundwater", confidence="high",
         evidence=("\"La Commune de Begnins est alimentée par plusieurs sources naturelles situées sur son [territoire] "
                   "… Le réseau supérieur est principalement alimenté par les sources La Combe et Biscou … Le réseau "
                   "inférieur est principalement alimenté par les sources La Tuffière, La Combe …\" — local springs on "
                   "both pressure zones, no treatment because the water is a protected local resource."),
         source_name="Commune de Begnins — Information sur la qualité de l'eau",
         url="https://www.begnins.ch/_doc/7303732", year="undated",
         notes="Own notice for the two networks; spring water only."),
    dict(commune="Montanaire", category="Groundwater", confidence="high",
         evidence=("\"Origine de l'eau\" table 2025, village by village: \"Sources communales des Biolettes, des Troncs "
                   "et des Oulaires\", \"Source communale de la Cuette\", \"Source communale du Nochet\", \"Source "
                   "communale de La Mine et des Nouvelles Esserts\", \"Source communale des Perallaz et de Vusery\" — "
                   "every village is on its own springs (Chanéaz and Correvon on the AIAE La Menthue network)."),
         source_name="Commune de Montanaire — Données sur l'eau 2025",
         url="https://montanaire.ch/wp-content/uploads/2026/01/Donnees-sur-leau-Montanaire-2025.pdf", year=2025,
         notes="Own 2025 table; the only non-local origin is the AIAE «La Menthue» adduction for Chanéaz and "
               "Correvon, which is itself a spring adduction. Nothing on the commune is surface water."),
    dict(commune="Savigny", category="Groundwater", confidence="medium",
         evidence=("\"Sources communales: 23 captages répartis dans les bois du Grand Jorat … 90 %\" (2013 notice; "
                   "55 % in 2011) — the commune's own spring catchments in the Grand Jorat woods cover most of the "
                   "demand, the rest being bought."),
         source_name="Commune de Savigny — Distribution de l'eau, information annuelle",
         url="https://savigny.ch/wp-content/uploads/2026/06/1673359831-distributiondel-eauinformationannee2013-f1_fr-5735-731.pdf",
         year=2013, notes="The newest yearly notice published on the site when checked was the 2013 one; the share "
                          "moved between 55 % (2011) and 90 % (2013) depending on the year, always from the same 23 "
                          "spring catchments."),
    dict(commune="Genolier", category="Groundwater", confidence="high",
         evidence=("\"En 2025, environ 76 % de l'eau fournie à Genolier provenait du Montant, 23 % des sources du "
                   "Bas-des-Côtes et 1 % de la SAPAN\" — the Montant spring (treated at the eaudici station) and the "
                   "Bas-des-Côtes springs cover 99 %; Lake Léman water from SAPAN is the complement."),
         source_name="Commune de Genolier — Service des eaux",
         url="https://www.genolier.ch/informations/service-des-eaux/", year=2025,
         notes="Own page with the 2025 shares. The lake share rises in dry years: the page says the split \"peut "
               "être très différente en période de sécheresse\" and describes the exceptional 2026 emergency supply "
               "from the Cézille water table."),
    dict(commune="Oron", status="needs check",
         evidence=("\"L'eau alimentant le réseau communal provient à 46.60 % de nos propres ressources\" (puits du Very "
                   "à Ecoteaux, captages de La Longive) \"Les 53.40 % restants proviennent de fournisseurs "
                   "extérieurs\": AIEJ 43,983 m3, AVGG 61,761 m3, Maracon 79,236 m3, Puidoux 85,575 m3."),
         source_name="Commune d'Oron — Information qualité de l'eau potable 2025",
         url="https://www.oron.ch/data/dataimages/Upload/info-qualite-de-l-eau-2025.pdf", year=2025,
         notes="The commune's own resources are a well and spring catchments, but 53.4 % of the volume is bought "
               "from four other utilities whose origin this notice does not state, so no kind can be shown above "
               "50 %."),
    dict(commune="Penthalaz", status="needs check",
         evidence=("\"Depuis le 26 mai 2020, l'alimentation de l'eau potable pour Penthalaz, vient de la station de "
                   "pompage de l'Islettaz et d'Eau Service Lausanne … L'eau de Lausanne vient du lac Léman\" — the "
                   "commune switched to Lausanne lake water after a chlorothalonil metabolite exceeded the limit in "
                   "its own springs, but the split between the Islettaz plant and Lausanne is not published."),
         source_name="Commune de Penthalaz — Eau",
         url="https://www.penthalaz.ch/eau/", year="undated",
         notes="Own page; it presents the Lausanne supply as temporary (\"le temps de trouver une solution pérenne\"). "
               "Two sources with no published share, so no majority."),
    dict(commune="Chexbres", status="needs check",
         evidence=("\"La Commune de Chexbres exploite ses propres sources qu'elle complète avec de l'eau achetée à la "
                   "Ville de Lausanne, dont la conduite provenant du Pays-d'en-Haut traverse notre territoire "
                   "communal\" — own springs plus bought Lausanne water, no share given."),
         source_name="Commune de Chexbres — Service technique, bâtiments, eaux",
         url="https://chexbres.ch/officiel/services-communaux/service-technique-batiments-eaux-parcs-routes-voirie.html",
         year="undated", notes="Own page; the 2024 quality report is a Lausanne-water document, so the two sources "
                               "are mixed without a published proportion."),
    dict(commune="Forel (Lavaux)", status="needs check",
         evidence=("\"Provenance de l'eau : réseau de l'AIEJ et sources des Charbonnières\" — the commune takes the "
                   "AIEJ (Association intercommunale des eaux du Jorat) network plus its own Charbonnières springs, "
                   "with no share."),
         source_name="Commune de Forel (Lavaux) — Information sur la qualité de l'eau distribuée, mars 2026",
         url="https://www.forel.ch/fileadmin/documents/forel.ch/pdf/Eau/Information_qualit%C3%A9_eau_piliers_publics_mars_2026.pdf",
         year=2026, notes="Own notice; the AIEJ network itself blends Lake Léman, Lac de Bret and spring water (see "
                          "the Jorat-Mézières row), so the two origins cannot be ranked from this page."),
]


def main():
    m = pd.read_csv(HERE / "municipalities.csv", dtype={"lau_id": str})
    cur = pd.read_csv(ROOT / "data" / "places_ch_communes.csv", dtype={"lau_id": str}).set_index("lau_id")
    found = {}

    def put(name, row):
        hit = m[m["lau_name"] == name]
        if len(hit) != 1:
            raise SystemExit(f"commune {name!r} matched {len(hit)} rows in municipalities.csv")
        lau = hit["lau_id"].iloc[0]
        if lau in found:
            raise SystemExit(f"{name} typed twice")
        r = dict(row)
        r["commune"] = name
        found[lau] = r

    for g in GROUPS:
        for c in g["communes"]:
            put(c, {k: v for k, v in g.items() if k != "communes"})
    for r in ROWS:
        put(r.pop("commune"), r)

    out = []
    for _, row in m.iterrows():
        lau = row["lau_id"]
        rec = {"country": "CH", "lau_id": lau, "municipality": row["lau_name"],
               "population": int(row["population"]) if pd.notna(row["population"]) else ""}
        if lau in cur.index:
            rec["current_category"] = cur.loc[lau, "category"]
            rec["current_value_type"] = cur.loc[lau, "value_type"]
        else:
            rec["current_category"] = rec["current_value_type"] = ""
        if lau in found:
            f = found[lau]
            st = f.get("status", "found")
            rec.update(found_category=f.get("category", "") if st == "found" else "",
                       confidence=f.get("confidence", "") if st == "found" else "",
                       evidence=f["evidence"], source_name=f["source_name"], source_url=f["url"],
                       year=f["year"], status=st, notes=f["notes"])
        elif lau in cur.index:
            rec.update(found_category="", confidence="",
                       evidence="", source_name="trinkwasser.ch (SVGW)",
                       source_url="https://www.trinkwasser.ch/karte",
                       year=cur.loc[lau, "year"], status="no source found",
                       notes="already has a trinkwasser.ch original in data/places_ch_communes.csv "
                             "(recorded in current_category/current_value_type); not re-researched here. The deep "
                             "supplier link stored there returned HTTP 404 when re-checked on 2026-12-10, so the "
                             "working map page is given instead of that link.")
        elif str(row["lau_name"]).startswith(("Lac ", "Murtensee")):
            rec.update(found_category="", confidence="", evidence="", source_name="", source_url="", year="",
                       status="no source found",
                       notes="lake area: a GISCO LAU unit (lake surface) without inhabitants and without a water "
                             "supply of its own; not a commune, nothing to search")
        else:
            rec.update(found_category="", confidence="", evidence="", source_name="", source_url="", year="",
                       status="no source found", notes="not searched (time box)")
        out.append(rec)

    d = pd.DataFrame(out)[COLS]
    d.to_csv(OUT, index=False)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(d)} rows")
    print(d["status"].value_counts().to_string())
    print(d[d.status == "found"]["found_category"].value_counts().to_string())
    pop = pd.to_numeric(d["population"], errors="coerce")
    print(f"population sourced: {pop[d.status == 'found'].sum():,.0f} of {pop.sum():,.0f} "
          f"({pop[d.status == 'found'].sum() / pop.sum():.1%})")


if __name__ == "__main__":
    main()
