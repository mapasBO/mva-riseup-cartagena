# 0. Visión general – Cartagena

**Referencia:** UNOSAT (2024). *Geospatial Workflow for Multidimensional Vulnerability Assessment (MVA)*, noviembre de 2024. Licencia CC BY-NC-ND 4.0. *(Confirmar título exacto y URL antes de publicar.)*
Esta documentación describe con palabras propias cómo se aplicó el flujo en Cartagena; no reproduce la guía.

## Alcance
- Área de estudio: Distrito de Cartagena de Indias; los indicadores y estadísticas se centran en el área urbana (máscara: decisión D08).
- Dimensiones: Clima (CC), Biodiversidad (BIO) y Urbana (URB). No hay dimensión social aparte (D11): pobreza y vivienda están en URB.
- CRS EPSG:9377, malla maestra de 12,5 m (D01, D02).

## Pasos y scripts
| Sección de la guía | Paso | Script | Documento |
|---|---|---|---|
| 1 Visión general | Carpetas, tabla de equivalencias | `00_setup_folders.py` | este archivo, `nomenclatura.md` |
| 2 Recolección de datos | Inventario de capas actuales | `config/layer_crosswalk_cartagena.csv` | `01_recoleccion_datos.md` |
| 3 Preprocesamiento | Reproyectar, recortar, remuestrear, rasterizar | `01_prepare_indicators.py` | `02_preprocesamiento.md` |
| 4 Indicadores y vulnerabilidad | Normalizar 0–1, promedio por dimensión, combinada | `02_…`, `03_vulnerability.py` | `03_indicadores_vulnerabilidad.md` |
| 5 Hotspots | Hexágonos de 500 m + barrios, mapas, bivariado | `04_hotspots.py` | `04_hotspots.md` |

Las decisiones de método quedan en `decisiones.md`.
