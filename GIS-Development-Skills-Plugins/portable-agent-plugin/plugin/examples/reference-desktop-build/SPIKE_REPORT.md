# Strategy Proof-of-Concept Spike Report (`SPIKE_REPORT`) — NileDesk GIS Pilot (`P12`)

- **Spike ID:** `SPK-20261209-NILEDESK-T2`
- **Decision Ref:** `DEC-20261209-NILEDESK-PILOT`
- **Scope & Question Tested:** Verify real headless `QGIS 4.2.3` (`PyQGIS` + `GDAL` + `PROJ`) CRS reprojection (`EPSG:4326 -> EPSG:32636`), GeoPackage write/readback, GeoTIFF `NoData=-9999` persistence, and lossless KML `<StyleMap>` export prior to packaging.
- **Target Host / Versions Pinned:** `QGIS 4.2.3-Belém do Pará` (`Qt 6.11.1`, `Python 3.12.14`, `GDAL 3.13.3`, `PROJ 9.8.1`, `GEOS 3.15.0` on Windows 11 x64).
- **Fixture & Oracle:** [`examples/golden-qgis-coordinate-audit/fixtures/points.geojson`](../golden-qgis-coordinate-audit/fixtures/points.geojson) (`2` valid Egypt WGS84 points filtered out of `5` raw features) -> projected `GPKG` (`EPSG:32636`), `GTiff` (`NoData=-9999`), and `KML`, verified via independent readback + `gis_data_flow_diagnostics.py`.
- **Observed Tier:** `T2` (native headless `python-qgis.bat`); full MSIX desktop shell UI `T3/T4` explicitly `NOT RUN`.
- **Correctness Verified:** Original input unmodified; CRS authority `EPSG:32636`, GeoTIFF `NoData=-9999`, and KML `StyleMap` + `ExtendedData` verified on readback.
- **Verdict:** `PASSED`
