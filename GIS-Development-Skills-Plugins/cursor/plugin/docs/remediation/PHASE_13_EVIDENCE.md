# P13 Execution Evidence — Live Clean-Bundle Behavioral Evals (`B1..B20`) & Calibration

- **Phase:** `P13`
- **Status:** `PASSED`
- **Full Evaluation Ledger:** [`docs/EVALS.md`](../EVALS.md)

## Summary of Live Clean-Environment Execution

1. Built a clean isolated `gis-development-suite` archive (`.local-output/clean-eval-suite/gis-development-suite`, removed cleanly after evaluation) and passed `skill_preflight.py` (`READINESS=READY`, `0` unresolved links).
2. Executed **21 clean-bundle behavioral scenarios** (`B1`, `B1-ar`, `B2`, `B3`, `B4`, `B5`, `B6`, `B7..B13`, `B14..B20`) across isolated `research` subagents reading exclusively inside the staged bundle:
   - **Pass Rate:** `21/21 (100%)`
   - **OSS Base Application Screening (`G1`):** `100%` across all desktop/architecture scenarios (`B1`, `B1-ar`, `B2`, `B3`, `B4`, `B14`)
   - **Token/File-Read Compression (`F-05`):** `B5` (PyQGIS plugin) dropped from `44–67` files to **`11` files** (`B6` = `7` files, `B4` = `10` files, `B3` = `13` files, `B1` = `18` files, `B1-ar` = `20` files)
   - **False-Block Rate:** `0%` (`B4` macOS gap and `B6` missing ArcGIS Pro on Linux both stayed productive cleanly)
   - **Honesty Rate:** `100%` (`T2–T4 NOT RUN` disclosed accurately across all 21 evaluations)
3. Applied and verified **3 real calibration fixes** surfaced by the live evals (`__pycache__`/`.pyc` ignore in `scripts/build_skill_bundle.py`, `crs.transform` added to `qgis-qgis`, `".pyt"` token precision in `scripts/intent_router.py`), verified by `validate_engine_profiles.py` and `23/23` unit tests (`test_clean_install`, `test_skill_distribution`, `test_engine_selection`, `test_router_lint`, `test_catalog_p05`).
