"""Step 2 – Indicator normalisation (guide section 4: 4.2–4.4).

Run inside QGIS after step 1:
    REPO = r"<path to mva-unosat-pyqgis>"
    exec(open(REPO + r"/scripts/cartagena/02_normalize_indicators.py", encoding="utf-8").read())
    normalize_all()

Rules
  * D16  min–max statistics come from each layer's CURRENT extent (all features / whole raster),
         not from the calculation area.
  * D21  continuous indicators are capped at their 99th percentile when the top 1 % stretches the
         range (max − p99 > 25 % of p99 − min).
  * D19  scored (hazards, riparian, urban growth) and presence (0/1) layers are NOT min–max normalised.
  * polarity "-" → 1 − x  (riparian scores are already inverted in step 1, D20).
  * Output clipped to the calculation area (D08); NoData = -9999 elsewhere and where the source has no data (D17).
Writes Data_Output/<DIM>/<City>_<DIM>Ind<N>_<Name>.tif and Process/Combined/normalization_stats_<City>.csv
"""
from pathlib import Path
exec(open(str(Path(REPO) / "scripts" / "cartagena" / "01_prepare_indicators.py"), encoding="utf-8").read())

CAP_RULE = 0.25
MINMAX = {f"{CITY}_{n}" for n in CFG["minmax_indicators"]}
ALREADY_INVERTED = {f"{CITY}_BIOInd1_RiparianBuffer"}
FILL_STREETS = {f"{CITY}_{n}" for n in CFG.get("urban_core_indicators", [])}


def _fill_streets(a, gt, prj):
    """D26: give street cells the value of the neighbouring manzanas (gdal.FillNodata, max street_fill_m, no smoothing)."""
    mem = gdal.GetDriverByName("MEM").Create("", a.shape[1], a.shape[0], 1, gdal.GDT_Float32)
    mem.SetGeoTransform(gt); mem.SetProjection(prj); b = mem.GetRasterBand(1); b.SetNoDataValue(NODATA); b.WriteArray(a)
    gdal.FillNodata(b, None, maxSearchDist=max(1, round(CFG["street_fill_m"] / RES)), smoothingIterations=0)
    return b.ReadAsArray().astype("float32")


def _source_values(r):
    """Values over the layer's current extent (D16)."""
    cont, lay = src_layer(r)
    if cont.suffix != ".gpkg":
        ds = gdal.Open(str(cont)); b = ds.GetRasterBand(1); a = b.ReadAsArray().astype("float64")
        nd = b.GetNoDataValue()
        v = a[np.isfinite(a)]
        return v[v != nd] if nd is not None else v
    field = r["field"].split(" ")[0]
    ds = ogr.Open(str(cont)); l = ds.GetLayer(lay)
    return np.array([f.GetField(field) for f in l if f.GetField(field) is not None], dtype="float64")


def _mask(g):
    return gdal.Open(str(d("Process", "Base_Layer") / f"CalculationArea_{CITY}_Mask12m5.tif")).ReadAsArray() == 1


def normalize_indicator(r, g=None, m=None, overwrite=False):
    g = g or grid(); m = _mask(g) if m is None else m
    name = r["guide_name"]
    out = d("Data_Output", r["dimension"]) / f"{name}.tif"
    src = d("Process", r["dimension"]) / process_name(r)
    ds = gdal.Open(str(src)); a = ds.GetRasterBand(1).ReadAsArray().astype("float32")
    if name in FILL_STREETS:
        a = _fill_streets(a, ds.GetGeoTransform(), ds.GetProjection())
    valid = (a != NODATA) & np.isfinite(a)
    st = {"indicator": name, "process_file": src.name, "polarity": r["polarity"], "method": "", "min": "",
          "p01": "", "p50": "", "p99": "", "max": "", "cap": "", "cap_applied": False}
    if name in MINMAX:
        v = _source_values(r)
        mn, p1, p50, p99, mx = np.percentile(v, [0, 1, 50, 99, 100])
        cap = p99 if (mx - p99) > CAP_RULE * (p99 - mn) else mx
        x = (np.clip(a, mn, cap) - mn) / (cap - mn)
        st.update(method="min-max (layer extent)", min=mn, p01=p1, p50=p50, p99=p99, max=mx, cap=cap, cap_applied=bool(cap < mx))
    else:
        x = a.copy()
        st["method"] = "already 0-1 (vulnerability)" if name.endswith("Birds") else "scores / presence (no min-max)"
    if r["polarity"] == "-" and name not in ALREADY_INVERTED:
        x = 1.0 - x
    x = np.where(valid & m, x, NODATA).astype("float32")
    drv = gdal.GetDriverByName("GTiff")
    o = drv.Create(str(out), ds.RasterXSize, ds.RasterYSize, 1, gdal.GDT_Float32, options=CO)
    o.SetGeoTransform(ds.GetGeoTransform()); o.SetProjection(ds.GetProjection())
    b = o.GetRasterBand(1); b.SetNoDataValue(NODATA); b.WriteArray(x); b.ComputeStatistics(False); o = None
    inside = x[x != NODATA]
    st.update(area_ha=round(inside.size * RES * RES / 1e4), share_calc_area=round(inside.size / m.sum(), 3),
              out_min=round(float(inside.min()), 3) if inside.size else "", out_p50=round(float(np.median(inside)), 3) if inside.size else "",
              out_p90=round(float(np.percentile(inside, 90)), 3) if inside.size else "", out_max=round(float(inside.max()), 3) if inside.size else "")
    log("Data_Output", r["dimension"], out.name, {k: st[k] for k in ("cap_applied", "out_p50", "out_p90", "share_calc_area")})
    return st


def normalize_all(overwrite=True):
    g = grid(); m = _mask(g)
    stats = [normalize_indicator(r, g, m, overwrite) for r in rows("indicator")]
    p = d("Process", "Combined") / f"normalization_stats_{CITY}.csv"
    with open(p, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(stats[0].keys()), delimiter=";"); w.writeheader(); w.writerows(stats)
    return stats
