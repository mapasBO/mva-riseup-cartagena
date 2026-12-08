# 4. Hotspots (guía §5)

## 4.1 Unidades de agregación
| Unidad | Unidades | Con MVA | Clases (desviación estándar respecto de la media de las unidades) |
|---|---|---|---|
| Barrios (POT 2026) | 182 | 182 | muy alta 15 · alta 37 · media 66 · baja 59 · muy baja 5 (media 0,534, σ 0,043) |
| UCG | 15 (disueltas por código) | 15 | muy alta 2 · alta 1 · media 8 · baja 3 · muy baja 1 (media 0,523, σ 0,023) |
| Hexágonos de 500 m | 1.012 (completos, que tocan el área de cálculo) | 538 | muy alta 43 · alta 78 · media 260 · baja 136 · muy baja 21 (media 0,514, σ 0,052) |

Campos: `CC_mean`, `BIO_mean`, `URB_mean`, `MVA_mean`, `MVA_median`, `MVA_stdev`, `MVA_count`, `MVA_area_pct` (porcentaje de la unidad con dato de MVA), `MVA_clase` (D29, D30).
Barrios más altos: Belén – La Bendición de Dios (0,70), Villa Rosa, Ciudadela La Paz, Villa Hermosa, Cerro de Albornoz, Nelson Mandela, Ciudad Bicentenario, Villa Fanny, Policarpa, Palestina – sobre todo por la dimensión urbana. Ciudadela La Paz (21 %) y Ciudad Bicentenario (24 %) tienen poca área con dato.
UCG más altas: UCG 15 y UCG 6; la más baja: UCG 1 (centro histórico, Bocagrande).

## 4.2 Mapas bivariados (guía §5.4)
Tres pares en hexágonos, 3 clases por dimensión por terciles (los cortes fijos 0–0,33–0,66 de la guía dejarían casi todos los hexágonos en una clase). Colores: las rampas de la guía para urbana (rojos) y clima (verdes), morados para biodiversidad, combinadas por multiplicación y calculadas por clase, de modo que la leyenda no depende del modo de fusión (D30, D31). Cada mapa tiene su leyenda 3×3 en PNG.

| Mapa | Hexágonos | Alta–alta |
|---|---|---|
| Clima × Urbana | 540 | 64 |
| Clima × Biodiversidad | 597 | 56 |
| Biodiversidad × Urbana | 683 | 46 |
