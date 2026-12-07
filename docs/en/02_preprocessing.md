# 2. Preprocessing  *(Phase 1 – to be completed)*

Target: every indicator as a GeoTIFF on the same 12.5 m grid (EPSG:9377, origin 4649658.501 / 2741689.915, 8023 × 11668 px), clipped to the district.

| Case | Operation |
|---|---|
| Raster, other CRS | reproject (UHI from 32618 if still in UTM) |
| Raster, 12.5069 m (DEM, slope) | resample bilinear and snap to grid |
| Categorical polygon (hazards) | rasterize with scores (D07) |
| Presence polygon | rasterize 0/1 |
| Continuous polygon (manzanas) | rasterize the field value |

Checks to log per layer: CRS, pixel size, origin, NoData, value range, % of NoData inside the mask.
