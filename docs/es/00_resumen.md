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
| 1 Flujo, carpetas, nombres | Carpetas, tabla de equivalencias | `cartagena/00_setup_folders.py` | este archivo, `cartagena/nomenclatura.md` | hecho |
| 2 Recolección de datos | Inventario de capas del proyecto | `config/layer_crosswalk_cartagena.csv` | `01_recoleccion_datos.md` | hecho |
| 3 Preprocesamiento | Reproyectar, recortar, alinear, rasterizar | `cartagena/01_…` | `02_preprocesamiento.md` | hecho |
| 4.2–4.4 Indicadores | Puntajes / min–max 0–1, polaridad | `cartagena/02_…` | `03_indicadores_vulnerabilidad.md` | hecho |
| 4.5 MVA | Vulnerabilidad por dimensión, pares y combinada | `cartagena/03_…` | `03_indicadores_vulnerabilidad.md` | hecho |
| 5 Hotspots | Barrios, UCG, hexágonos, bivariados | `cartagena/04_…` | `04_hotspots.md` | hecho |

Documentos de la ciudad en `docs/es/cartagena/`: galería `05_galeria_mapas.md`, productos `06_productos.md`, limitaciones `07_limitaciones.md`, cada decisión de método `decisiones.md` (D01–D31).

## Desviaciones respecto de la guía (Cartagena)

| Tema | Guía | Esta aplicación | Motivo |
|---|---|---|---|
| CRS | WGS 84 / Pseudo-Mercator (EPSG:3857) | MAGNA-SIRGAS Origen Nacional (EPSG:9377) | CRS nacional de Colombia; todas las capas del proyecto ya están en él; áreas reales para la estadística zonal (D01) |
| Tamaño de celda | 10 m | 12,5 m, origen de la malla del indicador de aves | Resolución nativa del DEM y de los rásteres MVA existentes (D02) |
| Insumos | Descarga de portales globales | Solo las capas del proyecto QGIS actual (POT 2026, DANE, GBIF, Landsat), ya validadas | Hay datos oficiales locales (D03, D15) |
| Área de análisis | Límite de la ciudad | (perímetro urbano ∪ manzanas censales) + 500 m, sin mar, sin Isla Fuerte / San Bernardo: 15.804 ha | El perímetro cortaba fenómenos de borde y dejaba fuera ~141.000 personas de los centros poblados (D08, D22) |
| Amenazas categóricas | Reclasificación binaria (0/1) | Puntajes Alta 1 / Media 0,67 / Baja 0,33, sin volver a normalizar | Las capas del POT traen niveles de intensidad (D07, D19) |
| Normalización | Min–max | Min–max sobre la extensión completa de cada capa, con recorte en p99 cuando hay valores extremos | Evitar que unas pocas manzanas extremas compriman la escala (D16, D21) |
| Datos faltantes | No se trata (cobertura completa) | Se conserva NoData; dimensión = promedio de indicadores disponibles; ráster de cobertura; calles rellenas con las manzanas vecinas (25 m) | Los indicadores por manzana no cubren calles ni terrenos abiertos (D17, D23, D26) |
| Vulnerabilidad combinada | Promedio de tres dimensiones | Igual, solo donde existen las tres | Si no, terrenos vacíos saldrían altos solo por biodiversidad (D27) |
| Indicadores excluidos | – | Elevación, accesibilidad a servicios, pendientes | Rango colapsado, sesgo fuerte, redundancia con movimientos en masa (D24, D25) |
| Clases de los mapas | Clases fijas de 0,2 | Clases por desviación estándar (las fijas se mantienen en los rásteres `_Classified`) | σ de la combinada = 0,06: con clases fijas el 88 % del área queda en una clase (D28) |
| Unidades de agregación | Hexágonos de 500 m | También 182 barrios y 15 UCG | Unidades de planificación de la Alcaldía (D29) |
| Mapas bivariados | Urbana × Clima, cortes fijos 0–0,33–0,66 | Tres pares, terciles; rampa de biodiversidad #e8e8e8/#c8b3d6/#9972af; colores calculados por clase | Los cortes fijos dejan casi todos los hexágonos en una clase (D30, D31) |
