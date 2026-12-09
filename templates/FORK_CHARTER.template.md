# Open-Source Fork Charter (`FORK_CHARTER`)

> Authoritative scoping contract for any `fork-extend` application project ([fork-extend-playbook.md](../references/fork-extend-playbook.md)).

- **Fork Project Name:** `<App Name>`
- **Upstream Base Application:** `<project_id & official Git repo URL>`
- **Pinned Upstream Version / Tag / Commit SHA:** `<e.g. final-3_40_1 / commit 40-char SHA>`
- **Upstream License (`SPDX`) & Derivative License:** `<e.g. GPL-2.0-or-later -> GPL-2.0-or-later>`
- **Why `fork-extend` Beat `extend-host` and `build-new`:** `<Reference ENGINE_DECISION.md>`

## 1. Customization Strategy (`Minimal Diff Budget`)
- **Profile / Config Layer First (`HIDE`):** `<QGISCustomization.ini / startup settings>`
- **Plugin / Extension Additions (`KEEP` / Extend):** `<custom tools kept isolated outside core C++ tree where possible>`
- **Targeted Core Patches (Only Where Config Cannot Solve):** `<list exact patches & upstream maintenance rationale>`

## 2. Protected Backend Invariants Checklist
- [ ] CRS / Datum / Ellipsoid transformations verified unmodified
- [ ] Undo/Redo stack (`QUndoStack`) & edit rollback preserved
- [ ] Save / Load / Autosave / Project recovery intact (`GPKG`/`GeoTIFF`/`KML` roundtrip)
- [ ] Vector & raster providers + geometry validity intact

## 3. Upstream Sync & Exit Plan
- **Upstream Rebasing Cadence:** `<Quarterly / LTS minor upgrades only>`
- **Build & Verification Evidence Gate:** Baseline build (`T2`) -> UI customization verification (`T3`) -> Packaging/Rebrand check (`REBRAND_CHECKLIST.md`).
