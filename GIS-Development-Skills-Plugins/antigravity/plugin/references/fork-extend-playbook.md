# Fork-Extend Engineering Playbook (`fork-extend`)

Operational guide for customizing and branding an audited open-source GIS/3D **Base Application** (`qgis-qgis`, `openjump-gis-openjump`, `cloudcompare-cloudcompare`, `osgeo-grass`, `saga-gis-saga-gis`, `kde-marble`, `freecad-freecad`) rather than rebuilding an application shell and map engine from scratch.

See [source-fork-and-ui-reuse.md](source-fork-and-ui-reuse.md), [Build Strategy Rubric](build-strategy-rubric.md), [SOURCE_FORK_FEATURE_INVENTORY.md](../templates/SOURCE_FORK_FEATURE_INVENTORY.md), [FORK_CHARTER.template.md](../templates/FORK_CHARTER.template.md), and [REBRAND_CHECKLIST.template.md](../templates/REBRAND_CHECKLIST.template.md).

## Mandatory Pre-Fork Gate (`P04` + `P05` + `P06`)

1. Confirm `license_spdx` and `fork_license_effect` in [`project-catalog.json`](project-catalog.json) match the user's distribution model (`strong-copyleft-derivative-must-be-gpl`, `weak-copyleft-dynamic-or-lgpl`, or `permissive-keep-notice`). Stop if commercial-closed redistribution is incompatible without an isolated IPC worker boundary.
2. Complete `FORK_CHARTER.md` pinning the exact upstream release tag / commit SHA, sync policy, protected subsystems, and exit plan.
3. Build and run the unmodified upstream baseline (or verified official installer baseline) BEFORE stripping any UI panels or commands (`Step 1 Baseline`). Record exact toolchain versions (`CMake`, `Qt`, `GDAL`, `PROJ`, compiler).

## UI Simplification Order (`HIDE -> DISABLE -> DEFER -> REMOVE`)

Apply cleanup strictly in reversible tiers (`qgis_ui_cleanup` / Qt `.ui` inventory via `scripts/inventory_ui_actions.py`):
1. **Preferences / Customization Profiles (`KEEP` / `HIDE` via config):** Hide extraneous toolbars/menus via host customization profiles (`QGISCustomization.ini`) or workspace presets with zero C++/source patch debt first.
2. **Menu & Dock Suppression (`DISABLE`):** Suppress unwanted UI actions in startup plugin/shell configuration without deleting underlying `QUndoStack`, Processing providers, or CRS dialogs.
3. **Component Extraction / Deferred Pruning (`DEFER` / `REPLACE`):** Only remove source UI classes (`REMOVE`) after command auditing (`scripts/gis_ui_command_audit.py`) proves no hidden slot, shortcut, Processing algorithm, or project-load hook depends on them.
4. **Never Break the 16 Protected Invariants:** CRS transforms, `QUndoStack`, project save/open/recovery, vector/raster providers, layer selection, geometry validity/snapping, expression engine, Processing, task threading, symbology, print layout export, Arabic UTF-8 BiDi, plugin host ABI, error diagnostics, path sanitization, and user profile isolation.

## Verification Requirements Before Release (`T0–T4`)

- Static link & Qt UI action inventory (`T0/T1`): `scripts/inventory_ui_actions.py` + `scripts/gis_ui_command_audit.py`.
- Rebrand integrity (`REBRAND_CHECKLIST.md`): verify copyright notices retained, clean config/profile separation, zero leftover upstream trademarks on icons/splash/installer IDs while keeping required SPDX attribution.
- Native headless & GUI roundtrip (`T2–T4` on target host): baseline smoke test, custom UI mode launch, sample GeoPackage + GeoTIFF + KML load/save/reopen, and clean uninstall check (`NOT RUN` when host toolchain unavailable).
