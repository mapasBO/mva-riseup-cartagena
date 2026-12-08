# 4. Hotspots  *(Phase 3 – to be completed)*

- Units: whole 500 m hexagons that intersect the calculation area (same grid as the bird indicator, not clipped) and barrios (D09, D18).
- Zonal statistics per unit: mean, median, standard deviation, pixel count.
- Choropleth map per dimension and for the combined index.
- Bivariate map: Climate × Urban by default (D10).

## Done (2026-12-07)
- `Cartagena_Combined_Vulnerability_Barrios.gpkg` and `_UCG.gpkg` in `Data_Output/Combined` (script `04_hotspots.py`, D29). Fields: `CC_mean`, `BIO_mean`, `URB_mean`, `MVA_mean`, `MVA_median`, `MVA_stdev`, `MVA_area_pct`, `MVA_clase`.
- `Cartagena_Combined_Vulnerability_Hex500m.gpkg` (D30) and the three bivariate maps `Cartagena_{ClimateUrban,ClimateBiodiversity,BiodiversityUrban}_Bivariate_Hex500m.gpkg`, each with its `_Bivariate_Legend.png` (D30, D31).
