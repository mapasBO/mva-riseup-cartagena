# Registro de decisiones

| ID | Fecha | Decisión | Estado |
|---|---|---|---|
| D01 | 2026-12-07 | CRS EPSG:9377 (MAGNA-SIRGAS Origen Nacional) para todos los productos. Las capas actuales ya están en 9377; solo el ráster UHI podría requerir reproyección. | Adoptada |
| D02 | 2026-12-07 | Malla maestra de 12,5 m, con el origen de `BIO_Ind4_Aves.tif` (4649658,501; 2741689,915), todo el distrito. | Adoptada |
| D03 | 2026-12-07 | Reutilizar y renombrar las capas ya calculadas y validadas; en la Fase 1 no se recalcula desde fuentes crudas. | Adoptada |
| D04 | 2026-12-07 | Documentación del repositorio en inglés y español. | Adoptada |
| D05 | 2026-12-07 | Nombres al estilo de la guía (ver `nomenclatura.md`); indicadores renumerados, nombres antiguos en la tabla de equivalencias. | Adoptada |
| D06 | 2026-12-07 | Min–max 0–1, 1 = más vulnerable; inversión según polaridad. El ráster de aves ya viene invertido. | Adoptada |
| D07 | 2026-12-07 | Amenazas categóricas con puntaje en escala absoluta 0–1: Alta 1 / Media 0,67 / Baja 0,33 / fuera de los polígonos (dentro del área de estudio de la amenaza) 0; 'Sin Identificar' de incendios = 0. Aplica a Flood, Landslide, SeaLevelFlood y Wildfire. Se prefiere a la reclasificación binaria de la guía porque las capas del POT traen niveles de intensidad. | Adoptada |
| D20 | 2026-12-07 | Rondas hídricas (`BIO_Ind2_RondasHidricas`, campo `elemento`): valor Faja paralela 0,8, Área de protección o conservación aferente 0,5, fuera 0, **invertido** (polaridad −, la ronda reduce la vulnerabilidad) → vulnerabilidad Faja 0,2, Aferente 0,5, fuera 1. Sin min–max (D19). Efecto: todas las celdas fuera de rondas valen 1 en este indicador. | Adoptada |
| D21 | 2026-12-07 | Valores extremos: los indicadores continuos se recortan en su percentil 99 antes del min–max cuando los extremos comprimen el rango. Densidad (`Densi2024`): mín 0, mediana 324, p90 683, p99 1.060, máx 3.898 hab/ha (manzanas diminutas); con min–max directo la mediana quedaba en 0,08 – con recorte en 1.060 la mediana es 0,31 y el p90 0,64. Las 1.350 manzanas sin residentes quedan en 0. Mismo control para IPM, déficit, accesibilidad, UHI y pendientes en la Fase 1. No está en la guía (sus datos de población no tenían extremos). | Adoptada |
| D19 | 2026-12-07 | Las capas con puntaje y las de presencia (0/1) **no** se vuelven a normalizar con min–max (si no, la 'Media' de incendios pasaría a 1). El min–max se aplica solo a los indicadores continuos: UrbanHeat, Elevation, Slope, PopDensity, Poverty_IPM, HousingDeficit, ServiceAccess, Census2018_NARP. Aves ya viene en 0–1. | Adoptada |
| D08 | 2026-12-07 | **Área de cálculo** = (perímetro urbano ∪ manzanas censales disueltas) + buffer de 500 m, intersectada con el límite distrital (sin mar). Manzanas: `Densidad_Poblacional_Ha` (10.096, marco DANE). Motivo: con solo perímetro + 500 m quedaban fuera 1.735 manzanas y ~141.000 personas (13 % de la población 2024), sobre todo los centros poblados (La Boquilla, Pasacaballos, Bayunca, Bocachica, Barú, Tierrabomba…) y 175 manzanas de cabecera fuera del perímetro. La falta de datos de amenaza allí se muestra con el ráster de cobertura (D17). | Adoptada (revisada dos veces) |
| D17 | 2026-12-07 | Cobertura: celdas sin dato quedan como NoData (amenazas = 0 solo dentro del área de estudio de cada amenaza). El promedio por dimensión usa los indicadores disponibles; se entrega un ráster de cobertura (n.º de indicadores por celda) y se marcan como baja confianza las celdas con < 60 % de los indicadores. | Adoptada |
| D18 | 2026-12-07 | Reporte: hexágonos de 500 m completos (sin recortar) que intersectan el área de cálculo, y barrios; el perímetro se dibuja como línea de referencia. | Adoptada |
| D16 | 2026-12-07 | Normalización min–max sobre la extensión actual de cada capa en el proyecto (sin recortar al perímetro); el promedio se hace en el área de cálculo (D08). Dentro del perímetro, las celdas fuera de polígonos de amenaza/presencia = 0 (no NoData). Verificar por indicador el min–max dentro y fuera del perímetro y reportar los rangos comprimidos. | Adoptada |
| D09 | 2026-12-07 | Barrios: `dp_barrios_pot2026` (182), la única capa de barrios del proyecto; asignar EPSG:9377 tras verificar coordenadas. | Adoptada |
| D10 | — | Par del mapa bivariado (por defecto Clima × Urbana). | Pendiente |
| D11 | 2026-10-04 | Sin dimensión social; IPM y déficit habitacional son indicadores URB. | Adoptada |
| D12 | 2026-12-07 | Sin datos en el repositorio; no se reproducen textos ni figuras de la guía (CC BY-NC-ND). | Adoptada |
| D13 | 2026-10-04 | Unidad mínima de mapeo de 1 ha para el mapa clasificado (Sieve). | Adoptada |
| D14 | 2026-12-07 | ~~Complementar con `Cartagena_indicators_MVA`~~ – reemplazada por D15. | Reemplazada |
| D15 | 2026-12-07 | El MVA usa **todas las capas temáticas del proyecto actual** `Cartagena_MVA_2026.qgz` y solo esas (17 indicadores: CC 7, BIO 3, URB 7). | Adoptada |
