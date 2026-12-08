# MVA – Evaluación de Vulnerabilidad Multidimensional (PyQGIS)

*[Read in English](README.md)*

Implementación reproducible en PyQGIS del flujo de evaluación de vulnerabilidad multidimensional (MVA) publicado por UNOSAT (noviembre de 2024), configurable por ciudad con un archivo YAML. Primer caso: **Cartagena de Indias, Colombia** (`config/cartagena.yaml`).

El flujo sigue las cinco secciones de la guía —visión general, recolección de datos, preprocesamiento, indicadores normalizados y vulnerabilidad, hotspots— con tres dimensiones: **Clima (CC)**, **Biodiversidad (BIO)** y **Urbana (URB)**, más la combinada.

> Este repositorio contiene **solo código, documentación del método y metadatos. No contiene datos.** Hay capas de uso interno, derivadas de microdatos censales o con licencias que exigen atribución.

## Estructura del repositorio
```
config/    cartagena.yaml (parámetros de la ciudad) · layer_crosswalk_cartagena.csv (capa actual -> nombre de la guía)
           local_paths.example.yaml (copiar a local_paths.yaml, ignorado por git)
scripts/   00_setup_folders.py · 01_prepare_indicators.py · 02_normalize_indicators.py
           03_vulnerability.py · 04_hotspots.py · common/
docs/es/   método por sección de la guía + registro de decisiones     docs/en/  lo mismo en inglés
metadata/  archivos .qmd exportados (solo XML)                         maps/     vistas previas PNG
```

## Estructura de datos (fuera del repositorio)
```
MVA/COL/Cartagena/
  Data_Input/  Process/  Data_Output/      cada una con Base_Layer, CC, BIO, URB, Combined
```

## Inicio rápido
1. Copiar `config/local_paths.example.yaml` como `config/local_paths.yaml` y poner las rutas propias.
2. Consola Python de QGIS 3.44: `exec(open(r'<repo>/scripts/00_setup_folders.py').read())`.
3. Ejecutar los pasos siguientes en orden (las fases 1–3 están en construcción).

## Estado
| Fase | Sección de la guía | Estado |
|---|---|---|
| 0 Preparación | 1 | ✅ carpetas, tabla de equivalencias, repositorio |
| 1 Indicadores | 2–4 | ✅ 14 indicadores en Data_Output |
| 2 Vulnerabilidad | 4.5 | ✅ |
| 3 Hotspots (hexágonos de 500 m + barrios + UCG, bivariado) | 5 | ✅ |

## Referencia y licencia
El método sigue la estructura de la guía de UNOSAT sobre el flujo geoespacial del MVA (noviembre de 2024). La guía tiene licencia CC BY-NC-ND: este repositorio la cita y sigue sus pasos, pero **no** reproduce su texto ni sus figuras. Ver `docs/es/00_vision_general.md`.

Código: MIT (ver `LICENSE`). Documentación: CC BY 4.0.
