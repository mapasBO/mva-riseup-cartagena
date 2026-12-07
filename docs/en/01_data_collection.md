# 1. Data collection

No new data were collected for Phase 1: we reuse layers already computed and validated (D03). Every input is listed in `config/layer_crosswalk_cartagena.csv` with its source container, field, polarity and planned preprocessing.

## Source containers (not versioned)
| Key | Folder | Content |
|---|---|---|
| `compartir` | `Cartagena_MVA_Compartir` | Main project (updated 6–7 Dec 2026): GPKG with 26 tables + rasters (UHI, birds, DEM, slope, hillshade) |
| `alcaldia` | `Cartagena_indicators_MVA` | Package for the Alcaldía (4 Oct 2026): coastal erosion, protected soil, roads, buildings, canopy, MapBiomas, LST |
| `indicators_compartir` | `Cartagena_2026_indicators_MVA_Compartir` | Copy of 26 Nov: only for CA flood condition and IPM hotspot |

## Summary of the crosswalk
| Dimension | Indicators | Context | Notes |
|---|---|---|---|
| Base | — | 11 base layers | incl. 500 m hexagon grid shared with the bird indicator |
| CC | 6 (Flood, Landslide, UrbanHeat, CoastalErosion, Elevation, Slope) | 6 | Elevation and Slope flagged as possibly redundant |
| BIO | 4 (ProtectedSoil, RiparianBuffer, CanopyHeight, Birds) | 6 | Birds is already a 0–1 vulnerability |
| URB | 7 (PopDensity, Poverty_IPM, HousingDeficit, InformalSettlements, ServiceAccess, RoadCondition, BuildingDensity) | 5 | IPM hotspot excluded (derived from IPM) |

## Licences and attribution (to cite in products)
GBIF (download DOI 0005212-260928105237408), Meta/WRI canopy height (CC BY 4.0), Google Open Buildings (CC BY 4.0), ALOS PALSAR RTC (ASF/JAXA), MapBiomas Colombia, INVEMAR/CDKN 2011, Alcaldía de Cartagena / SPD (POT 2026 – conditions pending), DANE (CNPV 2018, internal use).
