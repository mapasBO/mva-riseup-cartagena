# 1. Data collection

No new data were collected for Phase 1: we reuse layers already computed and validated (D03). Every input is listed in `config/layer_crosswalk_cartagena.csv` with its source container, field, polarity and planned preprocessing.

## Source (not versioned)
**All MVA inputs come from the current QGIS project only** (D15): `Cartagena_MVA_Compartir/Cartagena_MVA_2026.qgz`, its GeoPackage `Cartagena_MVA_2026_9377.gpkg` and its `RASTER/` folder. Every thematic layer of the project enters the calculation; redundancy is handled afterwards with Spearman/PCA, not by leaving layers out beforehand.

## Summary of the crosswalk
| Dimension | Indicators | Notes |
|---|---|---|
| Base | 10 base layers | barrios POT 2026; 500 m hexagons from the project GPKG |
| CC | 5: Flood, Landslide, UrbanHeat, SeaLevelFlood, Wildfire | SeaLevelFlood is contained in Flood; Wildfire has little variation; Elevation and Slope excluded (D24, D25) |
| BIO | 3: RiparianBuffer, Birds, DryForest | Birds is already a 0–1 vulnerability |
| URB | 6: PopDensity, Poverty_IPM, HousingDeficit, InformalSettlements, UrbanGrowth, Census2018_NARP | NARP: internal use, needs conceptual justification; ServiceAccess excluded (D24) |

Not in the project and therefore **not used**: coastal erosion, protected soil, canopy height, roads, buildings, MapBiomas, LST.

## Licences and attribution (to cite in products)
GBIF (download DOI 0005212-260928105237408), ALOS PALSAR RTC (ASF/JAXA), Landsat (USGS) for UHI, Alcaldía de Cartagena / SPD (POT 2026 – conditions pending), DANE (CNPV 2018, internal use).
