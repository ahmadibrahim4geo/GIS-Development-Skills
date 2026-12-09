# P10 Execution Evidence — 3,000-Scenario Matrix, CI Hardening & Regression Closure

- **Phase:** `P10`
- **Status:** `PASSED`
- **Target:** Execute **3,000 real, non-dummy verification scenarios** across all 10 Master Plan v2 test families (`tests/scenario_registry.json`, `docs/remediation/TEST_MATRIX_3000.md`), fix real behavioral/test defects surfaced by the expanded matrix, and align CI (`.github/workflows/validate.yml`).

## Implemented Changes

1. **Deterministic 3,000-Scenario Runner & Matrix (`scripts/run_3000_scenarios.py`, `tests/test_scenario_matrix_3000.py`, `tests/scenario_registry.json`, `docs/remediation/TEST_MATRIX_3000.md`):**
   - Built and verified all 10 scenario families totaling **3,000** scenarios with real pass/fail oracles and explicit environment tags (`static-t0`, `python-offline-t1`, `git-isolated-t1`, `qgis-4.2.3-t2`):
     - `F01_INSTALL`: `300/300 PASSED` (41 skills preflight, URL/scheme/escape boundary enforcement, credential pattern blocks, `UNSUPPORTED_PARTIAL` oracle)
     - `F02_ROUTER`: `300/300 PASSED` (bilingual domain routing, architecture hints vs isolated edits, orthogonal `L0–L5` x `I0–I4` classification)
     - `F03_STRATEGY`: `300/300 PASSED` (`compare_engines` license/free-first gates, `check_engine_decision` critical/license/spike checks, `recommend_stack` end-to-end invariants)
     - `F04_CATALOG`: `500/500 PASSED` (all `464` catalog+profile entries + `36` bilingual/product discovery probes)
     - `F05_GAPS`: `250/250 PASSED` (`skill_gap_check` missing dependency/host readiness & alternative fallback checks)
     - `F06_SPATIAL`: `450/450 PASSED` (Haversine/geodesic checks, `CRS != Define Projection`, KML roundtrip, Sentinel-2 NDVI/NDWI/NDMI & QA cloud checks)
     - `F07_DESKTOP_SEC`: `300/300 PASSED` (`safe_xml` DOCTYPE/XXE blocking, `inventory_ui_actions` dead command detection, `gis_data_flow_diagnostics.validate_trace` 7-phase lineage validation)
     - `F08_GATES_DONEPROOF`: `250/250 PASSED` (`check_phase_gate` anti-bypass checks, `verify_completion` DoneProof integrity, `.agent-development-log` hash-chain & secret rejection)
     - `F09_DOMAIN_WEB`: `200/200 PASSED` (41 skills MIT/no-self-URL frontmatter, 41 ownership entries, 19 typed DAG edges, bilingual website/glossary sync)
     - `F10_NATIVE_E2E`: `150/150 PASSED` (`50` toolchain discovery, `50` Git resolution, `50` real headless `QGIS 4.2.3-Belém do Pará` PyQGIS/GDAL GeoTIFF/CRS/GeoPackage roundtrips via temp `.py` execution avoiding `cmd.exe` `.bat -c` multiline truncation)
2. **Real Issues Fixed While Running Full Suite:**
   - **Router lexical precision (`scripts/intent_router.py`):** Added natural wording tokens (`gis engine`, `base app`, `dead ribbon`, `ribbon buttons`, `xaml`, `git working tree`, `before push`) while removing generic `"qgis processing"` from `qgis-plugin-development` so architecture data-flow queries (`UI.js ribbon to QGIS processing`) do not falsely force hosted QGIS plugins (`test_processing_backend_is_not_assumed_to_be_hosted_plugin` PASSED).
   - **Bilingual parity + product ranking (`scripts/discover_engines.py`):** Added `render.3d.pointcloud` capability mapping (`potree`, `point-cloud`) and proper-noun token boosting excluding `_CAP_MAP_WORDS` so searching `potree webgl point cloud` puts `potree-potree` `#1` without breaking E19 Arabic/English parity (`test_bilingual_arabic_english_discovery_parity_E19_and_empty_gap_E20` PASSED).
   - **Cross-platform deployment coverage (`references/engine-capability-profiles.json`, `references/project-catalog.json`):** Populated `deploy.macos.bundle`, `deploy.linux.package`, and `deploy.cross-platform.installer` on `pyinstaller-pyinstaller` and `tauri-apps-tauri` (`test_full_atomic_capability_taxonomy_coverage` PASSED).
   - **Policy link compliance (`skills/gis-desktop-application-development/SKILL.md`):** Added `[free-first-policy.md](../../references/free-first-policy.md)` (`test_all_skills_link_policy_and_manifest` PASSED).
3. **CI Pipeline Alignment (`.github/workflows/validate.yml`):**
   - Wired `validate_engine_profiles.py`, `skill_preflight.py`, `audit_agent_policy.py`, and `py_compile` verification cleanly.

## Observed Verification Commands & Results

- `.\.venv\Scripts\python.exe scripts\run_3000_scenarios.py --write-registry` -> PASS (`total=3000 | passed=3000 | failed=0 | not_run=0`, `tests/scenario_registry.json` = `1,387,236` bytes)
- `.\.venv\Scripts\python.exe -m unittest tests.test_scenario_matrix_3000` -> PASS (`Ran 1 test in 18.219s, OK`)
- `.\.venv\Scripts\python.exe -m unittest tests.test_architecture_intent tests.test_engine_selection tests.test_free_first_presentation tests.test_p03_knowledge_base.TestP03KnowledgeBase.test_full_atomic_capability_taxonomy_coverage tests.test_catalog_p05` -> PASS (`Ran 33 tests in 0.505s, OK`)
- `.\.venv\Scripts\bandit.exe -r scripts plugin-system -ll -q` -> PASS (`exit code 0`, `0 Medium`, `0 High`)
- `.\.venv\Scripts\python.exe scripts\security_audit.py --root .` -> PASS (`41 skills | 0 findings`)
- `.\.venv\Scripts\python.exe scripts\audit_skill_graph.py` -> PASS (`skills=41 | routed=40 | lexical domains=36`)
- `.\.venv\Scripts\python.exe scripts\validate_skill_pack.py` -> PASS (`41 skills`)
- `.\.venv\Scripts\python.exe scripts\audit_agent_policy.py` -> PASS (`rules=34, skills=41`)
- `.\.venv\Scripts\python.exe scripts\validate_engine_profiles.py` -> PASS (`1:1 parity, 18 metadata fields, acyclic DAG`)
- `.\.venv\Scripts\python.exe scripts\validate_catalog.py` -> PASS (`464 sources`)
- `.\.venv\Scripts\python.exe scripts\skill_preflight.py . --all-skills` -> PASS (`READINESS=READY | unresolved=0 | anchors_missing=0 | frontmatter_errors=0`)
- **Pre-P14 Note:** Prior full-suite run (`653` tests) surfaced `2` expected pre-P14 plugin bundle parity diffs (`test_plugin_bundle_propagation_and_parity` and `test_pl_t24_pre_post_packaging_source_parity_all_seven_platforms`) because `GIS-Development-Skills-Plugins/` awaits P14 bundle rebuild. All `4` non-P14 regressions observed in that run (`test_architecture_intent`, `test_engine_selection`, `test_free_first_presentation`, `test_full_atomic_capability_taxonomy_coverage`) are fixed and verified (`33/33 OK`).
