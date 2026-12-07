# Decision log

| ID | Date | Decision | Status |
|---|---|---|---|
| D01 | 2026-12-07 | CRS EPSG:9377 (MAGNA-SIRGAS Origen-Nacional) for all products. Existing layers are already in 9377; only the UHI raster may need reprojection. | Adopted |
| D02 | 2026-12-07 | Master grid 12.5 m, origin of `BIO_Ind4_Aves.tif` (4649658.501, 2741689.915), whole district. | Adopted |
| D03 | 2026-12-07 | Reuse and rename layers already computed and validated; no recomputation from raw sources in Phase 1. | Adopted |
| D04 | 2026-12-07 | Repository documentation in English and Spanish. | Adopted |
| D05 | 2026-12-07 | Guide-style naming (see `naming.md`); indicators renumbered, old names kept in the crosswalk. | Adopted |
| D06 | 2026-12-07 | Min–max 0–1, 1 = most vulnerable; inversion by polarity. Birds raster already inverted. | Adopted |
| D07 | 2026-12-07 | Categorical hazards scored on an absolute 0–1 scale: Alta 1 / Media 0.67 / Baja 0.33 / outside polygons (inside the hazard's study area) 0; wildfire 'Sin Identificar' = 0. Applies to Flood, Landslide, SeaLevelFlood, Wildfire. Preferred over the guide's binary reclassification because the POT layers carry intensity levels. | Adopted |
| D20 | 2026-12-07 | Riparian buffer (`BIO_Ind2_RondasHidricas`, field `elemento`): value Faja paralela 0.8, Área de protección o conservación aferente 0.5, outside 0, **inverted** (polarity −, the ronda reduces vulnerability) → vulnerability Faja 0.2, Aferente 0.5, outside 1. Not min–max normalised (D19). Effect: all cells outside rondas score 1 in this indicator. | Adopted |
| D21 | 2026-12-07 | Outliers: continuous indicators are capped at their 99th percentile before min–max when extremes compress the range. Population density (`Densi2024`): min 0, median 324, p90 683, p99 1,060, max 3,898 hab/ha (tiny manzanas); plain min–max put the median at 0.08 – with the cap at 1,060 the median is 0.31 and p90 0.64. The 1,350 manzanas with 0 residents stay 0. Same check for IPM, deficit, accessibility, UHI, slope in Phase 1. Not in the guide (its population data had no extremes). | Adopted |
| D19 | 2026-12-07 | Scored and presence (0/1) layers are **not** min–max normalised again (otherwise wildfire 'Media' would become 1). Min–max applies only to continuous indicators: UrbanHeat, Elevation, Slope, PopDensity, Poverty_IPM, HousingDeficit, ServiceAccess, Census2018_NARP. Birds is already 0–1. | Adopted |
| D08 | 2026-12-07 | **Calculation area** = (urban perimeter ∪ census manzanas dissolved) + 500 m buffer, intersected with the district boundary (no sea). Manzanas: `Densidad_Poblacional_Ha` (10,096, DANE frame). Reason: perimeter + 500 m alone left out 1,735 manzanas and ~141,000 people (13 % of 2024 population), mostly the centros poblados (La Boquilla, Pasacaballos, Bayunca, Bocachica, Barú, Tierrabomba…) and 175 cabecera manzanas outside the perimeter. Missing hazard data there is shown by the coverage raster (D17). | Adopted (revised twice) |
| D17 | 2026-12-07 | Coverage: cells without data stay NoData (hazards = 0 only inside each hazard's study area). Dimension mean uses available indicators; a coverage raster (n indicators per cell) is delivered and cells with < 60 % of indicators are flagged low-confidence. | Adopted |
| D18 | 2026-12-07 | Reporting: whole 500 m hexagons (not clipped) that intersect the calculation area, and barrios; the perimeter is drawn as a reference line. | Adopted |
| D16 | 2026-12-07 | Min–max normalisation over each layer's current extent in the project (not clipped to the perimeter); averaging happens in the calculation area (D08). Inside the perimeter, cells outside hazard/presence polygons = 0 (not NoData). Check per indicator the min–max inside vs. outside the perimeter and report compressed ranges. | Adopted |
| D09 | 2026-12-07 | Barrios: `dp_barrios_pot2026` (182), the only barrios layer in the project; assign EPSG:9377 after checking coordinates. | Adopted |
| D10 | — | Bivariate pair (default Climate × Urban). | Pending |
| D11 | 2026-10-04 | No social dimension; IPM and housing deficit are URB indicators. | Adopted |
| D12 | 2026-12-07 | No data in the repository; guide text and figures not reproduced (CC BY-NC-ND). | Adopted |
| D13 | 2026-10-04 | Minimum mapping unit 1 ha for the classified map (Sieve). | Adopted |
| D14 | 2026-12-07 | ~~Complement with `Cartagena_indicators_MVA`~~ – superseded by D15. | Superseded |
| D15 | 2026-12-07 | The MVA uses **all thematic layers of the current project** `Cartagena_MVA_2026.qgz` and only those (17 indicators: CC 7, BIO 3, URB 7). | Adopted |
