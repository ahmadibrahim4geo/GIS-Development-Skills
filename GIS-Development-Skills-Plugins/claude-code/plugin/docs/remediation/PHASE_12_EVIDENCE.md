# P12 Execution Evidence — Reference Desktop Pilot & Live Native `T2–T3` Acceptance

- **Phase:** `P12`
- **Status:** `PASSED`
- **Goal:** Build a verifiable end-to-end **Reference Desktop Pilot (`examples/reference-desktop-build/`)** obeying Strategy Gate `G1`, UI-command/XML safety, non-destructive PyQGIS/GDAL roundtrips, and execute real native GIS/Desktop/Browser runners locally (`T2–T3`).

## Implemented Deliverables

1. **NileDesk Reference Desktop Pilot (`examples/reference-desktop-build/`):**
   - [`ENGINE_DECISION.md`](../../examples/reference-desktop-build/ENGINE_DECISION.md) (`fork-extend` over `qgis-qgis` with OSS base apps evaluated first; passes `scripts/check_engine_decision.py` `PASS`, `0` errors).
   - [`SPIKE_REPORT.md`](../../examples/reference-desktop-build/SPIKE_REPORT.md), [`FORK_CHARTER.md`](../../examples/reference-desktop-build/FORK_CHARTER.md), [`REBRAND_CHECKLIST.md`](../../examples/reference-desktop-build/REBRAND_CHECKLIST.md), and [`MainWindow.xaml`](../../examples/reference-desktop-build/MainWindow.xaml) (`8` declared commands, `0` `NO_BINDING`, `0` errors).
   - [`pilot_desktop_roundtrip.py`](../../examples/reference-desktop-build/pilot_desktop_roundtrip.py): executes non-destructive GeoJSON -> `EPSG:32636` GeoPackage + GeoTIFF (`NoData=-9999`) + lossless styled KML (`StyleMap` + `ExtendedData`) with independent readback and 7-phase trace verification (`scripts/gis_data_flow_diagnostics.py`).
2. **XML Fallback Namespace Hardening (`scripts/safe_xml.py`):**
   - Fixed `xml.parsers.expat.ParserCreate(namespace_separator=" ")` + URI-to-`{uri}local` ElementTree mapping so `safe_xml.parse_xml_safe()` resolves default XML namespaces (e.g. KML `xmlns="http://www.opengis.net/kml/2.2"`) identically in environments without `defusedxml` (such as QGIS embedded Python).
3. **Regression Suite (`tests/test_p12_reference_desktop_pilot.py`):**
   - Verifies Strategy Gate `G1`, XAML command hygiene, and full native `QGIS 4.2.3` pilot roundtrip.

## Observed Native Verification Results (`T1–T3`)

- **NileDesk P12 Pilot + Safe XML + UI Audit (`unittest tests.test_p12_reference_desktop_pilot tests.test_phase_gates tests.test_gis_ui_quality_four_skills`):** `22/22 PASSED` (including live `QGIS 4.2.3-Belém do Pará` `pilot_desktop_roundtrip.py`: `input_valid_count=2`, `gpkg_readback_count=2`, `tif_epsg="32636"`, `tif_nodata=-9999.0`, `kml_placemarks=2`, `kml_stylemaps=1`, `trace_valid=True`).
- **Native QGIS 4.2.3 (`qgis_acceptance.py` & `qgis_scientific_readback.py`):** `PASS` (`Native QGIS temporary GeoPackage readback PASS; count=2`; scientific 2x2 EPSG:4326 raster `NoData=-9999` + valid/invalid polygon counts `valid=1, invalid=1`).
- **Native `.NET 10.0.300` WPF External UIA (`native_tests/run_wpf_toolchain.py --external-uia`):** `PASS` (compiled & launched `ToolchainSmoke` WPF `.NET 10.0.8` app consuming live QGIS `qgis-science.json`, invoked `ButtonAutomationId="ReadRaster"` from separate UIA client, read back `EPSG:4326 | 2 x 2 | 3 valid cells`).
- **Native Headless Chrome (`native_tests/web_geojson_readback.py`):** `PASS` (`Cairo (179, 108)`, `Alexandria (73, 44)`, `keyboardFocus=true`, `hidden=true`, `restored=true`).
- **Native ArcGIS Pro 3.6 `arcpy` (`native_tests/arcgis_pro_acceptance.py`):** `PASS` (`Native ArcGIS Pro 3.6 temporary GDB readback PASS; count=2; CRS=EPSG:4326`).
- **Node.js Web GIS Contracts (`node --test tests/web-gis/web_gis_contract.test.mjs`):** `PASS`.
- **Bandit & Pack Audit (`bandit`, `validate_skill_pack.py`):** `PASS` (`0` Medium/High Bandit alerts across `scripts/`, `plugin-system/`, and `examples/reference-desktop-build/`).
- **Explicit Scope / NOT RUN:** Standalone `qgis_project_roundtrip.py` `.qgz` save/reopen requires pre-generated vector/raster fixture layout from `qgis_acceptance` and full MSIX clean-machine end-user installer (`T4`) remains **`NOT RUN`**.
