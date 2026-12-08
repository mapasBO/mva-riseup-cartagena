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
| 1 Workflow, folders, names | Folders, crosswalk | `00_setup_folders.py` | this file, `naming.md` | done |
| 2 Data gathering | Inventory of project layers | `config/layer_crosswalk_cartagena.csv` | `01_data_collection.md` | done |
| 3 Pre-processing | Reproject, clip, align, rasterize | `01_prepare_indicators.py` | `02_preprocessing.md` | done |
| 4.2–4.4 Indicators | Scores / min–max 0–1, polarity | `02_normalize_indicators.py` | `03_indicators_vulnerability.md` | done |
| 4.5 MVA | Dimension, pairwise and combined vulnerability | `03_vulnerability.py` | `03_indicators_vulnerability.md` | done |
| 5 Hotspots | Barrios, UCG, hexagons, bivariate | `04_hotspots.py` | `04_hotspots.md` | done |

Products: `05_outputs.md`. Limitations: `06_limitations.md`. Every method choice: `decisions.md` (D01–D31).
