# 0. Overview – Cartagena

**Reference:** UNOSAT (2024). *Geospatial Workflow for Multidimensional Vulnerability Assessment (MVA)*, November 2024. Licence CC BY-NC-ND 4.0. *(Confirm the exact title and URL before publishing.)*
This documentation is our own description of how the workflow was applied in Cartagena; it does not reproduce the guide.

## Scope
- Study area: Distrito de Cartagena de Indias; indicators and statistics focus on the urban area (mask: decision D08).
- Dimensions: Climate (CC), Biodiversity (BIO), Urban (URB). No separate social dimension (D11): poverty and housing indicators sit in URB.
- CRS EPSG:9377, master grid 12.5 m (D01, D02).

## Steps and scripts
| Guide section | Our step | Script | Doc |
|---|---|---|---|
| 1 Overview | Folders, crosswalk | `00_setup_folders.py` | this file, `naming.md` |
| 2 Data collection | Inventory of current layers | `config/layer_crosswalk_cartagena.csv` | `01_data_collection.md` |
| 3 Preprocessing | Reproject, clip, resample, rasterize | `01_prepare_indicators.py` | `02_preprocessing.md` |
| 4 Indicators & vulnerability | Normalise 0–1, dimension mean, combined | `02_…`, `03_vulnerability.py` | `03_indicators_vulnerability.md` |
| 5 Hotspots | Hexagons 500 m + barrios, maps, bivariate | `04_hotspots.py` | `04_hotspots.md` |

All method choices are logged in `decisions.md`.
