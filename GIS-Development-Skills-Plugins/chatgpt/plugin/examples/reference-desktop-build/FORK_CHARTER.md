# Open-Source Fork Charter (`FORK_CHARTER`) — NileDesk GIS Viewer (`P12`)

- **Fork Project Name:** `NileDesk GIS Viewer`
- **Upstream Base Application:** `qgis-qgis` (`https://github.com/qgis/QGIS`, tag `final-4_2_3`)
- **Upstream License (`SPDX`) -> Derivative License:** `GPL-2.0-or-later` -> `GPL-2.0-or-later`
- **Strategy Rationale:** `fork-extend` preserves battle-tested `GDAL 3.13.3` / `PROJ 9.8.1` / `GEOS 3.15.0` providers and Qt6 Arabic RTL layout while customizing only menus, toolbar profiles, and field QC workflows.

## 1. Customization Strategy (`HIDE` Before `REMOVE`)

- **Profile / Config Layer First (`HIDE`):** Strip advanced developer panels via `QGISCustomization3.ini` and scoped user profiles; retain Layers Panel, Data Source Manager, CRS Selector, Measure, and KML/GPKG roundtrip tools.
- **Extension Layer (`KEEP` + Extend):** Package custom workflows in `pilot_desktop_roundtrip.py` / Processing plugin rather than mutating QGIS C++ core libraries (`0` patches to `src/core/`).

## 2. Protected Backend Invariants

- [x] CRS / Datum transformations preserved (`PROJ 9.8.1`)
- [x] Non-destructive writes to new output paths only
- [x] Independent GPKG / GTiff / KML readback verified (`pilot_desktop_roundtrip.py`)
- [x] Command UI bindings statically inventoried (`MainWindow.xaml`)
