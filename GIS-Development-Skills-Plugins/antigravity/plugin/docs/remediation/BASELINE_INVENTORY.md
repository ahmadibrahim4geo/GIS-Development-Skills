# P00 Baseline Repository Inventory

**Pinned baseline commit (`HEAD`):** `6ecaecf7d18ed461c9fc81f54e26d05a1b775a02` (`main`)
**Pinned Git tree SHA (`HEAD^{tree}`):** `f97b440e743d874660efaa40c6d17c92e231d0bb`
**Manifest / Package `VERSION`:** `0.4.0`
**Manifest counts (`references/repository-manifest.json`):** `41` skills · `464` curated software references · `53` public APIs · `26` curated data repositories
**Baseline Git tracked blobs:** `7,320`
**Uncommitted P00 probe/eval additions outside tracked baseline:** `scripts/_phase0_link_probe.py`, `evals/prompts/{B1,B1-ar,B2,B3,B4,B5,B6}.md` (read-only evaluation fixtures only; no canonical skill/code edits yet)

---

## 1. Host Environment & Toolchain Fingerprint

| Component | Observed version / path | Notes |
| --- | --- | --- |
| OS / Shell | Windows, PowerShell 5.1 (`ExecutionPolicy = Restricted`) | Cannot dot-source un-signed `.ps1` without host policy; Python entrypoints invoked directly |
| Python runtime | `.venv\Scripts\python.exe` — `Python 3.14.7` | Active virtualenv with `pytest`, `playwright`, `bandit` 1.9.4, `PyYAML`, `defusedxml`, `Pillow`, `locust` |
| Git CLI | `C:\Users\ahmad\AppData\Local\GitHubDesktop\app-3.7.1\resources\app\git\cmd\git.exe` | **Finding F-14:** bare `git` is missing from default PowerShell `PATH` after GitHub Desktop update (`app-3.6.5` -> `app-3.7.1`) |
| Node.js | `v26.7.0` | Runs ES module contract tests (`node --test`) |
| .NET SDK | `10.0.300` | Available on host PATH |
| Rust / Cargo | `cargo 1.99.0 (5f94df478 2026-08-27)` | Available on host PATH |
| Security scanners | `bandit` 1.9.4, `gitleaks` 8.30.1, `zizmor` 1.33.1, `osv-scanner` 2.7.1 | Local scanners installed in `.venv`/PATH |
| Native GIS installations observed on disk | `C:\Program Files\QGIS 4.2.3` (+ legacy ArcGIS / RustGIS dirs noted for P08/P12 probing) | Untested in P00; native GIS runtime probes scheduled in P08/P12 |

---

## 2. Git Blob Classification (`7,320` tracked blobs at `6ecaecf7`)

| Top-level directory / class | Tracked blobs | Classification | Manually read in P00? |
| --- | ---: | --- | --- |
| `GIS-Development-Skills-Plugins/` | 5,803 | Generated distribution payloads (7 platform packages) | Sampled adapters, configs, `source-map.json`, `platforms.json`; excluded from manual line-by-line duplicate read |
| `.agent-development-log/` | 426 | Hash-chained append-only project history (`STATE.md` at 147 steps) | `STATE.md` verified; full log integrity verified via `tests/` |
| `examples/` | 349 | Worked runnable fixtures, pilots, sample requests | Representative samples inspected (`engine-selection`, `intent-orchestrator`, `terrain-slope`, `stac-offline`, `gazetteer`, `visual-assets`) |
| `references/` | 158 | Canonical catalogs (`project-catalog.json` = 464, `engine-capability-profiles.json`, schemas/guides, reasoning policies) | Core orchestration, reuse, comparison, AAREF, security, and governance docs read/indexed |
| `reports/` | 136 | Historical build/verification reports (`plugin-lifecycle/`, etc.) | Sampled status/reports |
| `tests/` | 102 | Static, unit, contract, and offline integration suites (98 root files + fixtures) | Executed via `unittest` and `node --test`; per-file inventory in `TEST_INVENTORY.md` |
| `scripts/` | 52 | Python validators, comparators, bundle builder, router, journal, audit CLI tools | Core validators, comparators, router, builder, journal, readiness inspected |
| `plans/` | 51 | Active (`0001`, `0007`, `0009`, `0010`) and archived plans | Inspected `0007_Master-Integration/MASTER_AGENT_PROMPT.md` and `0010` status |
| `skills/` | 50 | `41` canonical `*/SKILL.md` + `skills/gis-development/LEGACY_FULL_SKILL.md` + agent helper manifests (`agents/` in 2 skills) + subdirs | **41/41 canonical `SKILL.md` files + `LEGACY_FULL_SKILL.md` read in full** |
| `plugin-system/` | 45 | 7-platform builder, adapters, validators, sync/rollback, schemas, tests | Read `core/pipeline.py`, `core/hashing.py`, `core/inventory.py`, `config/*`, ran all 23 tests |
| `<root>` | 33 | `AGENTS.md`, `CLAUDE.md`, `README.md`, `README.ar.md`, `index.html`, `explorer.html`, `project-wizard.html`, `PUBLISHING.md`, wrapper `.bat`/`.ps1` | Read core contracts and entrypoints |
| `assets/` | 30 | Brand Kit 3.1 SVG/PNG/CSS assets | Checked via manifest/website validators |
| `docs/` | 24 | User guides (`HOW_TO_USE*.md`, `SKILL_DISTRIBUTION.md`, `QUALITY_BENCHMARK.md`, historical PR audits) | Inspected distribution, guides, quality contracts |
| `schemas/` | 4 | JSON Schemas (`architecture-v2`, `engine-capability-profile`, `engine-selection-report`, `engine-selection-request`) | Inspected schema set & engine validator |
| `templates/` | 12 | Decision/acceptance/script templates | Enumerated & checked references |
| `native_tests/` | 11 | Native GIS test scripts (`qgis_acceptance.py`, etc.) | Inspected `qgis_acceptance.py`; runtime execution deferred to P08/P12 |
| `New Skill/`, `.github/`, `fixtures/`, `testing data/`, `testing results/`, `.agents/`, `.claude-plugin/`, `.cursor/`, `context/` | 39 | Quarantined candidate dir (10), CI workflows (10), fixtures (8), config/placeholders (11) | All 6 CI workflows read; `testing data/` preserved untouched |
| **Total** | **7,320** | **100% accounted for** | |

---

## 3. Baseline Command Execution Results

| Command | Exit | Outcome & Observed Details |
| --- | ---: | --- |
| `scripts/audit_skill_graph.py` | 0 | `PASS \| skills=41 \| routed=39 \| lexical domains=36` |
| `scripts/validate_skill_pack.py` | 0 | `Skill pack valid: 41 skills; README, reference and website paths checked` |
| `scripts/validate_catalog.py` | 0 | `Catalog valid: 464 sources` |
| `scripts/validate_api_catalog.py` | 0 | `API catalog valid: 53 services` |
| `scripts/validate_data_repositories.py` | 0 | `Data source directory valid: 26 entries` |
| `scripts/validate_engine_profiles.py` | 0 | `Engine capability profiles valid: 1:1 parity, 18 metadata fields, acyclic DAG` |
| `scripts/build_manifest.py --check` | 0 | `Manifest valid: 41 skills / 464 references / 53 APIs / 26 data repositories` |
| `scripts/security_audit.py --root . --format text` | 0 | `PASS \| 41 skills \| 0 findings (0 blocking)` (external scanners labeled `NOT RUN`) |
| `scripts/audit_agent_policy.py` | 0 | `Policy audit PASS: rules=34, skills=41` |
| `python -B plugin-system/core/pipeline.py --check-only --json` | 0 (at baseline `HEAD`) | Baseline `overall_state: UP_TO_DATE` across all 7 platforms, `source_commit: "unknown"` (F-14). (After adding P00 `scripts/_phase0_link_probe.py`, reports `OUTDATED`, exit 2, `bundle_file_count: 824` because `scripts/` is tracked in canonical inventory.) |
| `python -m unittest discover -s tests -v` | 1 | `Ran 622 tests`: `619 ok`, `1 skipped` (Windows symlink privilege), **`2 ERROR`** (`FileNotFoundError` calling bare `"git"` in `tests/test_git_repository_delivery.py:26` and `tests/test_p10_comprehensive_matrix.py:226` due to F-14) |
| `python -m unittest discover -s plugin-system/tests -v` | 0 | `Ran 23 tests`: **23 ok** |
| `node --test tests/web-gis/web_gis_contract.test.mjs tests/web-gis/anim_showcase_contract.test.mjs` | 0 | **7/7 pass** |
| `python -m unittest tests/mobile-gis/test_mobile_contracts.py -v` | 0 | `Ran 10 tests`: **10 ok** |
| `bandit -r scripts plugin-system -ll -f txt` | 1 | `13,908` lines scanned; `High=0`, **`Medium=4`** (`B314` `ET.fromstring` in `scripts/gis_ui_command_audit.py:112`, `scripts/inventory_ui_actions.py:82`, `scripts/project_readiness.py:98`; `B608` low-confidence false positive in `scripts/project_governance.py:121`), `Low=28` |
| `gitleaks git` (756 commits) | 1 | `40` `generic-api-key` false positives on docs/SHA hashes; **0 real credentials** |
| `zizmor .github/workflows` | 0 | `0` findings across all 6 workflow files (`7 suppressed`) |
| `osv-scanner` | N/A | CLI installed (`2.7.1`), no root lockfiles evaluated separately in P00 |
