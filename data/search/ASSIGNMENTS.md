# Who searches which country

Two people (each with their own agent) fill `data/search/`. To avoid doing the same work twice:

1. **Lanes.** Every country below has one owner. Only search countries in your own lane.
2. **Claim before you start.** Even inside your lane, open a draft pull request for the country (or region) *before*
   searching, so the other side can see it (steps in `CONTRIBUTING.md`).
3. **Done means merged.** A country is done when `data/search/<CC>.csv` (or all its region files) is on `main`.
4. **Lane empty?** You may take a country from the other lane only if it has no open pull request and no
   `search/<cc>...` branch, and you say so in the pull-request text. Prefer asking first.

Only the maintainer (davitens) edits this file. Change it in its own small pull request, never inside a country one.

`davitens` = the maintainer and their agents. `FRIEND` = the collaborator (replace with the GitHub handle).

## Done or in progress (do not touch)

| Country | State |
|---|---|
| AL | Done (master search file) |
| BE, BG, ME, MK, BA | Done (country files) |
| AT | 182 of 2,095 done; the rest is in the davitens lane |
| ES | Largest cities done; SINAC covers 2,176 municipalities |
| SI, HR | In progress (davitens) |
| FR, DE, PL, NO, NL, DK, FI | Official per-municipality or per-zone datasets already in the map; no search needed |

## Lanes

Ordered by priority (people still on an average or on the Eurostat fallback). Work top to bottom.

| Country | Owner | Why it matters |
|---|---|---|
| PT | FRIEND | 3,092 units (freguesias), 92% of people on a national average |
| EL | FRIEND | 6,137 units, 91% on an average |
| CZ | FRIEND | 6,258 units, 81% on an average |
| SK | FRIEND | 2,927 units, 92% on an average |
| SE | FRIEND | 290 municipalities, 81% on an average |
| IE | FRIEND | 166 units, 62% on an average (EPA SAFER lists every supply but is behind a CAPTCHA) |
| LT | FRIEND | 60 municipalities |
| LV | FRIEND | 119 municipalities |
| EE | FRIEND | 79 municipalities |
| LU | FRIEND | 102 communes |
| CY | FRIEND | 615 units |
| MT | FRIEND | 68 localities |
| IS | FRIEND | 69 municipalities |
| LI | FRIEND | 11 municipalities, no value at all yet |
| IT | davitens | 7,903 comuni, 85% on a regional average |
| RO | davitens | 3,181 units, 86% on an average |
| HU | davitens | 3,155 units, 80% on an average |
| ES (rest) | davitens | 5,945 municipalities without SINAC intakes |
| AT (rest) | davitens | 1,913 Gemeinden still on the national average |
| CH (rest) | davitens | 1,725 municipalities without a trinkwasser.ch value |
| RS | davitens | 169 units |
| XK | davitens | No LAU units and no Eurostat share; still grey |
| GB (Scotland, Northern Ireland, missing English and Welsh zones) | davitens | Zone layer, not LAU units |
