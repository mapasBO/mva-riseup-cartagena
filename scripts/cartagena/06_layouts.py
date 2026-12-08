"""Step 6 – Bilingual (ES/EN) A4 print layouts: MVA, 3 dimensions, MVA by barrio, MVA on 500 m hexagons,
3 bivariate maps and the 14 indicators (23 maps), with labels of representative barrios.

Run inside QGIS with the result layers loaded:
    REPO = r"<path to mva-unosat-pyqgis>"
    exec(open(REPO + r"/scripts/cartagena/06_layouts.py", encoding="utf-8").read())
    build_all()             # creates/replaces the layouts in the open project
    export_all()            # PDF + PNG to MVA_Cartagena2026/Mapas
    export_repo_png()       # PNG (150 dpi) to <repo>/docs/img/cartagena/maps
Each layout: ES/EN title, map, legend (ES/EN class names), barrio labels, scale bar, north arrow,
sources and a note on how classes read (relative SD classes, terciles, or absolute 0–1 for indicators).
"""
from pathlib import Path
exec(open(str(Path(REPO) / "scripts" / "cartagena" / "01_prepare_indicators.py"), encoding="utf-8").read())

from qgis.core import (Qgis, QgsProject, QgsPrintLayout, QgsLayoutItemMap, QgsLayoutItemLegend, QgsLayoutItemLabel,
                       QgsLayoutItemScaleBar, QgsLayoutItemPicture, QgsLayoutPoint, QgsLayoutSize, QgsUnitTypes,
                       QgsVectorLayer, QgsLayoutExporter, QgsRectangle, QgsFillSymbol, QgsLegendStyle,
                       QgsLayoutItemPage, QgsMapLayerLegendUtils, QgsFeature, QgsField, QgsVectorFileWriter,
                       QgsCoordinateTransformContext, QgsPalLayerSettings, QgsTextFormat, QgsTextBufferSettings,
                       QgsVectorLayerSimpleLabeling, QgsNullSymbolRenderer)
from qgis.PyQt.QtGui import QFont, QColor
from qgis.PyQt.QtCore import Qt, QVariant

PRJ = QgsProject.instance()
OUT_PDF = ROOT.parents[2] / "Mapas"
MAP_X, MAP_Y, MAP_W, MAP_H = 8, 27, 200, 175
PANEL_X, PANEL_W = 212, 78
METHOD = ("Método / Method: The Geospatial Workflow for Multilayered Vulnerability Assessment (MVA), UN-Habitat RISE UP / "
          "UNITAR-UNOSAT, 2024. Procesamiento / Processing: ONU-Hábitat / UN-Habitat. Malla / Grid 12,5 m, EPSG:9377 "
          "(MAGNA-SIRGAS Origen Nacional). Diciembre / December 2026.")
SRC_GEN = "Base: POT 2026 y SPD – Alcaldía de Cartagena."
NOTES = {
    "rel": ("Las clases son relativas: desviación estándar respecto de la media de Cartagena. «Alta» = más vulnerable que el "
            "promedio de la ciudad, no un nivel absoluto.",
            "Classes are relative: standard deviations around the Cartagena mean. «High» = more vulnerable than the city "
            "average, not an absolute level."),
    "biv": ("Terciles de cada dimensión (relativos a Cartagena). El color más oscuro = hexágonos con ambas dimensiones en el "
            "tercio más alto (hotspots).",
            "Terciles of each dimension (relative to Cartagena). Darkest colour = hexagons with both dimensions in the top "
            "third (hotspots)."),
    "ind": ("Valores estandarizados 0–1 (1 = mayor vulnerabilidad), clases fijas de la guía. Amenazas: Alta 1 / Media 0,67 / "
            "Baja 0,33.",
            "Standardized values 0–1 (1 = highest vulnerability), fixed guide classes. Hazards: High 1 / Medium 0.67 / "
            "Low 0.33."),
}
CLASS_EN = [("Muy baja", "Very low"), ("Muy alta", "Very high"), ("Baja", "Low"), ("Media", "Medium"), ("Alta", "High")]

IND = {  # key: (title ES, title EN, source)
    "CCInd1_Flood": ("Amenaza por inundación", "Flood hazard", "Inundaciones_Integrada_Urbano – POT 2026."),
    "CCInd2_Landslide": ("Amenaza por movimientos en masa", "Landslide hazard", "Movimientos en masa urbano – POT 2026."),
    "CCInd3_UrbanHeat": ("Isla de calor urbana", "Urban heat island", "Severidad térmica UHI, Landsat 8/9 (USGS) 2014–2025, Google Earth Engine."),
    "CCInd4_SeaLevelFlood": ("Amenaza por aumento del nivel del mar", "Sea-level rise flood hazard", "Amenaza IN ANM urbana actual – POT 2026."),
    "CCInd5_Wildfire": ("Amenaza por incendios forestales", "Wildfire hazard", "Amenaza de incendios forestales urbano y expansión – POT 2026."),
    "BIOInd1_RiparianBuffer": ("Rondas hídricas", "Riparian buffers", "Rondas Ciénaga de la Virgen y Arroyo Matute – POT 2026 (faja 0,2 · aferente 0,5 · fuera 1)."),
    "BIOInd2_Birds": ("Vulnerabilidad de la avifauna", "Bird vulnerability", "Aves GBIF 2016–2025 (DOI 0005212-260928105237408), modelo random forest."),
    "BIOInd3_DryForest": ("Bosque seco tropical", "Tropical dry forest", "Bosque seco tropical urbano – POT 2026."),
    "URBInd1_PopDensity": ("Densidad poblacional", "Population density", "Densidad 2024 por manzana – DANE CNPV 2018 proyectado."),
    "URBInd2_Poverty_IPM": ("Pobreza multidimensional (IPM)", "Multidimensional poverty (IPM)", "IPM por manzana – DANE CNPV 2018."),
    "URBInd3_HousingDeficit": ("Déficit habitacional", "Housing deficit", "Déficit habitacional por manzana – DANE CNPV 2018."),
    "URBInd4_InformalSettlements": ("Asentamientos informales", "Informal settlements", "Asentamientos humanos informales – Alcaldía de Cartagena."),
    "URBInd5_UrbanGrowth": ("Crecimiento urbano", "Urban growth", "Crecimiento urbano 2000–2013–2023 – Alcaldía de Cartagena."),
    "URBInd6_Census2018_NARP": ("Población NARP (%)", "NARP population (%)", "Población negra, afrocolombiana, raizal y palenquera – DANE CNPV 2018 (uso interno / internal use)."),
}
DIM = {"CC": ("clima", "climate"), "BIO": ("biodiversidad", "biodiversity"), "URB": ("urbana", "urban")}

# (layout name, layer, title ES, title EN, subtitle ES, subtitle EN, note key, extra note ES, extra note EN, source, png name)
SPECS = [
    ("01_MVA_combinado", "Cartagena_Combined_Vulnerability", "Evaluación de Vulnerabilidad Multicapa (MVA)",
     "Multilayered Vulnerability Assessment (MVA)", "Vulnerabilidad combinada: promedio de clima, biodiversidad y urbana",
     "Combined vulnerability: mean of climate, biodiversity and urban", "rel", "", "",
     "14 indicadores estandarizados / 14 standardized indicators.", "Combined_Vulnerability"),
    ("02_Vulnerabilidad_clima", "Cartagena_Climate_Vulnerability", "Vulnerabilidad – dimensión clima", "Vulnerability – climate dimension",
     "Promedio de 5 indicadores: inundación, movimientos en masa, isla de calor, nivel del mar, incendios",
     "Mean of 5 indicators: flood, landslide, urban heat, sea-level rise, wildfire", "rel", "", "",
     "Amenazas POT 2026; Landsat (USGS).", "Climate_Vulnerability"),
    ("03_Vulnerabilidad_biodiversidad", "Cartagena_Biodiversity_Vulnerability", "Vulnerabilidad – dimensión biodiversidad",
     "Vulnerability – biodiversity dimension", "Promedio de 3 indicadores: rondas hídricas, avifauna, bosque seco",
     "Mean of 3 indicators: riparian buffers, birds, dry forest", "rel", "", "", "POT 2026; GBIF.", "Biodiversity_Vulnerability"),
    ("04_Vulnerabilidad_urbana", "Cartagena_Urban_Vulnerability", "Vulnerabilidad – dimensión urbana", "Vulnerability – urban dimension",
     "Promedio de 6 indicadores: densidad, IPM, déficit, asentamientos, crecimiento, % NARP",
     "Mean of 6 indicators: density, poverty, housing deficit, informal settlements, growth, % NARP", "rel", "", "",
     "DANE CNPV 2018; Alcaldía de Cartagena.", "Urban_Vulnerability"),
    ("05_MVA_barrios", "Cartagena_Combined_Vulnerability_Barrios", "MVA por barrio", "MVA by neighbourhood (barrio)",
     "Media del MVA en 182 barrios (POT 2026)", "Mean MVA in 182 barrios (POT 2026)", "rel",
     " Clases calculadas sobre los barrios.", " Classes computed over the barrios.", "Barrios POT 2026.", "Barrios_Combined"),
    ("06_Bivariado_clima_urbana", "Cartagena_ClimateUrban_Bivariate_Hex500m", "Hotspots: clima × urbana", "Hotspots: climate × urban",
     "Mapa bivariado en hexágonos de 500 m", "Bivariate map on 500 m hexagons", "biv", "", "",
     "Vulnerabilidades por dimensión en hexágonos / Dimension vulnerabilities on hexagons.", "Bivariate_URB_x_CC"),
    ("07_Bivariado_clima_biodiversidad", "Cartagena_ClimateBiodiversity_Bivariate_Hex500m", "Hotspots: clima × biodiversidad",
     "Hotspots: climate × biodiversity", "Mapa bivariado en hexágonos de 500 m", "Bivariate map on 500 m hexagons", "biv", "", "",
     "Vulnerabilidades por dimensión en hexágonos / Dimension vulnerabilities on hexagons.", "Bivariate_BIO_x_CC"),
    ("08_Bivariado_biodiversidad_urbana", "Cartagena_BiodiversityUrban_Bivariate_Hex500m", "Hotspots: biodiversidad × urbana",
     "Hotspots: biodiversity × urban", "Mapa bivariado en hexágonos de 500 m", "Bivariate map on 500 m hexagons", "biv", "", "",
     "Vulnerabilidades por dimensión en hexágonos / Dimension vulnerabilities on hexagons.", "Bivariate_URB_x_BIO"),
    ("09_MVA_hexagonos", "Cartagena_Combined_Vulnerability_Hex500m", "MVA en hexágonos de 500 m", "MVA on 500 m hexagons",
     "Media del MVA en 538 hexágonos con datos", "Mean MVA in 538 hexagons with data", "rel",
     " Clases calculadas sobre los hexágonos.", " Classes computed over the hexagons.",
     "Hexágonos de 500 m (misma malla del indicador de aves).", "Hexagon_500m_Combined"),
]
for _i, (_k, (_tes, _ten, _src)) in enumerate(IND.items()):
    _dim = _k.split("Ind")[0]
    SPECS.append((f"{10 + _i:02d}_Ind_{_k}", f"{CITY}_{_k}", f"Indicador {_k.split('_')[0]} – {_tes}",
                  f"Indicator {_k.split('_')[0]} – {_ten}", f"Dimensión {DIM[_dim][0]} · indicador estandarizado",
                  f"{DIM[_dim][1].capitalize()} dimension · standardized indicator", "ind", "", "", _src, _k))
PNG_NAME = {s[0]: s[10] for s in SPECS}

# ---------------------------------------------------------------- representative barrios
SMALL = {"DE", "LA", "EL", "LOS", "LAS", "DEL", "Y"}


def _nice(name):
    w = str(name).replace("(COM 5)", "").strip().split()
    return " ".join(x.lower() if (i and x.upper() in SMALL) else x.capitalize() for i, x in enumerate(w))


def barrio_labels(overwrite=False):
    """Point layer with the representative barrios: largest barrio of each UCG, well-known reference barrios
    and the 3 barrios with the highest MVA (D32). Saved as Data_Output/Base_Layer/<City>_BL_NeighbourhoodLabels.gpkg."""
    out = d("Data_Output", "Base_Layer") / f"{CITY}_BL_NeighbourhoodLabels.gpkg"
    if out.exists() and not overwrite:
        return out
    src = QgsVectorLayer(str(d("Data_Output", "Combined") / f"{CITY}_Combined_Vulnerability_Barrios.gpkg"), "b", "ogr")
    feats = list(src.getFeatures())
    pick = {}
    for f in feats:
        u = str(f["ucg"])
        if u in ("NULL", "None") or f["Nombre_Ter"] == "ZONA INDUSTRIAL":
            continue
        if u not in pick or (f["Area_ha"] or 0) > (pick[u]["Area_ha"] or 0):
            pick[u] = f
    chosen = {f.id(): f for f in pick.values()}
    refs = ("CENTRO", "BOCAGRANDE", "CRESPO", "LA BOQUILLA", "GETSEMANI", "PIE DE LA POPA", "EL CABRERO")
    for f in feats:
        if str(f["Nombre_Ter"]).upper() in refs:
            chosen[f.id()] = f
    num = [f for f in feats if isinstance(f["MVA_mean"], float)]
    for f in sorted(num, key=lambda f: -f["MVA_mean"])[:3]:
        chosen[f.id()] = f
    mem = QgsVectorLayer(f"Point?crs={CRS}", out.stem, "memory")
    mem.dataProvider().addAttributes([QgsField("nombre", QVariant.String), QgsField("ucg", QVariant.String)]); mem.updateFields()
    new = []
    for f in chosen.values():
        nf = QgsFeature(mem.fields()); nf.setGeometry(f.geometry().pointOnSurface())
        nf.setAttributes([_nice(f["Nombre_Ter"]), str(f["ucg"])]); new.append(nf)
    mem.dataProvider().addFeatures(new)
    opt = QgsVectorFileWriter.SaveVectorOptions(); opt.driverName = "GPKG"; opt.layerName = out.stem
    for ext in ("", "-wal", "-shm"):
        if os.path.exists(str(out) + ext):
            os.remove(str(out) + ext)
    QgsVectorFileWriter.writeAsVectorFormatV3(mem, str(out), QgsCoordinateTransformContext(), opt)
    log(len(new), "barrio labels:", sorted(f["nombre"] for f in new))
    return out


def _context_layers():
    """District background, urban perimeter line and barrio labels, in a hidden group 'MVA_Mapas_Base'."""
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
            lyr.renderer().setSymbol(QgsFillSymbol.createSimple({"color": fill if fill != "transparent" else "0,0,0,0",
                                                                 "outline_color": stroke, "outline_width": str(width)}))
            PRJ.addMapLayer(lyr, False); grp.addLayer(lyr)
        out[key] = lyr
    lab = next(iter(PRJ.mapLayersByName("Barrios (etiquetas)")), None)
    if lab is not None:
        out["labels"] = lab
        return out
    lab = QgsVectorLayer(str(barrio_labels()), "Barrios (etiquetas)", "ogr")
    lab.setRenderer(QgsNullSymbolRenderer())
    s = QgsPalLayerSettings(); s.fieldName = "nombre"; s.placement = Qgis.LabelPlacement.OverPoint
    tf = QgsTextFormat(); tf.setFont(QFont("Arial")); tf.setSize(6.5); tf.setColor(QColor("#1f1f1f"))
    b = QgsTextBufferSettings(); b.setEnabled(True); b.setSize(0.8); b.setColor(QColor(255, 255, 255, 230)); tf.setBuffer(b)
    s.setFormat(tf); s.priority = 10
    lab.setLabeling(QgsVectorLayerSimpleLabeling(s)); lab.setLabelsEnabled(True)
    PRJ.addMapLayer(lab, False); grp.addLayer(lab)
    out["labels"] = lab
    return out


def _extent(ratio):
    e = QgsRectangle(_context_layers()["perimeter"].extent()); e.grow(1500)
    cx, cy, w, h = e.center().x(), e.center().y(), e.width(), e.height()
    if w / h < ratio:
        w = h * ratio
    else:
        h = w / ratio
    return QgsRectangle(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


def _place(lo, it, x, y, w=None, h=None):
    """Add first, then move/resize (resizing before adding leaves size 0)."""
    lo.addLayoutItem(it)
    it.attemptMove(QgsLayoutPoint(x, y, QgsUnitTypes.LayoutMillimeters))
    if w is not None:
        it.attemptResize(QgsLayoutSize(w, h, QgsUnitTypes.LayoutMillimeters))
    return it


def _label(lo, text, x, y, w, h, size=8, bold=False, color="#222222", italic=False):
    it = QgsLayoutItemLabel(lo); it.setText(text)
    f = QFont("Arial", int(size)); f.setBold(bold); f.setItalic(italic)
    fmt = it.textFormat(); fmt.setFont(f); fmt.setSize(size); fmt.setColor(QColor(color)); it.setTextFormat(fmt)
    it.setHAlign(Qt.AlignLeft); it.setVAlign(Qt.AlignTop)
    return _place(lo, it, x, y, w, h)


def _bilingual(text):
    for es, en in CLASS_EN:
        if text.startswith(es):
            return f"{es} / {en}{text[len(es):]}"
    return text


def make_layout(name, layer_name, t_es, t_en, s_es, s_en, note, x_es, x_en, source, _png):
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
    _label(lo, t_es, MAP_X, 4, 280, 8, 15, True)
    _label(lo, t_en, MAP_X, 11.5, 280, 6, 11, False, "#444444", True)
    _label(lo, f"{s_es} · {s_en} · Distrito de Cartagena de Indias", MAP_X, 18.5, 280, 7, 7.5, False, "#555555")
    m = QgsLayoutItemMap(lo); _place(lo, m, MAP_X, MAP_Y, MAP_W, MAP_H)
    m.setCrs(lyr.crs()); m.setLayers([ctx["labels"], ctx["perimeter"], lyr, ctx["district"]]); m.setKeepLayerSet(True)
    m.setExtent(_extent(MAP_W / MAP_H)); m.setFrameEnabled(True); m.setFrameStrokeColor(QColor("#888888"))
    m.setBackgroundColor(QColor("#dfe9f0"))
    na = QgsLayoutItemPicture(lo); na.setPicturePath(":/images/north_arrows/layout_default_north_arrow.svg")
    na.setLinkedMap(m); na.setNorthMode(QgsLayoutItemPicture.GridNorth)
    _place(lo, na, MAP_X + MAP_W - 16, MAP_Y + 4, 11, 15)
    sb = QgsLayoutItemScaleBar(lo); sb.setLinkedMap(m); sb.setStyle("Single Box")
    sb.setUnits(QgsUnitTypes.DistanceKilometers); sb.setUnitLabel("km"); sb.setNumberOfSegments(3); sb.setNumberOfSegmentsLeft(0)
    sb.setUnitsPerSegment(2.0); sb.setHeight(2.2)
    sb.setBackgroundEnabled(True); sb.setBackgroundColor(QColor(255, 255, 255, 210))
    _place(lo, sb, MAP_X + 3, MAP_Y + MAP_H - 16); sb.update()
    y = MAP_Y
    if "Bivariate" in layer_name:
        pair = layer_name.replace(f"{CITY}_", "").replace("_Bivariate_Hex500m", "")
        _label(lo, "Leyenda / Legend", PANEL_X, y, PANEL_W, 6, 10, True); y += 7
        pic = QgsLayoutItemPicture(lo); pic.setPicturePath(str(d("Data_Output", "Combined") / f"{CITY}_{pair}_Bivariate_Legend.png"))
        _place(lo, pic, PANEL_X, y, 56, 52); y += 54
        _label(lo, "Línea negra: perímetro urbano / Black line: urban perimeter.", PANEL_X, y, PANEL_W, 8, 7); y += 9
    else:
        lg = QgsLayoutItemLegend(lo); lg.setTitle("Leyenda / Legend"); lg.setLinkedMap(m); lg.setAutoUpdateModel(False)
        root = lg.model().rootGroup(); root.clear()
        n1 = root.addLayer(lyr); n1.setUseLayerName(False)
        n1.setName("Vulnerabilidad / Vulnerability" if "Vulnerability" in layer_name else "Valor estandarizado / Standardized value")
        n2 = root.addLayer(ctx["perimeter"]); n2.setUseLayerName(False); n2.setName("Perímetro urbano / Urban perimeter")
        lg.setStyleFont(QgsLegendStyle.Title, QFont("Arial", 10, QFont.Bold))
        lg.setStyleFont(QgsLegendStyle.Subgroup, QFont("Arial", 8, QFont.Bold))
        lg.setStyleFont(QgsLegendStyle.SymbolLabel, QFont("Arial", 8))
        lg.setSymbolWidth(6); lg.setSymbolHeight(4); lg.setResizeToContents(False)
        _place(lo, lg, PANEL_X, y, PANEL_W, 62)
        nodes = lg.model().layerLegendNodes(n1)
        keep = [i for i, nd in enumerate(nodes) if not str(nd.data(Qt.DisplayRole)).startswith(("Band", "Banda"))]
        for i in keep:                       # ES / EN class names (legend only); index = original node index
            QgsMapLayerLegendUtils.setLegendNodeUserLabel(n1, i, _bilingual(str(nodes[i].data(Qt.DisplayRole))))
        QgsMapLayerLegendUtils.setLegendNodeOrder(n1, keep); lg.model().refreshLayerLegend(n1)
        QgsMapLayerLegendUtils.setLegendNodeUserLabel(n2, 0, "Perímetro urbano / Urban perimeter")
        lg.model().refreshLayerLegend(n2); lg.refresh()
        y += 64
    es, en = NOTES[note]
    _label(lo, "Cómo leer el mapa / How to read the map", PANEL_X, y, PANEL_W, 5, 8, True); y += 5
    _label(lo, es + x_es, PANEL_X, y, PANEL_W, 17, 6.5); y += 16
    _label(lo, en + x_en, PANEL_X, y, PANEL_W, 17, 6.5, False, "#444444", True); y += 17
    _label(lo, "Fuentes / Sources", PANEL_X, y, PANEL_W, 5, 8, True); y += 5
    _label(lo, f"{source} {SRC_GEN} Etiquetas: barrios representativos (POT 2026) / Labels: representative barrios.",
           PANEL_X, y, PANEL_W, 20, 6.5)
    _label(lo, METHOD, PANEL_X, 172, PANEL_W, 30, 6, False, "#555555")
    lm.addLayout(lo)
    return lo


def build_all():
    made = [s_[0] for s_ in SPECS if make_layout(*s_)]
    log(len(made), "layouts"); return made


def _export(name, path, fmt, dpi):
    lo = PRJ.layoutManager().layoutByName(name)
    if lo is None:
        return False
    ex = QgsLayoutExporter(lo)
    if fmt == "pdf":
        st = QgsLayoutExporter.PdfExportSettings(); st.dpi = 200; st.rasterizeWholeImage = False
        return ex.exportToPdf(str(path), st) == QgsLayoutExporter.Success
    st = QgsLayoutExporter.ImageExportSettings(); st.dpi = dpi
    return ex.exportToImage(str(path), st) == QgsLayoutExporter.Success


def export_all(first=0, last=None):
    """PDF + PNG (150 dpi) of each layout to MVA_Cartagena2026/Mapas."""
    OUT_PDF.mkdir(parents=True, exist_ok=True)
    return [(n, _export(n, OUT_PDF / f"{n}.pdf", "pdf", 200) and _export(n, OUT_PDF / f"{n}.png", "png", 150))
            for n in [s_[0] for s_ in SPECS][first:last]]


def export_repo_png(dpi=150):
    """PNG of every layout to <repo>/docs/img/<city>/maps, named like the products (map gallery)."""
    out = Path(REPO) / "docs" / "img" / CITY.lower() / "maps"; out.mkdir(parents=True, exist_ok=True)
    return [(f"{CITY}_{PNG_NAME[n]}.png", _export(n, out / f"{CITY}_{PNG_NAME[n]}.png", "png", dpi)) for n in PNG_NAME]
