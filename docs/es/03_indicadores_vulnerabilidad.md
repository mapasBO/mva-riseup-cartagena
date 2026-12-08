# 3. Indicadores y vulnerabilidad (guía §4)

## 3.1 Indicadores (14)
| Dim. | Indicador | Capa fuente (campo) | Transformación | Polaridad |
|---|---|---|---|---|
| CC | CCInd1 Flood | Inundaciones_Integrada_Urbano (Amz_Integr) | puntajes Alta 1 / Media 0,67 / Baja 0,33 | + |
| CC | CCInd2 Landslide | Movimientos_en_masa_Urbano (AME_MM_VAL) | puntajes | + |
| CC | CCInd3 UrbanHeat | UHI thermal severity (Landsat, GEE) | min–max, recorte p99 | + |
| CC | CCInd4 SeaLevelFlood | Amenaza_IN_ANM_Urbano_Actual (Categoria) | puntajes | + |
| CC | CCInd5 Wildfire | Amenaza_Incendios_Forestales_U_Exp (Amenaza) | puntajes | + |
| BIO | BIOInd1 RiparianBuffer | BIO_Ind2_RondasHidricas (elemento) | faja 0,2 / aferente 0,5 / fuera 1 | − (ya invertido) |
| BIO | BIOInd2 Birds | BIO_Ind4_Aves (GBIF model) | ya es vulnerabilidad 0–1 | + |
| BIO | BIOInd3 DryForest | Bosque_Seco_Tropical_Urbano | presencia, invertida | − |
| URB | URBInd1 PopDensity | Densidad_Poblacional_Ha (Densi2024) | min–max, recorte 1.060 hab/ha, calles rellenas | + |
| URB | URBInd2 Poverty_IPM | IPM_Cartagena (ipm) | min–max, calles rellenas | + |
| URB | URBInd3 HousingDeficit | VH_Deficit_Habitacional_Manzanas (dvhabitat) | min–max, calles rellenas | + |
| URB | URBInd4 InformalSettlements | Asentamientos_humanos_informales | presencia | + |
| URB | URBInd5 UrbanGrowth | CU_Crecimiento_Urbano (Año) | 2013–2023 1 / 2000–2013 0,5 / anterior 0 | + |
| URB | URBInd6 Census2018_NARP | URB_Censo2018_PctNARP (pct_narp) | min–max, calles rellenas | + |

Excluidos tras la revisión: Elevación (rango colapsado), Accesibilidad (muy sesgada), Pendientes (redundante con movimientos en masa) – D24, D25.

Reglas:
- Las estadísticas min–max salen de toda la extensión de cada capa, no del área de cálculo (D16); los indicadores continuos se recortan en p99 cuando el 1 % superior estira el rango (D21).
- Los puntajes y las capas de presencia ya están en escala absoluta 0–1 y no se vuelven a normalizar (D19).
- 1 = más vulnerable; la polaridad − se invierte (1 − x).
- Los indicadores de manzana rellenan las calles con las manzanas vecinas hasta 25 m; los valores NULL quedan como NoData (D23, D26).

## 3.2 Vulnerabilidad (guía §4.5)
- **Dimensión** = promedio de sus indicadores disponibles en cada celda (D17). La urbana exige al menos un indicador de manzana o un asentamiento informal mapeado (D26).
- **Pares** (paso 2 de la guía) = promedio de dos dimensiones donde existen ambas.
- **MVA (combinada)** = promedio de las tres dimensiones, solo donde existen las tres (D27).
- `_Coverage` = proporción de indicadores con dato; `_Classified` = clases 1–5 de la guía, filtradas a 1 ha (D13).
- Visualización: clases por desviación estándar respecto de la media de Cartagena, con nombre (Muy baja … Muy alta) y rango (D28); estilos en `styles/`.

## 3.3 Resultados
| Capa | Área con dato | Media | Muy baja | Baja | Media | Alta | Muy alta |
|---|---|---|---|---|---|---|---|
| Clima | 9.490 ha | 0,51 | 90 | 387 | 8.198 | 810 | 4 |
| Biodiversidad | 15.804 ha | 0,86 | 0 | 0 | 387 | 3.830 | 11.586 |
| Urbana | 9.539 ha | 0,16 | 6.049 | 2.612 | 721 | 137 | 19 |
| **MVA (combinada)** | 8.413 ha | 0,52 | 0 | 219 | 7.440 | 753 | 1 |

Hectáreas por clase con las clases absolutas de la guía (0–0,2 … 0,8–1). Medias de los pares (paso 2 de la guía): Clima × Urbana 0,33, Clima × Biodiversidad 0,70, Biodiversidad × Urbana 0,52.

La combinada se concentra cerca de la media (σ 0,06) porque biodiversidad alta y urbana baja se compensan; las clases relativas (desviación estándar) y los mapas de hotspots muestran las diferencias.
