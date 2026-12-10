# Attica (EL_ATTICA): drinking-water source search

Region: Attica, 102 LAU units (2021 list, prefixes 45–49, 51), 3.59 M people. Greece has no per-unit file, so the search
is per LAU unit, largest population first. The top 20 units were searched; the other 82 are `not searched (time box)`.

**Result: 0 found; 1 needs check (Athens); 101 no source found. Stays a draft: fewer than 5 found.**

## Opened sources
- EYDAP sources page, https://www.eydap.gr/TheCompany/Water/WaterSources/ : "Η ΕΥΔΑΠ προμηθεύεται ακατέργαστο νερό, κυρίως
  από επιφανειακούς υδατικούς πόρους (Μαραθώνας, Υλίκη, Μόρνος, Εύηνος)." Also more than 100 boreholes in Attica and Boeotia
  as standby sources. No percentage split and no municipality list.
- EYDAP water page, https://www.eydap.gr/TheCompany/Water : "Η ΕΥΔΑΠ τροφοδοτεί την Αττική με ένα από τα πιο ποιοτικά νερά
  της Ευρώπης." Attica-wide, not per municipality.
- EYDAP big customers page: lists only the category "Ο.Τ.Α." , no municipalities.
- Municipal pages of the top 20 (Athens, Piraeus, Peristeri, Acharnes, Kallithea, Nikaia, Glyfada, Ilion, Ilioupoli,
  Keratsini-Drapetsona, Chalandri, Nea Smyrni, Amarousio, Agios Dimitrios, Zografou, Egaleo, Nea Ionia, Palaio Faliro,
  Korydallos, Vyronas): none names a drinking-water supplier or source. Chalandri and Nea Smyrni mention EYDAP only for
  sewerage. Ilion mentions water-use permits for municipal boreholes, not supply.

## Why Athens is only `needs check`
EYDAP supplies Attica, but no opened statement names the Athens municipality. cityofathens.gr returned HTTP 403, and
athens.gr returned an empty page.

## Not reachable
- Athens (403), Nikaia, Amarousio, Agios Dimitrios, Palaio Faliro, Vyronas (DNS not found), Korydallos (HTTP 404).
- EYDAP water-quality data PDF (linked from the water page): fetched as binary, not parsed. It may list supply zones per
  municipality; this is an open lead, not a source for any row yet.

## Open leads
- Parse the EYDAP water-quality PDF for supply-zone-to-municipality mapping.
- Find EYDAP's list of municipalities (the Mornos aqueduct page names 18 municipalities and communities outside
  Attica; the rest of Attica is not listed on the pages read).
- Municipal utilities (ΔΕΥΑ) in Attica, if any, for the units EYDAP does not serve.
