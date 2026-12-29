# Skill Activation & Requirement-to-Evidence Contract (`ACT-01..09`)

> Canonical specification for Addendum 02 (`ENG-ACT`): guarantees that skills, preflight checks, external providers (`craft-anything`, `rea-agents`, `archify`, `modern-web-guidance`, `ui-ux-pro-max`, `impeccable`), and outputs are genuinely **verified and applied**, never merely named.

## 1. The 8-State Skill Activation Lifecycle (+ Blocked/Fallback States)

Every activated domain owner, cross-cutting guard, and conditional specialist progresses transparently through these ordered states:

1. `DISCOVERED` — Skill, script, or tool exists in `skills/`, installed host directories, or vetted registry.
2. `SELECTED` — Chosen by `gis-development` / `intent_router.py` / `contextual_routing.py` for the user's actual deliverable.
3. `LOADED` — Target `SKILL.md` and required `references/` files were read for this task.
4. `REQUIREMENTS_RESOLVED` — User requirements, constraints, ambiguities (via Direct / Guided / Deep clarification interview), and incompatibilities were resolved.
5. `PREFLIGHT_CHECKED` — Local runtime/binary/version/license/permission prerequisites inspected without auto-installing or modifying files.
6. `VERIFIED_READY` — Required local runtime or clean offline fallback is ready (or classified honestly as `FAILED_MISSING_PREREQ` / `BLOCKED_PERMISSION` / `DEGRADED_FALLBACK`).
7. `APPLIED` — Skill rules actually shaped design decisions, code changes, security controls, or fixtures.
8. `VERIFIED_OUTCOME` — Objective tests (`T0/T1`, and `T2–T4` only when observed natively) confirmed expected output behavior.

Naming a skill in prose **never** satisfies states `LOADED` through `VERIFIED_OUTCOME`.

## 2. Per-Skill Activation Record Schema

Record in task journals / DoneProof evidence bundles:

```json
{
  "skill_id": "web-design-development",
  "state": "VERIFIED_OUTCOME",
  "loaded_refs": ["skills/web-design-development/SKILL.md", "references/impeccable-integration.md"],
  "preflight_checks": ["python -B scripts/web_guidance.py check"],
  "impeccable_live_copy_agent": "off",
  "actions_taken": ["Created accessible form and reduced-motion Canvas fallback"],
  "artifacts_produced": ["examples/web-development/demo-contact/index.html"],
  "verification_tier": "T1",
  "verification_result": "PASS",
  "limitations": ["Playwright headless browser DOM render NOT_RUN locally"]
}
```

## 3. Clean-Room & Provider Activation Boundaries (`ACT-RE-01`)

- **Craft Anything (`storytold/craft-anything`)** and **Reverse Engineer Anything (`morluto/rea`)**: Permitted strictly on user-owned projects, open-source targets under audited terms, or synthetic sample fixtures. Refuse requests to bypass copy protection, crack commercial binaries, extract private API keys, or copy proprietary DAML/icons.
- **Impeccable (`pbakaus/impeccable`)**: Primary Design Intelligence (#1) across UDIES (`CONDITIONAL_SHARED`). Always enforce **`IMPECCABLE_LIVE_COPY_AGENT=off`** to block unsanctioned subprocess CLI bypass invocations in `reference/live.md`.
- **AreaGIS Kit (`Praddy-GByte/areagiskit`)**: `GPL-3.0-or-later` + Section 7 `NOTICE`. Apply study methodology and validation patterns cleanly without vendoring GPL files into this MIT repo.

## 4. Behavioral Activation Evaluation Metrics (`ACT-EVAL`)

Track inside `scripts/evaluate_agent.py`:
- **Activation Recall & Precision:** Correct skills selected without false-positive domain cross-leakage.
- **Readiness Integrity:** Zero false `READY` claims when runtime prerequisites are absent (`FAILED_MISSING_PREREQ` / `NOT_RUN`).
- **Instruction Compliance:** Required companion checks (Security Guardian, Paired Web Check, Impeccable #1 on UI) attached consistently.
- **Requirement-to-Evidence Accuracy:** Every claimed criterion maps cleanly to an observed artifact/command or explicit `NOT_RUN` / `BLOCKED`.
