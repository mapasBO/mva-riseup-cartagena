# 3. Indicadores y vulnerabilidad  *(Fases 1–2 – por completar)*

- Normalización min–max a 0–1 sobre la extensión actual de cada capa (D16); 1 = más vulnerable.
- Área de cálculo: (perímetro urbano ∪ manzanas censales) + 500 m, sin mar (D08). Los promedios por dimensión usan los indicadores disponibles en cada celda, con un ráster de cobertura (D17).
- Las amenazas categóricas usan puntajes absolutos (Alta 1 / Media 0,67 / Baja 0,33 / fuera 0) y las capas de presencia 0/1; ninguna se vuelve a normalizar con min–max (D07, D19).
- La polaridad `-` se invierte (1 − x'). `Cartagena_BIOInd4_Birds` ya está invertido y no se vuelve a invertir (D06).
- Vulnerabilidad por dimensión = promedio de sus indicadores; combinada = promedio de las tres dimensiones.
- Cinco clases de igual intervalo (0–0,2 … 0,8–1); la versión cartográfica se filtra con una unidad mínima de 1 ha (D13).
- Antes de cerrar el conjunto de indicadores: correlaciones de Spearman (|r| > 0,8 = redundante) y ACP por dimensión, como se acordó el 4 de octubre de 2026.
