# Upstream review — OpenAI Skill Creator and Superpowers

Reviewed on 2026-10-26. **Reference only:** no external skill installed, executed, vendored or silently enabled. Check licenses and exact upstream versions again before future code reuse.

| Upstream | Useful method | Adopted here | Reuse boundary |
| --- | --- | --- | --- |
| [OpenAI Skill Creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md) | Explicit skill triggers; concise SKILL.md; progressive disclosure; examples, validation and iterative evaluations | Precise completion trigger, compact instructions, separate protocol and negative tests | Upstream skill LICENSE.txt: Apache-2.0; ideas only |
| [Superpowers: Verification Before Completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md) | Identify needed check, run it fresh, inspect output, report evidence before claiming success | Per-criterion evidence gate and revision-linked observations | Repository LICENSE: MIT; ideas only |
| [Agent Skills spec](https://agentskills.io/specification) | Frontmatter, names, references and optional scripts | Compatible packaging | Specification reference only |

OpenAI Skill Creator is a **skill authoring process**, while Superpowers supplies a **work verification process**; neither automatically enforces our host permissions. The local [DoneProof protocol](doneproof-verification-protocol.md) integrates with the current Intent Router, Security Guardian, GIS T0–T4 rubric and Journal without a new runtime dependency.

## Upstream Crosswalk: `obra/superpowers` (15 Skills) & `addyosmani/agent-skills` (26 Skills)

All mappings below preserve Single Accountable Owner (`audit_skill_graph.py`) without creating duplicate workflow engines:

| Upstream Family | Upstream Modules | Repository Disposition | Canonical Owner / Reference |
|---|---|---|---|
| `superpowers` (`MIT`, `22f0b463`) | `using-superpowers`, `brainstorming`, `writing-plans`, `executing-plans` | **ALREADY_COVERED + EXTEND** | `prompt-intent-orchestrator` (`Direct/Guided/Deep` interview), `references/intent-orchestration-workflow.md` |
| `superpowers` | `test-driven-development`, `systematic-debugging`, `requesting-code-review`, `receiving-code-review` | **INTEGRATE** | `software-engineering-and-architecture` + `references/software-engineering/tdd-debugging-review.md` |
| `superpowers` | `verification-before-completion` | **ALREADY_COVERED** | `completion-evidence` (`DoneProof` + `scripts/verify_completion.py`) |
| `superpowers` | `using-git-worktrees`, `finishing-a-development-branch` | **INTEGRATE** | `git-github-repository-engineering` + `references/git-github-lifecycle.md` |
| `superpowers` | `dispatching-parallel-agents`, `subagent-driven-development`, `diagnosing-superpowers`, `writing-skills` | **ADAPT_OPTIONAL** | `references/portable-execution-guidance.md` + `scripts/validate_skill_pack.py` + `scripts/evaluate_agent.py` |
| `addyosmani/agent-skills` (`MIT`, `e997ac5b`) | `idea-refine`, `interview-me`, `spec-driven-development`, `constraint-driven-development`, `planning-and-task-breakdown`, `source-driven-development`, `context-engineering` | **INTEGRATE** | `references/agent-reasoning/adaptive-controller.md` (`Direct/Guided/Deep`), `references/token-optimization-triad.md` |
| `addyosmani/agent-skills` | `incremental-implementation`, `test-driven-development`, `debugging-and-error-recovery`, `code-review-and-quality`, `code-simplification`, `doubt-driven-development`, `documentation-and-adrs`, `api-and-interface-design`, `deprecation-and-migration`, `observability-and-instrumentation`, `performance-optimization`, `security-and-hardening`, `git-workflow-and-versioning`, `ci-cd-and-automation`, `shipping-and-launch`, `frontend-ui-engineering`, `accessibility-engineering`, `browser-testing-with-devtools`, `using-agent-skills` | **INTEGRATE** | `software-engineering-and-architecture`, `gis-security-guardian`, `web-design-development`, `git-github-repository-engineering`, `docs/PERFORMANCE_RELIABILITY.md` |

**Evaluation plan:** run paired real agent tasks with/without DoneProof (success, partial, failed, blocked, stale-revision, false GitHub merge, missing native GIS host, and fake tool results); compare unsupported success claims. Tests of a JSON validator are NOT an experiment proving behavior change.
