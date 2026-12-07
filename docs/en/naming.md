# Naming convention

| Product | Pattern | Example |
|---|---|---|
| Indicator | `<City>_<DIM>Ind<N>_<Name>` | `Cartagena_CCInd1_Flood` |
| Context layer (not in the index) | `<City>_<DIM>Ctx_<Name>` | `Cartagena_CCCtx_LST_2022_2025` |
| Base layer | `<City>_BL_<Name>` | `Cartagena_BL_Neighbourhoods` |
| Dimension vulnerability | `<City>_<Dimension>_Vulnerability` | `Cartagena_Climate_Vulnerability` |
| Combined | `<City>_Combined_Vulnerability` | |
| Hotspots | `<City>_<Dimension>_Vulnerability_<Unit>` | `Cartagena_Urban_Vulnerability_Hex500m` |

Folders: `MVA/<ISO3>/<City>/<Data_Input|Process|Data_Output>/<Base_Layer|CC|BIO|URB|Combined>`.

Indicator numbers were reassigned when moving to the guide names (e.g. old `CC_Ind2_Inundaciones` → `Cartagena_CCInd1_Flood`). The old name is kept in the `current_layer` column of the crosswalk.
