# Open-Source Fork Charter (`FORK_CHARTER`) — Worked Reference Example

- **Fork Project Name:** `NileDesk GIS Viewer`
- **Upstream Base Application:** `qgis-qgis` (`https://github.com/qgis/QGIS`)
- **Pinned Upstream Version / Tag / Commit SHA:** `final-4_2_3` (`pinned before fork checkout; local runtime observed 4.2.3`)
- **Upstream License (`SPDX`) & Derivative License:** `GPL-2.0-or-later` -> `GPL-2.0-or-later`
- **Why `fork-extend` Beat `extend-host` and `build-new`:** User requested a standalone, simplified offline Windows installer for Arabic RTL KML/GeoPackage/GeoTIFF editing without writing a custom GDAL/Qt map canvas (`DEC-20261207-QGIS-FORK`).

## 1. Customization Strategy (`Minimal Diff Budget`)
- **Profile / Config Layer First (`HIDE`):** Apply `QGISCustomization3.ini` and default profile preset hiding advanced GRASS/Mesh/3D developer menus while keeping Layer Panel, Vector/Raster Open, CRS Selector, Measure, and KML/GPKG Export active.
- **Plugin / Extension Additions (`KEEP` / Extend):** Bundle custom Arabic Field QC plugin under `plugins/niledesk_qc/` without modifying QGIS core source C++ libraries.
- **Targeted Core Patches (Only Where Config Cannot Solve):** Window branding icon/about resource wrapper only (0 changes to `src/core/`).

## 2. Protected Backend Invariants Checklist
- [x] CRS / Datum / Ellipsoid transformations preserved (`PROJ 9.8.1`)
- [x] Undo/Redo stack (`QUndoStack`) preserved cleanly (zero action deletion)
- [x] Save / Load / Project recovery preserved (verified readback on `.qgz`/`.gpkg` plan)
- [x] Vector & raster providers + geometry validity intact (`GDAL 3.13.3`)

## 3. Upstream Sync & Exit Plan
- **Upstream Rebasing Cadence:** Pin to QGIS LTS minor tags (`4.x`), keeping customizations strictly external via profile + plugin so upstream rebase touches `< 5` branding/packaging files.
- **Build & Verification Evidence Gate:** Baseline `qgis_process` check (`T2`) -> Profile GUI launch (`T3`) -> Rebrand compliance (`REBRAND_CHECKLIST.example.md`).
