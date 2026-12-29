# P00 Exit Evidence — Freeze, Full Inventory & Baseline Reproduction

- **Phase:** `P00 — Freeze, full inventory and reproduce`
- **Status:** **PASSED** (`41/41` canonical skills audited, `7,320` blobs classified, clean-install paths A/B/C reproduced, all baseline validators/tests executed, `14` controlled behavioral trials completed, findings `F-01..F-21` registered)
- **Pinned Baseline:** `HEAD = 6ecaecf7d18ed461c9fc81f54e26d05a1b775a02`, `HEAD^{tree} = f97b440e743d874660efaa40c6d17c92e231d0bb`, `VERSION = 0.4.0`

## Delivered Artifacts
1. [BASELINE_INVENTORY.md](BASELINE_INVENTORY.md) — Pinned SHAs, host toolchain versions (`Python 3.14.7`, `.NET 10.0.300`, `Node v26.7.0`, `Cargo 1.99.0`, `QGIS 4.2.3`, `Bandit 1.9.4`, `Gitleaks 8.30.1`, `Zizmor 1.33.1`, `osv-scanner 2.7.1`), 7,320-blob breakdown, and exact command outputs (`619/622` root tests + `2` Git PATH errors + `1` symlink skip; `23/23` plugin-system; `7/7` web-gis; `10/10` mobile).
2. [SKILL_AUDIT.md](SKILL_AUDIT.md) — Full `41/41` per-skill matrix + `LEGACY_FULL_SKILL.md` + deep review of the focus orchestration/architecture skills.
3. [DISTRIBUTION_BASELINE.md](DISTRIBUTION_BASELINE.md) — Clean-install experiments (`Path A: 0/72`, `Path B: 0/72`, `Path C: 72/72` router links / `673` resolved + `12` code-token gaps) + 7-platform inventory.
4. [TEST_INVENTORY.md](TEST_INVENTORY.md) — All `100` runnable baseline test files (`639` test defs) mapped to the 10-family `3,000`-scenario expansion plan.
5. [BASELINE_EVALS.md](BASELINE_EVALS.md) — Complete `N=14` (`7 Path A` + `7 Path C`) behavioral eval results & token telemetry proving `F-01`, `F-02`, `F-03`, `F-05`, `F-06`, and `F-21`.
6. [FINDINGS_REGISTER.md](FINDINGS_REGISTER.md) — Tracked registry `F-01` through `F-21` with reproduction, status, and phase owners.

## Gate Decision
P00 Exit Gate satisfied honestly with zero premature code edits. Advancing to **P01 — Canonical architecture and responsibility map**.
