# P02 Execution Evidence — Packaging, Clean Install, Link & Tooling Readiness

- **Phase:** `P02`
- **Status:** `PASSED`
- **Related Findings Resolved / Remediated:** `F-01`, `F-08` (install contract part), `F-09` (prefix & license/root-inline validator fixes), `F-14`, `F-17`, `F-19`
- **Related Matrix:** [INSTALL_MATRIX.md](INSTALL_MATRIX.md)

## Implemented Changes

1. **Unified Install & Preflight Gate (`F-01`, `F-17`):**
   - Created [`scripts/skill_preflight.py`](../../scripts/skill_preflight.py), reusing `scripts/build_skill_bundle.py` (`audit_directory`, `bundle_identity`, `markdown_anchors`) and `scripts/validate_skill_pack.py` (`validate_frontmatter`). Removed temporary P00 helper `scripts/_phase0_link_probe.py` after folding its link/anchor probe logic into `skill_preflight.py`.
   - Normalized inline `scripts/...` helper links in [`skills/geospatial-engine-selection/SKILL.md`](../../skills/geospatial-engine-selection/SKILL.md), [`skills/gis-code-discovery/SKILL.md`](../../skills/gis-code-discovery/SKILL.md), and [`skills/git-github-repository-engineering/SKILL.md`](../../skills/git-github-repository-engineering/SKILL.md).
   - Reconciled install documentation and web copy to make `gis-development-suite` (release archive / `build_skill_bundle.py` / 7 platform packages + `scripts/skill_preflight.py`) the primary complete install route while marking single `--skill gis-development` or isolated folder copy explicitly `UNSUPPORTED` across [`README.md`](../../README.md), [`README.ar.md`](../../README.ar.md), [`PUBLISHING.md`](../../PUBLISHING.md), [`docs/HOW_TO_USE.md`](../../docs/HOW_TO_USE.md), [`docs/HOW_TO_USE.ar.md`](../../docs/HOW_TO_USE.ar.md), [`docs/SKILL_DISTRIBUTION.md`](../../docs/SKILL_DISTRIBUTION.md), [`index.html`](../../index.html), [`explorer.html`](../../explorer.html), and [`tests/test_how_to_use.py`](../../tests/test_how_to_use.py).
2. **Git Resolution Across Windows Environments Without Bare `git` in PATH (`F-14`):**
   - Added `resolve_git_executable()` in `scripts/project_structure.py` and wired into `scripts/build_skill_bundle.py`, `scripts/project_governance.py` (`classify_git_tree`), `plugin-system/core/hashing.py` (`resolve_git_commit`), `tests/test_git_repository_delivery.py`, and `tests/test_p10_comprehensive_matrix.py`. Verified both `skill_preflight.py` and bundle builds resolve real 40-char commit `6ecaecf7d18ed461c9fc81f54e26d05a1b775a02`.
3. **Validator Hardening (`F-09`, `F-19`):**
   - Fixed `"explorer.html:"` error prefixes in [`scripts/validate_skill_pack.py`](../../scripts/validate_skill_pack.py), enforced YAML `license:` when `references/repository-manifest.json` exists, added anchor checks, rejected self-repo GitHub links inside installable `SKILL.md` files, and checked inline repo-root `scripts/`/`references/`/`templates/`/`schemas/` tokens.
   - Aligned synthetic `_create_mini_repo` fixture in `plugin-system/tests/test_plugin_lifecycle.py` with the mandatory `license: MIT` rule.
4. **Clean-Install Regression Suite:**
   - Added [`tests/test_clean_install.py`](../../tests/test_clean_install.py) testing source checkout preflight (`41/41`), expanded bundle & ZIP preflight, partial single-skill `UNSUPPORTED_PARTIAL` failure, tampered bundle rejection, missing `#fragment` & self-repo URL rejection, Arabic/Unicode + spaced + read-only paths, and clean uninstall.

## Observed Verification Commands & Results

- `.\.venv\Scripts\python.exe scripts\validate_skill_pack.py` -> PASS (`41 skills; README, reference and website paths checked`)
- `.\.venv\Scripts\python.exe scripts\audit_skill_graph.py` -> PASS (`skills=41 | routed=39 | lexical domains=36`)
- `.\.venv\Scripts\python.exe scripts\audit_agent_policy.py` -> PASS (`rules=34, skills=41`)
- `.\.venv\Scripts\python.exe scripts\build_manifest.py --check` -> PASS (`41 skills / 464 references / 53 APIs / 26 data repositories`)
- `.\.venv\Scripts\python.exe scripts\skill_preflight.py . --all-skills --format text` -> PASS (`READINESS=READY`, `files=41`, `resolved=685`, `unresolved=0`, `anchors_missing=0`, `frontmatter_errors=0`, `source_commit=6ecaecf7d18ed461c9fc81f54e26d05a1b775a02`)
- `.\.venv\Scripts\python.exe -m unittest tests.test_clean_install tests.test_skill_pack tests.test_skill_distribution tests.test_git_repository_delivery -v` -> PASS (`20 tests in 36.897s, OK`)
- `.\.venv\Scripts\python.exe -m unittest tests.test_how_to_use tests.test_home_redesign tests.test_readme_layout tests.test_discoverability tests.test_skill_pack tests.test_clean_install -v` -> PASS (`26 tests in 18.603s, OK`)
- `.\.venv\Scripts\python.exe -m unittest discover -s plugin-system/tests -v` -> PASS (`23 tests in 168.205s, OK`)
- Note: Full root discovery run earlier in `task-754` ran `632` tests cleanly across all root modules except the `7` pre-fix `mini-gis-repo` license fixture errors, which then passed `23/23` in `task-771` after updating `plugin-system/tests/test_plugin_lifecycle.py:79`; the existing `test_p10_comprehensive_matrix` and `test_git_repository_delivery` failures from `F-14` both passed after `resolve_git_executable()`. Live `npx skills add` CLI downloads remain `NOT_RUN` in this offline check.
