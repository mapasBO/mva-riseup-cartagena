"""Step 1 – Data collection & preprocessing (guide sections 2–3).   [Phase 1 – TODO]

For each row of config/layer_crosswalk_cartagena.csv:
  * copy the current layer to Data_Input/<DIM> under its guide name;
  * reproject to EPSG:9377 if needed, clip to the district boundary;
  * vectors  -> rasterize on the 12.5 m master grid (origin/size in cartagena.yaml)
                categorical hazards use `hazard_scores`, presence layers 0/1;
  * rasters  -> warp/snap to the master grid (bilinear for continuous, near for classes);
  * write the aligned GeoTIFF to Process/<DIM>.
Reuses layers already computed and validated (decision D03); nothing is recomputed from raw sources.
"""
raise NotImplementedError("Phase 1")
