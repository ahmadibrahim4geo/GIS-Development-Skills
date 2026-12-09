# Fork Rebrand & Attribution Compliance Checklist (`REBRAND_CHECKLIST`)

Mandatory verification before distributing any customized OSS Base Application (`fork-extend`).

- [ ] **Application Identity Separated:** Custom executable name, Windows AppUserModelID / macOS Bundle ID / Linux `.desktop` ID, installer GUID, and user profile settings directory (`~/.config/<BrandApp>`) do not collide with or overwrite upstream installations (`e.g. ~/.local/share/QGIS`).
- [ ] **Original Icons & Splash Artwork:** Replace upstream product logos/trademarks with original or permissively licensed artwork while updating `<file>` resources cleanly; never reuse proprietary vendor icons (`ArcGIS`, `Google Earth`).
- [ ] **Copyright & License Attribution Preserved:** Retain all original upstream `LICENSE`/`COPYING` files, SPDX headers, third-party `NOTICE` attributions (`GDAL`, `PROJ`, `Qt`, `PDAL`, `Clipper2`), and source-offer link (for `GPL`/`LGPL` components) visibly in About dialog + distribution root.
- [ ] **No Residual Broken Strings or Dead Commands:** Run `scripts/gis_ui_command_audit.py` and UI string sweep across EN/AR UI to confirm every visible menu item maps to a live handler and no broken upstream brand references remain in error dialogs or help links.
- [ ] **Runtime & Clean-Machine Smoke Test (`T3/T4`):** Confirm app launches in clean user account, opens sample `.gpkg` / `.tif` / `.kml`, saves and re-reads project cleanly, and uninstalls without leaving registry/profile corruption (`NOT RUN` if native packaging unavailable).
