# Spain (ES): dataset leads

Discovery question: "Which datasets or registers identify the drinking-water source per municipality, utility or
supply zone, covering the whole country?" Checked by the maintainer on 2026-12-10 (region-wide pass).

| Lead | URL | Checked | Verdict | What it gives |
|---|---|---|---|---|
| SINAC, Ministerio de Sanidad (citizen pages) | https://sinac.sanidad.gob.es/CiudadanoWeb/ciudadano/informacionAbastecimientoActionEntrada.do | 2026-12-10 | usable | Every distribution network per municipality, with the population served and its intakes by type and count ("Río/Embalse/Canal (3); Pozo Entubado (1)"). Counts, not volumes: a network takes a kind only when all its intakes are of that kind. Read for all 52 provinces by `build_es.py` (4,921 municipalities typed). |
| EIEL, Encuesta de Infraestructura y Equipamientos Locales (national download) | https://eiel.mpt.es/descarga-informes | 2026-12-10 | unreachable | Municipalities under 50,000 inhabitants, intakes by type (manantial, pozo, embalse, río…) and which settlements each intake serves. The site's TLS certificate expired on 2026-12-04; retry later. |
| EIEL Pontevedra (Diputación de Pontevedra) | https://ide.depo.gal/documents/620101/620337/captaciones.zip | 2026-12-10 | wrong level | 2,155 intakes (2017) by type, but listed by the municipality where the intake lies, not the one it supplies (EIEL manual: "todas las captaciones existentes en el término Municipal, aunque den servicio a otros Municipios"). Needs the intake-to-settlement table of the full EIEL. |
| EIEL manual (codes) | https://mptmd.gob.es/content/dam/mpt/politica-territorial/mod/Manual%20de%20Instrucciones.pdf | 2026-12-10 | partial | Code lists: TIPO_CAPT MT manantial, PO pozo entubado, PX pozo excavado, GA galería, RI río, EB embalse, CA canal, AM agua del mar, AS salobre, AL aljibe; USO UO ordinario, UE extraordinario. |
| MITECO protected areas for drinking-water abstraction | https://www.miteco.gob.es/es/agua/servicios/acceso-rapido-datos-agua.html | 2026-12-10 | wrong level | Water bodies with an abstraction for human consumption; does not say which municipality is supplied. |
| Canal de Isabel II, "El ciclo integral del agua en la Comunidad de Madrid" (2021) | https://gestiona3.madrid.org/bvirtual/BVCM050506.pdf | 2026-12-10 | usable | "más del 90 % del agua suministrada a la red" comes from its 13 reservoirs. Used for Canal networks with several kinds of intake. |
| Aigües de Barcelona, Memoria de explotación 2023 | https://www.aiguesdebarcelona.cat/documents/42802/481302/Memoria-Explotacion-AB-2023.pdf | 2026-12-10 | usable | Normal year: 74% surface, 21% groundwater, 5% desalinated; 2023 drought: 19% surface, 23% groundwater, 33% desalinated, 25% regenerated. |
| EMASESA (Sevilla), Captación | https://www.emasesa.com/gestion-del-agua/ciclo-integral-del-agua/captacion/ | 2026-12-10 | usable | Water collected in its 6 reservoirs (101.05 hm³ in 2025); served municipalities listed on its "Poblaciones abastecidas" page. Sevilla city itself has no intake row in SINAC. |
| Global Omnium / EMSHI (Valencia metropolitan area) | https://www.valencia.es/cas/actualidad/-/content/plan-de-sequ%C3%ADa | 2026-12-10 | partial | Turia and Júcar rivers via La Presa and El Realón, wells as complement; no share from the operator itself, and Global Omnium also runs groundwater systems elsewhere, so not applied by operator name. |
| Consorcio de Aguas Bilbao Bizkaia, Embalses and El Consorcio | https://www.consorciodeaguas.eus/gestion-del-agua/embalses/ | 2026-12-10 | usable | The Zadorra reservoirs 'almacenan el 90% del agua que el Consorcio de Aguas distribuye'; 98 member municipalities listed at https://www.consorciodeaguas.eus/quienes-somos/el-consorcio/ (SINAC names the operator as EKUIS, so applied by member list): 74 more municipalities typed. Its calidad-del-agua page also gives each municipality's supply zone (ETAP). |
| ACA 2014 inventory (Catalonia) | https://govern.cat/ | earlier | partial | Intakes by comarca (already used as a labelled comarca average). |

## Next

- Retry the national EIEL download once its certificate is renewed: its intake-to-settlement table would type most of
  the 3,064 municipalities SINAC leaves unresolved.
- More operator statements for networks with several kinds: FCC Aqualia (many systems, needs per-system statements),
  AMAEM (Alicante), EMUASA (Murcia), EMASA (Málaga), Mancomunidad de la Comarca de Pamplona, Aljarafesa, Aquavall.
