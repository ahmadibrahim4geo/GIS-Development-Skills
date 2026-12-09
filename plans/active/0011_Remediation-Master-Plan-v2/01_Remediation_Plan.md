# Plan 0011 — Remediation & Behavioral Reliability Master Plan v2 (`P00..P15`)

- **Normative reference:** `D:\My Software\Skills\GIS_SKILLS_REMEDIATION_MASTER_PLAN_v2.md` (§§0–10 normative; Appendix Z archival traceability only)
- **Baseline:** `HEAD=6ecaecf7d18ed461c9fc81f54e26d05a1b775a02`, `HEAD^{tree}=f97b440e743d874660efaa40c6d17c92e231d0bb`, `VERSION=0.4.0`
- **Design rule:** Extend existing components (`prompt-intent-orchestrator`, `gis-development`, `geospatial-engine-selection`, `source-fork-and-ui-reuse.md`, `skill-activation-matrix.json`, `plugin-system/`) with zero duplicate routers, engines, validators, or plugin builders.

## Phase Sequence

- **P00:** Baseline Freeze, Full 41-Skill & Artifact Inventory, Clean-Install Probes (`Path A/B/C`), `B1..B6` (+ `B1-ar`) Evals, Findings Register (`F-01..F-20`).
- **P01:** Canonical Ownership Matrix, Dependency Graph, Metadata Frontmatter (`license: MIT` on 41/41), Archiving `LEGACY_FULL_SKILL.md` cleanly.
- **P02:** Unified Install Contract (`gis-development-suite`), Inline `scripts/` / Anchor Checks, `scripts/skill_preflight.py`, Windows Git Fallback (`F-14`), Clean-Install Test Suite.
- **P03:** Orchestration Simplification (`gis-development/SKILL.md` <= 120–150 lines, Strategy-First Table, Progressive `references/gis-skill-index.md` & `references/glossary.md`, Router Lint Tests).
- **P04:** Architecture Strategy Gate & Reuse-First Calibration (`geospatial-engine-selection/SKILL.md`, fixing `scripts/compare_engines.py` library bias & `recommend_stack.py` app-base discovery, `.gis-build/ENGINE_DECISION.md` + `SPIKE_REPORT.md` + `scripts/check_engine_decision.py`).
- **P05:** Catalog Schema Upgrade & Verified Backfill (`project-catalog.json` additive P05 schema fields, `validate_catalog.py`, `search_catalog.py` filters, Explorer Role filter, `catalog-schema.md`, verified backfill on top `base_application` entries).
- **P06:** Fork/Extension Playbook, Customization Ladder Templates & Clean-Room Precondition Gate (`source-fork-and-ui-reuse.md`, `references/fork-extend-playbook.md`, `templates/FORK_CHARTER*`, `templates/REBRAND_CHECKLIST*`, `clean-room-reference-implementation/SKILL.md`).
- **P07:** Capability Coverage Map & Readiness Gates (`references/capability-map.json`, `scripts/skill_gap_check.py`, `templates/SKILL_GAP*`, `docs/remediation/GAP_BACKLOG.md`).
- **P08:** Domain Hardening, Process Slimming & Real Host Probes (`docs/APPROVAL_POLICY.md`, `references/stage-activation-matrix.md`, `gis-desktop-application-development/SKILL.md` slimmed with Step 0 gate + handoff table, `QGIS 4.2.3` native T2/T3 tests, `tests/` coverage per skill).
- **P09:** Security, Evidence Freshness & Resilience (`scripts/check_phase_gate.py`, Bandit `B314` `defusedxml` fix in 3 scripts, Git resolver helper across `hashing.py`/`build_skill_bundle.py`, forged approval & hostile input tests).
- **P10:** Validators, CI Workflows & 3,000-Scenario Real Test Suite (`tests/scenario_registry.json` + parameterized/domain-oracle scenarios across all 10 families, zero dummy tests, CI workflow stage split).
- **P11:** Bilingual Documentation, Changelog, Archive & Website Sync (`README.md` <= 250 lines, `README.ar.md`, `docs/archive/README_history.md`, `docs/generated/COUNTS.md`, `explorer.html`, `index.html`, `project-wizard.html`, `CHANGELOG.md`).
- **P12:** Reference Pilot Builds in Isolated `.gis-build` / `examples/` (`examples/reference-desktop-build/`, QGIS 4.2.3 Processing plugin slice, 3D/CRS vertical slice).
- **P13:** Behavioral Benchmarks & Regression (`B1..B6` + `B7..B20` control / old / upgraded comparisons + holdouts + `docs/EVALS.md`).
- **P14:** Rebuild & Verify All 7 Platform Plugin Packages (`plugin-system/core/pipeline.py --build-only`, `--check-only`, parity, ZIP safety, isolated clean-profile checks).
- **P15:** Final Audit, Full Suite Verification, v2 Scorecard (>= `90/100`), Final Acceptance Report, Journal Closure & Authorized Push to `main`.
