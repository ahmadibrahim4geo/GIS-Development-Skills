---
name: git-github-repository-engineering
description: Engineer safe Git and GitHub repository lifecycles across any codebase, classifying working-tree state, blocking leaked secrets and oversized GIS binaries, organizing atomic commits, and managing pull requests, SemVer releases, GitHub Pages, and SHA-pinned Actions.
license: MIT
compatibility: Read-only working-tree inspection runs with Git 2.30+ and Python 3.11+; remote push, PR creation, releases, GitHub CLI (gh), git-lfs, and actionlint/zizmor checks require explicit host authorization and installed runtimes.
---

# Git & GitHub Repository Engineering (`GIT-01..GIT-30`)

**Free-first & impact gate:** Follow [free-first-policy.md](../../references/free-first-policy.md) and [AAREF impact rules](../../references/agent-reasoning/adaptive-controller.md). Working-tree inspection is `I0`; local staging/commits on authorized branches are `I1–I2`; remote push, release publishing, history rewriting (`git-filter-repo`), or destructive resets are `I3` and **blocked without explicit owner approval**.

## Core Workflow

1. **Read-Only Repository Reconnaissance:** Inspect branch, ahead/behind divergence, and NUL-safe `git status --porcelain=v1 -z -uall` via [git-github-lifecycle.md](../../references/git-github-lifecycle.md) and [`project_governance.py`](../../scripts/project_governance.py) (`python scripts/project_governance.py --project . git-audit`) before touching files.
2. **Pre-Stage Secret & Large Binary Guard:** Scan untracked and modified paths against [Security Guardian](../gis-security-guardian/SKILL.md) rules (`SEC-SECRET-01..12`), blocking `.env*`, keys, tokens, build caches, and oversized `.tif`/`.laz`/`.gpkg`/`.zip` files (`> 10 MB` LFS/release check) prior to `git add`.
3. **Structured Commits, PRs & Releases:** Group atomic commits cleanly, synchronize `VERSION`/`CHANGELOG.md`/plugin bundles (`DIST-PLUGIN-01`), verify SHA-pinned `.github/workflows/*.yml`, and check relative subpath links for GitHub Pages.
4. **Honest Tool Reporting:** Verify actual `git`, `gh`, `git-lfs`, `actionlint`, or `zizmor` presence before invoking; mark absent tools/remotes `NOT_RUN` or `BLOCKED` inside [DoneProof](../completion-evidence/SKILL.md) and preserve history in [Development Journal](../agent-development-journal/SKILL.md).
