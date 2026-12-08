# Nomenclatura

| Producto | Patrón | Ejemplo |
|---|---|---|
| Indicador | `<Ciudad>_<DIM>Ind<N>_<Nombre>` | `Cartagena_CCInd1_Flood` |
| Capa de contexto (no entra al índice) | `<Ciudad>_<DIM>Ctx_<Nombre>` | `Cartagena_CCCtx_LST_2022_2025` |
| Capa base | `<Ciudad>_BL_<Nombre>` | `Cartagena_BL_Neighbourhoods` |
| Vulnerabilidad por dimensión | `<Ciudad>_<Dimensión>_Vulnerability` | `Cartagena_Climate_Vulnerability` |
| Combinada | `<Ciudad>_Combined_Vulnerability` | |
| MVA agregado | `<Ciudad>_Combined_Vulnerability_<Unidad>` | `Cartagena_Combined_Vulnerability_Barrios` |
| Pares | `<Ciudad>_<Dim1><Dim2>_Vulnerability` | `Cartagena_ClimateUrban_Vulnerability` |
| Bivariado | `<Ciudad>_<Dim1><Dim2>_Bivariate_<Unidad>` | `Cartagena_ClimateUrban_Bivariate_Hex500m` |
| Archivos de proceso | `<Qué>_<Ciudad>_<qué se hizo>` | `Flood_Cartagena_12m5.tif` |

Los nombres de productos se dejan en inglés, como en la guía. Carpetas: `MVA/<ISO3>/<Ciudad>/<Data_Input|Process|Data_Output>/<Base_Layer|CC|BIO|URB|Combined>`.

Al pasar a los nombres de la guía se renumeraron los indicadores (p. ej., el antiguo `CC_Ind2_Inundaciones` pasa a `Cartagena_CCInd1_Flood`). El nombre anterior queda en la columna `current_layer` de la tabla de equivalencias.
