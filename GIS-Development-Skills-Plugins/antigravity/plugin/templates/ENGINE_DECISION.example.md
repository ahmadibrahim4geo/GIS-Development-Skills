# Engine Decision Gate (`ENGINE_DECISION`) — Worked Reference Example

```json
{
  "schema_version": "1.0",
  "decision_id": "DEC-20261207-QGIS-FORK",
  "goal": "Deliver an offline Windows open-source desktop GIS viewer/editor for KML, Shapefile, GeoPackage, and GeoTIFF with Arabic RTL UI.",
  "strategy": "fork-extend",
  "selected_candidates": [
    {
      "project_id": "qgis-qgis",
      "role": "base-application",
      "license_spdx": "GPL-2.0-or-later",
      "weighted_score": 88.5,
      "critical_features_supported": [
        "io.vector.kml.kmz",
        "io.vector.gpkg.roundtrip.zm",
        "io.raster.geotiff",
        "render.2d.projected",
        "crs.transform",
        "ui.qt.rtl"
      ],
      "critical_features_missing": []
    }
  ],
  "rejected_alternatives": [
    {
      "project_id": "maplibre-maplibre-gl-js",
      "reason": "Missing arbitrary projected CRS 2D editing and native KMZ StyleMap roundtrip fidelity."
    },
    {
      "project_id": "osgeo-gdal",
      "reason": "Compute/IO library only; lacks interactive Qt desktop GUI shell without authoring full UI from scratch."
    }
  ],
  "single_candidate_rationale": null,
  "critical_features": [
    "io.vector.kml.kmz",
    "io.vector.gpkg.roundtrip.zm",
    "io.raster.geotiff",
    "render.2d.projected",
    "crs.transform",
    "ui.qt.rtl"
  ],
  "base_apps_considered": {
    "checked_candidates": ["qgis-qgis", "openjump-gis-openjump"],
    "why_base_app_selected_or_unsuitable": "Selected qgis-qgis base application for native Qt6/Qt5 RTL UI stripping via UI customization profiles and full GDAL/PROJ/KML support under GPL-2.0-or-later compliance."
  },
  "license_compatibility": {
    "policy": "gpl-ok",
    "compatible": true,
    "boundary": "source-fork-copyleft",
    "notes": "Complete desktop derivative licensed GPL-2.0-or-later with original copyright notices retained."
  },
  "spike_report": {
    "status": "PASSED",
    "report_ref": "templates/SPIKE_REPORT.example.md",
    "observed_tier": "T2"
  }
}
```
