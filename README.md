# MVA – Multilayered Vulnerability Assessment, Cartagena de Indias (PyQGIS)

*[Leer en español](README.es.md)*

Reproducible PyQGIS implementation of **The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA)** (UN-Habitat RISE UP, November 2024, technical assistance from UNITAR-UNOSAT), configured per city through a YAML file. First case: **Cartagena de Indias, Colombia** (`config/cartagena.yaml`).

The MVA crosses three dimensions – **Climate (CC)**, **Biodiversity (BIO)** and **Urban (URB)** – to find where vulnerabilities overlap. Indicators are normalised to 0–1 (1 = most vulnerable), averaged by dimension, combined into the MVA and aggregated to barrios, UCG and 500 m hexagons, with bivariate hotspot maps.

> **No data in this repository** – only code, method documentation, styles and metadata. Several layers are for internal use, derive from census microdata or require attribution.

## Cartagena at a glance
- 14 indicators: CC 5 (flood, landslide, urban heat, sea-level flood, wildfire) · BIO 3 (riparian buffer, birds, dry forest) · URB 6 (density, poverty IPM, housing deficit, informal settlements, urban growth, % NARP).
- Calculation area 15,804 ha, EPSG:9377, 12.5 m grid.
- Outputs: dimension and combined MVA rasters; MVA by 182 barrios, 15 UCG and 1,012 hexagons; three bivariate maps.

## Repository layout
```
config/    cartagena.yaml · layer_crosswalk_cartagena.csv (project layer → guide name) · local_paths.example.yaml
scripts/   00_setup_folders · 01_prepare_indicators · 02_normalize_indicators · 03_vulnerability · 04_hotspots · 05_metadata · 06_layouts · common/
docs/en/   00 overview · 01 data · 02 preprocessing · 03 indicators & vulnerability · 04 hotspots · 05 outputs · 06 limitations · decisions · naming
docs/es/   the same in Spanish
styles/    QGIS .qml styles of the result maps          metadata/  QGIS .qmd metadata of the products (XML only)
```
Data folders (outside the repo) follow the guide: `MVA/COL/Cartagena/{Data_Input,Process,Data_Output}/{Base_Layer,CC,BIO,URB,Combined}`.

## Running
1. Copy `config/local_paths.example.yaml` to `config/local_paths.yaml` and set your paths (git-ignored).
2. In the QGIS 3.44 Python console run the steps in order – see `docs/en/05_outputs.md`.

## Status
| Phase | Guide section | Status |
|---|---|---|
| 0 Preparation | 1 | ✅ |
| 1 Indicators | 2–4.4 | ✅ 14 indicators |
| 2 Vulnerability | 4.5 | ✅ dimensions, pairs, MVA |
| 3 Hotspots | 5 | ✅ barrios, UCG, hexagons, 3 bivariate maps |
| 4 Documentation | – | ✅ EN/ES, decisions D01–D31, metadata |

## Reference and licence
UN-Habitat (2024). *The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA)*. RISE UP, United Nations Human Settlements Programme; technical assistance UNITAR-UNOSAT (M. M. Billah, K. Mashfiq, W. Bunnasarn). The guide is licensed CC BY-NC-ND: this repository cites it and follows its structure but does not reproduce its text or figures.

Code: MIT (`LICENSE`). Documentation: CC BY 4.0.
