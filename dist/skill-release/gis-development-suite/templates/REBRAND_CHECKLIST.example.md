# Fork Rebrand & Attribution Compliance Checklist (`REBRAND_CHECKLIST`) — Worked Reference Example

- **Target Derivative:** `NileDesk GIS Viewer` (from `qgis-qgis`, `GPL-2.0-or-later`)
- [x] **Application Identity Separated:** Config/profile isolated via `--profiles-path %APPDATA%\NileDeskGIS\profiles` and distinct MSI UpgradeCode (`does not clobber upstream QGIS 4.2.3 profile`).
- [x] **Original Icons & Splash Artwork:** Original MIT/SVG splash & toolbar icon set staged (`visual-asset-discovery-integration`), zero Esri/Google/QGIS trademarks reused as own product mark.
- [x] **Copyright & License Attribution Preserved:** `COPYING` (`GPL-2.0-or-later`), `AUTHORS`, `THIRD_PARTY_NOTICES.txt` (`GDAL`, `PROJ`, `GEOS`, `Qt6`) included at install root and accessible via **Help -> About & Open-Source Licenses**.
- [x] **No Residual Broken Strings or Dead Commands:** Static XML/QAction inventory clean via `scripts/inventory_ui_actions.py`; disabled developer panels cleanly suppressed in INI customization without orphaned shortcut triggers.
- [ ] **Runtime & Clean-Machine Smoke Test (`T3/T4`):** `NOT RUN` (packager MSI/MSIX build not run offline in workspace; native `qgis_process` backend verified `T2`).
