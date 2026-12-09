---
name: geospatial-engine-selection
description: Select, compare, compose, and reuse GIS engines, kernels, renderers, frameworks, and open-source codebases without inventing nonexistent libraries or forcing a single stack. Use for new GIS apps, engine selection/replacement, source forks (QGIS cleanup), Clean-Room reference UIs, multi-engine compositions, اختيار محرك, بناء برنامج جديد, اشتقاق/فورك, or واجهة مثل ArcGIS Pro/Google Earth.
license: MIT
---

# Geospatial Engine Selection & Architecture Intelligence (`Strategy Gate G1`)

Follow **Discover Before Building · Reuse Before Reinventing · Free and Open Source First · Verify Before Claiming · Integrate Without Regression**. Apply [free-first policy](../../references/free-first-policy.md), [Build Strategy Rubric](../../references/build-strategy-rubric.md), and coordinate intake via [GIS Development](../gis-development/SKILL.md), [Prompt Intent Orchestrator](../prompt-intent-orchestrator/SKILL.md), [Security Guardian](../gis-security-guardian/SKILL.md), [DoneProof](../completion-evidence/SKILL.md), and [Development Journal](../agent-development-journal/SKILL.md).

## Mandatory Strategy Gate (`G1`) Rules

1. **Base Application Before Embed/Build-New:** Before recommending embedding libraries or writing custom code for any desktop/web GIS application, check eligible OSS **Base Applications** (`QGIS`, `OpenJUMP`, `gvSIG`, `uDig`, `GRASS`, `SAGA`, `CloudCompare`, `Marble`, `Potree`) first using [build-strategy-rubric.md](../../references/build-strategy-rubric.md). Only choose `embed-engine` or `build-new` after documenting concrete constraints making existing base applications unsuitable.
2. **Non-Compensable Critical Features:** Weighted scores never override a missing mandatory capability, unsupported target OS, commercial gate violation (`free_only`), or incompatible license. Any candidate failing a critical feature is `rejected` or `needs-evidence` even if its overall score is highest.
3. **Entity & Role Disambiguation:** Separate the 24 software types (`Application`, `Engine`, `Core`, `Kernel`, `Library`, `Renderer`, `SDK`, `Service`, `Fork`) per [engine-architecture-taxonomy.md](../../references/engine-architecture-taxonomy.md). Ambiguous names (`UI.js`) remain `unresolved` until repository URL, version, and SPDX license are verified.
4. **Offline-First 9-Step Discovery & License Matrix:** Run [`discover_engines.py`](../../scripts/discover_engines.py) (`scripts/discover_engines.py`) and [`compare_engines.py`](../../scripts/compare_engines.py) (`scripts/compare_engines.py`) without inventing libraries; check SPDX redistribution effects (`MIT`/`Apache-2.0`/`LGPL`/`EPL`/`GPL`/`AGPL`) in [build-strategy-rubric.md](../../references/build-strategy-rubric.md). Treat [external-agent-skills-registry.json](../../references/external-agent-skills-registry.json) strictly as `reference-only` until audited.
5. **Executable Decision & Proof-of-Concept Spike Gate:** Record architectural selections in `ENGINE_DECISION.md` ([template](../../templates/ENGINE_DECISION.template.md)) backed by a verified `SPIKE_REPORT.md` ([template](../../templates/SPIKE_REPORT.template.md)), and validate with [`check_engine_decision.py`](../../scripts/check_engine_decision.py) (`python scripts/check_engine_decision.py --decision <path>`) **before** starting UI/application implementation.
6. **Fork, Clean-Room & Multi-Engine Boundaries:** For `fork-extend` (`KEEP/HIDE/DISABLE/REMOVE/REPLACE/DEFER`), inventory Qt `.ui` declarations via [`inventory_ui_actions.py`](../../scripts/inventory_ui_actions.py) and hand off to [QGIS Engine Integration](../qgis-engine-integration/SKILL.md) and [UI Command Audit](../gis-ui-command-audit/SKILL.md). For behavioral inspiration (`ArcGIS Pro`, `Google Earth Pro`), delegate Clean-Room design to [Clean-Room Reference Implementation](../clean-room-reference-implementation/SKILL.md) after OSS base-app screening.

**Out of Scope:** Do not replace `gis-development` routing, write host-specific plugin/app code owned by Web/Mobile/Desktop/QGIS/ArcGIS specialists, grant install/network permissions, or claim `T0/T1` selection reports as `T2–T4` native execution.

## Standard Workflow & CLI Helpers

1. Validate profile registry: `python scripts/validate_engine_profiles.py` ([source](../../scripts/validate_engine_profiles.py)).
2. Discover candidates: `python scripts/discover_engines.py --query "<AR/EN goal>" --platform <os> --format json`.
3. Evaluate hard gates & weights: `python scripts/compare_engines.py --request <request.json> --format json` (`scripts/engine_repo_metadata.py` optional `metadata-only`).
4. Generate balanced strategy & stack report: `python scripts/recommend_stack.py --request <request.json> --format markdown` ([source](../../scripts/recommend_stack.py)).
5. Record & validate Strategy Gate `G1` before app coding: `python scripts/check_engine_decision.py --decision <ENGINE_DECISION.md-or-json>`.
6. Delegate snippet/cookbook lookup to [GIS Code Discovery](../gis-code-discovery/SKILL.md) ([`gis_code_discovery.py`](../../scripts/gis_code_discovery.py)) and record artifacts using:
   - [ENGINE_DECISION.template.md](../../templates/ENGINE_DECISION.template.md) · [SPIKE_REPORT.template.md](../../templates/SPIKE_REPORT.template.md)
   - [TECHNOLOGY_SELECTION_REPORT.md](../../templates/TECHNOLOGY_SELECTION_REPORT.md) · [ENGINE_EVALUATION_REPORT.md](../../templates/ENGINE_EVALUATION_REPORT.md)
   - [ARCHITECTURE_DECISION_RECORD.md](../../templates/ARCHITECTURE_DECISION_RECORD.md) · [SOURCE_FORK_FEATURE_INVENTORY.md](../../templates/SOURCE_FORK_FEATURE_INVENTORY.md)
   - [REFERENCE_UI_COMMAND_MAPPING.md](../../templates/REFERENCE_UI_COMMAND_MAPPING.md) · [engine-selection-report.schema.json](../../schemas/engine-selection-report.schema.json) · [ui-engine-architecture-contract.md](../../references/ui-engine-architecture-contract.md)
