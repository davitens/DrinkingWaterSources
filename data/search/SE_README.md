# Sweden (SE): main drinking-water source per municipality

Output: `data/search/SE.csv`, 290 rows, one per GISCO LAU 2021 kommun. Build: `python3 data/search/SE/build_se.py`
(all statements, quotes and URLs are in that script; edit it, not the CSV). Leads: `SE/leads.md`. Reuse terms:
`SE/reuse.csv`.

Before this file, Sweden on the map was 4 city statements plus the SCB county averages (`build_regional_average.py`).

## Result

| Status | Count |
|---|---|
| found | 70 |
| needs check | 1 (Norrtälje) |
| no source found | 219 (all `not searched (time box)`) |

Sourced population: **61%** of 10.38 M (target about 80%; stopped at the time box).

| Category | high | medium | low | Total |
|---|---|---|---|---|
| Surface water | 5 | 9 | 44 | **58** |
| Groundwater | 2 | 3 | 7 | **12** |

43 rows are region-wide (notes start with `region-wide:`; the map hatches them):

- **Stockholm county, 26 kommuner (2.4 M people).** Regional vattenförsörjningsplan för Stockholms län (Region
  Stockholm, 2023), section 8.1: all 26 municipalities (and Knivsta) get water from Norrvatten, Stockholm Vatten och
  Avfall or Telge Nät, whose raw water is "predominantly" Östra Mälaren; Telge Nät's part is Mälaren water infiltrated
  into an esker (artificial recharge = surface water). Surface water, `low`, utility-level.
- **Sydvatten, 17 owner municipalities in western Skåne (about 1 M people).** Annual report 2025, p. 5: supplies the
  17 owners from Bolmen and Vombsjön. Surface water, `low`, utility-level.

The other 27 `found` rows are one municipality each: the municipality's or utility's own statement (water-services
plan, utility page, council minutes, county plan). Göteborg repeats the city statement already in
`places_cities_communes.csv`.

## Main datasets

| Dataset | URL | Used for |
|---|---|---|
| Regional vattenförsörjningsplan för Stockholms län (2023) | https://www.regionstockholm.se/4a8912/siteassets/regional-utveckling/regional-utveckling/regional-vattenforsorjningsplan.pdf | 26 kommuner |
| Sydvatten, Hållbarhets- och årsredovisning 2025 | https://sydvatten.se//app/uploads/2026/04/Sydvatten_Hallbarhets_Arsredovisning_2025_lankad.pdf | 17 kommuner |
| Regional vattenförsörjningsplan för Gävleborgs län (2023) | https://www.lansstyrelsen.se/download/18.8cd5a1b19362fb4fc226d5/1732537499256/Regional%20vattenf%C3%B6rs%C3%B6rjningsplan%20f%C3%B6r%20G%C3%A4vleborgs%20l%C3%A4n.pdf | Gävle; tables B3-1/B4-1 list every municipality's current water bodies (no shares) for the next pass |
| Municipal vattentjänstplaner | one per municipality (e.g. Uddevalla, Borås, Västerås) | gap pass |

No open national register exists (see `SE/leads.md`): SGU's Vattentäktsarkivet and Svenskt Vatten's VASS need an
account and would cover the whole country.

## Merge warnings

- **Esker groundwater with artificial infiltration.** Many Swedish towns pump esker groundwater that is "strengthened"
  by infiltrating river or lake water. The project rule counts artificial recharge as surface water, but the sources
  give no shares. These rows are typed **Groundwater, `low`**, because the source itself calls the supply groundwater,
  and say so in `notes`: Eskilstuna, Gävle, Kungsbacka, Luleå, Umeå. Uppsala has shares (artificial infiltration
  40–50% of production, so natural groundwater 50–60%): Groundwater, `low`, close to Mixed. Where the source says the
  water comes from the lake or river (Västerås "mainly from Mälaren", Kungälv "Göta älv main source"), the row is
  Surface water. The maintainer may want to treat the esker rows differently.
- **Utility-level rows.** The 43 region-wide rows and Öckerö, Timrå and Skövde apply a bulk supplier's statement to
  the municipalities it supplies. Some Stockholm and Sydvatten municipalities also run small own groundwater works
  (named in the plans: Södertälje, Botkyrka, Värmdö, Haninge, Nynäshamn), so the share for those is not measured.
- **Norrtälje** is `needs check`: a Norrvatten member, but with several own works and many private wells; no share
  found.
- **Strängnäs** is named in the Stockholm plan as receiving water from one of the producers, but it was left
  unsearched: it also has its own works.
- **Water bodies:** 57 of 58 surface rows name it. Uddevalla is blank: the plan does not name the lake. No coordinates
  were added.

## Not searched (time box)

219 municipalities, 4.07 M people. The largest: Jönköping, Karlstad, Kristianstad, Skellefteå, Varberg, Östersund,
Gotland, Nyköping, Borlänge, Hässleholm, Enköping, Falkenberg, Trelleborg, Motala, Lerum, Piteå, Alingsås, Lidköping,
Vänersborg, Sandviken, Härryda, Hudiksvall, Strängnäs, Västervik, Mark, Katrineholm, Värnamo, Falköping, Karlshamn,
Ale, Nässjö, Ystad, Karlskoga, Gislaved, Ronneby, Ljungby, Boden, Mjölby, Vetlanda.

Partial findings for the next pass:
- **Jönköping:** Vättern (Häggeberg works) plus groundwater works; no share found.
- **Borlänge:** Lennheden and Övre Tjärna groundwater, shared with Falun; no Borlänge statement found yet.
- **Skövde's neighbours Skara and Falköping:** members of Skaraborgsvatten (Vättern), not confirmed as the majority
  source.
- **Östersund:** Minnesgärdet surface intake in Storsjön; needs the municipality's own statement.
- **Gotland:** groundwater plus Tingstäde träsk and brackish-water desalination; needs shares.
- **Nyköping and Oxelösund:** Högåsen works uses artificial groundwater recharge; no share found.

## Reuse terms

All 28 source names are in `SE/reuse.csv` as `not checked`, so the 70 `found` rows rest on `not checked` terms. They
are mostly Swedish public authorities' documents (county boards, municipalities, SGU) and municipal companies' reports.
No `not allowed` source has been found yet.

## Checks

`python data/search/validate_countries.py --require-leads SE`: ALL OK. Five random `found` rows (Malmö/Sydvatten,
Borås, Göteborg, Örebro, Kalmar) were re-opened on 2026-12-10, and each quote was found on its page.
