# 4. Hotspots  *(Fase 3 – por completar)*

- Unidades: hexágonos de 500 m completos que intersectan el área de cálculo (misma malla del indicador de aves, sin recortar) y barrios (D09, D18).
- Estadística zonal por unidad: media, mediana, desviación estándar y número de píxeles.
- Mapa coroplético por dimensión y del índice combinado.
- Mapa bivariado: Clima × Urbana por defecto (D10).

## Hecho (2026-12-07)
- `Cartagena_Combined_Vulnerability_Barrios.gpkg` y `_UCG.gpkg` en `Data_Output/Combined` (script `04_hotspots.py`, D29). Campos: `CC_mean`, `BIO_mean`, `URB_mean`, `MVA_mean`, `MVA_median`, `MVA_stdev`, `MVA_area_pct`, `MVA_clase`.
- `Cartagena_Combined_Vulnerability_Hex500m.gpkg` (D30) y los tres bivariados `Cartagena_{ClimateUrban,ClimateBiodiversity,BiodiversityUrban}_Bivariate_Hex500m.gpkg`, cada uno con su `_Bivariate_Legend.png` (D30, D31).
