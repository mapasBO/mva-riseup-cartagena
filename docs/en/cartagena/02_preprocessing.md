# 2. Preprocessing  *(Phase 1 – done)*

Target: every indicator as a GeoTIFF on the same 12.5 m grid (EPSG:9377, origin 4649658.501 / 2741689.915, 8023 × 11668 px), clipped to the district.

| Case | Operation |
|---|---|
| Raster, other CRS | reproject (UHI from 32618 if still in UTM) |
| Raster, 12.5069 m (DEM, slope) | resample bilinear and snap to grid |
| Categorical polygon (hazards) | rasterize with scores (D07) |
| Presence polygon | rasterize 0/1 |
| Continuous polygon (manzanas) | rasterize the field value |

Checks to log per layer: CRS, pixel size, origin, NoData, value range, % of NoData inside the mask.


## Phase 1 results (2026-12-07)
Calculation area 15,804 ha; grid 3,812 × 4,796 px (EPSG:9377, 12.5 m, origin of the master grid). Share = part of the calculation area with data (the rest is NoData, D17).

| Indicator | Method | p99 cap | Output median | Output p90 | Coverage |
|---|---|---|---|---|---|
| CCInd1 Flood | scores | – | 1.00 | 1.00 | 56 % |
| CCInd2 Landslide | scores | – | 0.33 | 0.67 | 56 % |
| CCInd3 UrbanHeat | min–max | yes (2.6 °C) | 0.80 | 0.92 | 49 % |
| CCInd4 SeaLevelFlood | scores | – | 0.33 | 0.33 | 58 % |
| CCInd5 Wildfire | scores | – | 0.33 | 0.67 | 57 % |
| ~~CCCtx Elevation (−)~~ excluido D24 | min–max | yes (130 m) | 0.81 | 0.85 | 92 % |
| ~~CCCtx Slope~~ excluded D25 | min–max | yes (11.5°) | 0.25 | 0.60 | 92 % |
| BIOInd1 RiparianBuffer | scores (inverted) | – | 1.00 | 1.00 | 100 % |
| BIOInd2 Birds | already 0–1 | – | 0.69 | 0.84 | 100 % |
| BIOInd3 DryForest (−) | presence | – | 1.00 | 1.00 | 100 % |
| URBInd1 PopDensity | min–max | yes (1,053 hab/ha) | 0.01 | 0.41 | 50 % |
| URBInd2 Poverty_IPM | min–max | no | 0.00 | 0.38 | 50 % |
| URBInd3 HousingDeficit | min–max | no | 0.42 | 1.00 | 31 % |
| URBInd4 InformalSettlements | presence | – | 0.00 | 0.00 | 100 % |
| ~~URBCtx ServiceAccess (−)~~ excluido D24 | min–max | yes (0.28) | 0.92 | 1.00 | 50 % |
| URBInd5 UrbanGrowth | scores | – | 0.00 | 0.50 | 100 % |
| URBInd6 Census2018_NARP | min–max | no | 0.08 | 0.60 | 27 % |

Medians are pixel-weighted (large manzanas weigh more). Full statistics: `Process/Combined/normalization_stats_Cartagena.csv` (not versioned).
