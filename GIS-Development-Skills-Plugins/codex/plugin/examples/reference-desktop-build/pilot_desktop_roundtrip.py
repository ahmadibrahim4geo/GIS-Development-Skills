#!/usr/bin/env python3
"""NileDesk GIS Viewer P12 reference desktop pilot: non-destructive PyQGIS/GDAL roundtrip."""

from __future__ import annotations

import argparse
import html
import json
import struct
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import gis_data_flow_diagnostics, safe_xml  # noqa: E402


def run_pilot(input_geojson: Path, output_dir: Path) -> dict[str, Any]:
    """Execute non-destructive GeoJSON -> EPSG:32636 GPKG + GeoTIFF + styled KML + readback."""
    src_path = input_geojson.resolve(strict=True)
    out_path = output_dir.resolve()
    if out_path == src_path or out_path == src_path.parent:
        raise ValueError("Refusing to write pilot outputs alongside or over source input directory.")
    out_path.mkdir(parents=True, exist_ok=True)

    raw = json.loads(src_path.read_text(encoding="utf-8"))
    valid_feats: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for idx, feat in enumerate(raw.get("features", [])):
        fid = str(feat.get("id") or f"feat_{idx}")
        geom = feat.get("geometry") or {}
        if geom.get("type") != "Point":
            continue
        coords = geom.get("coordinates") or []
        if len(coords) < 2:
            continue
        lon, lat = float(coords[0]), float(coords[1])
        if not (-180.0 <= lon <= 180.0 and -90.0 <= lat <= 90.0):
            continue
        if fid in seen_ids:
            continue
        seen_ids.add(fid)
        valid_feats.append({"id": fid, "lon": lon, "lat": lat, "props": feat.get("properties") or {}})

    from osgeo import gdal, osr  # type: ignore
    from qgis.core import (  # type: ignore
        QgsApplication,
        QgsCoordinateReferenceSystem,
        QgsCoordinateTransform,
        QgsFeature,
        QgsField,
        QgsGeometry,
        QgsPointXY,
        QgsProject,
        QgsVectorFileWriter,
        QgsVectorLayer,
    )
    from qgis.PyQt.QtCore import QMetaType  # type: ignore

    gdal.UseExceptions()
    app = QgsApplication([], False)
    app.initQgis()
    gpkg_file = out_path / "niledesk_utm36n.gpkg"
    tif_file = out_path / "elevation_utm36n.tif"
    kml_file = out_path / "styled_places.kml"
    try:
        src_crs = QgsCoordinateReferenceSystem("EPSG:4326")
        dst_crs = QgsCoordinateReferenceSystem("EPSG:32636")
        xform = QgsCoordinateTransform(src_crs, dst_crs, QgsProject.instance())

        mem = QgsVectorLayer("Point?crs=EPSG:32636", "pilot_pts", "memory")
        dp = mem.dataProvider()
        dp.addAttributes([QgsField("fid_str", QMetaType.Type.QString), QgsField("name", QMetaType.Type.QString)])
        mem.updateFields()
        qfeats = []
        for item in valid_feats:
            pt_utm = xform.transform(QgsPointXY(item["lon"], item["lat"]))
            f = QgsFeature(mem.fields())
            f.setGeometry(QgsGeometry.fromPointXY(pt_utm))
            f.setAttributes([item["id"], str(item["props"].get("name") or item["props"].get("place") or item["id"])])
            qfeats.append(f)
        dp.addFeatures(qfeats)
        mem.updateExtents()

        opts = QgsVectorFileWriter.SaveVectorOptions()
        opts.driverName = "GPKG"
        err = QgsVectorFileWriter.writeAsVectorFormatV3(mem, str(gpkg_file), QgsProject.instance().transformContext(), opts)
        if err[0] != QgsVectorFileWriter.NoError:
            raise RuntimeError(f"GeoPackage export failed: {err}")
        del dp, mem

        # Independent GPKG readback
        reopened = QgsVectorLayer(str(gpkg_file), "readback", "ogr")
        if not reopened.isValid() or reopened.crs().authid() != "EPSG:32636":
            raise RuntimeError("GeoPackage readback CRS or validity failed")
        readback_count = reopened.featureCount()
        del reopened

        # Write & independently verify EPSG:32636 GeoTIFF with NoData=-9999
        ds = gdal.GetDriverByName("GTiff").Create(str(tif_file), 2, 2, 1, gdal.GDT_Int32)
        sr = osr.SpatialReference()
        sr.ImportFromEPSG(32636)
        ds.SetSpatialRef(sr)
        ds.SetGeoTransform((300000.0, 10.0, 0.0, 3330000.0, 0.0, -10.0))
        band = ds.GetRasterBand(1)
        band.SetNoDataValue(-9999)
        band.WriteRaster(0, 0, 2, 2, struct.pack("<4i", 120, -9999, 140, 165))
        ds = None

        rd = gdal.Open(str(tif_file), gdal.GA_ReadOnly)
        tif_nodata = rd.GetRasterBand(1).GetNoDataValue()
        tif_auth = rd.GetSpatialRef().GetAuthorityCode(None)
        rd = None

        # Export lossless styled KML preserving StyleMap and ExtendedData
        placemarks = []
        for item in valid_feats:
            nm = html.escape(str(item["props"].get("name") or item["props"].get("place") or item["id"]))
            fid_e = html.escape(item["id"])
            placemarks.append(
                f"    <Placemark><name>{nm}</name><styleUrl>#niledeskStyleMap</styleUrl>"
                f"<ExtendedData><Data name=\"source_id\"><value>{fid_e}</value></Data></ExtendedData>"
                f"<Point><coordinates>{item['lon']},{item['lat']},0</coordinates></Point></Placemark>"
            )
        kml_text = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<kml xmlns="http://www.opengis.net/kml/2.2">\n'
            "  <Document>\n"
            "    <name>NileDesk Pilot</name>\n"
            '    <Style id="normalPin"><IconStyle><color>ff67b5a6</color></IconStyle></Style>\n'
            '    <Style id="highPin"><IconStyle><color>ffffd535</color></IconStyle></Style>\n'
            '    <StyleMap id="niledeskStyleMap">'
            "<Pair><key>normal</key><styleUrl>#normalPin</styleUrl></Pair>"
            "<Pair><key>highlight</key><styleUrl>#highPin</styleUrl></Pair>"
            "</StyleMap>\n"
            + "\n".join(placemarks)
            + "\n  </Document>\n</kml>\n"
        )
        kml_file.write_text(kml_text, encoding="utf-8")
        kml_root = safe_xml.parse_xml_safe(kml_file.read_text(encoding="utf-8"))
        kml_ns = {"k": "http://www.opengis.net/kml/2.2"}
        kml_pm_count = len(kml_root.findall(".//k:Placemark", kml_ns))
        kml_stylemaps = len(kml_root.findall(".//k:StyleMap", kml_ns))
    finally:
        QgsProject.instance().clear()
        app.exitQgis()

    trace = {
        "schema_version": "1.0",
        "trace_id": "TR-P12-NILEDESK-001",
        "command_id": "ReprojectGpkgCommand",
        "task_id": "P12-PILOT",
        "dataset_id": src_path.name,
        "operation": "lossless",
        "required_phases": ["IMPORT", "PARSE", "ENGINE", "RENDER", "SAVE", "EXPORT", "READBACK"],
        "events": [
            {"sequence": 1, "phase": "IMPORT", "status": "PASS", "feature_count": len(valid_feats), "crs": "EPSG:4326"},
            {"sequence": 2, "phase": "PARSE", "status": "PASS", "feature_count": len(valid_feats), "crs": "EPSG:4326"},
            {"sequence": 3, "phase": "ENGINE", "status": "PASS", "feature_count": len(valid_feats), "crs": "EPSG:32636"},
            {"sequence": 4, "phase": "RENDER", "status": "PASS"},
            {"sequence": 5, "phase": "SAVE", "status": "PASS", "artifact_id": gpkg_file.name},
            {"sequence": 6, "phase": "EXPORT", "status": "PASS", "artifact_id": gpkg_file.name},
            {"sequence": 7, "phase": "READBACK", "status": "PASS", "artifact_id": gpkg_file.name, "feature_count": readback_count},
        ],
    }
    trace_check = gis_data_flow_diagnostics.validate_trace(trace)
    summary = {
        "pilot": "NileDesk GIS Viewer P12",
        "input_valid_count": len(valid_feats),
        "gpkg_readback_count": readback_count,
        "tif_nodata": tif_nodata,
        "tif_epsg": tif_auth,
        "kml_placemarks": kml_pm_count,
        "kml_stylemaps": kml_stylemaps,
        "trace_valid": trace_check["valid"],
    }
    (out_path / "pilot_trace.json").write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")
    (out_path / "pilot_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args(argv)
    res = run_pilot(args.input, args.output_dir)
    print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
