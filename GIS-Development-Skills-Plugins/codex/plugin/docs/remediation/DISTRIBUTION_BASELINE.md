# P00 Distribution & Installation Baseline (`INSTALL_TEST` + 7-Platform Inventory)

**Pinned baseline commit:** `6ecaecf7d18ed461c9fc81f54e26d05a1b775a02`
**Generated plugin inventory:** `7` platforms under `GIS-Development-Skills-Plugins/` (`5,803` tracked blobs at `6ecaecf7`; `index.json` pinned `source_commit: "4b2529157c438bd7e420ac6f2a3ca988a9f0ca2f"`)

---

## 1. Clean-Install Path Experiments (`scratch/phase0_install_probe/`)

| Path | Command / Setup | Installed Files Observed | Link Probe Result | Disposition |
| --- | --- | --- | --- | --- |
| **Path A — CLI Single Skill (`npx skills add`)** | `cmd /c "npx.cmd --yes skills add ahmadibrahim4geo/GIS-Development-Skills --skill gis-development --agent claude-code --copy -y --json"` | `skills-lock.json`, `.claude\skills\gis-development\SKILL.md`, `.claude\skills\gis-development\LEGACY_FULL_SKILL.md` | **FAIL (`exit=1`):** `resolved=0 \| unresolved=72 (missing_anchors=0)` across `.claude/` | **F-01 CONFIRMED:** installing `--skill gis-development` alone drops every sibling skill, reference, template, script, and example |
| **Path B — Manual Folder Copy (`skills/gis-development/`)** | Copy `skills/gis-development/` directly into disposable client profile | `skills\gis-development\SKILL.md`, `skills\gis-development\LEGACY_FULL_SKILL.md` | Wait-free broken graph (identical 2-file layout; every `../` and `../../` link missing) | **F-01 CONFIRMED:** `README.md:469` manual single-folder copy produces the exact same broken dependency graph |
| **Path C — Built Suite Bundle (`build_skill_bundle.py`)** | `python scripts/build_skill_bundle.py --output-dir ...\path_c_bundle` | Self-contained `gis-development-suite/` + deterministic `gis-development-suite.zip` (`sha256: 41eabb0236a22407d0a538eaf5ab0df4c8aed08426783d1b5b9411dfde2b2ad4`) | Root `SKILL.md`: `resolved=6 \| unresolved=0`; Router `skills/gis-development/SKILL.md`: `resolved=72 \| unresolved=0`; `--all-skills --include-code` (42 files): `resolved=673 \| unresolved=12 \| external_url=69` | **WORKS for Markdown links (`72/72`),** with 12 unresolved inline `scripts/...` backtick tokens (`F-17`), extra `LEGACY_FULL_SKILL.md` in `skills/gis-development/` (`F-01`), and `source_commit: "unknown"` when `git` is missing from default PATH (`F-14`) |
| **Repo Checkout (direct scan)** | `python scripts/_phase0_link_probe.py . --all-skills --include-code` | Canonical `41` `skills/*/SKILL.md` | `resolved=667 \| unresolved=12 \| external_url=69 (self_repo=0) \| anchor_missing=0` | `F-17` reproduced directly on canonical source |

---

## 2. Documentation Route Contradictions Observed

| File & Line | Advertised Instruction | Conflict |
| --- | --- | --- |
| `README.md:407,464,469` | `npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill gis-development` and *"copy `skills/gis-development/`"* | Directs users into Path A / Path B broken installs (`0/72` links resolve) |
| `PUBLISHING.md:19-20` | `npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill gis-development` | Presents single-skill install as discovery/confirm check without suite caveat |
| `docs/HOW_TO_USE.md:18,24,27-35` | Shows `npx skills add ... --skill gis-development` first, then warns that it may copy only the nested skill and points to `build_skill_bundle.py` | Split contract encourages broken partial installation first |
| `docs/SKILL_DISTRIBUTION.md:1-7,60-72` | Explicitly warns against single-skill copy and documents `gis-development-suite.zip` | Accurate, but contradicted by `README.md` and `PUBLISHING.md` |

---

## 3. Seven-Platform Plugin Baseline (`plugin-system/`)

Observed in `plugin-system/config/platforms.json`, `plugin-system/config/source-map.json`, `GIS-Development-Skills-Plugins/index.json`, and `plugin-system/core/pipeline.py --check-only`:

| Platform ID | Manifest / Entry Layout | `file_count` (`index.json`) | Phase Target | Local Sync / Verify Support | Baseline State (`6ecaecf7` vs live tree) |
| --- | --- | ---: | --- | --- | --- |
| `portable` | `plugin/plugin.json` + `gis-development-suite.zip` | 825 | `ACTIVE_P02` | `sync=true, verify=true, hooks=false` | Baseline `UP_TO_DATE` -> live `OUTDATED` after P00 added `scripts/_phase0_link_probe.py` (`bundle_file_count: 824`) |
| `codex` | `plugin/.codex-plugin/plugin.json` + `.agents/plugins/marketplace.json` | 825 | `ACTIVE_P09` | `sync=true, verify=true, hooks=false` | Same |
| `chatgpt` | `plugin/plugin.json` (`openai-directory`) | 825 | `ACTIVE_P09` | `sync=false, verify=false, hooks=false` | Same; cloud delivery not locally testable |
| `claude-code` | `plugin/.claude-plugin/plugin.json` + `.claude-plugin/marketplace.json` | 827 | `ACTIVE_P09` | `sync=true, verify=true, hooks=true` | Same |
| `claude-ai` | `plugin/plugin.json` (`claude-code` payload share) | 826 | `ACTIVE_P09` | `sync=false, verify=false, hooks=false` | Same; portal upload not locally testable |
| `antigravity` | `plugin/plugin.json` | 826 | `ACTIVE_P09` | `sync=true, verify=true, hooks=false` | Same |
| `cursor` | `plugin/.cursor-plugin/plugin.json` + `.cursor/rules/` | 826 | `ACTIVE_P09` | `sync=true, verify=true, hooks=false` | Same |

- **Additional findings:** `plugin-system/core/hashing.py:66-81` (`resolve_git_commit`) returns `"unknown"` on Windows when `git` is only installed inside GitHub Desktop (`F-14`). Actual native client installation parity (`codex`, `claude-code`, `antigravity`, `cursor`) has **not** yet been tested in clean isolated client profiles (`P02` & `P14`).
