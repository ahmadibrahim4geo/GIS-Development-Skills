# P08 Execution Evidence — Domain Quality, Approval Consolidation, Stage Triggers & Native QGIS T2 Tests

- **Phase:** `P08`
- **Status:** `PASSED`
- **Related Findings Resolved / Remediated:** `F-02` (Step 0 `G1` gate inside Desktop skill), `F-05`/`F-07` (`stage-activation-matrix.md` replaces always-apply bloat with explicit event triggers), `F-06` (`docs/APPROVAL_POLICY.md` replaces duplicate state machines), `F-11` (`What You May Build vs What You May Claim` split across 8 domain skills + native QGIS 4.2.3 acceptance tests)

## Implemented Changes

1. **Unified Approval & Stage Activation Policies (`F-06`, `F-07`):**
   - Created [`docs/APPROVAL_POLICY.md`](../../docs/APPROVAL_POLICY.md): ask approval once per scope/strategy before consequential edits (`I2+`), avoid interrupting routine internal edits, and require re-approval only on strategy pivots, scope shifts, permission escalations, or destructive/external actions (`I3+`).
   - Created [`references/stage-activation-matrix.md`](../../references/stage-activation-matrix.md): replaces blanket always-load checklists with explicit event triggers for `gis-security-guardian`, `completion-evidence`, `geospatial-engine-selection`, and `skill_gap_check.py`.
   - Updated [`skills/prompt-intent-orchestrator/SKILL.md`](../../skills/prompt-intent-orchestrator/SKILL.md) and [`skills/gis-security-guardian/SKILL.md`](../../skills/gis-security-guardian/SKILL.md) with matching policy contracts.
2. **Slimmed Desktop Domain Skill (`skills/gis-desktop-application-development/SKILL.md`) & Extracted Playbook:**
   - Reduced from `221` lines down to **`35` lines (`<= 120` target)** while extracting detailed Qt6/WPF/WebView2/threading architecture guidance into [`references/desktop-build-playbook.md`](../../references/desktop-build-playbook.md).
   - Added mandatory `Step 0: Strategy Gate G1` (`check_engine_decision.py`), cross-skill handoff matrix, and explicit `What You May Build vs What You May Claim` (`Definition of Done`).
3. **Consistent Build-vs-Claim Contract Across Flagged Host-Dependent Domain Skills (`F-11`):**
   - Added crisp `What You May Build vs What You May Claim` sections to `arcgis-toolbox-engineering`, `global-mapper-development`, `gis-mobile-application-development`, `gis-desktop-e2e-testing`, `qgis-engine-integration`, `qgis-plugin-development`, and `geospatial-api-integration`.
4. **Fixed Catalog/Website Regressions Discovered in P08 Run:**
   - Fixed `x.canonical_role` -> `entry.canonical_role` inside `forEach(entry => ...)` in [`explorer.html`](../../explorer.html) (preventing browser `ReferenceError` when rendering cards) and updated [`tests/test_gis_software_source_registry.py`](../../tests/test_gis_software_source_registry.py) to validate P05 `source_checked` verified upstream licenses cleanly while retaining `native_runtime_verified == False`.
5. **P08 Regression & Real Native `QGIS 4.2.3` T2 Tests (`tests/test_domain_quality_p08.py`):**
   - Executed `native_tests/qgis_acceptance.py` and `native_tests/qgis_scientific_readback.py` directly inside local `QGIS 4.2.3-Belém do Pará` (`python-qgis.bat` + `qgis_process-qgis.bat`), verifying GeoPackage write/re-read (`count=2`) and GeoTIFF CRS/NoData/grid mismatch detection (`EPSG:4326`, `NODATA=-9999`, `CRS_MISMATCH`, `GRID_MISMATCH`).

## Observed Verification Commands & Results

- `.\.venv\Scripts\python.exe -m unittest tests.test_domain_quality_p08 tests.test_gis_software_source_registry tests.test_website_runtime_integrity tests.test_earth_view_reference tests.test_global_mapper_references tests.test_google_earth_blog_reference tests.test_repository_orchestration_contract tests.test_intent_orchestrator tests.test_gis_ui_quality_four_skills tests.test_gis_mobile_application tests.test_qgis_engine_integration tests.test_aaref_policy_and_reasoning -v` -> PASS (`84 tests in 8.182s, OK`)
- `.\.venv\Scripts\python.exe scripts\validate_skill_pack.py` & `.\.venv\Scripts\python.exe scripts\audit_skill_graph.py` & `.\.venv\Scripts\python.exe scripts\skill_preflight.py . --all-skills` -> PASS (`41 skills`, `639` resolved links, `0` unresolved)
