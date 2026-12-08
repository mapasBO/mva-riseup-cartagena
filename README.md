# MVA Cartagena - Multilayered Vulnerability Assessment (Cartagena de Indias, Colombia)

**English** · [Español](#español)

Reproducible application of the UN-Habitat / UNITAR-UNOSAT *Geospatial Workflow for Multilayered Vulnerability Assessment (MVA)* (RISE UP, November 2024) to **Cartagena de Indias, Colombia**. The workflow combines three dimensions – Climate Change (CC), Biodiversity (BIO) and Urban (URB) – into:

- 14 indicators normalized 0–1 (1 = highest vulnerability), on a 12.5 m grid in EPSG:9377;
- three dimension vulnerabilities;
- a combined vulnerability (MVA);
- aggregation to 182 barrios, 15 UCG and 500 m hexagons, including three bivariate hotspot maps;
- 23 bilingual (ES/EN) A4 maps with representative barrio labels.

[![Cartagena - combined vulnerability](docs/img/cartagena/maps/Cartagena_Combined_Vulnerability.png)](docs/img/cartagena/maps/Cartagena_Combined_Vulnerability.png)

> The guide itself is (c) UN-Habitat / UNITAR-UNOSAT under CC BY-NC-ND. This repository follows its structure and cites it; it does not reproduce its text or figures.

## Start here

| | English | Español |
|---|---|---|
| Overview and deviations from the guide | [00_overview](docs/en/00_overview.md) | [00_resumen](docs/es/00_resumen.md) |
| Phase 0–1 – data and layer mapping | [01](docs/en/cartagena/01_data_collection.md) | [01](docs/es/cartagena/01_recoleccion_datos.md) |
| Phase 1 – preprocessing | [02](docs/en/cartagena/02_preprocessing.md) | [02](docs/es/cartagena/02_preprocesamiento.md) |
| Phase 1–2 – indicators and vulnerability | [03](docs/en/cartagena/03_indicators_vulnerability.md) | [03](docs/es/cartagena/03_indicadores_vulnerabilidad.md) |
| Phase 3 – hotspots (barrios, UCG, hexagons, bivariate) | [04](docs/en/cartagena/04_hotspots.md) | [04](docs/es/cartagena/04_hotspots.md) |
| **Map gallery (23 maps)** | [05](docs/en/cartagena/05_map_gallery.md) | [05](docs/es/cartagena/05_galeria_mapas.md) |
| Products and how to re-run | [06](docs/en/cartagena/06_outputs.md) | [06](docs/es/cartagena/06_productos.md) |
| Limitations | [07](docs/en/cartagena/07_limitations.md) | [07](docs/es/cartagena/07_limitaciones.md) |
| Decision log (D01–D32) | [decisions](docs/en/cartagena/decisions.md) | [decisiones](docs/es/cartagena/decisiones.md) |

## Key results (guide classes 0–0.2 … 0.8–1, hectares)

| Dimension | Very low | Low | Medium | High | Very high | Mean |
|---|---|---|---|---|---|---|
| Climate | 90 | 387 | 8,198 | 810 | 4 | 0.51 |
| Biodiversity | 0 | 0 | 387 | 3,830 | 11,586 | 0.86 |
| Urban | 6,049 | 2,612 | 721 | 137 | 19 | 0.16 |
| **Combined** | 0 | 219 | 7,440 | 753 | 1 | 0.52 |

With fixed classes 88 % of the combined index is "medium" (σ = 0.06), so maps use standard-deviation classes that show **relative** hotspots within Cartagena. 15 barrios are very high – Belén–La Bendición de Dios, Villa Rosa, Ciudadela La Paz, Villa Hermosa, Nelson Mandela, among others – driven mainly by the urban dimension; UCG 15 and UCG 6 are the highest UCG. 64 hexagons are in the top third of both urban and climate vulnerability ([04](docs/en/cartagena/04_hotspots.md)).

## Repository layout

| Folder | Content |
|---|---|
| `docs/en`, `docs/es` | Method, decisions and deviations from the guide, step by step |
| `docs/img/cartagena` | 23 bilingual maps (PNG, 150 dpi) and the 3×3 bivariate legends |
| `config/cartagena.yaml` | CRS, grid, masks, scores and indicator list; `layer_crosswalk_cartagena.csv` maps project layers to guide names |
| `scripts/cartagena` | PyQGIS scripts, one per step (run in order 00 → 06) |
| `styles/cartagena` | QGIS styles (.qml) with labelled classes |
| `metadata/cartagena` | QGIS metadata (.qmd) of the 36 products |

Data (rasters, GeoPackages) are **not** included because of their licences and size.

## Requirements and use

QGIS 3.44 or newer (PyQGIS, GDAL and NumPy included). Copy `config/local_paths.example.yaml` to `config/local_paths.yaml`, set your folders, and run the scripts from the QGIS Python console (see [scripts/README](scripts/README.md)).

## Licence and citation

- Code (`scripts/`, `config/`): [MIT](LICENSE).
- Documentation, maps, styles and metadata: [CC BY 4.0](LICENSE-docs.md).
- How to cite: [CITATION.cff](CITATION.cff).

Maps show results of a technical vulnerability assessment; they are not official boundaries or hazard maps.

---

## Español

Aplicación reproducible de la guía de ONU-Hábitat / UNITAR-UNOSAT *Geospatial Workflow for Multilayered Vulnerability Assessment (MVA)* (RISE UP, noviembre de 2024) en **Cartagena de Indias, Colombia**. El flujo combina tres dimensiones – Cambio Climático (CC), Biodiversidad (BIO) y Urbana (URB) – en:

- 14 indicadores normalizados de 0 a 1 (1 = mayor vulnerabilidad), en una malla de 12,5 m en EPSG:9377;
- tres vulnerabilidades por dimensión;
- una vulnerabilidad combinada (MVA);
- agregación por 182 barrios, 15 UCG y hexágonos de 500 m, con tres mapas bivariados de hotspots;
- 23 mapas A4 bilingües (ES/EN) con nombres de barrios representativos.

> La guía es (c) ONU-Hábitat / UNITAR-UNOSAT bajo licencia CC BY-NC-ND. Este repositorio sigue su estructura y la cita; no reproduce su texto ni sus figuras.

**Por dónde empezar:** ver la tabla *Start here* (columna Español), en especial la [galería de mapas](docs/es/cartagena/05_galeria_mapas.md).

**Resultados principales:** con las clases fijas de la guía el 88 % del índice combinado queda en "media" (σ = 0,06); por eso los mapas usan clases por desviación estándar, que muestran hotspots **relativos** dentro de Cartagena. 15 barrios quedan en muy alta – Belén–La Bendición de Dios, Villa Rosa, Ciudadela La Paz, Villa Hermosa, Nelson Mandela, entre otros – sobre todo por la dimensión urbana; las UCG 15 y 6 son las más altas. 64 hexágonos están en el tercio superior de vulnerabilidad urbana y climática a la vez ([04](docs/es/cartagena/04_hotspots.md)).

**Estructura:**

- `docs/en` y `docs/es`: método, decisiones y desviaciones, paso a paso.
- `docs/img/cartagena`: 23 mapas PNG bilingües y leyendas bivariadas.
- `config/cartagena.yaml`: SRC, malla, máscaras, puntajes e indicadores; `layer_crosswalk_cartagena.csv`: capas del proyecto → nombres de la guía.
- `scripts/cartagena`: scripts PyQGIS por paso (ejecutar en orden 00 → 06).
- `styles/cartagena`: estilos QGIS .qml.
- `metadata/cartagena`: metadatos .qmd de los 36 productos.

Los datos (rásteres, GeoPackages) **no** se incluyen por sus licencias y su tamaño.

**Requisitos y uso:** QGIS 3.44 o superior. Copie `config/local_paths.example.yaml` como `config/local_paths.yaml`, ponga sus carpetas y ejecute los scripts desde la consola Python de QGIS (ver [scripts/README](scripts/README.md)).

**Licencia y cita:**

- Código: [MIT](LICENSE).
- Documentación, mapas, estilos y metadatos: [CC BY 4.0](LICENSE-docs.md).
- Cómo citar: [CITATION.cff](CITATION.cff).

Los mapas muestran resultados de una evaluación técnica de vulnerabilidad; no son límites ni mapas de amenaza oficiales.
