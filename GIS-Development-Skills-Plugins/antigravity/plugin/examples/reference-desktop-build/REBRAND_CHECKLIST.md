# Fork Rebrand & Attribution Compliance Checklist (`REBRAND_CHECKLIST`) — NileDesk GIS Pilot (`P12`)

- **Target Derivative:** `NileDesk GIS Viewer` (over `qgis-qgis`, `GPL-2.0-or-later`)
- [x] **Profile & Config Isolation:** Uses dedicated `--profiles-path` directory without overwriting system QGIS profiles.
- [x] **Attribution & Copyleft Compliance:** Preserves `COPYING` (`GPL-2.0-or-later`), `AUTHORS`, and `THIRD_PARTY_NOTICES.txt` (`GDAL`, `PROJ`, `GEOS`, `Qt6`).
- [x] **Declarative UI Command Hygiene:** [`MainWindow.xaml`](MainWindow.xaml) defines wired commands (`OpenGeoJsonCommand`, `ReprojectGpkgCommand`, `ExportKmlCommand`, `InspectRasterCommand`) with zero dead buttons.
- [ ] **End-User MSIX Clean-Machine Install (`T4`):** `NOT RUN` in sandbox (backend `T2` executed against `QGIS 4.2.3`).
