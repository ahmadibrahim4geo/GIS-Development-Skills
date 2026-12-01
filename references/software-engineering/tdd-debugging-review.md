# TDD, Systematic Debugging & Severity-Ranked Code Review (`ENG-13..ENG-20`)

> Distills best practices from `obra/superpowers` (`22f0b463`, MIT) and `addyosmani/agent-skills` (`e997ac5b`, MIT) cleanly into existing repository workflows (`L3 Root Cause Analysis`, `Role -> Reviewer -> Tester -> Acceptance`).

## 1. Test-Driven Behavior (`ENG-13..15`)

- Before changing non-trivial business logic or fixing a confirmed defect, capture a concrete reproducing failure or observable acceptance assertion.
- Test negative paths alongside happy paths: invalid CRS/units, webhook forgery, replay idempotency, rate-limit `429`, path traversal, empty/null DB geometry, and `reduced-motion` / WebGL fallback.
- Never silently relax failing assertions or delete existing tests to force green status.

## 2. Systematic Debugging (`ENG-16..18`)

1. Reproduce cleanly with exact runtime/command/fixture version.
2. Isolate the **first divergence** along the data/control chain (`input -> validator -> domain -> adapter -> persistence -> UI`).
3. Formulate distinct falsifiable hypotheses and run the smallest discriminating check.
4. Trigger `REPLAN` after 2 uninformative identical failures and halt cleanly (`BLOCKED` / `PARTIAL`) after 3 repeats or any security block.

## 3. Severity-Ranked Code Review (`ENG-19..20`)

Classify findings objectively without self-justifying programmer rationales:
- **CRITICAL / HIGH:** Secrets/PII exposure, auth/RLS bypass, webhook forgery, unvalidated uploads/SSRF, corrupted CRS/data mutation, false `VERIFIED` claims.
- **MEDIUM:** Cyclic coupling, missing edge error handling, accessibility/focus defects, missing idempotency.
- **LOW:** Clarity, naming, minor doc drift.
Respect `review_mode` honesty (`SELF_REVIEW` vs `INDEPENDENT_AGENT` backed by real isolated subagent artifacts).
