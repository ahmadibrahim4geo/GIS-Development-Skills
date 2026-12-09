# P05 Execution Evidence — Unified Catalog Schema, Upstream Backfill & Point-Cloud Metadata

- **Phase:** `P05`
- **Status:** `PASSED`
- **Related Findings Resolved / Remediated:** `F-04` (catalog schema missing structured app/fork/license/build/capability metadata), `F-21` (`pdal-pdal` `NOASSERTION`/`unknown`, empty `cloudcompare-cloudcompare`/`potree-potree` capabilities, multi-OS deployment taxonomy missing `macos`/`linux`)

## Implemented Changes

1. **Canonical Additive Schema Across All `464` Projects (`references/project-catalog.json`):**
   - Documented in [`references/catalog-schema.md`](../../references/catalog-schema.md).
   - Added `canonical_role` (`10` standardized roles replacing `78` ad-hoc role strings for discovery while preserving legacy `role` intact), `roles`, `stack`, `license_spdx`, `fork_license_effect`, `extension_mechanisms`, `ui_replaceable`, `build_system`, `windows_build_verified`, `maintenance`, `capability_tags`, `source_present`, `source_checked`.
   - Kept uninspected entries strictly `"UNKNOWN"` / `"unknown"` (`source_checked: false`, `windows_build_verified: false`), refusing to fabricate unverified capabilities or local builds.
2. **Directly Verified Upstream Backfill (`11` Repositories — [`CATALOG_BACKFILL_REPORT.md`](CATALOG_BACKFILL_REPORT.md)):**
   - Inspected upstream `LICENSE`/`COPYING` and build files (`CMakeLists.txt`, `pom.xml`, `package.json`, `pyproject.toml`) directly via GitHub raw/API for: `qgis-qgis`, `pdal-pdal`, `cloudcompare-cloudcompare`, `potree-potree`, `potree-potreeconverter`, `connormanning-entwine`, `laspy-laspy`, `openjump-gis-openjump`, `saga-gis-saga-gis`, `osgeo-grass`, and `kde-marble`.
   - Synced verified licenses (`BSD-3-Clause` for `PDAL`, `BSD-2-Clause` for `Potree`/`laspy`, `GPL-2.0-or-later` for `CloudCompare`/`GRASS`/`QGIS`, `LGPL-2.1-or-later` for `Marble`/`SAGA API`, `LGPL-2.1` for `Entwine`), `source-fork` build models, and non-empty capabilities into [`references/engine-capability-profiles.json`](../../references/engine-capability-profiles.json).
   - Extended `scripts/validate_engine_profiles.py` to enforce P05 schema constraints and `source_checked -> license_verified` truthfulness across all `464` entries.
3. **Taxonomy & Search UI (`F-21`):**
   - Added `deploy.macos.bundle`, `deploy.linux.package`, `deploy.cross-platform.installer`, and bilingual `lidar_pointcloud` synonyms to [`references/engine-capability-taxonomy.json`](../../references/engine-capability-taxonomy.json).
   - Extended `scripts/discover_engines.py` `--role` matching across normalized `canonical_role`/`roles`, and extended [`explorer.html`](../../explorer.html) role filter/chips/search index cleanly.
4. **Tests:**
   - Added [`tests/test_catalog_p05.py`](../../tests/test_catalog_p05.py) validating all `464` schema entries, `11` verified upstream backfills, `F-21` LiDAR discovery, `base_application` filtering, and multi-OS taxonomy entries.

## Observed Verification Commands & Results

- `.\.venv\Scripts\python.exe scripts\validate_catalog.py` -> PASS (`Catalog valid: 464 sources`)
- `.\.venv\Scripts\python.exe scripts\validate_engine_profiles.py` -> PASS (`1:1 parity, 18 metadata fields, acyclic DAG`)
- `.\.venv\Scripts\python.exe scripts\audit_license_catalog.py` -> PASS (`Audited file evidence: 34/464 project source licenses; 430 unverified`)
- `.\.venv\Scripts\python.exe scripts\build_manifest.py --check` -> PASS (`41 skills / 464 references / 53 APIs / 26 data repositories`)
- `.\.venv\Scripts\python.exe -m unittest tests.test_catalog tests.test_catalog_p05 tests.test_catalog_validator_failures tests.test_license_audit tests.test_engine_profiles tests.test_engine_selection tests.test_engine_decision -v` -> PASS (`36 tests in 1.233s, OK`)
