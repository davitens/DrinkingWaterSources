# Western Greece (EL_WESTERN_GREECE): drinking-water source search

Region: prefix 37 of the 2021 LAU list, 245 units, 0.31 M people. Greece has no per-unit file, so the search is per LAU
unit, largest population first. Patras (168k) is the largest unit.

**Result: 0 found; 1 needs check (Patras); 244 no source found. Stays a draft: fewer than 5 found, and the top-20 rule is not met:
7 of the 20 most populous were searched; 13 were not (DEYAP unreachable).**

## Opened sources
- dnews.gr water-cut notice, https://www.dnews.gr/dhmosio/18750/diakopi-neroy-ayrio-se-perioxes-tis-patras (dated 23.10.2013):
  "Διακοπή νερού θα πραγματοποιηθεί αύριο Πέμπτη σε περιοχές της Πάτρας σύμφωνα με ανακοίνωση της ΔΕΥΑΠ." Names DEYAP as the
  supplier for Patras. No source, no area split.
- e-patras.gr (Patras municipal portal), https://www.e-patras.gr/ : read in full. No statement on springs, boreholes or rivers. Only a
  footer link to DEYAP.

## Not reached
- DEYAP, https://www.deyap.gr/ : connection refused (ECONNREFUSED), both hostnames and paths. This is the utility for Patras and
  the Patras municipal units, so the top-20 rule cannot be met while it is unreachable.
- patras.gr : certificate does not match the host (altnames are e-patras.gr only).
- aftodioikisi.gr article on the Pititsa springs (2018), sira-ergon-ydrefsis-apofasise-deva-patreon: HTTP 403, not read. The search
  snippet names Pititsa springs as the planned source for Rio and Agios Vasileios; not used as evidence until the page is read.
- DNS failures: aigialeia.gr, deya-aigialeias.gr (DEYA Aigialeias), katoachaia.gr, diakopto.gr, aigeira.gr.
- akrata.gr: HTTP 403. kalavryta.gr: 404 template page, no water content.

## Not searched
Top 20 units: 13 not searched (Paralia, Ovria, Saravali, Vrachnaika, Agios Vasileios, Mintilogli, Elikistra, Aktaio, Krini Patron,
Rododafni, Sagaiika, Metochi, and Rio): all Patras municipal units except Aigio-area units and Sagaiika/Metochi. Their utility is DEYAP
(Patras) or DEYA Aigialeias, both unreachable from here.

## Open leads
- DEYAP sources and supply areas (once the site is reachable from another host).
- Pititsa springs article (aftodioikisi.gr, 403): supply plan for Rio and Agios Vasileios.
- DEYA Aigialeias: correct host for Aigio and the Aigialeia units.
