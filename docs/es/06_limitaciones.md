# 6. Limitaciones

- **Cobertura de clima.** Las amenazas del POT y el UHI cubren solo el área urbana (≈ 9.500 ha); los centros poblados no tienen valor de clima, así que el MVA (que exige las tres dimensiones) falta allí (D17, D27).
- **Saturación de biodiversidad.** Las rondas y el bosque seco valen 1 fuera de esas coberturas, así que la dimensión es ≥ 0,8 casi en todas partes; la variación viene de aves (modelado, R² de validación cruzada 0,17) y de esas dos coberturas (D20).
- **Sesgo urbano.** Muchas manzanas tienen IPM 0 o no tienen residentes; el déficit habitacional (41 % del área) y el %NARP (38 %) tienen cobertura parcial. El %NARP usa la etnia como indicador de vulnerabilidad y requiere justificación explícita; los derivados del censo son de uso interno.
- **Índice concentrado.** σ de la combinada = 0,06: las clases absolutas de la guía dejan casi toda la ciudad en "media"; los mapas usan clases relativas por desviación estándar, así que "alta" significa alta respecto de Cartagena (D28).
- **Pesos iguales.** Todos los indicadores y dimensiones pesan lo mismo, como en la guía. El tamizaje por ACP/correlaciones previsto el 4 de octubre de 2026 se reemplazó por revisión experta (D24, D25).
- **Áreas excluidas.** Isla Fuerte y San Bernardo (~2.250 personas) quedan fuera del área de cálculo (D22).
- **Escala.** Los rásteres de 12,5 m vienen de fuentes de 30 m (UHI) o por manzana; los resultados se leen a escala de barrio / hexágono. Unidad mínima de mapeo 1 ha.
