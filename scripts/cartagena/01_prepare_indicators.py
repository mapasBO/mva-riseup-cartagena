"""Step 1 – Data collection & preprocessing (guide sections 2–3).

Run inside QGIS 3.44 (Python console):
    REPO = r"<path to mva-unosat-pyqgis>"
    exec(open(REPO + r"/scripts/cartagena/01_prepare_indicators.py", encoding="utf-8").read())
    run_all()            # or call the steps one by one: copy_inputs(), base_layers(), calculation_area(), ...

All steps are idempotent: an existing output is skipped unless overwrite=True.
Decisions referenced (Dxx) are in docs/<lang>/decisions.
"""
import csv
import json
import os
import sys
from pathlib import Path

import numpy as np
from osgeo import gdal, ogr, osr

gdal.UseExceptions()
REPO = Path(globals().get("REPO") or Path(__file__).resolve().parents[2])
sys.path.insert(0, str(REPO / "scripts"))
from common.mva_config import city_root, load_config, read_crosswalk  # noqa: E402

CFG = load_config("cartagena")
ROOT = city_root(CFG)
SRC = {k: Path(v) for k, v in CFG["paths"]["sources"].items()}
RES = float(CFG["resolution_m"])
OX, OY = CFG["grid_origin"]["x"], CFG["grid_origin"]["y"]
CRS = CFG["crs"]
NODATA = -9999.0
CO = ["COMPRESS=DEFLATE", "TILED=YES", "PREDICTOR=2", "BIGTIFF=IF_SAFER"]
CITY = CFG["city"]


def d(stage, dim):
    p = ROOT / stage / dim
    p.mkdir(parents=True, exist_ok=True)
    return p


def rows(role=None):
    return [r for r in read_crosswalk(CFG) if role is None or r["role"] == role]


def src_layer(r):
    """(container path, layer name) of a crosswalk row; layer name without the '(…)' note."""
    return SRC[r["source"]] / r["container"], r["current_layer"].split(" (")[0]


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- 1. Data_Input
def copy_inputs(overwrite=False):
    """Copy each source layer, with its ORIGINAL name, to Data_Input/<DIM> (guide §1, folder rules)."""
    for r in rows():
        if r["role"] == "context":
            continue
        cont, lay = src_layer(r)
        dim = r["dimension"]
        if cont.suffix == ".gpkg":
            out = d("Data_Input", dim) / f"{lay}.gpkg"
            if out.exists() and not overwrite:
                continue
            gdal.VectorTranslate(str(out), str(cont), layers=[lay], layerName=lay, format="GPKG",
                                 accessMode="overwrite")
        else:
            out = d("Data_Input", dim) / cont.name
            if out.exists() and not overwrite:
                continue
            gdal.Translate(str(out), str(cont), creationOptions=CO)
        log("Data_Input", dim, out.name)


# ---------------------------------------------------------------- 2. Base layers
def base_layers(overwrite=False):
    """Base layers to Data_Output/Base_Layer as <City>_BL_<Name>.gpkg (EPSG:9377)."""
    for r in rows("base"):
        cont, lay = src_layer(r)
        name = r["guide_name"]
        if cont.suffix != ".gpkg":
            out = d("Data_Output", "Base_Layer") / f"{name}.tif"
            if not out.exists() or overwrite:
                gdal.Translate(str(out), str(cont), creationOptions=CO)
            continue
        out = d("Data_Output", "Base_Layer") / f"{name}.gpkg"
        if out.exists() and not overwrite:
            continue
        kw = dict(layers=[lay], layerName=name, format="GPKG", accessMode="overwrite")
        if "assign CRS" in r["phase1_action"]:          # dp_barrios_pot2026: 'Undefined SRS' (D09)
            kw.update(dstSRS=CRS, reproject=False)
        if name.endswith("Hex500m"):
            kw.update(SQLStatement=f'SELECT geom, hex_id FROM "{lay}"', SQLDialect="SQLite", layers=None)
        gdal.VectorTranslate(str(out), str(cont), **kw)
        log("Base_Layer", out.name)


# ---------------------------------------------------------------- 3. Calculation area + grid
def calculation_area(overwrite=False):
    """(urban perimeter ∪ census manzanas) + 500 m, clipped to the district boundary (D08)."""
    import processing
    out = d("Data_Output", "Base_Layer") / f"{CITY}_BL_CalculationArea.gpkg"
    if out.exists() and not overwrite:
        return out
    bl = d("Data_Output", "Base_Layer")
    tmp = d("Process", "Base_Layer")
    man = src_layer(next(r for r in rows() if r["guide_name"].endswith("PopDensity")))
    merged = processing.run("native:mergevectorlayers", {
        "LAYERS": [str(bl / f"{CITY}_BL_UrbanPerimeter.gpkg"), f"{man[0]}|layername={man[1]}"],
        "CRS": CRS, "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    buf = processing.run("native:buffer", {"INPUT": merged, "DISTANCE": CFG["masks"]["calculation_area"]["buffer_m"],
                                           "SEGMENTS": 8, "DISSOLVE": True, "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    buf_path = tmp / f"CalculationArea_{CITY}_Buffer500m.gpkg"
    processing.run("native:savefeatures", {"INPUT": buf, "OUTPUT": str(buf_path)})
    dist = processing.run("native:dissolve", {"INPUT": str(bl / f"{CITY}_BL_DistrictBoundary.gpkg"),
                                              "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    clip = processing.run("native:clip", {"INPUT": str(buf_path), "OVERLAY": dist, "OUTPUT": "TEMPORARY_OUTPUT"})["OUTPUT"]
    clip_path = tmp / f"CalculationArea_{CITY}_Clip.gpkg"
    processing.run("native:savefeatures", {"INPUT": clip, "OUTPUT": str(clip_path)})
    _drop_parts(clip_path, out, man)
    log("Calculation area", out.name)
    return out


def _drop_parts(src, out, man):
    """Keep only parts that hold census manzanas and are not in the excluded remote corregimientos (D22)."""
    from qgis.core import (QgsVectorLayer, QgsGeometry, QgsFeature, QgsVectorFileWriter,
                           QgsCoordinateTransformContext, QgsProject)
    ex = set(CFG["masks"]["calculation_area"].get("exclude_corregimientos", []))
    cor = QgsVectorLayer(str(d("Data_Output", "Base_Layer") / f"{CITY}_BL_Corregimientos.gpkg"), "c", "ogr")
    ex_geoms = [f.geometry() for f in cor.getFeatures() if f["corregimie"] in ex]
    cents = [f.geometry().centroid() for f in QgsVectorLayer(f"{man[0]}|layername={man[1]}", "m", "ogr").getFeatures()]
    lyr = QgsVectorLayer(str(src), "ca", "ogr")
    geom = QgsGeometry.unaryUnion([f.geometry() for f in lyr.getFeatures()])
    keep = []
    for part in geom.asGeometryCollection():
        c = part.centroid()
        if any(g.contains(c) for g in ex_geoms):
            continue
        eng = QgsGeometry.createGeometryEngine(part.constGet()); eng.prepareGeometry()
        if any(eng.intersects(m.constGet()) for m in cents):
            keep.append(part)
    feat = QgsFeature(); feat.setGeometry(QgsGeometry.collectGeometry(keep))
    mem = QgsVectorLayer(f"MultiPolygon?crs={CRS}", out.stem, "memory")
    mem.dataProvider().addFeatures([feat])
    opt = QgsVectorFileWriter.SaveVectorOptions(); opt.driverName = "GPKG"; opt.layerName = out.stem
    opt.actionOnExistingFile = QgsVectorFileWriter.CreateOrOverwriteLayer if out.exists() else QgsVectorFileWriter.CreateOrOverwriteFile
    err = QgsVectorFileWriter.writeAsVectorFormatV3(mem, str(out), QgsCoordinateTransformContext(), opt)
    if err[0] != QgsVectorFileWriter.NoError:
        raise RuntimeError(f"Writing {out.name}: {err}")
    log(f"Calculation area: kept {len(keep)} of {len(geom.asGeometryCollection())} parts")


def grid(overwrite=False):
    """Snap the calculation-area extent to the master grid and burn the mask (1 inside)."""
    gj = d("Process", "Base_Layer") / f"Grid_{CITY}_12m5.json"
    mask = d("Process", "Base_Layer") / f"CalculationArea_{CITY}_Mask12m5.tif"
    if gj.exists() and mask.exists() and not overwrite:
        return json.loads(gj.read_text())
    ca = d("Data_Output", "Base_Layer") / f"{CITY}_BL_CalculationArea.gpkg"
    ds = ogr.Open(str(ca)); xmin, xmax, ymin, ymax = ds.GetLayer(0).GetExtent(); ds = None
    xmin = OX + np.floor((xmin - OX) / RES) * RES
    xmax = OX + np.ceil((xmax - OX) / RES) * RES
    ymax = OY - np.floor((OY - ymax) / RES) * RES
    ymin = OY - np.ceil((OY - ymin) / RES) * RES
    g = {"bounds": [float(xmin), float(ymin), float(xmax), float(ymax)], "res": RES, "crs": CRS,
         "cols": int(round((xmax - xmin) / RES)), "rows": int(round((ymax - ymin) / RES))}
    gj.write_text(json.dumps(g, indent=2))
    gdal.Rasterize(str(mask), str(ca), outputBounds=g["bounds"], xRes=RES, yRes=RES, outputType=gdal.GDT_Byte,
                   burnValues=[1], initValues=[0], noData=0, outputSRS=CRS, creationOptions=CO)
    log("Grid", g)
    return g


# ---------------------------------------------------------------- 4. Indicators to the grid (Process)
def _sql_scores(lay, field, scores, outside=None):
    cases = " ".join(f"WHEN '{k}' THEN {v}" for k, v in scores.items() if k != "outside")
    return f'SELECT geom, CAST(CASE "{field}" {cases} ELSE 0 END AS REAL) AS v FROM "{lay}"'


def rasterize(src, lay, sql, out, init=NODATA, g=None):
    g = g or grid()
    gdal.Rasterize(str(out), str(src), SQLStatement=sql, SQLDialect="SQLite", attribute="v",
                   outputBounds=g["bounds"], xRes=RES, yRes=RES, outputType=gdal.GDT_Float32,
                   noData=NODATA, initValues=[init], outputSRS=CRS, creationOptions=CO)


def warp(src, out, resample="bilinear", src_nodata=None, g=None):
    g = g or grid()
    gdal.Warp(str(out), str(src), outputBounds=g["bounds"], xRes=RES, yRes=RES, dstSRS=CRS,
              resampleAlg=resample, srcNodata=src_nodata, dstNodata=NODATA, outputType=gdal.GDT_Float32,
              creationOptions=CO, multithread=True)


def process_name(r):
    # guide rule for Process: <what>_<City>_<what was done>
    return f"{r['guide_name'].split('Ind', 1)[1].split('_', 1)[1]}_{CITY}_12m5.tif"


def prepare_indicator(r, overwrite=False, g=None):
    """Raw (continuous) or scored values on the grid. NoData outside the layer's coverage (D17)."""
    cont, lay = src_layer(r)
    out = d("Process", r["dimension"]) / process_name(r)
    if out.exists() and not overwrite:
        return out
    act, field, name = r["phase1_action"], r["field"].split(" ")[0], r["guide_name"]
    if cont.suffix != ".gpkg":                                           # rasters
        nod = "nan" if "UHI" in lay else None
        warp(cont, out, src_nodata=nod, g=g)
    elif name.endswith(("Flood", "Landslide", "SeaLevelFlood", "Wildfire")):
        # D07: Alta 1 / Media .67 / Baja .33; outside the layer's polygons = NoData (hazard study area)
        rasterize(cont, lay, _sql_scores(lay, field, CFG["hazard_scores"]), out, g=g)
    elif name.endswith("RiparianBuffer"):
        # D20: inverted scores, outside rondas = 1 inside the calculation area
        rasterize(cont, lay, _sql_scores(lay, field, CFG["riparian_scores"]), out,
                  init=CFG["riparian_scores"]["outside"], g=g)
    elif name.endswith(("DryForest", "InformalSettlements")):
        # presence: inside 1, outside 0 (polarity applied in step 2)
        rasterize(cont, lay, f'SELECT geom, 1.0 AS v FROM "{lay}"', out, init=0.0, g=g)
    elif name.endswith("UrbanGrowth"):
        sc = CFG["urban_growth_scores"]
        rasterize(cont, lay, f'SELECT geom, CAST(CASE CAST("{field}" AS INTEGER) '
                  + " ".join(f"WHEN {k} THEN {v}" for k, v in sc.items() if k != "outside")
                  + f' ELSE 0 END AS REAL) AS v FROM "{lay}"', out, init=sc["outside"], g=g)
    else:                                                                # continuous manzana fields
        # NULL attributes stay NoData (e.g. %NARP suppressed in 1,801 manzanas)
        rasterize(cont, lay, f'SELECT geom, CAST("{field}" AS REAL) AS v FROM "{lay}" WHERE "{field}" IS NOT NULL', out, g=g)
    log("Process", r["dimension"], out.name)
    return out


def prepare_all(overwrite=False):
    g = grid()
    return [prepare_indicator(r, overwrite, g) for r in rows("indicator")]


def run_all(overwrite=False):
    copy_inputs(overwrite); base_layers(overwrite); calculation_area(overwrite); grid(overwrite)
    prepare_all(overwrite)
