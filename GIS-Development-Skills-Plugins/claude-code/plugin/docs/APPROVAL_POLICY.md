# Unified Plan Approval & Scope-Revision Policy (`F-06`)

Consolidates plan approval rules across [`prompt-intent-orchestrator`](../skills/prompt-intent-orchestrator/SKILL.md), [`gis-development`](../skills/gis-development/SKILL.md), and all domain skills into one deterministic contract.

## 1. When Approval Is Required (Once Per Scope)

1. **Read-Only Exploration (`L0`/`I0`) — Zero Gate Friction:** Answering questions, inspecting code, running read-only validators (`validate_*`, `discover_engines.py`, `skill_preflight.py`, `skill_gap_check.py`), and printing options never require formal approval.
2. **Bounded Low-Risk Fix (`L1`/`I1`) — Direct After User Ask:** Single-file bug fixes explicitly requested by the user do not trigger multi-document ceremony; verify changed lines and report concisely.
3. **Consequential Implementation (`L2–L5`/`I2+`) — Single Scope Approval Gate (`G2`):** Present numbered objectives, `ENGINE_DECISION` strategy summary (on `L3+` apps/forks), affected files, permission boundaries, and verification plan **once** before mutating workspace files.

## 2. When You Must NOT Re-Ask (Routine Work Inside Approved Scope)

Do **not** stop and re-request permission during routine execution inside an already-approved plan for:
- Refactoring helper functions or splitting modules within approved files;
- Writing or running offline unit tests inside approved directories;
- Fixing compiler/test failures discovered while implementing approved tasks.

## 3. When Re-Approval IS Strictly Mandatory (`I3` / Strategy Pivot)

Halt and obtain explicit fresh user approval before proceeding if ANY occur:
- **Strategy Change:** Switching build mode (e.g., `fork-extend` -> `embed-engine` or `build-new`) or overriding `ENGINE_DECISION.md`;
- **Permission Escalation:** Installing external SDKs/packages (`pip`, `npm`, `winget`, Qt/SDK), opening outbound remote endpoints, accessing camera/GPS/credentials;
- **Scope / Target Shift:** Modifying protected inputs (`testing data/`), unrelated user modules, switching licenses (e.g. `MIT` -> `GPL` in-process linkage);
- **Destructive / External Delivery (`I3–I4`):** Deleting non-scratch data, resetting Git history, force-pushing, publishing releases, or sending externally.
