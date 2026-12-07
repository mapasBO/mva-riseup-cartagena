# 2. Preprocesamiento  *(Fase 1 – hecha)*

Meta: cada indicador como GeoTIFF en la misma malla de 12,5 m (EPSG:9377, origen 4649658,501 / 2741689,915, 8023 × 11668 px), recortado al distrito.

| Caso | Operación |
|---|---|
| Ráster en otro CRS | reproyectar (UHI desde 32618 si sigue en UTM) |
| Ráster de 12,5069 m (DEM, pendientes) | remuestreo bilineal y ajuste a la malla |
| Polígono categórico (amenazas) | rasterizar con puntajes (D07) |
| Polígono de presencia | rasterizar 0/1 |
| Polígono continuo (manzanas) | rasterizar el valor del campo |

Controles por capa: CRS, tamaño de píxel, origen, NoData, rango de valores, % de NoData dentro de la máscara.


## Resultados de la Fase 1 (2026-12-07)
Área de cálculo 15.804 ha; malla de 3.812 × 4.796 px (EPSG:9377, 12,5 m, origen de la malla maestra). Cobertura = parte del área de cálculo con datos (el resto es NoData, D17).

| Indicador | Método | Recorte p99 | Mediana salida | p90 salida | Cobertura |
|---|---|---|---|---|---|
| CCInd1 Flood | puntajes | – | 1.00 | 1.00 | 56 % |
| CCInd2 Landslide | puntajes | – | 0.33 | 0.67 | 56 % |
| CCInd3 UrbanHeat | min–max | sí (2.6 °C) | 0.80 | 0.92 | 49 % |
| CCInd4 SeaLevelFlood | puntajes | – | 0.33 | 0.33 | 58 % |
| CCInd5 Wildfire | puntajes | – | 0.33 | 0.67 | 57 % |
| ~~CCCtx Elevation (−)~~ excluido D24 | min–max | sí (130 m) | 0.81 | 0.85 | 92 % |
| ~~CCCtx Slope~~ excluido D25 | min–max | sí (11.5°) | 0.25 | 0.60 | 92 % |
| BIOInd1 RiparianBuffer | puntajes (invertidos) | – | 1.00 | 1.00 | 100 % |
| BIOInd2 Birds | ya en 0–1 | – | 0.69 | 0.84 | 100 % |
| BIOInd3 DryForest (−) | presencia | – | 1.00 | 1.00 | 100 % |
| URBInd1 PopDensity | min–max | sí (1,053 hab/ha) | 0.01 | 0.41 | 50 % |
| URBInd2 Poverty_IPM | min–max | no | 0.00 | 0.38 | 50 % |
| URBInd3 HousingDeficit | min–max | no | 0.42 | 1.00 | 31 % |
| URBInd4 InformalSettlements | presencia | – | 0.00 | 0.00 | 100 % |
| ~~URBCtx ServiceAccess (−)~~ excluido D24 | min–max | sí (0.28) | 0.92 | 1.00 | 50 % |
| URBInd5 UrbanGrowth | puntajes | – | 0.00 | 0.50 | 100 % |
| URBInd6 Census2018_NARP | min–max | no | 0.08 | 0.60 | 27 % |

Las medianas están ponderadas por píxel (las manzanas grandes pesan más). Estadísticas completas: `Process/Combined/normalization_stats_Cartagena.csv` (no se versiona).
