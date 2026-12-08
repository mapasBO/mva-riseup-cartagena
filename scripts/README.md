# Scripts

PyQGIS scripts per guide step (QGIS 3.44). Run them in order (00 → 06) in the QGIS Python console:
`REPO = r'<path>/mva-unosat-pyqgis'; exec(open(REPO + '/scripts/cartagena/03_vulnerability.py', encoding='utf-8').read())`.
Before running, copy `config/local_paths.example.yaml` to `config/local_paths.yaml` and set your folders.

Scripts PyQGIS por paso de la guía (QGIS 3.44). Se ejecutan en orden en la consola Python de QGIS con la línea anterior.
Antes de ejecutar, copie `config/local_paths.example.yaml` como `config/local_paths.yaml` y ponga sus carpetas.

| Script | Phase / Fase | Output / Producto |
|---|---|---|
| `cartagena/00_setup_folders.py` | 0 | Guide folder tree / Árbol de carpetas de la guía |
| `cartagena/01_prepare_indicators.py` | 1 | Inputs, base layers, calculation area, aligned indicators / Insumos, capas base, área de cálculo, indicadores alineados |
| `cartagena/02_normalize_indicators.py` | 1 | 14 indicators 0–1 / 14 indicadores 0–1 |
| `cartagena/03_vulnerability.py` | 2 | Dimension, pairwise and combined vulnerability / Vulnerabilidad por dimensión, pares y combinada |
| `cartagena/04_hotspots.py` | 3 | Barrios, UCG, hexagons, bivariate maps / Barrios, UCG, hexágonos, bivariados |
| `cartagena/05_metadata.py` | 4 | QGIS metadata (.qmd) / Metadatos QGIS |
| `cartagena/06_layouts.py` | 3 | 23 bilingual A4 layouts with barrio labels, PDF and PNG export / 23 composiciones A4 bilingües con barrios, exportación PDF y PNG |
| `common/mva_config.py` | – | Shared config helpers / Funciones de configuración comunes |
