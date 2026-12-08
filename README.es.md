# MVA – Evaluación de Vulnerabilidad Multicapa, Cartagena de Indias (PyQGIS)

*[Read in English](README.md)*

Implementación reproducible en PyQGIS de **The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA)** (ONU-Hábitat RISE UP, noviembre de 2024, con asistencia técnica de UNITAR-UNOSAT), configurable por ciudad con un archivo YAML. Primer caso: **Cartagena de Indias, Colombia** (`config/cartagena.yaml`).

El MVA cruza tres dimensiones – **Clima (CC)**, **Biodiversidad (BIO)** y **Urbana (URB)** – para encontrar dónde se superponen las vulnerabilidades. Los indicadores se normalizan a 0–1 (1 = más vulnerable), se promedian por dimensión, se combinan en el MVA y se agregan por barrios, UCG y hexágonos de 500 m, con mapas bivariados de hotspots.

> **Este repositorio no contiene datos** – solo código, documentación del método, estilos y metadatos. Hay capas de uso interno, derivadas de microdatos censales o que exigen atribución.

## Cartagena en breve
- 14 indicadores: CC 5 (inundación, movimientos en masa, isla de calor, inundación por ANM, incendios) · BIO 3 (rondas hídricas, aves, bosque seco) · URB 6 (densidad, pobreza IPM, déficit habitacional, asentamientos informales, crecimiento urbano, % NARP).
- Área de cálculo de 15.804 ha, EPSG:9377, malla de 12,5 m.
- Productos: rásteres por dimensión y MVA combinado; MVA por 182 barrios, 15 UCG y 1.012 hexágonos; tres mapas bivariados.

## Estructura del repositorio
```
config/    cartagena.yaml · layer_crosswalk_cartagena.csv (capa del proyecto → nombre de la guía) · local_paths.example.yaml
scripts/   00_setup_folders · 01_prepare_indicators · 02_normalize_indicators · 03_vulnerability · 04_hotspots · 05_metadata · 06_layouts · common/
docs/es/   00 visión general · 01 datos · 02 preprocesamiento · 03 indicadores y vulnerabilidad · 04 hotspots · 05 productos · 06 limitaciones · decisiones · nomenclatura
docs/en/   lo mismo en inglés
styles/    estilos .qml de los mapas de resultados        metadata/  metadatos .qmd de los productos (solo XML)
```
Las carpetas de datos (fuera del repositorio) siguen la guía: `MVA/COL/Cartagena/{Data_Input,Process,Data_Output}/{Base_Layer,CC,BIO,URB,Combined}`.

## Ejecución
1. Copiar `config/local_paths.example.yaml` como `config/local_paths.yaml` y poner las rutas propias (ignorado por git).
2. En la consola Python de QGIS 3.44 ejecutar los pasos en orden – ver `docs/es/05_productos.md`.

## Estado
| Fase | Sección de la guía | Estado |
|---|---|---|
| 0 Preparación | 1 | ✅ |
| 1 Indicadores | 2–4.4 | ✅ 14 indicadores |
| 2 Vulnerabilidad | 4.5 | ✅ dimensiones, pares, MVA |
| 3 Hotspots | 5 | ✅ barrios, UCG, hexágonos, 3 bivariados |
| 4 Documentación | – | ✅ EN/ES, decisiones D01–D31, metadatos |

## Referencia y licencia
ONU-Hábitat (2024). *The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA)*. RISE UP, Programa de las Naciones Unidas para los Asentamientos Humanos; asistencia técnica de UNITAR-UNOSAT (M. M. Billah, K. Mashfiq, W. Bunnasarn). La guía tiene licencia CC BY-NC-ND: este repositorio la cita y sigue su estructura, pero no reproduce su texto ni sus figuras.

Código: MIT (`LICENSE`). Documentación: CC BY 4.0.
