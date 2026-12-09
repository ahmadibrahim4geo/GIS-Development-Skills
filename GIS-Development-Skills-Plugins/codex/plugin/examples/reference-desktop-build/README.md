# NileDesk GIS Viewer — Reference Desktop Pilot (`P12`)

This directory is the worked **Reference Desktop Pilot (`P12`)** demonstrating the full repository engineering chain for a standalone Windows Arabic/English desktop GIS viewer/editor:

1. **Strategy Gate (`G1`) First:** [`ENGINE_DECISION.md`](ENGINE_DECISION.md) evaluates open-source **Base Applications** (`qgis-qgis`, `openjump-gis-openjump`) before authoring a custom desktop shell, selecting **`fork-extend`** over **`qgis-qgis` (`final-4_2_3`, `GPL-2.0-or-later`)** rather than reinventing a desktop GIS canvas from scratch. Passes `python scripts/check_engine_decision.py --decision examples/reference-desktop-build/ENGINE_DECISION.md --project-root examples/reference-desktop-build`.
2. **Evidence-Backed Spike:** [`SPIKE_REPORT.md`](SPIKE_REPORT.md) records headless `QGIS 4.2.3-Belém do Pará` (`Qt 6.11.1`, `GDAL 3.13.3`, `PROJ 9.8.1`) CRS, GeoPackage, GeoTIFF, and KML readback.
3. **Fork Governance & Rebrand Safety:** [`FORK_CHARTER.md`](FORK_CHARTER.md) (`HIDE` before `REMOVE`, zero core C++ breakage) and [`REBRAND_CHECKLIST.md`](REBRAND_CHECKLIST.md) isolate profiles (`--profiles-path`), attribution notices, and [`MainWindow.xaml`](MainWindow.xaml) UI command wiring (`scripts/gis_ui_command_audit.py`).
4. **Non-Destructive Engine Pilot:** [`pilot_desktop_roundtrip.py`](pilot_desktop_roundtrip.py) ingests points GeoJSON (preserving source immutably), reprojects `EPSG:4326 -> EPSG:32636` into a new output directory (`GPKG`, `GTiff`, `KML` with `StyleMap`/`ExtendedData`), verifies independent readback, and writes a sanitized 7-phase lineage trace validated by `scripts/gis_data_flow_diagnostics.py`.

## Reproduction

```powershell
# T0/T1 Strategy Gate check
python scripts/check_engine_decision.py --decision examples/reference-desktop-build/ENGINE_DECISION.md --project-root examples/reference-desktop-build

# T2 Native QGIS 4.2.3 headless roundtrip pilot (writes to new directory)
"C:\Program Files\QGIS 4.2.3\bin\python-qgis.bat" examples/reference-desktop-build/pilot_desktop_roundtrip.py --input examples/golden-qgis-coordinate-audit/fixtures/points.geojson --output-dir .local-output/pilot-desktop
```

- **Honest Verification Scope:** Headless backend `T2` (`QGIS 4.2.3` + `GDAL` + `PROJ`) and static UI/decision checks (`T0/T1`) are reproducible on hosts with `QGIS 4.2.3`; interactive Qt GUI launch and MSIX clean-machine installer tiers (`T3/T4` for full `NileDeskGIS`) remain **`NOT RUN`** until packaged and tested on target end-user machines.
