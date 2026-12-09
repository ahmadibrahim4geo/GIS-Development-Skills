# Stage & Security Trigger Activation Matrix (`F-07`)

Replaces blanket always-apply loading of every checklist with explicit event-driven activation across pipeline stages `P-A .. P-H` (`G1–G3`), without weakening any security control.

| Specialist / Gate | Activation Mode | Exact Trigger Condition | Skipped When |
| --- | --- | --- | --- |
| `gis-development` | Always (`Entry`) | Every GIS request | Never |
| `skill_preflight.py` | Once per session / root | First skill invocation or install path check | Already verified on same workspace & unchanged tree |
| `prompt-intent-orchestrator` | `L2+` / `I2+` | Ambiguous goals, multi-step tasks, or consequential edits | Simple read-only `L0` lookup or 1-line typo fix |
| `geospatial-engine-selection` | Gate `G1` (`L3+`) | New apps, architecture selection, forks, stack replacement | Pure algorithm fix or existing single-plugin edit |
| `skill_gap_check.py` | On target constraints | Cross-OS installers, licensed hosts (`ArcGIS`/`GM`), offline constraints, unfamiliar capabilities | Simple single-stack pure Python task |
| `gis-security-guardian` | **Event-Triggered Gate** | **Always fires on:** untrusted external data (`KML/KMZ/GeoJSON/GPX`), external repos/`New Skill/`, network APIs/auth/secrets, package installs, packaging/ZIP/release, Git staging/push | Pure local mathematical CRS formula or docs reading without external inputs/writes |
| `completion-evidence` (`DoneProof`) | Gate `G3` (`Delivery`) | Before any claim of fixed, tested, built, verified, merged, or released | Mid-task exploratory questions |
| `agent-development-journal` | Milestone / Handoff | Substantial edits (`L2+`), Strategy Decisions (`Decision Capsule`), phase handoffs | Trivial read-only `L0` chat reply |
