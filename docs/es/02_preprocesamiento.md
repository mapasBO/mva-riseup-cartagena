# 2. Preprocesamiento  *(Fase 1 – por completar)*

Meta: cada indicador como GeoTIFF en la misma malla de 12,5 m (EPSG:9377, origen 4649658,501 / 2741689,915, 8023 × 11668 px), recortado al distrito.

| Caso | Operación |
|---|---|
| Ráster en otro CRS | reproyectar (UHI desde 32618 si sigue en UTM) |
| Ráster de 12,5069 m (DEM, pendientes) | remuestreo bilineal y ajuste a la malla |
| Polígono categórico (amenazas) | rasterizar con puntajes (D07) |
| Polígono de presencia | rasterizar 0/1 |
| Polígono continuo (manzanas) | rasterizar el valor del campo |

Controles por capa: CRS, tamaño de píxel, origen, NoData, rango de valores, % de NoData dentro de la máscara.
