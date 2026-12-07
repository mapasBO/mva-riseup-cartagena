# 1. Recolección de datos

En la Fase 1 no se recolectan datos nuevos: se reutilizan las capas ya calculadas y validadas (D03). Cada insumo está en `config/layer_crosswalk_cartagena.csv` con su contenedor de origen, campo, polaridad y preprocesamiento previsto.

## Contenedores de origen (no se versionan)
| Clave | Carpeta | Contenido |
|---|---|---|
| `compartir` | `Cartagena_MVA_Compartir` | Proyecto principal (actualizado 6–7 dic 2026): GPKG con 26 tablas + rásteres (UHI, aves, DEM, pendientes, sombreado) |
| `alcaldia` | `Cartagena_indicators_MVA` | Paquete para la Alcaldía (4 oct 2026): erosión costera, suelo de protección, vías, edificaciones, dosel, MapBiomas, LST |
| `indicators_compartir` | `Cartagena_2026_indicators_MVA_Compartir` | Copia del 26 nov: solo para la condición de amenaza CA y el hotspot del IPM |

## Resumen de la tabla de equivalencias
| Dimensión | Indicadores | Contexto | Notas |
|---|---|---|---|
| Base | — | 11 capas base | incluye la malla de hexágonos de 500 m del indicador de aves |
| CC | 6 (Flood, Landslide, UrbanHeat, CoastalErosion, Elevation, Slope) | 6 | Elevación y pendientes, posiblemente redundantes |
| BIO | 4 (ProtectedSoil, RiparianBuffer, CanopyHeight, Birds) | 6 | Aves ya es una vulnerabilidad 0–1 |
| URB | 7 (PopDensity, Poverty_IPM, HousingDeficit, InformalSettlements, ServiceAccess, RoadCondition, BuildingDensity) | 5 | Hotspot del IPM excluido (derivado del IPM) |

## Licencias y atribución (citar en los productos)
GBIF (DOI de la descarga 0005212-260928105237408), altura de dosel Meta/WRI (CC BY 4.0), Google Open Buildings (CC BY 4.0), ALOS PALSAR RTC (ASF/JAXA), MapBiomas Colombia, INVEMAR/CDKN 2011, Alcaldía de Cartagena / SPD (POT 2026, condiciones por confirmar), DANE (CNPV 2018, uso interno).
