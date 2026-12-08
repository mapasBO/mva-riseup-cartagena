# 5. Productos (no se versionan – `MVA/COL/Cartagena/Data_Output`)

| Carpeta | Producto | Tipo | Contenido |
|---|---|---|---|
| Base_Layer | `Cartagena_BL_*.gpkg` | vector | 10 capas base + `Cartagena_BL_CalculationArea` (15.804 ha) |
| CC | `Cartagena_CCInd1…5_*.tif` | ráster 12,5 m, 0–1 | 5 indicadores de clima |
| BIO | `Cartagena_BIOInd1…3_*.tif` | ráster 12,5 m, 0–1 | 3 indicadores de biodiversidad |
| URB | `Cartagena_URBInd1…6_*.tif` | ráster 12,5 m, 0–1 | 6 indicadores urbanos |
| CC / BIO / URB | `Cartagena_<Dimensión>_Vulnerability.tif` (+ `_Classified`, `_Coverage`, `.qml`) | ráster | vulnerabilidad por dimensión |
| CC / URB | `Cartagena_CCCtx_*`, `Cartagena_URBCtx_*` | ráster | indicadores excluidos, como contexto (elevación, pendientes, accesibilidad) |
| Combined | `Cartagena_Combined_Vulnerability.tif` (+ `_Classified`, `_Coverage`, `.qml`) | ráster | **MVA** |
| Combined | `Cartagena_{ClimateUrban,ClimateBiodiversity,BiodiversityUrban}_Vulnerability.tif` | ráster | vulnerabilidad por pares |
| Combined | `Cartagena_Combined_Vulnerability_{Barrios,UCG,Hex500m}.gpkg` | vector | MVA y dimensiones por unidad |
| Combined | `Cartagena_*_Bivariate_Hex500m.gpkg` + `_Bivariate_Legend.png` | vector + png | hotspots bivariados |

Archivos de proceso: valores alineados (`Process/<DIM>/*_Cartagena_12m5.tif`), máscara y malla (`Process/Base_Layer`), estadísticas `normalization_stats_Cartagena.csv` y `vulnerability_summary_Cartagena.csv` (`Process/Combined`).
Cada producto tiene su ficha de metadatos QGIS (`.qmd`) al lado; copias en `metadata/cartagena/`.

## Volver a ejecutar
```
# Consola Python de QGIS 3.44
REPO = r"<ruta>/mva-unosat-pyqgis"
for s in ["00_setup_folders", "01_prepare_indicators"]: exec(open(REPO + f"/scripts/cartagena/{s}.py", encoding="utf-8").read())
run_all()                                    # paso 1
exec(open(REPO + "/scripts/cartagena/02_normalize_indicators.py", encoding="utf-8").read()); normalize_all()
exec(open(REPO + "/scripts/cartagena/03_vulnerability.py", encoding="utf-8").read()); vulnerability_all()
exec(open(REPO + "/scripts/cartagena/04_hotspots.py", encoding="utf-8").read())
for u in ["Barrios", "UCG", "Hex500m"]: aggregate_unit(u)
bivariate_all("Hex500m")
exec(open(REPO + "/scripts/cartagena/05_metadata.py", encoding="utf-8").read()); write_all_metadata()
exec(open(REPO + "/scripts/cartagena/06_layouts.py", encoding="utf-8").read()); build_all(); export_all(); export_repo_png()
```
En Windows, las capas cargadas en un proyecto QGIS bloquean sus archivos: quitarlas del proyecto antes de volver a ejecutar.

## Diseños de impresión
22 diseños A4 en el proyecto QGIS (`06_layouts.py`): 01 MVA · 02–04 dimensiones · 05 MVA por barrio · 06–08 bivariados · 10–23 los 14 indicadores. Cada uno con leyenda, escala, norte, fuentes y una nota sobre cómo leer las clases (relativas por desviación estándar, terciles, o 0–1 absoluto en indicadores). PDF en `MVA_Cartagena2026/Mapas` (no se versionan).
