# Cartagena - Galería de mapas

Todos los mapas son composiciones A4 exportadas de `Cartagena_MVA_2026.qgz` (script `scripts/cartagena/06_layouts.py`), 23 mapas bilingües (ES/EN) a 150 dpi. Haga clic en un mapa para verlo en tamaño completo. Valores 0–1, 1 = mayor vulnerabilidad.

**Cómo leer los mapas.** Los mapas de indicadores usan 5 clases fijas de 0,2 (amenazas con puntajes Alta 1 / Media 0,67 / Baja 0,33). Los mapas de vulnerabilidad y por barrio usan clases por desviación estándar respecto de la media de Cartagena: *alta* significa más vulnerable que el promedio de la ciudad, no un nivel absoluto (D28). Los bivariados usan terciles de cada dimensión; el color más oscuro marca hexágonos donde ambas dimensiones están en el tercio más alto. Leyendas de los bivariados: `docs/img/cartagena/legends`.

**Etiquetas.** Cada mapa muestra 25 barrios representativos: el más grande de cada UCG, barrios de referencia (Centro, Getsemaní, Bocagrande, Crespo, El Cabrero, Pie de la Popa) y los 3 barrios con mayor MVA (D32).

## Indicadores de cambio climático

<table>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_CCInd1_Flood.png"><img src="../../img/cartagena/maps/Cartagena_CCInd1_Flood.png" width="400" alt="CC1 Inundación (POT 2026)"></a><br><sub>CC1 Inundación (POT 2026)</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_CCInd2_Landslide.png"><img src="../../img/cartagena/maps/Cartagena_CCInd2_Landslide.png" width="400" alt="CC2 Movimientos en masa (POT 2026)"></a><br><sub>CC2 Movimientos en masa (POT 2026)</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_CCInd3_UrbanHeat.png"><img src="../../img/cartagena/maps/Cartagena_CCInd3_UrbanHeat.png" width="400" alt="CC3 Isla de calor urbana (Landsat)"></a><br><sub>CC3 Isla de calor urbana (Landsat)</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_CCInd4_SeaLevelFlood.png"><img src="../../img/cartagena/maps/Cartagena_CCInd4_SeaLevelFlood.png" width="400" alt="CC4 Inundación por ascenso del nivel del mar (POT 2026)"></a><br><sub>CC4 Inundación por ascenso del nivel del mar (POT 2026)</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_CCInd5_Wildfire.png"><img src="../../img/cartagena/maps/Cartagena_CCInd5_Wildfire.png" width="400" alt="CC5 Incendios forestales (POT 2026)"></a><br><sub>CC5 Incendios forestales (POT 2026)</sub></td>
</tr>
</table>

## Indicadores de biodiversidad

<table>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_BIOInd1_RiparianBuffer.png"><img src="../../img/cartagena/maps/Cartagena_BIOInd1_RiparianBuffer.png" width="400" alt="BIO1 Rondas hídricas (invertido)"></a><br><sub>BIO1 Rondas hídricas (invertido)</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_BIOInd2_Birds.png"><img src="../../img/cartagena/maps/Cartagena_BIOInd2_Birds.png" width="400" alt="BIO2 Vulnerabilidad de la avifauna (modelo GBIF)"></a><br><sub>BIO2 Vulnerabilidad de la avifauna (modelo GBIF)</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_BIOInd3_DryForest.png"><img src="../../img/cartagena/maps/Cartagena_BIOInd3_DryForest.png" width="400" alt="BIO3 Bosque seco tropical (invertido)"></a><br><sub>BIO3 Bosque seco tropical (invertido)</sub></td>
</tr>
</table>

## Indicadores urbanos

<table>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_URBInd1_PopDensity.png"><img src="../../img/cartagena/maps/Cartagena_URBInd1_PopDensity.png" width="400" alt="URB1 Densidad poblacional"></a><br><sub>URB1 Densidad poblacional</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_URBInd2_Poverty_IPM.png"><img src="../../img/cartagena/maps/Cartagena_URBInd2_Poverty_IPM.png" width="400" alt="URB2 Pobreza multidimensional (IPM)"></a><br><sub>URB2 Pobreza multidimensional (IPM)</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_URBInd3_HousingDeficit.png"><img src="../../img/cartagena/maps/Cartagena_URBInd3_HousingDeficit.png" width="400" alt="URB3 Déficit habitacional"></a><br><sub>URB3 Déficit habitacional</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_URBInd4_InformalSettlements.png"><img src="../../img/cartagena/maps/Cartagena_URBInd4_InformalSettlements.png" width="400" alt="URB4 Asentamientos informales"></a><br><sub>URB4 Asentamientos informales</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_URBInd5_UrbanGrowth.png"><img src="../../img/cartagena/maps/Cartagena_URBInd5_UrbanGrowth.png" width="400" alt="URB5 Crecimiento urbano 2000–2023"></a><br><sub>URB5 Crecimiento urbano 2000–2023</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_URBInd6_Census2018_NARP.png"><img src="../../img/cartagena/maps/Cartagena_URBInd6_Census2018_NARP.png" width="400" alt="URB6 Población NARP (%) – derivado censal de uso interno"></a><br><sub>URB6 Población NARP (%) – derivado censal de uso interno</sub></td>
</tr>
</table>

## Vulnerabilidad (ráster de 12,5 m, clases por desviación estándar)

<table>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Climate_Vulnerability.png"><img src="../../img/cartagena/maps/Cartagena_Climate_Vulnerability.png" width="400" alt="Vulnerabilidad clima"></a><br><sub>Vulnerabilidad clima</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Biodiversity_Vulnerability.png"><img src="../../img/cartagena/maps/Cartagena_Biodiversity_Vulnerability.png" width="400" alt="Vulnerabilidad biodiversidad"></a><br><sub>Vulnerabilidad biodiversidad</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Urban_Vulnerability.png"><img src="../../img/cartagena/maps/Cartagena_Urban_Vulnerability.png" width="400" alt="Vulnerabilidad urbana"></a><br><sub>Vulnerabilidad urbana</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Combined_Vulnerability.png"><img src="../../img/cartagena/maps/Cartagena_Combined_Vulnerability.png" width="400" alt="Vulnerabilidad combinada – MVA"></a><br><sub>Vulnerabilidad combinada – MVA</sub></td>
</tr>
</table>

## Agregación y hotspots bivariados

<table>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Barrios_Combined.png"><img src="../../img/cartagena/maps/Cartagena_Barrios_Combined.png" width="400" alt="MVA por barrio (182 barrios)"></a><br><sub>MVA por barrio (182 barrios)</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Hexagon_500m_Combined.png"><img src="../../img/cartagena/maps/Cartagena_Hexagon_500m_Combined.png" width="400" alt="MVA en hexágonos de 500 m (538 con datos)"></a><br><sub>MVA en hexágonos de 500 m (538 con datos)</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Bivariate_URB_x_CC.png"><img src="../../img/cartagena/maps/Cartagena_Bivariate_URB_x_CC.png" width="400" alt="Bivariado Urbana × Clima (hexágonos de 500 m)"></a><br><sub>Bivariado Urbana × Clima (hexágonos de 500 m)</sub></td>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Bivariate_BIO_x_CC.png"><img src="../../img/cartagena/maps/Cartagena_Bivariate_BIO_x_CC.png" width="400" alt="Bivariado Biodiversidad × Clima"></a><br><sub>Bivariado Biodiversidad × Clima</sub></td>
</tr>
<tr>
<td align="center" width="50%"><a href="../../img/cartagena/maps/Cartagena_Bivariate_URB_x_BIO.png"><img src="../../img/cartagena/maps/Cartagena_Bivariate_URB_x_BIO.png" width="400" alt="Bivariado Urbana × Biodiversidad"></a><br><sub>Bivariado Urbana × Biodiversidad</sub></td>
</tr>
</table>
