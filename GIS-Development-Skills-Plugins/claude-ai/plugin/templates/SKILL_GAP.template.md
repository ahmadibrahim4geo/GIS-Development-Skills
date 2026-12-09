# Skill & Runtime Capability Gap Report (`SKILL_GAP`)

> Issued by `scripts/skill_gap_check.py` when any requested capability, target OS installer, or proprietary host falls outside verified local runtime capabilities. Never freeze deliverable T0/T1 work just because T3/T4 packaging or an external OS host is unavailable (`F-11`).

- **Request / Task ID:** `<ID>`
- **Active Host OS:** `<windows | linux | macos>`
- **Target Deliverables & OS:** `<e.g. Windows desktop, macOS DMG, Web Potree viewer>`
- **Overall Coverage:** `COVERED | PARTIAL_WITH_GAPS | UNSUPPORTED_GAP`

## 1. Capability Gap Breakdown

| Requested Item / Target OS | Owner Skill | Blocker Class | Exact Precondition / Reason |
| --- | --- | --- | --- |
| `<capability_id>` | `<skill>` | `os_or_host_unavailable \| unmapped_capability` | `<missing macOS host / unlicensed ArcGIS Pro>` |

## 2. Non-Blocking Work You MAY Implement & Test Now (`T0–T2`)
- `<Code authoring, unit tests, schema validation, CI workflow templates, OSS fallbacks>`

## 3. Blocked Claims (`NOT RUN` Until Target Runtime Verified)
- `<macOS .dmg codesign/launch, ArcGIS Pro workstation test, etc.>`
