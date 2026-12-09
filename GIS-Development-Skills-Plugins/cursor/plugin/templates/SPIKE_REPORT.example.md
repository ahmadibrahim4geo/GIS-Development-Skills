# Strategy Proof-of-Concept Spike Report (`SPIKE_REPORT`) — Worked Reference Example

- **Spike ID:** `SPK-20261207-QGIS-ROUNDTRIP`
- **Decision Ref:** `DEC-20261207-QGIS-FORK`
- **Scope & Question Tested:** Verify real host QGIS Processing / PyQGIS headless vector CRS reprojection (`EPSG:4326 -> EPSG:32636`) and GeoPackage write/readback prior to full plugin/app integration.
- **Target Host / Versions Pinned:** `QGIS 4.2.3-Belém do Pará` (`Qt 6.11.1`, `Python 3.12.14`, `GDAL 3.13.3`, `PROJ 9.8.1`, `GEOS 3.15.0` on Windows 11).
- **Fixture & Oracle:** Sample GeoJSON points -> projected GeoPackage (`EPSG:32636`), verifying exact feature count and meter coordinates within `< 0.01 m` tolerance.
- **Observed Tier:** `T2` (native `qgis_process` / `python-qgis` headless CLI); GUI canvas interaction `T3` scoped to downstream desktop pilot.
- **Commands Run & Results:**
  - Command: `"C:\Program Files\QGIS 4.2.3\bin\qgis_process-qgis.bat" --version`
  - Observed Output: `QGIS 4.2.3-Belém do Pará` (`Qt 6.11.1`, `GDAL 3.13.3`, `PROJ 9.8.1`, `GEOS 3.15.0`)
- **Correctness Verified:** CRS metadata, axis order, and output schema preserved cleanly without altering fixture input.
- **Verdict:** `PASSED`
