#!/usr/bin/env python3
"""Build data/search/IT_ITF5.csv (Basilicata, NUTS 2 ITF5) from the group assignments below.

Sources (all opened 2026-12-10):
  R2019a = Acquedotto Lucano press release 22/12/2019, turbidity of the Frida and San Giovanni springs
  R2019b = Acquedotto Lucano press release 23/12/2019, "comuni serviti dal Frida" (adds Calciano, Montescaglioso)
  REPORT = Regione Basilicata, "Crisi idrica - relazione del Presidente Bardi", July 2025 (PDF)
  EGRIB  = EGRIB, "Gestore" page: the comuni of each Acquedotto Lucano operational centre
  ALPOT  = Acquedotto Lucano, "La potabilizzazione": Camastra and Montalbano Ionico treat reservoir water

No value is a measurement for a single comune. Category only where a source gives a majority.
"""
import pandas as pd

BASE = "data/search"
STEM = "IT_ITF5"

R2019A = "https://www.acquedottolucano.it/problemi-nellerogazione-idrica-per-intorbidimento-sorgenti-frida-e-san-giovanni"
R2019B = "https://www.acquedottolucano.it/nuovo-aggiornamento-erogazione-idrica-comuni-serviti-dal-frida"
REPORT = "https://agr.regione.basilicata.it/wp-content/uploads/2025/07/CRISI-IDRICA-LUGLIO.pdf"
EGRIB = "https://www.egrib.it/gestore/"
ALPOT = "https://www.acquedottolucano.it/la-potabilizzazione-cose-come-avviene"

REPORT_NAME = "Regione Basilicata, relazione del Presidente sulla crisi idrica (luglio 2025)"

# --- comuni served by the Frida spring (2019 press releases), springs are the majority ---------
# Collina Materana scheme = 73% Frida spring + 27% low springs (REPORT). All spring water.
FRIDA_GROUNDWATER = {
    "Francavilla in Sinni": R2019B,
    "Chiaromonte": R2019B,
    "San Costantino Albanese": R2019B,
    "San Paolo Albanese": R2019B,
    "Cersosimo": R2019B,
    "Noepoli": R2019B,
    "San Mauro Forte": R2019B,
    "Accettura": R2019B,
    "Cirigliano": R2019B,
    "Gorgoglione": R2019B,
    "Oliveto Lucano": R2019B,
    "Garaguso": R2019B,
    "Stigliano": R2019B,
    "Salandra": R2019B,
    "Calciano": R2019B,
    "Grassano": R2019B,
    "Grottole": R2019B,
    "Pomarico": R2019B,
    "Miglionico": R2019B,
    "Ferrandina": R2019B,
}

# ionic / Sinni-side comuni: the Frida springs reach them, but the 2025 report documents the
# Montalbano Ionico (Monte Cotugno) and Missanello (Pertusillo) surface plants for the same area.
FRIDA_PLUS_SURFACE = [
    "Senise",
    "Pisticci",
    "Craco",
    "Montalbano Jonico",
    "Tursi",
    "Rotondella",
    "Nova Siri",
    "Colobraro",
    "Valsinni",
    "San Giorgio Lucano",
]

MATERA_REPORT = ["Matera", "Montescaglioso"]

# EGRIB operational centres Vulture-Melfese (Melfi, Venosa) and Alto Bradano (Genzano di Lucania)
VULTURE = [
    "Melfi", "Barile", "Filiano", "Ginestra", "Rapolla", "Rapone",
    "Rionero in Vulture", "Ripacandida", "Ruvo del Monte", "San Fele", "Atella",
    "Venosa", "Forenza", "Lavello", "Maschito", "Montemilone", "Palazzo San Gervasio",
    "Genzano di Lucania", "Acerenza", "Banzi", "Cancellara", "Oppido Lucano",
    "San Chirico Nuovo", "Tolve",
]

FRIDA_EVID = (
    "Acquedotto Lucano, announcing the return of supply after the Frida spring became turbid, writes of the "
    "\u00abcomuni served by the Frida spring\u00bb (\u00abcomuni serviti dalla sorgente del Frida\u00bb) and names "
    "{name} among them. The Region's July 2025 water-crisis report says the Collina Materana scheme is fed "
    "\u00ab73% by the Frida spring and the remaining 27% by low springs\u00bb (\u00abper il 73% dalla sorgente Frida "
    "e per il restante 27% da sorgenti basse\u00bb); springs are therefore the majority of that supply."
)

FRIDA_NOTES = (
    "Utility-level: the press release names the comune as served by the Frida spring scheme; there is no per-comune "
    "share. Majority basis is the scheme-level 73% spring figure in the 2025 regional report ({report}). "
    "The first notice of the same outage (22/12/2019): {r2019a}. Population GISCO POP_2021."
)

MATERA_EVID = (
    "The Region's July 2025 water-crisis report states that \u00abMatera and Montescaglioso, with 69,000 inhabitants, "
    "depend entirely on external supplies: from the Monte Cotugno reservoir (treated at Parco del Marchese), from the "
    "Pertusillo (treated at Missanello) and from the Sele aqueduct via Altamura\u00bb (\u00abdipendono interamente da "
    "forniture esterne\u00bb), with deliveries of \u00ab300 l/s from the Sinni/Pertusillo system and 50 l/s from the "
    "Murgia\u00bb. Two of the three named sources are reservoirs, about 86% of the stated flow."
)

MATERA_NOTES = (
    "Regional (scheme-level) statement that names the comune, not a per-comune measurement. The 2025 report puts the "
    "reservoir share at about 300 of the 350 l/s. Montescaglioso's rural zones were also affected by the 2019 Frida "
    "spring outage ({r2019a}), so a spring component reaches part of the comune. Report itself: {report}."
)

IONIC_EVID = (
    "The July 2025 regional report describes the Fascia Jonica supply as coming from \u00abthe Montalbano Ionico "
    "potabilizzatore, fed by the Monte Cotugno reservoir, and the Missanello potabilizzatore, which treats Pertusillo "
    "water\u00bb (\u00abil potabilizzatore di Montalbano Ionico, alimentato dall\u2019invaso di Monte Cotugno; "
    "e il potabilizzatore di Missanello, che tratta le acque del Pertusillo\u00bb), both surface water, and Acquedotto "
    "Lucano lists {name} among the comuni whose supply stopped when "
    "the Frida and San Giovanni springs became turbid in 2019. Both a surface scheme and springs are documented for the "
    "comune and no share is published, so no kind can be claimed."
)

IONIC_NOTES = (
    "needs check because two kinds are documented without a share (not because the source is missing). "
    "Sources: {report} and {r2019a}. Senise also hosts the Monte Cotugno dam and its water is treated at Montalbano "
    "Ionico (Acquedotto Lucano, {alpot})."
)

VULTURE_EVID = (
    "The July 2025 regional report says the Vulture-Melfese scheme, which \u00abserves 13 comuni and 74,000 "
    "inhabitants\u00bb, takes \u00ab86% of the supply from the Sele aqueduct (AQP) and only 14% from local resources\u00bb "
    "(\u00abL\u201986% dell\u2019approvvigionamento arriva dall\u2019acquedotto del Sele (AQP) e solo il 14% da risorse locali\u00bb), "
    "and that \u00abthe springs of the Sele and the Conza reservoir feed the Vulture-Melfese scheme\u00bb (\u00aballe "
    "sorgenti del Sele e all\u2019invaso di Conza, che alimentano lo schema del Vulture-Melfese\u00bb). The report does "
    "not say what share of the 86% is spring and what is reservoir water, so the kind cannot be fixed."
)

VULTURE_NOTES = (
    "needs check: the scheme has a published share (86/14) but the kind of the 86% is not stated (the same report "
    "names both the Sele springs and the Conza reservoir). {name} is in Acquedotto Lucano's Vulture-Melfese / Alto "
    "Bradano operational area (EGRIB list of comuni per centre, {egrib}); the report does not name the 13 comuni of "
    "the scheme. Sources: {report}, {egrib}."
)

NOT_SEARCHED_EVID = (
    "No comune-level source was opened for this comune: the three-hour box ended after the dataset and scheme pass. "
    "The region-wide sources used in this file (Acquedotto Lucano plants and press releases, the EGRIB service-area "
    "list, the July 2025 regional water-crisis report) do not name this comune."
)

NOT_SEARCHED_NOTES = "not searched (time box)"


def main():
    m = pd.read_csv(f"{BASE}/{STEM}/municipalities.csv", dtype={"LAU_ID": str})
    m = m.sort_values("POP_2021", ascending=False)
    rows = []
    for _, r in m.iterrows():
        name, lid, pop = r["LAU_NAME"], r["LAU_ID"], int(r["POP_2021"])
        row = dict(country="IT", lau_id=lid, municipality=name, population=pop,
                   current_category="", current_value_type="", found_category="",
                   confidence="", evidence="", source_name="", source_url="", year="",
                   status="no source found", notes="")
        if name in FRIDA_GROUNDWATER:
            row.update(
                found_category="Groundwater", confidence="low", status="found",
                evidence=FRIDA_EVID.format(name=name),
                source_name="Acquedotto Lucano (press release 2019) and " + REPORT_NAME,
                source_url=FRIDA_GROUNDWATER[name], year="2025",
                notes=FRIDA_NOTES.format(report=REPORT, r2019a=R2019A),
            )
        elif name in MATERA_REPORT:
            row.update(
                found_category="Surface water", confidence="low", status="found",
                evidence=MATERA_EVID,
                source_name=REPORT_NAME,
                source_url=REPORT, year="2025",
                notes=MATERA_NOTES.format(r2019a=R2019A, report=REPORT),
            )
        elif name in FRIDA_PLUS_SURFACE:
            row.update(
                status="needs check",
                evidence=IONIC_EVID.format(name=name),
                source_name=REPORT_NAME + "; Acquedotto Lucano",
                source_url=REPORT, year="2025",
                notes=IONIC_NOTES.format(report=REPORT, r2019a=R2019A, alpot=ALPOT),
            )
        elif name in VULTURE:
            row.update(
                status="needs check",
                evidence=VULTURE_EVID,
                source_name=REPORT_NAME + "; EGRIB",
                source_url=REPORT, year="2025",
                notes=VULTURE_NOTES.format(name=name, report=REPORT, egrib=EGRIB),
            )
        else:
            row.update(evidence=NOT_SEARCHED_EVID, notes=NOT_SEARCHED_NOTES,
                       source_name="", source_url="", year="")
        rows.append(row)

    cols = ["country", "lau_id", "municipality", "population", "current_category",
            "current_value_type", "found_category", "confidence", "evidence",
            "source_name", "source_url", "year", "status", "notes"]
    out = pd.DataFrame(rows)[cols].sort_values("lau_id")
    out.to_csv(f"{BASE}/{STEM}.csv", index=False)
    print(f"wrote {BASE}/{STEM}.csv: {len(out)} rows")
    print(out["status"].value_counts().to_string())
    print(out.groupby("status")["population"].sum().to_string())


if __name__ == "__main__":
    main()
