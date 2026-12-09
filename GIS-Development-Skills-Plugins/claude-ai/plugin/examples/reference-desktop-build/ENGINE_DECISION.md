# Engine Decision Gate (`ENGINE_DECISION`) — NileDesk GIS Pilot (`P12`)

```json
{
  "schema_version": "1.0",
  "decision_id": "DEC-20261209-NILEDESK-PILOT",
  "goal": "Deliver an offline Windows open-source desktop GIS viewer/editor for KML, GeoPackage, and GeoTIFF with Arabic RTL UI and verified CRS readback.",
  "strategy": "fork-extend",
  "selected_candidates": [
    {
      "project_id": "qgis-qgis",
      "role": "base-application",
      "license_spdx": "GPL-2.0-or-later",
      "weighted_score": 89.2,
      "critical_features_supported": [
        "io.vector.gpkg.roundtrip.zm",
        "io.raster.window",
        "crs.transform",
        "render.2d.projected",
        "ui.rtl"
      ],
      "critical_features_missing": []
    }
  ],
  "rejected_alternatives": [
    {
      "project_id": "osgeo-gdal",
      "reason": "Library-only core without interactive Qt GUI canvas, print layouts, or layer tree; requires building an entire desktop shell from scratch."
    },
    {
      "project_id": "maplibre-maplibre-gl-js",
      "reason": "Web Mercator browser renderer; lacks arbitrary projected desktop CRS editing and offline native Qt UI."
    }
  ],
  "single_candidate_rationale": null,
  "critical_features": [
    "io.vector.gpkg.roundtrip.zm",
    "io.raster.window",
    "crs.transform",
    "render.2d.projected",
    "ui.rtl"
  ],
  "base_apps_considered": {
    "checked_candidates": ["qgis-qgis", "openjump-gis-openjump", "osgeo-grass"],
    "why_base_app_selected_or_unsuitable": "Selected qgis-qgis via fork-extend (profile INI customization + Python processing plugin) to preserve PROJ 9.8.1, GDAL 3.13.3, GeoPackage, GeoTIFF, and native Arabic Qt RTL without reimplementing a desktop shell."
  },
  "license_compatibility": {
    "policy": "gpl-ok",
    "compatible": true,
    "boundary": "source-fork-copyleft",
    "notes": "Derivative distributed under GPL-2.0-or-later preserving upstream QGIS copyright and third-party notices."
  },
  "spike_report": {
    "status": "PASSED",
    "report_ref": "SPIKE_REPORT.md",
    "observed_tier": "T2"
  }
}
```
