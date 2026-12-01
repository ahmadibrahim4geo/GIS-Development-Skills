# P00 Baseline & Unified Gap Analysis (Plans 01–04)

> **Baseline Commit:** `ff570b724e353f78eb324d93c8454b06f4f49a21` (`codex/engineering-suite` == `main` == `origin/main`)  
> **Version:** `0.3.5` · **Skills:** `37` · **Catalog Projects / Profiles:** `461` · **APIs:** `53` · **Data Repositories:** `26` · **External Candidates:** `62` · **AAREF Rules:** `27` · **Journal Entries:** `#0001–#0130`

## 1. Baseline Health Check Summary

All repository baseline checks passed cleanly before any edits:
- `validate_catalog.py`: `461` projects valid (`validate_engine_profiles.py` 1:1 parity).
- `validate_api_catalog.py`: `53` public APIs valid; `validate_data_repositories.py`: `26` data catalogs valid.
- `validate_skill_pack.py` & `audit_skill_graph.py`: `37` skills (`35` routed + `gis-development` + `agent-development-journal`), `32` lexical domains.
- `audit_agent_policy.py`: `27` AAREF rules across `L0–L5` and `I0–I4`.
- `security_audit.py --root .`: `0` findings (`External scanners: NOT RUN`).
- `web_guidance.py check`: `READY` (`modern_web_guidance 1.0.1`, `ui-ux-pro-max`, `node v26.7.0`, `python 3.14.7`).
- Tests: `600` Python unit tests (`599` passed, `1` Windows symlink skip), `6/6` Web GIS Node tests, `10/10` Mobile GIS tests, `23/23` Plugin lifecycle/platform tests (`786` files across 7 platforms `UP_TO_DATE`).

## 2. Host Runtime Availability Probe

| Available Locally | Version / Status | Missing / `NOT_RUN` Externals |
|---|---|---|
| Python | `3.14.7` | `gh` CLI |
| Node.js / npm / npx | `v26.7.0` | `qgis`, `qgis_process`, `ogr2ogr`, `gdalinfo` |
| Git | `2.53.0.windows.4` | `gitleaks`, `bandit`, `semgrep`, `osv-scanner`, `zizmor` |
| `.NET` SDK (`dotnet`) | Installed | `clamscan`, `k6`, `playwright` |
| `craft-anything-cli` | `0.6.1` | Native ArcGIS Pro / Android SDK / Xcode |
| `rea-agents` | `6.7.0` | Live third-party payment / SaaS gateways |

## 3. Cross-Plan Consolidation & Conflict Resolution

1. **Preserve all 37 existing skills:** No existing capability, AAREF rule, DoneProof gate, or Security Guardian invariant is replaced.
2. **Minimal 4-skill expansion (37 → 41) to avoid duplicate bloat:**
   - **New Domain Owners (3):** `web-design-development` (non-GIS HTML/CSS/JS/TS/SEO/ANIM), `git-github-repository-engineering` (generic project Git/GitHub lifecycle), `automated-geospatial-research` (6-domain AreaGIS methodology).
   - **New Cross-Cutting Engineering Specialist (1):** `software-engineering-and-architecture` (architecture fitness, TDD/debugging/review, Karpathy/Superpowers/Humanizer).
   - **Shared Capabilities Integrated Without Redundant Skills:** Impeccable Priority #1 + UDIES (`gis-ui-ux-design-testing` + `modern-web-guidance` + `web-design-development`), `ACT-01..09` (`prompt-intent-orchestrator` + `completion-evidence`), Secret/Web-App/Rate/Auth/Data/File Upload/Payments/Contact (`gis-security-guardian` + `spatial-databases` + delivery owners).
3. **Impeccable Live-Mode Security Gate:** `pbakaus/impeccable` ships `reference/live.md` CLI fallback (`--dangerously-bypass-approvals-and-sandbox` / `--permission-mode bypassPermissions`); hardened via mandatory `IMPECCABLE_LIVE_COPY_AGENT=off` default.
4. **AreaGIS Kit GPL-3.0 + Section 7 Boundary:** `Praddy-GByte/areagiskit` carries `GPL-3.0-or-later` plus Section 7 `NOTICE` attribution and trademark/icon non-transfer terms plus `CC BY-NC` dataset exclusions; zero GPL source files are copied into this MIT repo.
