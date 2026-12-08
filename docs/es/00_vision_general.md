# 0. Visión general – Cartagena

**Referencia:** ONU-Hábitat (2024). *The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA)*. Resilient Settlements for the Urban Poor (RISE UP), Programa de las Naciones Unidas para los Asentamientos Humanos, noviembre de 2024. Con asistencia técnica de UNITAR-UNOSAT (M. M. Billah, K. Mashfiq, W. Bunnasarn). Licencia CC BY-NC-ND.
Esta documentación describe con palabras propias cómo se aplicó el flujo en Cartagena. Cita la guía y sigue sus cinco secciones, pero no reproduce su texto ni sus figuras (licencia sin obras derivadas).

## Alcance
- Área de estudio: Distrito de Cartagena de Indias. **Área de cálculo** = (perímetro urbano ∪ manzanas censales) + 500 m, sin mar y sin las islas lejanas Isla Fuerte y San Bernardo: 15.804 ha (D08, D22).
- Dimensiones: Clima (CC), Biodiversidad (BIO) y Urbana (URB). Sin dimensión social aparte; pobreza y vivienda están en URB (D11).
- CRS EPSG:9377 (MAGNA-SIRGAS Origen Nacional), malla maestra de 12,5 m (D01, D02).
- Insumos: solo las capas del proyecto actual `Cartagena_MVA_2026.qgz`, ya calculadas y validadas (D03, D15).

## Flujo
```
Data_Input (capas originales) → Process (malla de 12,5 m, valores/puntajes)
→ Data_Output: 14 indicadores 0–1 → 3 vulnerabilidades por dimensión → MVA (combinada)
→ agregación: barrios · UCG · hexágonos de 500 m → 3 mapas bivariados
```

| Sección de la guía | Paso | Script | Documento | Estado |
|---|---|---|---|---|
| 1 Flujo, carpetas, nombres | Carpetas, tabla de equivalencias | `00_setup_folders.py` | este archivo, `nomenclatura.md` | hecho |
| 2 Recolección de datos | Inventario de capas del proyecto | `config/layer_crosswalk_cartagena.csv` | `01_recoleccion_datos.md` | hecho |
| 3 Preprocesamiento | Reproyectar, recortar, alinear, rasterizar | `01_prepare_indicators.py` | `02_preprocesamiento.md` | hecho |
| 4.2–4.4 Indicadores | Puntajes / min–max 0–1, polaridad | `02_normalize_indicators.py` | `03_indicadores_vulnerabilidad.md` | hecho |
| 4.5 MVA | Vulnerabilidad por dimensión, pares y combinada | `03_vulnerability.py` | `03_indicadores_vulnerabilidad.md` | hecho |
| 5 Hotspots | Barrios, UCG, hexágonos, bivariados | `04_hotspots.py` | `04_hotspots.md` | hecho |

Productos: `05_productos.md`. Limitaciones: `06_limitaciones.md`. Cada decisión de método: `decisiones.md` (D01–D31).
