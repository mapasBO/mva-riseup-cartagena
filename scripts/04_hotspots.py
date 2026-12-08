"""Step 4 – Aggregation and hotspots (guide section 5).

Run inside QGIS after step 3:
    REPO = r"<path to mva-unosat-pyqgis>"
    exec(open(REPO + r"/scripts/04_hotspots.py", encoding="utf-8").read())
    aggregate_unit("Barrios"); aggregate_unit("UCG")          # hexagons: aggregate_unit("Hex500m")

For each unit: zonal mean of the three dimension rasters and of the combined MVA (guide 5.2),
median and st. dev. of the MVA, and the share of the unit's area with MVA data.
MVA classes per unit level: standard deviation around the mean of the units (D28, D29),
labelled Muy baja … Muy alta with value ranges.
Output: Data_Output/Combined/<City>_Combined_Vulnerability_<Unit>.gpkg (+ .qml style)
"""
from pathlib import Path
exec(open(str(Path(REPO) / "scripts" / "01_prepare_indicators.py"), encoding="utf-8").read())

UNITS = {"Barrios": (f"{CITY}_BL_Neighbourhoods", "Nombre_Ter"),
         "UCG": (f"{CITY}_BL_UCG", "ucg"),
         "Hex500m": (f"{CITY}_BL_Hex500m", "hex_id")}
RASTERS = [("CC", "CC", "Climate_Vulnerability"), ("BIO", "BIO", "Biodiversity_Vulnerability"),
           ("URB", "URB", "Urban_Vulnerability"), ("MVA", "Combined", "Combined_Vulnerability")]
CLASS_NAMES = ["Muy baja", "Baja", "Media", "Alta", "Muy alta"]
CLASS_COLORS = ["#2c7bb6", "#abd9e9", "#ffffbf", "#fdae61", "#d7191c"]


def sd_breaks(values):
    v = np.array([x for x in values if x is not None], float)
    mu, sd = v.mean(), v.std()
    cuts = [mu - 1.5 * sd, mu - 0.5 * sd, mu + 0.5 * sd, mu + 1.5 * sd]
    return mu, sd, float(v.min()), float(v.max()), cuts


def aggregate_unit(unit, min_share=0.0):
    import processing
    from qgis.core import (QgsVectorLayer, QgsField, QgsRendererRange, QgsGraduatedSymbolRenderer,
                           QgsSymbol, QgsVectorLayerUtils)
    from qgis.PyQt.QtCore import QVariant
    from qgis.PyQt.QtGui import QColor
    lay, key = UNITS[unit]
    src = str(d("Data_Output", "Base_Layer") / f"{lay}.gpkg")
    cur = src
    if unit == "UCG":   # D29: UCG 1 comes in 4 separate polygons and one 11 ha polygon has no code -> dissolve by code
        cur = processing.run("native:extractbyexpression", {"INPUT": src, "EXPRESSION": f'"{key}" IS NOT NULL',
                                                             "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
        cur = processing.run("native:dissolve", {"INPUT": cur, "FIELD": [key], "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    if unit == "Hex500m":  # D18: whole hexagons that intersect the calculation area (not clipped)
        cur = processing.run("native:extractbylocation", {
            "INPUT": src, "PREDICATE": [0], "OUTPUT": "TEMPORARY_OUTPUT",
            "INTERSECT": str(d("Data_Output", "Base_Layer") / f"{CITY}_BL_CalculationArea.gpkg")})["OUTPUT"]
    for pre, dim, nm in RASTERS:
        stats = [2] if pre != "MVA" else [0, 2, 3, 4]          # mean (+ count, median, stdev for MVA)
        cur = processing.run("native:zonalstatisticsfb", {
            "INPUT": cur, "INPUT_RASTER": str(d("Data_Output", dim) / f"{CITY}_{nm}.tif"), "RASTER_BAND": 1,
            "COLUMN_PREFIX": f"{pre}_", "STATISTICS": stats, "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    vl = cur if isinstance(cur, QgsVectorLayer) else QgsVectorLayer(cur, unit, "ogr")
    pr = vl.dataProvider()
    pr.addAttributes([QgsField("MVA_area_pct", QVariant.Double), QgsField("MVA_clase", QVariant.String)])
    vl.updateFields()
    px_ha = RES * RES / 1e4
    vals = []
    for f in vl.getFeatures():
        area = f.geometry().area() / 1e4
        pct = round(100 * (f["MVA_count"] or 0) * px_ha / area, 1) if area else 0
        pr.changeAttributeValues({f.id(): {vl.fields().indexOf("MVA_area_pct"): pct}})
        if f["MVA_mean"] is not None and pct > min_share:
            vals.append(f["MVA_mean"])
    mu, sd, vmin, vmax, cuts = sd_breaks(vals)
    edges = [vmin] + cuts + [vmax]
    idx_c = vl.fields().indexOf("MVA_clase")
    for f in vl.getFeatures():
        v = f["MVA_mean"]
        c = "Sin datos" if v is None else CLASS_NAMES[int(np.digitize(v, cuts, right=True))]
        pr.changeAttributeValues({f.id(): {idx_c: c}})
    out = d("Data_Output", "Combined") / f"{CITY}_Combined_Vulnerability_{unit}.gpkg"
    for ext in ("", "-wal", "-shm"):           # replace a previous run
        if os.path.exists(str(out) + ext):
            os.remove(str(out) + ext)
    processing.run("native:savefeatures", {"INPUT": vl, "OUTPUT": str(out), "LAYER_NAME": out.stem})
    res = QgsVectorLayer(str(out), out.stem, "ogr")
    fmt = lambda x: f"{x:.2f}".replace(".", ",")
    ranges = []
    for k in range(5):
        lo_, hi_ = max(edges[k], vmin), min(edges[k + 1], vmax)
        if hi_ < lo_:
            continue
        sym = QgsSymbol.defaultSymbol(res.geometryType()); sym.setColor(QColor(CLASS_COLORS[k]))
        sym.symbolLayer(0).setStrokeColor(QColor("#ffffff")); sym.symbolLayer(0).setStrokeWidth(0.2)
        ranges.append(QgsRendererRange(lo_ - (1e-6 if k == 0 else 0), hi_ + (1e-6 if k == 4 else 0), sym,
                                       f"{CLASS_NAMES[k]} ({fmt(lo_)} – {fmt(hi_)})"))
    res.setRenderer(QgsGraduatedSymbolRenderer("MVA_mean", ranges))
    res.saveNamedStyle(str(out)[:-5] + ".qml")
    summary = {c: 0 for c in CLASS_NAMES + ["Sin datos"]}
    for f in res.getFeatures():
        summary[f["MVA_clase"]] += 1
    log(unit, out.name, f"mean {mu:.3f} sd {sd:.3f}", summary)
    return out, (mu, sd, cuts), summary, key


# ------------------------------------------------------------------ bivariate map (guide 5.4)
URB_RAMP = ["#e8e8e8", "#eeaeae", "#f47474"]     # guide colours, variable 1 (urban, vertical)
CC_RAMP = ["#e8e8e8", "#aec3bc", "#749f91"]      # guide colours, variable 2 (climate, horizontal)
LEVEL = ["baja", "media", "alta"]


def _multiply(c1, c2):
    from qgis.PyQt.QtGui import QColor
    a, b = QColor(c1), QColor(c2)
    return QColor(a.red() * b.red() // 255, a.green() * b.green() // 255, a.blue() * b.blue() // 255)


def bivariate(unit="Hex500m", x=("CC_mean", "Clima"), y=("URB_mean", "Urbana")):
    """3 x 3 bivariate classes with terciles of each dimension over the units (D30).
    Colours = guide ramps combined with 'multiply', computed per class so the legend is fixed."""
    import processing
    from qgis.core import (QgsVectorLayer, QgsField, QgsCategorizedSymbolRenderer, QgsRendererCategory, QgsSymbol)
    from qgis.PyQt.QtCore import QVariant
    from qgis.PyQt.QtGui import QColor
    src = d("Data_Output", "Combined") / f"{CITY}_Combined_Vulnerability_{unit}.gpkg"
    out = d("Data_Output", "Combined") / f"{CITY}_ClimateUrban_Bivariate_{unit}.gpkg"
    for ext in ("", "-wal", "-shm"):
        if os.path.exists(str(out) + ext):
            os.remove(str(out) + ext)
    vl = QgsVectorLayer(str(src), "src", "ogr")
    num = lambda v: isinstance(v, (int, float))          # GPKG NULLs arrive as QVariant, not None
    feats = [f for f in vl.getFeatures() if num(f[x[0]]) and num(f[y[0]])]
    tx = np.percentile([float(f[x[0]]) for f in feats], [100 / 3, 200 / 3])
    ty = np.percentile([float(f[y[0]]) for f in feats], [100 / 3, 200 / 3])
    mem = processing.run("native:extractbyexpression", {"INPUT": str(src), "EXPRESSION":
                         f'"{x[0]}" IS NOT NULL AND "{y[0]}" IS NOT NULL', "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    pr = mem.dataProvider()
    pr.addAttributes([QgsField("CC_t", QVariant.Int), QgsField("URB_t", QVariant.Int), QgsField("BIV_clase", QVariant.String)])
    mem.updateFields()
    ix, iy, ic = (mem.fields().indexOf(n) for n in ("CC_t", "URB_t", "BIV_clase"))
    for f in mem.getFeatures():
        cx = int(np.digitize(f[x[0]], tx, right=True)) + 1
        cy = int(np.digitize(f[y[0]], ty, right=True)) + 1
        pr.changeAttributeValues({f.id(): {ix: cx, iy: cy, ic: f"C{cx}U{cy}"}})
    processing.run("native:savefeatures", {"INPUT": mem, "OUTPUT": str(out), "LAYER_NAME": out.stem})
    res = QgsVectorLayer(str(out), out.stem, "ogr")
    fmt = lambda v: f"{v:.2f}".replace(".", ",")
    cats, counts = [], {}
    for f in res.getFeatures():
        counts[f["BIV_clase"]] = counts.get(f["BIV_clase"], 0) + 1
    for cy in (3, 2, 1):
        for cx in (1, 2, 3):
            code = f"C{cx}U{cy}"
            sym = QgsSymbol.defaultSymbol(res.geometryType()); sym.setColor(_multiply(URB_RAMP[cy - 1], CC_RAMP[cx - 1]))
            sym.symbolLayer(0).setStrokeColor(QColor("#ffffff")); sym.symbolLayer(0).setStrokeWidth(0.2)
            cats.append(QgsRendererCategory(code, sym, f"{x[1]} {LEVEL[cx-1]} · {y[1]} {LEVEL[cy-1]} ({counts.get(code, 0)})"))
    res.setRenderer(QgsCategorizedSymbolRenderer("BIV_clase", cats))
    res.saveNamedStyle(str(out)[:-5] + ".qml")
    log("Bivariate", out.name, "terciles", x[1], [round(float(v), 3) for v in tx], y[1], [round(float(v), 3) for v in ty])
    return out, tx, ty, counts


def bivariate_legend_png(out_png, x_name="Clima", y_name="Urbana"):
    """3 x 3 legend image (guide 5.4.2 uses the Bivariate Legend plugin; this draws the same grid)."""
    from qgis.PyQt.QtGui import QImage, QPainter, QColor, QFont
    from qgis.PyQt.QtCore import Qt, QRectF
    s, m = 60, 70
    img = QImage(m + 3 * s + 20, 3 * s + m + 10, QImage.Format_ARGB32); img.fill(QColor("white"))
    p = QPainter(img); p.setRenderHint(QPainter.Antialiasing)
    for cy in (1, 2, 3):
        for cx in (1, 2, 3):
            p.fillRect(QRectF(m + (cx - 1) * s, (3 - cy) * s + 10, s, s), _multiply(URB_RAMP[cy - 1], CC_RAMP[cx - 1]))
    p.setPen(QColor("#333333")); f = QFont("Arial", 11); p.setFont(f)
    p.drawText(QRectF(m, 3 * s + 15, 3 * s, 25), Qt.AlignCenter, f"{x_name} →")
    p.save(); p.translate(20, 10 + 3 * s); p.rotate(-90); p.drawText(QRectF(0, 0, 3 * s, 25), Qt.AlignCenter, f"{y_name} →"); p.restore()
    p.end(); img.save(str(out_png))
    return out_png
