# 4. Hotspots (guide §5)

## 4.1 Aggregation units
| Unit | Units | With MVA | Classes (SD around the unit mean) |
|---|---|---|---|
| Barrios (POT 2026) | 182 | 182 | very high 15 · high 37 · moderate 66 · low 59 · very low 5 (mean 0.534, σ 0.043) |
| UCG | 15 (dissolved by code) | 15 | very high 2 · high 1 · moderate 8 · low 3 · very low 1 (mean 0.523, σ 0.023) |
| 500 m hexagons | 1,012 (whole, touching the calculation area) | 538 | very high 43 · high 78 · moderate 260 · low 136 · very low 21 (mean 0.514, σ 0.052) |

Fields: `CC_mean`, `BIO_mean`, `URB_mean`, `MVA_mean`, `MVA_median`, `MVA_stdev`, `MVA_count`, `MVA_area_pct` (share of the unit with MVA data), `MVA_clase` (D29, D30).
Highest barrios: Belén – La Bendición de Dios (0.70), Villa Rosa, Ciudadela La Paz, Villa Hermosa, Cerro de Albornoz, Nelson Mandela, Ciudad Bicentenario, Villa Fanny, Policarpa, Palestina – mostly driven by the urban dimension. Ciudadela La Paz (21 %) and Ciudad Bicentenario (24 %) have little area with data.
Highest UCG: UCG 15 and UCG 6; lowest: UCG 1 (historic centre, Bocagrande).

## 4.2 Bivariate maps (guide §5.4)
Three pairs on hexagons, 3 classes per dimension by terciles (the guide's fixed 0–0.33–0.66 would put almost all hexagons in one class). Colours: the guide's ramps for urban (reds) and climate (greens), purples for biodiversity, combined by multiply and computed per class, so the legend does not depend on layer blending (D30, D31). Each map has a 3×3 legend PNG.

| Map | Hexagons | High–high |
|---|---|---|
| Climate × Urban | 540 | 64 |
| Climate × Biodiversity | 597 | 56 |
| Biodiversity × Urban | 683 | 46 |
