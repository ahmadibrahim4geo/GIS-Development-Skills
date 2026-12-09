# P04 Execution Evidence — Strategy Gate `G1`, Anti-Library-Bias & Executable Engine Decision

- **Phase:** `P04`
- **Status:** `PASSED`
- **Related Findings Resolved / Remediated:** `F-02` (executable Strategy Gate `G1` + spike requirement), `F-03` (`-0.5` `Application`/`Fork` penalty removed from `compare_engines.py`), `F-04` (OSS Base Application evaluation + alternative/clone prompt fix in `recommend_stack.py`)

## Implemented Changes

1. **Removed Library Bias & Fixed Alternative-App Detection:**
   - Updated [`scripts/compare_engines.py`](../../scripts/compare_engines.py) (`is_base_application()`, `deploy_raw`) to eliminate the unconditional `-0.5` score penalty on `Application`/`Fork` candidates, keeping deployment scoring strategy-neutral unless the user's strategy (`base-application` vs lightweight CLI/library) justifies it.
   - Updated [`scripts/recommend_stack.py`](../../scripts/recommend_stack.py) (`_infer_request_from_query()`, `recommend()`) so `"open-source alternative / بديل مجاني / desktop GIS app"` prompts evaluate `source-fork` and matching OSS Base Applications explicitly (`strategy_comparison.base_app_considered_before_embed`) without accidentally trapping `"alternative to ArcGIS Pro"` in `extend-host`.
2. **Executable Decision Gate (`check_engine_decision.py`):**
   - Created [`schemas/engine-decision.schema.json`](../../schemas/engine-decision.schema.json), [`templates/ENGINE_DECISION.template.md`](../../templates/ENGINE_DECISION.template.md), [`templates/ENGINE_DECISION.example.md`](../../templates/ENGINE_DECISION.example.md), [`templates/SPIKE_REPORT.template.md`](../../templates/SPIKE_REPORT.template.md), [`templates/SPIKE_REPORT.example.md`](../../templates/SPIKE_REPORT.example.md), and [`scripts/check_engine_decision.py`](../../scripts/check_engine_decision.py).
   - Enforces: non-compensable critical features (high score cannot mask missing critical features), SPDX license compatibility, OSS Base Application screening prior to `embed-engine` / `compose-multi` / `build-new`, `>= 2` evaluated alternatives (or documented scarcity rationale), placeholder/forged-template rejection, and passing `SPIKE_REPORT` linkage.
3. **Formal Strategy Rubric & License Compatibility Matrix:**
   - Created [`references/build-strategy-rubric.md`](../../references/build-strategy-rubric.md) documenting the ordered 6-strategy ladder and a **10-row SPDX compatibility table** (`MIT/BSD/ISC`, `Apache-2.0`, `BSL-1.0`, `MPL-2.0`, `LGPL-2.1/3.0`, `EPL-1.0/2.0`, `GPL-2.0-only`, `GPL-2.0+/3.0`, `AGPL-3.0`, `Proprietary`).
   - Updated [`skills/geospatial-engine-selection/SKILL.md`](../../skills/geospatial-engine-selection/SKILL.md) to enforce Base App checks, non-compensable features, and `check_engine_decision.py` before desktop/web coding.
4. **Tests:**
   - Added [`tests/test_engine_decision.py`](../../tests/test_engine_decision.py) validating positive gate checks, negative blocking gates (missing critical feature despite `98.0` score, incompatible GPL under `permissive-only`, single candidate without rationale, `embed-engine` ignoring base apps, failed/contradictory spike), zero `-0.5` penalty on Base Applications, and `>9` SPDX rubric rows.

## Observed Verification Commands & Results

- `.\.venv\Scripts\python.exe -m unittest tests.test_engine_selection tests.test_engine_decision tests.test_router_lint -v` -> PASS (`12 tests in 0.673s, OK`)
- `.\.venv\Scripts\python.exe scripts\check_engine_decision.py --decision templates\ENGINE_DECISION.example.md --project-root . --format text` -> PASS (`Engine decision check: PASS | id=DEC-20261207-QGIS-FORK | strategy=fork-extend`)
- `.\.venv\Scripts\python.exe scripts\validate_engine_profiles.py` -> PASS (`1:1 parity, 18 metadata fields, acyclic DAG`)
- `.\.venv\Scripts\python.exe scripts\validate_skill_pack.py` & `.\.venv\Scripts\python.exe scripts\audit_skill_graph.py` -> PASS (`41 skills`)
