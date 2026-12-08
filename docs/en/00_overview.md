# 0. Overview – Cartagena

**Reference:** UN-Habitat (2024). *The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA)*. Resilient Settlements for the Urban Poor (RISE UP), United Nations Human Settlements Programme, November 2024. With technical assistance from UNITAR-UNOSAT (M. M. Billah, K. Mashfiq, W. Bunnasarn). Licence CC BY-NC-ND.
This documentation describes, in our own words, how the workflow was applied in Cartagena. It cites the guide and follows its five sections but does not reproduce its text or figures (licence: no derivatives).

## Scope
- Study area: Distrito de Cartagena de Indias. **Calculation area** = (urban perimeter ∪ census manzanas) + 500 m, without sea and without the remote islands Isla Fuerte and San Bernardo: 15,804 ha (D08, D22).
- Dimensions: Climate (CC), Biodiversity (BIO), Urban (URB). No separate social dimension; poverty and housing sit in URB (D11).
- CRS EPSG:9377 (MAGNA-SIRGAS Origen Nacional), master grid 12.5 m (D01, D02).
- Inputs: only the layers of the current project `Cartagena_MVA_2026.qgz`, already computed and validated (D03, D15).

## Workflow
```
Data_Input (original layers) → Process (12.5 m grid, raw values/scores)
→ Data_Output: 14 indicators 0–1 → 3 dimension vulnerabilities → MVA (combined)
→ aggregation: barrios · UCG · 500 m hexagons → 3 bivariate maps
```

| Guide section | Step | Script | Doc | Status |
|---|---|---|---|---|
| 1 Workflow, folders, names | Folders, crosswalk | `cartagena/00_setup_folders.py` | this file, `cartagena/naming.md` | done |
| 2 Data gathering | Inventory of project layers | `config/layer_crosswalk_cartagena.csv` | `01_data_collection.md` | done |
| 3 Pre-processing | Reproject, clip, align, rasterize | `cartagena/01_…` | `02_preprocessing.md` | done |
| 4.2–4.4 Indicators | Scores / min–max 0–1, polarity | `cartagena/02_…` | `03_indicators_vulnerability.md` | done |
| 4.5 MVA | Dimension, pairwise and combined vulnerability | `cartagena/03_…` | `03_indicators_vulnerability.md` | done |
| 5 Hotspots | Barrios, UCG, hexagons, bivariate | `cartagena/04_…` | `04_hotspots.md` | done |

City documents in `docs/en/cartagena/`: map gallery `05_map_gallery.md`, products `06_outputs.md`, limitations `07_limitations.md`, every method choice `decisions.md` (D01–D31).

## Deviations from the guide (Cartagena)

| Topic | Guide | This application | Reason |
|---|---|---|---|
| CRS | WGS 84 / Pseudo-Mercator (EPSG:3857) | MAGNA-SIRGAS Origen Nacional (EPSG:9377) | National CRS of Colombia; all project layers already in it; true areas for zonal statistics (D01) |
| Cell size | 10 m | 12.5 m, origin of the bird-indicator grid | Native resolution of the project DEM and existing MVA rasters (D02) |
| Inputs | Download from global portals | Only the layers of the current QGIS project (POT 2026, DANE, GBIF, Landsat), already validated | Local official data available (D03, D15) |
| Area of analysis | City boundary | (urban perimeter ∪ census manzanas) + 500 m, no sea, without Isla Fuerte / San Bernardo: 15,804 ha | The perimeter cut edge phenomena and left out ~141,000 people in centros poblados (D08, D22) |
| Categorical hazards | Binary reclassification (0/1) | Graded scores Alta 1 / Media 0.67 / Baja 0.33, not min–max normalised again | POT layers carry intensity levels (D07, D19) |
| Normalisation | Min–max | Min–max over each layer's full extent, capped at p99 where outliers stretch the range | Avoid a few extreme manzanas compressing the scale (D16, D21) |
| Missing data | Not addressed (full coverage) | NoData kept; dimension = mean of available indicators; coverage raster; streets filled from neighbouring manzanas (25 m) | Block-level indicators do not cover streets or open land (D17, D23, D26) |
| Combined vulnerability | Mean of three dimensions | Same, only where the three dimensions exist | Empty land would otherwise score high from biodiversity alone (D27) |
| Excluded indicators | – | Elevation, service access, slope | Collapsed range, strong skew, redundancy with landslide (D24, D25) |
| Map classes | Fixed 0.2 classes | Standard-deviation classes (fixed classes kept in `_Classified` rasters) | Combined σ = 0.06: fixed classes put 88 % of the area in one class (D28) |
| Aggregation units | 500 m hexagons | Also 182 barrios and 15 UCG | Planning units of the Alcaldía (D29) |
| Bivariate maps | Urban × Climate, fixed 0–0.33–0.66 | Three pairs, terciles; biodiversity ramp #e8e8e8/#c8b3d6/#9972af; colours computed per class | Fixed breaks put almost all hexagons in one class (D30, D31) |
