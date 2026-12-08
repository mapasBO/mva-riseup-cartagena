# 6. Limitations

- **Climate coverage.** POT hazard layers and UHI cover the urban area only (≈ 9,500 ha); the centros poblados have no climate value, so the MVA (which needs the three dimensions) is missing there (D17, D27).
- **Biodiversity saturation.** Riparian buffers and dry forest score 1 outside those covers, so the dimension is ≥ 0.8 almost everywhere; variation comes from birds (modelled, cross-validated R² 0.17) and the two covers (D20).
- **Urban skew.** Many manzanas have IPM 0 or no residents; housing deficit (41 % of the area) and %NARP (38 %) have partial coverage. %NARP uses ethnicity as a vulnerability proxy and needs explicit justification; census derivatives are internal-use.
- **Concentrated index.** Combined σ = 0.06: absolute guide classes put most of the city in "moderate"; maps use relative SD classes, so "high" means high compared with Cartagena (D28).
- **Equal weights.** All indicators and dimensions weigh the same, as in the guide. The PCA/correlation screening planned on 4 Oct 2026 was replaced by expert review (D24, D25).
- **Excluded areas.** Isla Fuerte and San Bernardo (~2,250 people) are outside the calculation area (D22).
- **Scale.** 12.5 m rasters come from sources at 30 m (UHI) or block level; read results at barrio / hexagon scale. Minimum mapping unit 1 ha.
