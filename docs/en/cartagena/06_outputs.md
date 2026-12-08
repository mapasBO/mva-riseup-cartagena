# 5. Outputs (not versioned – `MVA/COL/Cartagena/Data_Output`)

| Folder | Product | Type | Content |
|---|---|---|---|
| Base_Layer | `Cartagena_BL_*.gpkg` | vector | 10 base layers + `Cartagena_BL_CalculationArea` (15,804 ha) |
| CC | `Cartagena_CCInd1…5_*.tif` | raster 12.5 m, 0–1 | 5 climate indicators |
| BIO | `Cartagena_BIOInd1…3_*.tif` | raster 12.5 m, 0–1 | 3 biodiversity indicators |
| URB | `Cartagena_URBInd1…6_*.tif` | raster 12.5 m, 0–1 | 6 urban indicators |
| CC / BIO / URB | `Cartagena_<Dimension>_Vulnerability.tif` (+ `_Classified`, `_Coverage`, `.qml`) | raster | vulnerability per dimension |
| CC / URB | `Cartagena_CCCtx_*`, `Cartagena_URBCtx_*` | raster | excluded indicators kept as context (elevation, slope, access) |
| Combined | `Cartagena_Combined_Vulnerability.tif` (+ `_Classified`, `_Coverage`, `.qml`) | raster | **MVA** |
| Combined | `Cartagena_{ClimateUrban,ClimateBiodiversity,BiodiversityUrban}_Vulnerability.tif` | raster | pairwise vulnerability |
| Combined | `Cartagena_Combined_Vulnerability_{Barrios,UCG,Hex500m}.gpkg` | vector | MVA and dimensions per unit |
| Combined | `Cartagena_*_Bivariate_Hex500m.gpkg` + `_Bivariate_Legend.png` | vector + png | bivariate hotspots |

Process files: aligned raw values (`Process/<DIM>/*_Cartagena_12m5.tif`), mask and grid (`Process/Base_Layer`), statistics `normalization_stats_Cartagena.csv` and `vulnerability_summary_Cartagena.csv` (`Process/Combined`).
Every product has a QGIS metadata file (`.qmd`) next to it; copies in `metadata/cartagena/`.

## Re-running
```
# QGIS 3.44 Python console
REPO = r"<path>/mva-unosat-pyqgis"
for s in ["00_setup_folders", "01_prepare_indicators"]: exec(open(REPO + f"/scripts/cartagena/{s}.py", encoding="utf-8").read())
run_all()                                    # step 1
exec(open(REPO + "/scripts/cartagena/02_normalize_indicators.py", encoding="utf-8").read()); normalize_all()
exec(open(REPO + "/scripts/cartagena/03_vulnerability.py", encoding="utf-8").read()); vulnerability_all()
exec(open(REPO + "/scripts/cartagena/04_hotspots.py", encoding="utf-8").read())
for u in ["Barrios", "UCG", "Hex500m"]: aggregate_unit(u)
bivariate_all("Hex500m")
exec(open(REPO + "/scripts/cartagena/05_metadata.py", encoding="utf-8").read()); write_all_metadata()
exec(open(REPO + "/scripts/cartagena/06_layouts.py", encoding="utf-8").read()); build_all(); export_all(); export_repo_png()
```
Layers loaded in a QGIS project lock their files on Windows: remove them from the project before re-running.

## Print layouts
22 A4 layouts in the QGIS project (`06_layouts.py`): 01 MVA · 02–04 dimensions · 05 MVA by barrio · 06–08 bivariate · 10–23 the 14 indicators. Each has legend, scale bar, north arrow, sources and a note on how to read the classes (relative SD classes, terciles, or absolute 0–1 for indicators). PDFs in `MVA_Cartagena2026/Mapas` (not versioned).
