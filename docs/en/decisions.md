# Decision log

| ID | Date | Decision | Status |
|---|---|---|---|
| D01 | 2026-12-07 | CRS EPSG:9377 (MAGNA-SIRGAS Origen-Nacional) for all products. Existing layers are already in 9377; only UHI/LST and canopy need reprojection. | Adopted |
| D02 | 2026-12-07 | Master grid 12.5 m, origin of `BIO_Ind4_Aves.tif` (4649658.501, 2741689.915), whole district. | Adopted |
| D03 | 2026-12-07 | Reuse and rename layers already computed and validated; no recomputation from raw sources in Phase 1. | Adopted |
| D04 | 2026-12-07 | Repository documentation in English and Spanish. | Adopted |
| D05 | 2026-12-07 | Guide-style naming (see `naming.md`); indicators renumbered, old names kept in the crosswalk. | Adopted |
| D06 | 2026-12-07 | Min–max 0–1, 1 = most vulnerable; inversion by polarity. Birds raster already inverted. | Adopted |
| D07 | 2026-12-07 | Categorical hazard scores Alta 1 / Media 0.67 / Baja 0.33 / outside 0. Erosion (5 levels) to be defined. | Proposal |
| D08 | — | Analysis mask: urban perimeter vs. homologated urban area (used for UHI). | Pending |
| D09 | — | Barrios layer: `REF_Barrios` (170) vs. `dp_barrios_pot2026` (182, CRS undefined). | Pending |
| D10 | — | Bivariate pair (default Climate × Urban). | Pending |
| D11 | 2026-10-04 | No social dimension; IPM and housing deficit are URB indicators. | Adopted |
| D12 | 2026-12-07 | No data in the repository; guide text and figures not reproduced (CC BY-NC-ND). | Adopted |
| D13 | 2026-10-04 | Minimum mapping unit 1 ha for the classified map (Sieve). | Adopted |
| D14 | 2026-12-07 | Main source: `Cartagena_MVA_Compartir`; `Cartagena_indicators_MVA` for layers missing there. | Adopted |
