"""Step 6 – Print layouts (A4 landscape) for the 14 indicators, the 3 dimensions, the MVA, MVA by barrios and the 3 bivariate maps.

Run inside QGIS with the result layers loaded (group MVA_Resultados / MVA_UNOSAT):
    REPO = r"<path to mva-unosat-pyqgis>"
    exec(open(REPO + r"/scripts/cartagena/06_layouts.py", encoding="utf-8").read())
    build_all()                  # creates/replaces the layouts in the open project
    export_all(first, last)      # PDFs to MVA_Cartagena2026/Mapas (batches, to keep calls short)
Each layout: title, map, legend, scale bar, north arrow, sources, and a note on how classes read
(relative SD classes for vulnerability maps, terciles for bivariate maps, absolute 0–1 for indicators).
"""
from pathlib import Path
exec(open(str(Path(REPO) / "scripts" / "cartagena" / "01_prepare_indicators.py"), encoding="utf-8").read())

from qgis.core import (QgsProject, QgsPrintLayout, QgsLayoutItemMap, QgsLayoutItemLegend, QgsLayoutItemLabel,
                       QgsLayoutItemScaleBar, QgsLayoutItemPicture, QgsLayoutPoint, QgsLayoutSize, QgsUnitTypes,
                       QgsVectorLayer, QgsLayoutExporter, QgsRectangle, QgsLayoutItemShape, QgsFillSymbol,
                       QgsLegendStyle, QgsLayoutItemPage)
from qgis.PyQt.QtGui import QFont, QColor
from qgis.PyQt.QtCore import Qt

PRJ = QgsProject.instance()
OUT_PDF = ROOT.parents[2] / "Mapas"
MAP_X, MAP_Y, MAP_W, MAP_H = 8, 24, 200, 178
PANEL_X, PANEL_W = 212, 78
DATE = "Diciembre de 2026"
METHOD = ("Método: The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA), ONU-Hábitat RISE UP / "
          "UNITAR-UNOSAT, 2024. Procesamiento: ONU-Hábitat. Malla de 12,5 m, EPSG:9377 (MAGNA-SIRGAS Origen Nacional).")
SRC_GEN = "Base: POT 2026 y SPD – Alcaldía de Cartagena."
NOTE_REL = ("Las clases son relativas: se calculan por desviación estándar respecto de la media de Cartagena. "
            "«Alta» significa más vulnerable que el promedio de la ciudad, no un nivel absoluto.")
NOTE_BIV = ("Clases por terciles de cada dimensión (relativas a Cartagena). El color más oscuro indica hexágonos donde "
            "ambas dimensiones están en el tercio más alto: hotspots de superposición.")
NOTE_IND = ("Valores estandarizados de 0 a 1 (1 = mayor vulnerabilidad). Clases fijas de la guía MVA; "
            "las amenazas categóricas usan puntajes Alta 1 / Media 0,67 / Baja 0,33.")

IND_TITLES = {
    "CCInd1_Flood": ("Amenaza por inundación", "Inundaciones_Integrada_Urbano – POT 2026."),
    "CCInd2_Landslide": ("Amenaza por movimientos en masa", "Movimientos en masa urbano – POT 2026."),
    "CCInd3_UrbanHeat": ("Isla de calor urbana", "Severidad térmica UHI, Landsat 8/9 (USGS) 2014–2025, procesada en Google Earth Engine."),
    "CCInd4_SeaLevelFlood": ("Amenaza por aumento del nivel del mar", "Amenaza IN ANM urbana actual – POT 2026."),
    "CCInd5_Wildfire": ("Amenaza por incendios forestales", "Amenaza de incendios forestales urbano y expansión – POT 2026."),
    "BIOInd1_RiparianBuffer": ("Rondas hídricas", "Rondas de la Ciénaga de la Virgen y Arroyo Matute – POT 2026 (faja 0,2 · aferente 0,5 · fuera 1)."),
    "BIOInd2_Birds": ("Vulnerabilidad de la avifauna", "Registros de aves GBIF 2016–2025 (DOI de descarga 0005212-260928105237408), modelo random forest."),
    "BIOInd3_DryForest": ("Bosque seco tropical", "Bosque seco tropical urbano – POT 2026."),
    "URBInd1_PopDensity": ("Densidad poblacional", "Densidad 2024 por manzana – DANE CNPV 2018 proyectado."),
    "URBInd2_Poverty_IPM": ("Pobreza multidimensional (IPM)", "IPM por manzana – DANE CNPV 2018."),
    "URBInd3_HousingDeficit": ("Déficit habitacional", "Déficit habitacional por manzana – DANE CNPV 2018."),
    "URBInd4_InformalSettlements": ("Asentamientos informales", "Asentamientos humanos informales – Alcaldía de Cartagena."),
    "URBInd5_UrbanGrowth": ("Crecimiento urbano", "Crecimiento urbano 2000–2013–2023 – Alcaldía de Cartagena."),
    "URBInd6_Census2018_NARP": ("Población NARP (%)", "Población negra, afrocolombiana, raizal y palenquera por manzana – DANE CNPV 2018 (uso interno)."),
}
SPECS = [
    ("01_MVA_combinado", "Cartagena_Combined_Vulnerability", "Evaluación de Vulnerabilidad Multicapa (MVA)",
     "Vulnerabilidad combinada: promedio de clima, biodiversidad y urbana", NOTE_REL, "14 indicadores estandarizados (ver mapas 10–23)."),
    ("02_Vulnerabilidad_clima", "Cartagena_Climate_Vulnerability", "Vulnerabilidad – dimensión clima",
     "Promedio de 5 indicadores: inundación, movimientos en masa, isla de calor, nivel del mar, incendios", NOTE_REL, "Amenazas POT 2026; Landsat (USGS)."),
    ("03_Vulnerabilidad_biodiversidad", "Cartagena_Biodiversity_Vulnerability", "Vulnerabilidad – dimensión biodiversidad",
     "Promedio de 3 indicadores: rondas hídricas, avifauna, bosque seco", NOTE_REL, "POT 2026; GBIF."),
    ("04_Vulnerabilidad_urbana", "Cartagena_Urban_Vulnerability", "Vulnerabilidad – dimensión urbana",
     "Promedio de 6 indicadores: densidad, IPM, déficit, asentamientos, crecimiento, % NARP", NOTE_REL, "DANE CNPV 2018; Alcaldía de Cartagena."),
    ("05_MVA_barrios", "Cartagena_Combined_Vulnerability_Barrios", "MVA por barrio",
     "Media del MVA en 182 barrios (POT 2026)", NOTE_REL + " Clases recalculadas sobre los barrios.", "Barrios POT 2026."),
    ("06_Bivariado_clima_urbana", "Cartagena_ClimateUrban_Bivariate_Hex500m", "Hotspots: clima × urbana",
     "Mapa bivariado en hexágonos de 500 m", NOTE_BIV, "Vulnerabilidades por dimensión agregadas a hexágonos."),
    ("07_Bivariado_clima_biodiversidad", "Cartagena_ClimateBiodiversity_Bivariate_Hex500m", "Hotspots: clima × biodiversidad",
     "Mapa bivariado en hexágonos de 500 m", NOTE_BIV, "Vulnerabilidades por dimensión agregadas a hexágonos."),
    ("08_Bivariado_biodiversidad_urbana", "Cartagena_BiodiversityUrban_Bivariate_Hex500m", "Hotspots: biodiversidad × urbana",
     "Mapa bivariado en hexágonos de 500 m", NOTE_BIV, "Vulnerabilidades por dimensión agregadas a hexágonos."),
]
DIM_ES = {"CC": "clima", "BIO": "biodiversidad", "URB": "urbana"}
for i, (k, (t, s)) in enumerate(IND_TITLES.items()):
    dim = k.split("Ind")[0]
    SPECS.append((f"{10 + i:02d}_Ind_{k}", f"{CITY}_{k}", f"Indicador {k.split('_')[0]} – {t}",
                  f"Dimensión {DIM_ES[dim]} · indicador estandarizado", NOTE_IND, s))


def _context_layers():
    """Light district background and urban perimeter line, kept in a hidden group 'MVA_Mapas_Base'."""
    root = PRJ.layerTreeRoot()
    grp = root.findGroup("MVA_Mapas_Base") or root.addGroup("MVA_Mapas_Base")
    grp.setItemVisibilityChecked(False)
    out = {}
    for key, fname, alias, fill, stroke, width in [
            ("district", f"{CITY}_BL_DistrictBoundary", "Límite distrital", "#f3f1ec", "#9a9a9a", 0.2),
            ("perimeter", f"{CITY}_BL_UrbanPerimeter", "Perímetro urbano", "transparent", "#222222", 0.45)]:
        lyr = next((l for l in PRJ.mapLayersByName(alias) if fname in l.source()), None)
        if lyr is None:
            lyr = QgsVectorLayer(str(d("Data_Output", "Base_Layer") / f"{fname}.gpkg"), alias, "ogr")
            lyr.setRenderer(lyr.renderer().clone())
            sym = QgsFillSymbol.createSimple({"color": fill if fill != "transparent" else "0,0,0,0",
                                              "outline_color": stroke, "outline_width": str(width)})
            lyr.renderer().setSymbol(sym)
            PRJ.addMapLayer(lyr, False); grp.addLayer(lyr)
        out[key] = lyr
    return out


def _extent(ratio):
    per = _context_layers()["perimeter"].extent()
    e = QgsRectangle(per); e.grow(1500)
    cx, cy, w, h = e.center().x(), e.center().y(), e.width(), e.height()
    if w / h < ratio:
        w = h * ratio
    else:
        h = w / ratio
    return QgsRectangle(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


def _label(lo, text, x, y, w, h, size=8, bold=False, color="#222222", align=Qt.AlignLeft):
    it = QgsLayoutItemLabel(lo); it.setText(text)
    f = QFont("Arial", size); f.setBold(bold)
    fmt = it.textFormat(); fmt.setFont(f); fmt.setSize(size); fmt.setColor(QColor(color)); it.setTextFormat(fmt)
    it.setHAlign(align); it.setVAlign(Qt.AlignTop)
    return _place(lo, it, x, y, w, h)


def _place(lo, it, x, y, w=None, h=None):
    """Add first, then move/resize (resizing before adding leaves size 0)."""
    lo.addLayoutItem(it)
    it.attemptMove(QgsLayoutPoint(x, y, QgsUnitTypes.LayoutMillimeters))
    if w is not None:
        it.attemptResize(QgsLayoutSize(w, h, QgsUnitTypes.LayoutMillimeters))
    return it


def make_layout(name, layer_name, title, subtitle, note, source):
    lm = PRJ.layoutManager()
    old = lm.layoutByName(name)
    if old:
        lm.removeLayout(old)
    lyr = next((l for l in PRJ.mapLayersByName(layer_name)), None)
    if lyr is None:
        log("missing layer", layer_name); return None
    ctx = _context_layers()
    lo = QgsPrintLayout(PRJ); lo.initializeDefaults(); lo.setName(name)
    lo.pageCollection().page(0).setPageSize("A4", QgsLayoutItemPage.Landscape)
    # title band
    _label(lo, title, MAP_X, 6, 280, 9, 16, True)
    _label(lo, subtitle + " · Distrito de Cartagena de Indias", MAP_X, 15, 280, 6, 9, False, "#555555")
    # map
    m = QgsLayoutItemMap(lo); _place(lo, m, MAP_X, MAP_Y, MAP_W, MAP_H)
    m.setCrs(lyr.crs()); m.setLayers([ctx["perimeter"], lyr, ctx["district"]]); m.setKeepLayerSet(True)
    m.setExtent(_extent(MAP_W / MAP_H)); m.setFrameEnabled(True); m.setFrameStrokeColor(QColor("#888888"))
    m.setBackgroundColor(QColor("#dfe9f0"))
    # north arrow
    na = QgsLayoutItemPicture(lo); na.setPicturePath(":/images/north_arrows/layout_default_north_arrow.svg")
    na.setLinkedMap(m); na.setNorthMode(QgsLayoutItemPicture.GridNorth)
    _place(lo, na, MAP_X + MAP_W - 16, MAP_Y + 4, 11, 15)
    # scale bar
    sb = QgsLayoutItemScaleBar(lo); sb.setLinkedMap(m); sb.setStyle("Single Box")
    sb.setUnits(QgsUnitTypes.DistanceKilometers); sb.setUnitLabel("km"); sb.setNumberOfSegments(3); sb.setNumberOfSegmentsLeft(0)
    sb.setUnitsPerSegment(2.0); sb.setHeight(2.2)
    sb.setBackgroundEnabled(True); sb.setBackgroundColor(QColor(255, 255, 255, 210))
    _place(lo, sb, MAP_X + 3, MAP_Y + MAP_H - 16); sb.update()
    # legend
    y = MAP_Y
    if "Bivariate" in layer_name:
        pair = layer_name.replace(f"{CITY}_", "").replace("_Bivariate_Hex500m", "")
        _label(lo, "Leyenda", PANEL_X, y, PANEL_W, 6, 10, True); y += 7
        pic = QgsLayoutItemPicture(lo); pic.setPicturePath(str(d("Data_Output", "Combined") / f"{CITY}_{pair}_Bivariate_Legend.png"))
        _place(lo, pic, PANEL_X, y, 52, 52); y += 55
        _label(lo, "Perímetro urbano: línea negra.", PANEL_X, y, PANEL_W, 5, 7); y += 7
    else:
        lg = QgsLayoutItemLegend(lo); lg.setTitle("Leyenda"); lg.setLinkedMap(m); lg.setAutoUpdateModel(False)
        root = lg.model().rootGroup(); root.clear()
        n1 = root.addLayer(lyr)
        # label only in the legend: never rename the layer itself
        n1.setUseLayerName(False); n1.setName("Vulnerabilidad" if "Vulnerability" in layer_name else "Valor estandarizado")
        n2 = root.addLayer(ctx["perimeter"]); n2.setUseLayerName(False); n2.setName("Perímetro urbano")
        from qgis.core import QgsMapLayerLegendUtils
        from qgis.PyQt.QtCore import Qt as _Qt
        nodes = lg.model().layerLegendNodes(n1)          # drop the raster "Band 1 (Gray)" line
        keep = [i for i, nd in enumerate(nodes) if not str(nd.data(_Qt.DisplayRole)).startswith(("Band", "Banda"))]
        QgsMapLayerLegendUtils.setLegendNodeOrder(n1, keep); lg.model().refreshLayerLegend(n1)
        lg.setStyleFont(QgsLegendStyle.Title, QFont("Arial", 10, QFont.Bold))
        lg.setStyleFont(QgsLegendStyle.Subgroup, QFont("Arial", 8, QFont.Bold))
        lg.setStyleFont(QgsLegendStyle.SymbolLabel, QFont("Arial", 8))
        lg.setSymbolWidth(6); lg.setSymbolHeight(4)
        lg.setResizeToContents(False)
        _place(lo, lg, PANEL_X, y, PANEL_W, 62); lg.refresh()
        y += 64
    # note + sources
    _label(lo, "Cómo leer el mapa", PANEL_X, y, PANEL_W, 5, 8, True); y += 5
    _label(lo, note, PANEL_X, y, PANEL_W, 30, 7); y += 32
    _label(lo, "Fuentes", PANEL_X, y, PANEL_W, 5, 8, True); y += 5
    _label(lo, f"{source} {SRC_GEN}", PANEL_X, y, PANEL_W, 26, 7); y += 27
    _label(lo, METHOD + f" {DATE}.", PANEL_X, 168, PANEL_W, 34, 6, False, "#555555")
    lm.addLayout(lo)
    return lo


def build_all():
    made = [s[0] for s in SPECS if make_layout(*s)]
    log(len(made), "layouts"); return made


PNG_NAME = {"01_MVA_combinado": "Combined_Vulnerability", "02_Vulnerabilidad_clima": "Climate_Vulnerability",
            "03_Vulnerabilidad_biodiversidad": "Biodiversity_Vulnerability", "04_Vulnerabilidad_urbana": "Urban_Vulnerability",
            "05_MVA_barrios": "Barrios_Combined", "06_Bivariado_clima_urbana": "Bivariate_URB_x_CC",
            "07_Bivariado_clima_biodiversidad": "Bivariate_BIO_x_CC", "08_Bivariado_biodiversidad_urbana": "Bivariate_URB_x_BIO"}


def export_repo_png(dpi=150):
    """PNG of every layout to <repo>/docs/img/<city>/maps, named like the products (map gallery)."""
    out = Path(REPO) / "docs" / "img" / CITY.lower() / "maps"; out.mkdir(parents=True, exist_ok=True)
    done = []
    for name in [s[0] for s in SPECS]:
        lo = PRJ.layoutManager().layoutByName(name)
        if lo is None:
            continue
        fn = f"{CITY}_{PNG_NAME.get(name, name.split('_Ind_')[-1])}.png"
        st = QgsLayoutExporter.ImageExportSettings(); st.dpi = dpi
        done.append((fn, QgsLayoutExporter(lo).exportToImage(str(out / fn), st) == QgsLayoutExporter.Success))
    return done


def export_all(first=0, last=None, fmt="pdf"):
    OUT_PDF.mkdir(parents=True, exist_ok=True)
    done = []
    for name in [s[0] for s in SPECS][first:last]:
        lo = PRJ.layoutManager().layoutByName(name)
        if lo is None:
            continue
        ex = QgsLayoutExporter(lo)
        if fmt == "pdf":
            st = QgsLayoutExporter.PdfExportSettings(); st.dpi = 200; st.rasterizeWholeImage = False
            r = ex.exportToPdf(str(OUT_PDF / f"{name}.pdf"), st)
        else:
            st = QgsLayoutExporter.ImageExportSettings(); st.dpi = 110
            r = ex.exportToImage(str(OUT_PDF / f"{name}.png"), st)
        done.append((name, r == QgsLayoutExporter.Success))
    return done
