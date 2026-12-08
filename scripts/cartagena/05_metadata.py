"""Step 5 – QGIS metadata (.qmd, ISO 19115 profile) for every product in Data_Output.

Run inside QGIS after steps 1–4:
    REPO = r"<path to mva-unosat-pyqgis>"
    exec(open(REPO + r"/scripts/cartagena/05_metadata.py", encoding="utf-8").read())
    write_all_metadata()          # writes <product>.qmd next to each file and copies them to <repo>/metadata/
"""
import shutil
from pathlib import Path
exec(open(str(Path(REPO) / "scripts" / "cartagena" / "01_prepare_indicators.py"), encoding="utf-8").read())

GUIDE = ("UN-Habitat (2024). The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA). RISE UP, "
         "United Nations Human Settlements Programme; technical assistance UNITAR-UNOSAT.")
RIGHTS = ("Derived product for internal use of UN-Habitat RISE UP and the Alcaldía de Cartagena. Inputs: POT 2026 / SPD layers "
          "(conditions to confirm with the source), DANE CNPV 2018 derivatives (internal use), GBIF (cite download DOI "
          "0005212-260928105237408), Landsat/USGS. Not for redistribution without confirming source licences.")
DIM_ES = {"CC": "clima", "BIO": "biodiversidad", "URB": "urbana", "Combined": "combinada"}
REPO_URL = "mva-unosat-pyqgis (docs/<lang>/decisions)"


def _md(layer, title, abstract, keywords, history):
    from qgis.core import (QgsLayerMetadata, QgsAbstractMetadataBase, QgsBox3D, QgsDateTimeRange)
    from qgis.PyQt.QtCore import QDateTime
    m = QgsLayerMetadata()
    m.setIdentifier(Path(layer.source().split("|")[0]).stem)
    m.setTitle(title); m.setAbstract(abstract); m.setType("dataset"); m.setLanguage("SPA")
    m.setKeywords({"MVA": ["Multilayered Vulnerability Assessment", "vulnerabilidad", "RISE UP", "Cartagena de Indias"],
                   "gmd:topicCategory": ["environment", "planningCadastre", "society"], "theme": keywords})
    m.setCrs(layer.crs())
    ext = QgsLayerMetadata.SpatialExtent(); ext.extentCrs = layer.crs()
    e = layer.extent(); ext.bounds = QgsBox3D(e.xMinimum(), e.yMinimum(), 0, e.xMaximum(), e.yMaximum(), 0)
    ex = QgsLayerMetadata.Extent(); ex.setSpatialExtents([ext])
    ex.setTemporalExtents([QgsDateTimeRange(QDateTime.fromString("2014-01-01", "yyyy-MM-dd"), QDateTime.fromString("2025-12-31", "yyyy-MM-dd"))])
    m.setExtent(ex)
    c1 = QgsAbstractMetadataBase.Contact("UN-Habitat RISE UP – Cartagena"); c1.role = "processor"; c1.organization = "UN-Habitat"
    c2 = QgsAbstractMetadataBase.Contact("Alcaldía de Cartagena / SPD"); c2.role = "originator"
    m.setContacts([c1, c2])
    m.setRights([RIGHTS]); m.setLicenses(["To confirm with the source entities (see rights)."])
    m.setHistory(history + [f"Method: {GUIDE}", f"Decisions: {REPO_URL}", f"Produced {QDateTime.currentDateTime().toString('yyyy-MM-dd')} with QGIS 3.44 / GDAL."])
    m.setEncoding("UTF-8")
    return m


def _products():
    """(path, title, abstract, keywords, history)"""
    P = []
    common = ("Grid 12.5 m EPSG:9377, calculation area = (urban perimeter ∪ census manzanas) + 500 m without sea "
              "and without Isla Fuerte / San Bernardo (D08, D22). 1 = highest vulnerability. NoData = -9999.")
    for r in rows("indicator"):
        dim, name = r["dimension"], r["guide_name"]
        P.append((d("Data_Output", dim) / f"{name}.tif", f"{name} – indicador {DIM_ES[dim]} (0–1)",
                  f"MVA indicator {name.split('_', 1)[1]}. Source: {r['current_layer']} ({r['field']}). "
                  f"Transformation: {r['phase1_action']}. Polarity {r['polarity']}. Notes: {r['notes']} {common}",
                  [DIM_ES[dim], name.split("_")[-1]], ["Steps 01_prepare_indicators + 02_normalize_indicators (D07, D16, D19–D21, D23, D26)."]))
    for dim, v in CFG["dimensions"].items():
        if "output" not in v:
            continue
        nm = f"{CITY}_{v['output']}"
        if dim == "Combined":
            ab = ("MVA – combined vulnerability: mean of the climate, biodiversity and urban vulnerabilities, only where the three exist (D27). ")
        else:
            ab = (f"Vulnerability of the {v['label_en'].lower()} dimension: mean of its indicators available in each cell (D17)"
                  + (", urban only where a manzana indicator or informal settlement exists (D26). " if dim == "URB" else ". "))
        for suf, extra in [("", ""), ("_Classified", "Classes 1–5 of the guide (0–0.2 … 0.8–1) sieved to 1 ha (D13). "),
                           ("_Coverage", "Share of indicators with data in each cell (D17). ")]:
            P.append((d("Data_Output", dim) / f"{nm}{suf}.tif", f"{nm}{suf} – vulnerabilidad {DIM_ES[dim]}",
                      ab + extra + common, [DIM_ES[dim], "vulnerabilidad"], ["Step 03_vulnerability."]))
    for pair in ["ClimateUrban", "ClimateBiodiversity", "BiodiversityUrban"]:
        P.append((d("Data_Output", "Combined") / f"{CITY}_{pair}_Vulnerability.tif", f"{CITY}_{pair}_Vulnerability – par de dimensiones",
                  f"Pairwise vulnerability (guide step 2): mean of two dimensions where both exist. {common}", ["pares", pair], ["Step 03_vulnerability."]))
        P.append((d("Data_Output", "Combined") / f"{CITY}_{pair}_Bivariate_Hex500m.gpkg", f"{CITY}_{pair}_Bivariate_Hex500m – mapa bivariado",
                  "Bivariate hotspot map on whole 500 m hexagons: 3 × 3 classes by terciles of each dimension; field BIV_clase; "
                  "colours = guide ramps combined by multiply (D30, D31).", ["bivariado", "hotspots", pair], ["Step 04_hotspots (bivariate_all)."]))
    for unit in ["Barrios", "UCG", "Hex500m"]:
        P.append((d("Data_Output", "Combined") / f"{CITY}_Combined_Vulnerability_{unit}.gpkg", f"{CITY}_Combined_Vulnerability_{unit} – MVA por {unit}",
                  f"Zonal statistics by {unit}: CC_mean, BIO_mean, URB_mean, MVA_mean, MVA_median, MVA_stdev, MVA_count, MVA_area_pct "
                  "(share of the unit with MVA data) and MVA_clase (standard deviation classes around the mean of the units, D28–D30).",
                  ["agregación", unit, "hotspots"], ["Step 04_hotspots (aggregate_unit)."]))
    P.append((d("Data_Output", "Base_Layer") / f"{CITY}_BL_CalculationArea.gpkg", f"{CITY}_BL_CalculationArea – área de cálculo",
              "Calculation area of the MVA: (urban perimeter ∪ census manzanas) + 500 m, clipped to the district boundary, "
              "without Isla Fuerte, San Bernardo and parts without manzanas. 15,804 ha (D08, D22).", ["área de cálculo"], ["Step 01_prepare_indicators."]))
    return P


def write_all_metadata():
    from qgis.core import QgsRasterLayer, QgsVectorLayer
    dst = Path(REPO) / "metadata" / CITY.lower(); dst.mkdir(parents=True, exist_ok=True)
    done = []
    for path, title, abstract, kw, hist in _products():
        if not path.exists():
            log("missing", path.name); continue
        lyr = QgsRasterLayer(str(path), path.stem) if path.suffix == ".tif" else QgsVectorLayer(str(path), path.stem, "ogr")
        lyr.setMetadata(_md(lyr, title, abstract, kw, hist))
        qmd = path.with_suffix(".qmd")
        msg, ok = lyr.saveNamedMetadata(str(qmd))
        if ok:
            shutil.copy(qmd, dst / qmd.name); done.append(qmd.name)
        else:
            log("error", path.name, msg)
    log(len(done), "metadata files written")
    return done
