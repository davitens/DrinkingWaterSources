# Portugal, Porto district (LAU_ID prefix 13): main drinking-water source per freguesia

Output: `data/search/PT_D13.csv`, 243 rows, one per GISCO LAU 2021 unit with `LAU_ID` starting `13` (region split by
district, largest population first; Lisboa, D11, was merged in #5).

## Result

| Status | Count |
|---|---|
| found | 4 (all Valongo units, confidence low, utility-level) |
| needs check | 14 (Gondomar 7, Porto 7; utility-level, low) |
| no source found | 225 |

Found: Ermesinde (131503), Valongo (131505), União das freguesias de Campo e Sobrado (131506), Alfena (131501).
Category Surface water, from the concelho statement in the Valongo municipal report (see below).
**Only 4 rows are found, so this PR stays a draft (fewer than 5 `found`).**

## Needs check (opened sources, no category set)

- **Gondomar (7 units):** Câmara Municipal de Gondomar, Relatório REOT (dez. 2018), pp. 61–62, citing Águas de Gondomar:
  the intake table lists captações by pressure zone ("Alta"/"Baixa") but not water type. Not set as found.
- **Porto (7 units):** Águas do Porto, Relatório e Contas 2016, p. 13: bulk supply is the "multimunicipal de captação,
  tratamento e abastecimento de água, a Águas do Douro e Paiva". No intake or water type given.

## Verified source (opened)

- Câmara Municipal de Valongo, "2.ª Revisão do PDM de Valongo, Relatório de Caracterização, 7. Infraestruturas", p. 4
  (`https://www.cm-valongo.pt/cmvalongo/uploads/document/file/9990/02_a__relcarat_07_infrbasicas.pdf`, opened and
  text extracted locally). Quote: "Com origem nas captações de Lever, no Rio Douro, o abastecimento de água ao concelho
  de Valongo realiza-se a partir de Crestuma/Lever, concelho de Gondomar". The same page: the bulk network "é da
  responsabilidade da empresa Águas do Douro e Paiva". Undated.

## What was searched

- **Municipal pages for Gaia, Gondomar, Maia, Matosinhos, Porto, Póvoa de Varzim, Vila do Conde.** Search only; no
  opened page gave a concelho intake statement. Gondomar and Póvoa de Varzim have only snippets (utility-level Cávado
  and Crestuma mentions). Not used in any row.
- **APFN water sheets (fichas 182, 188, 189, 192).** Opened; the PDFs were read locally. They are municipal documents
  (e.g. Vila do Conde supply regulation, an internal information note) with no intake statement. Not used.
- **Águas do Douro e Paiva / Águas do Porto (utilities).** Search snippets only; no page was opened and quoted. Snippets
  name a Douro intake at Lever as the raw-water origin for the south of Greater Porto, and Crestuma-Lever as a supply
  reservoir. This is utility-level context, not a per-freguesia statement, so no row uses it.
- **Historic groundwater, Porto city.** Search snippets mention the Paranhos and Salgueiros groundwater sources
  historically. They are not a current per-freguesia statement, so no row uses them.
- **Póvoa de Varzim.** A snippet says the network draws from the Cávado river. Not opened, not used.
- **National groundwater abstractions dataset (dados.gov.pt, "captações de água subterrânea").** The page returned HTTP
  404 when opened, so its fields and coverage could not be checked.
- **ERSAR RASARP (2019 volume 1).** Already known to be unreadable (over 10 MB fetch limit), see the Lisboa README.

## What was not searched

- The 20 most populous freguesias were **not** all checked one by one with opened utility and municipality pages.
  Only Valongo (Ermesinde is #11) has an opened source. The other most-populous units are not verified.
- The decree-law 82/2025 page returned empty text; the AdDP 2020 report's TLS certificate does not match its host.
- Gaia, Maia, Matosinhos, Póvoa de Varzim, Vila do Conde: only search snippets; the Maia REOT 2024 PDF returns 404.
  Their rows remain `no source found` (not verified).
- Other freguesias: rows remain `not searched (time box)`.

## Notes for the merge

- This is a documented negative, not a finished source list. The district stays grey on the map.
- Before filling any row, open a source page that names the intake per concelho or freguesia; the utility-level Douro
  statement would need `confidence=low` and "utility-level" in `notes`.
