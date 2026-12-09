# Desktop GIS Application Build Playbook (`P08`)

Detailed UI shell, docking, WebView2/CesiumJS, GDAL/PROJ packaging, and readback guidance extracted from `gis-desktop-application-development` for progressive disclosure (`F-05`, `F-06`). Always satisfy Strategy Gate `G1` (`ENGINE_DECISION.md` + `SPIKE_REPORT.md`) before starting implementation.

## 1. Choosing Approved Architecture Shell (After `G1`)

- **Fork-Extend First (when OSS Base App fits):** Prefer configuring/customizing [`QGIS`](../skills/qgis-engine-integration/SKILL.md) or another audited OSS Base Application (`openjump`, `cloudcompare`, `grass`, `marble`) via [fork-extend-playbook.md](fork-extend-playbook.md) before hand-coding a bespoke desktop shell.
- **Qt 6 C++ / PySide6 Custom Shell:** Pair Qt6 Widgets/`QMainWindow` with permissively licensed dynamic libs (`Qt-Advanced-Docking-System` `LGPL-2.1`, `SARibbon` `MIT`), `GDAL`/`PROJ` compute worker, and optional `Cesium Native` or `QWebEngineView` (`MapLibre` / `CesiumJS`). Keep long-running raster/vector ops off the GUI thread via `QThreadPool` + explicit `CancellationToken`.
- **.NET WPF (Windows Enterprise):** Pair `.NET 8/10` WPF (`Fluent.Ribbon` `MIT` + `AvalonDock` `Ms-PL`) with an isolated `WebView2` (`MapLibre`/`CesiumJS`) or `Mapsui` (`MIT`) viewport and an out-of-process `GDAL`/`PyQGIS` IPC worker (`worker-service`). Validate host `.NET` toolchain locally via `native_tests/run_wpf_toolchain.py`.

## 2. Core Functional Invariants Across Desktop Builds

1. **Separated Concerns (`UI != Renderer != Compute Engine`):** UI ribbons/buttons emit typed commands (`ICommandRegistry`); map viewports handle 2D projected (`OpenLayers`/`Mapsui`/`Qt`) and 3D ellipsoid (`CesiumJS`/`Cesium Native`) views independently without corrupting coordinates (`render.2d.projected != render.globe.ellipsoid`).
2. **Thread Affinity & Recovery:** Dispatch spatial I/O, reprojection, and indexing to background workers with cancellation, progress signals, and crash-safe project autosave (`Atomic Write` to temp file + rename).
3. **KML/KMZ & Geodata Fidelity:** Route imported `KML`/`KMZ` through [`kml-kmz-engineering`](../skills/kml-kmz-engineering/SKILL.md), preserving `StyleMap`, folder trees, `gx` extensions, and ZIP assets (`google-earth-pro-engineering.md`, `historical-imagery-timeline.md`, `blue-marble-global-mapper.md`, `earth-view-architecture.md`).
4. **Arabic RTL / BiDi & Source Hygiene:** Support RTL/LTR mirror layouts cleanly ([`gis-internationalization-arabic`](../skills/gis-internationalization-arabic/SKILL.md)), validate `.ui`/`.xaml` actions via `scripts/inventory_ui_actions.py`, and keep `PROJ_DATA`/`GDAL_DATA` paths portable without mixing conflicting Conda/OSGeo4W/PyPI DLLs.

## 3. Native & Offline Verification Tiers

- `T0/T1`: `scripts/inventory_ui_actions.py`, `scripts/gis_ui_command_audit.py`, `scripts/gis_data_flow_diagnostics.py`, headless serialization roundtrips.
- `T2`: Real `qgis_process` / `python-qgis` headless CRS/raster/project persistence (`native_tests/qgis_project_roundtrip.py`), `.NET dotnet build` (`native_tests/run_wpf_toolchain.py`).
- `T3/T4`: Interactive desktop UI Automation (`FlaUI`), clean-machine MSI/MSIX launch, `WebView2` render inspection (`native_tests/web_geojson_readback.py`). Always report unexecuted tiers **`NOT RUN`**.
