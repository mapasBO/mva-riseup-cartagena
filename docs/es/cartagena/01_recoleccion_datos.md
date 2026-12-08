# 1. Recolección de datos

En la Fase 1 no se recolectan datos nuevos: se reutilizan las capas ya calculadas y validadas (D03). Cada insumo está en `config/layer_crosswalk_cartagena.csv` con su contenedor de origen, campo, polaridad y preprocesamiento previsto.

## Fuente (no se versiona)
**Todos los insumos del MVA salen solo del proyecto QGIS actual** (D15): `Cartagena_MVA_Compartir/Cartagena_MVA_2026.qgz`, su GeoPackage `Cartagena_MVA_2026_9377.gpkg` y su carpeta `RASTER/`. Todas las capas temáticas del proyecto entran al cálculo; la redundancia se trata después con Spearman/ACP, no excluyendo capas de antemano.

## Resumen de la tabla de equivalencias
| Dimensión | Indicadores | Notas |
|---|---|---|
| Base | 10 capas base | barrios POT 2026; hexágonos de 500 m del GPKG del proyecto |
| CC | 5: Flood, Landslide, UrbanHeat, SeaLevelFlood, Wildfire | SeaLevelFlood está contenida en Flood; Wildfire varía poco; Elevación y pendientes excluidas (D24, D25) |
| BIO | 3: RiparianBuffer, Birds, DryForest | Aves ya es una vulnerabilidad 0–1 |
| URB | 6: PopDensity, Poverty_IPM, HousingDeficit, InformalSettlements, UrbanGrowth, Census2018_NARP | NARP: uso interno, requiere justificación conceptual; Accesibilidad excluida (D24) |

No están en el proyecto y por tanto **no se usan**: erosión costera, suelo de protección, altura de dosel, vías, edificaciones, MapBiomas, LST.

## Licencias y atribución (citar en los productos)
GBIF (DOI de la descarga 0005212-260928105237408), ALOS PALSAR RTC (ASF/JAXA), Landsat (USGS) para el UHI, Alcaldía de Cartagena / SPD (POT 2026, condiciones por confirmar), DANE (CNPV 2018, uso interno).
