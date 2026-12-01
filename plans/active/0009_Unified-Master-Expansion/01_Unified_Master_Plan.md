# Unified Master Expansion Plan (`0009_Unified-Master-Expansion`)

> **Status:** `IN_PROGRESS` (`I1–I2` local canonical execution authorized; `P14` remote push/release/Pages deploy & global OS installs held for explicit owner authorization)  
> **Predecessor:** `plans/active/0007_Master-Integration` (`P00–P11` `COMPLETED_WITH_ENV_NOT_RUN`) & `plans/archive/0008_Agent-Intelligence-AAREF` (`AR00–AR10` completed)  
> **Merged Sources:** `01 Master_Expansion_Plan_v1.2.md`, `02 Engineering_and_Skill_Activation_Addendum.md`, `03 Security_Payments_Communication_Addendum.md`, `04_Impeccable_Primary_Design_Integration_Addendum.md`

## Architectural Consolidation Strategy (No Duplicate Routers)

1. **Preserve all 37 existing canonical skills** (`skills/*/SKILL.md`), AAREF governance (`L0–L5` + `I0–I4`), Single Accountable Owner (`audit_skill_graph.py`), and Brand Kit 3.1.
2. **Add exactly 4 non-overlapping skills (`37 → 41`):**
   - `web-design-development` — Non-GIS Web Engineering, Responsive Systems, SEO (`SEO-01..38`), Advanced Motion/3D Interactive Web (`ANIM` §5.9), and hosting selection; co-routes with UDIES + Impeccable #1 + `modern-web-guidance` + `ui-ux-pro-max`.
   - `git-github-repository-engineering` — Cross-project Git & GitHub lifecycle (`GIT-01..30`), dirty-tree classification, LFS/secret prevention, atomic commits, PR/SemVer/Release/CI hygiene, and optional `gh skill` interop.
   - `automated-geospatial-research` — AreaGIS 6-domain scientific GIS methodology (`floodstudy`, `lulc`, `landslide`, `cropstudy`, `urbanstudy`, `healthstudy`), `SCI-01..18`, data provenance, independent validation, and uncertainty reporting without copying GPL-3.0 upstream code.
   - `software-engineering-and-architecture` — Supporting cross-stack architecture, TDD, systematic debugging, code review, dependency fitness checks (`ENG-01..24`), Karpathy 4 pillars, Superpowers deltas, and Humanizer prose gate.
3. **Integrate shared cross-cutting capabilities inside existing owners & canonical references:**
   - **Skill Activation Lifecycle (`ACT-01..09`, `ACT-EVAL`, Grill Me):** `prompt-intent-orchestrator` + `completion-evidence` + `references/orchestration/skill-activation-matrix.json`.
   - **Impeccable Priority #1 + UDIES (`WEB-D01..15`, `M3-01..15`, `DES-MOTION-01`):** `gis-ui-ux-design-testing` + `modern-web-guidance` + `web-design-development` + `references/impeccable-integration.md` + `references/unified-design-intelligence.md`, keeping hard gate `IMPECCABLE_LIVE_COPY_AGENT=off`.
   - **Security, Rate Limiting, Auth, Multi-Tenant Data, Payments, Contact & Uploads (`SEC-SECRET`, `SEC-W01..28`, `RATE`, `AUTH`, `DATA`, `PAY-01..24`, `COM-01..18`, `FILE-01..14`):** `gis-security-guardian` + `spatial-databases` + delivery owners + `references/security/` modules.
   - **Performance, Caching, Queues & Load (`CACHE`, `JOB`, `LOAD`):** `docs/PERFORMANCE_RELIABILITY.md` + `references/application-performance-reliability.md`.

## Dependency-Ordered Execution Phases

| Plan Task ID | Unified Plan Phases Merged | Key Deliverables & Verification Gate |
|---|---|---|
| `T0_BASELINE_AUDIT` | `P00/E00/S00/IMP-00` & `P01/E01/S01/IMP-01` | Baseline JSON, traceability matrix, master test matrix, pinned-SHA upstream license audit, updated catalog & quarantined registry (`EXT-063+`) |
| `T1_ORCH_ACTIVATION` | `P02/E02/S02/IMP-02` | `ACT-01..09` activation lifecycle, Grill Me modes, Superpowers/Osmani crosswalk, extended router/readiness/eval scripts + tests |
| `T2_SECURITY_PROVIDERS` | `P03/S03/E04` | `SEC-SECRET`, `SEC-W01..28`, `RATE/AUTH/DATA/FILE`, `IMPECCABLE_LIVE_COPY_AGENT=off`, expanded `security_audit.py`/`security_guardian.py`, E04 local CLI smoke checks |
| `T3_UDIES_IMPECCABLE_WEB` | `P04/P05/P06/E06/IMP-02..05` | `impeccable-integration.md`, `unified-design-intelligence.md`, `web-design-development` skill, `SEO-01..38`, `ANIM` §5.9 |
| `T4_SWE_PERF_PAY_COM` | `E03/E05/S04..S07` | `software-engineering-and-architecture` skill, fitness checks, `CACHE/JOB/LOAD`, `PAY-01..24`, `COM-01..18`, `FILE-01..14`, `DEMO-01..10` + `AN-DEMO` offline demos & contract tests |
| `T5_GIT_AREAGIS` | `P07/P08/P09/P10` | `git-github-repository-engineering` + `automated-geospatial-research` + isolated bare-remote & scientific fixture test suites |
| `T6_SYNC_PLUGINS` | `P11/E08/S08/IMP-06` | Bilingual README/HOW_TO_USE, CHANGELOG, explorer/index/wizard, `build_manifest.py`, rebuild & parity verification of all 7 plugins |
| `T10_FINAL_ACCEPTANCE` | `P12/P13/E07/E09/S09/IMP-07` | Full validators, unit/Node/plugin/GAIB tests, DoneProof `--require-verified`, journal closure, and final Arabic acceptance report |
| `P14_REMOTE_HOLD` | `P14/IMP-08` | **BLOCKED pending explicit user authorization:** `git push`, GitHub PR/Release, live Pages verify, global/personal platform sync |
