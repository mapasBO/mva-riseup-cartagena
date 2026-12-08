# MVA – Multidimensional Vulnerability Assessment (PyQGIS)

*[Leer en español](README.es.md)*

Reproducible PyQGIS implementation of the multidimensional vulnerability assessment (MVA) workflow published by UNOSAT (November 2024), configured per city through a YAML file. First case: **Cartagena de Indias, Colombia** (`config/cartagena.yaml`).

The workflow follows the five sections of the guide — overview, data collection, preprocessing, normalised indicators and vulnerability, hotspots — with three dimensions: **Climate (CC)**, **Biodiversity (BIO)** and **Urban (URB)**, plus their combination.

> This repository contains **code, method documentation and metadata only. No data.** Several layers are for internal use, derive from census microdata or carry licences that require attribution.

## Repository layout
```
config/    cartagena.yaml (city settings) · layer_crosswalk_cartagena.csv (current layer -> guide name)
           local_paths.example.yaml (copy to local_paths.yaml, git-ignored)
scripts/   00_setup_folders.py · 01_prepare_indicators.py · 02_normalize_indicators.py
           03_vulnerability.py · 04_hotspots.py · common/
docs/en/   method per guide section + decision log      docs/es/  same, in Spanish
metadata/  exported .qmd files (XML only)               maps/     PNG previews
```

## Data folder layout (outside the repo)
```
MVA/COL/Cartagena/
  Data_Input/  Process/  Data_Output/      each with Base_Layer, CC, BIO, URB, Combined
```

## Quick start
1. Copy `config/local_paths.example.yaml` to `config/local_paths.yaml` and set your paths.
2. QGIS 3.44 Python console: `exec(open(r'<repo>/scripts/00_setup_folders.py').read())`.
3. Run the next steps in order (phases 1–3 are under construction).

## Status
| Phase | Guide section | Status |
|---|---|---|
| 0 Preparation | 1 | ✅ folders, crosswalk, repo |
| 1 Indicators | 2–4 | ✅ 14 indicators in Data_Output |
| 2 Vulnerability | 4.5 | ✅ |
| 3 Hotspots (hexagons 500 m + barrios + UCG, bivariate) | 5 | ✅ |

## Reference and licence
The method follows the structure of the UNOSAT guide on the geospatial workflow for MVA (November 2024). The guide is licensed CC BY-NC-ND: this repository cites it and follows its steps but does **not** reproduce its text or figures. See `docs/en/00_overview.md`.

Code: MIT (see `LICENSE`). Documentation: CC BY 4.0.
