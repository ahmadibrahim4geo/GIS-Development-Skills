# P00 Full 41-Skill Audit & Focus Architectural Review

**Pinned baseline commit:** `6ecaecf7d18ed461c9fc81f54e26d05a1b775a02`
**Review method:** Direct full-file read of all `41` canonical `skills/*/SKILL.md` files + `skills/gis-development/LEGACY_FULL_SKILL.md`, paired with link resolution (`scripts/_phase0_link_probe.py`), graph audit (`scripts/audit_skill_graph.py`), and pack validation (`scripts/validate_skill_pack.py`).

---

## 1. Per-Skill Audit Matrix (`41/41` Canonical Skills + `LEGACY_FULL_SKILL.md`)

| # | Skill ID | Lines | License | MD Links | `scripts/` inline tokens | Extra files | Observed Baseline Audit Notes |
| --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | `agent-development-journal` | 77 | `MIT` | 11 | 0 | — | Functional hash-chained journal contract; needs clearer stage-boundary invocation (`P08`) so agents do not log every trivial step |
| 2 | `arcgis-toolbox-engineering` | 73 | `MIT` | 12 | 0 | — | Clean ArcMap/Pro separation; **F-16 stale count** (`L20: "39-service API catalog"` vs manifest `53`); native ArcGIS host `NOT_RUN` at baseline |
| 3 | `automated-geospatial-research` | 27 | `MIT` | 13 | 0 | — | Compact AreaGIS 6-domain wrapper with GPLv3 Sec.7 isolation and CC BY-NC toggle |
| 4 | `clean-room-reference-implementation` | 61 | `MIT` | 3 | 1 | — | Strong separation between strict clean room vs reference-driven code; **F-04 missing OSS fork precondition**, **F-17 unresolved external Z-EARTH `scripts/reference_lab_audit.py`** token |
| 5 | `completion-evidence` | 28 | `MIT` | 11 | 0 | — | Concise DoneProof gate linked cleanly to `verify_completion.py` & `GIS_ACCEPTANCE_REPORT.md` |
| 6 | `coordinate-reference-systems` | 76 | `MIT` | 2 | 0 | — | Solid Esri PE / PROJ / vertical datum rules; minimal internal link cross-references |
| 7 | `geospatial-ai-agents` | 45 | `MIT` | 20 | 0 | — | Schema/approval/audit rules clear; overlaps slightly with Intent/MCP ceremony |
| 8 | `geospatial-api-integration` | 71 | `MIT` | 10 | 0 | — | Solid quota/auth/geocoder separation; **F-16 stale count** (`L13: "52-entry JSON"` vs `53`) |
| 9 | `geospatial-data-catalogs` | 30 | `MIT` | 12 | 0 | — | Clear portal/directory vs API separation; `26` catalog directory entries validated |
| 10 | `geospatial-data-discovery` | 60 | `MIT` | 5 | 0 | — | Clear dataset/provider lookup; **F-16 stale count** (`L20: "52 service entries"` vs `53`) |
| 11 | `geospatial-data-processing` | 26 | `MIT` | 12 | 0 | — | Crisp GDAL/GeoPandas/Shapely/PROJ pipeline focus; needs P08 domain acceptance oracle matrix |
| 12 | `geospatial-engine-selection` | 34 | `MIT` | 25 | 5 | — | Strong 24-entity / 11-mode foundation (`V03`), **but** lacks mandatory pre-code `ENGINE_DECISION.md` + spike hard gate (`F-02`), underlying `compare_engines.py` penalizes `Application`/`Fork` (`F-03`), **F-17** 5 inline `scripts/*.py` tokens fail relative resolution |
| 13 | `geospatial-web-mapping` | 67 | `MIT` | 39 | 0 | — | Comprehensive MapLibre/GeoLibre/Cesium 2D/3D separation; clean Node contract tests (`7/7`) |
| 14 | `gis-architecture-visualization` | 42 | `MIT` | 21 | 1 | — | Well-scoped conditional Archify support; **F-17** 1 inline `scripts/` token |
| 15 | `gis-cartography-symbology` | 78 | `MIT` | 26 | 0 | — | Clear symbol/ramp/label/Icon Manager contract; preserves original KMZ symbols separately |
| 16 | `gis-code-discovery` | 71 | **`<MISSING>`** | 18 | 3 | `agents/` | **F-15 missing `license: MIT`**, **F-20 extra `agents/` subdir**, **F-17** 3 inline `scripts/` tokens |
| 17 | `gis-data-flow-diagnostics` | 29 | `MIT` | 17 | 0 | — | Crisp import→engine→render→export lineage tracing contract |
| 18 | `gis-desktop-application-development` | 221 | `MIT` | 60 | 0 | — | **Oversized (221 lines, 60 links):** duplicates 9-state machine (`L14–L40`, **F-06**), jumps to shell routes (`L52–L59`) without enforcing `geospatial-engine-selection` gate (`F-02`), mixes build guidance and failure disclaimers (`F-11`) |
| 19 | `gis-desktop-e2e-testing` | 33 | `MIT` | 14 | 0 | — | Clear Windows UIA/Qt/WebView2 T3/T4 evidence rules; native Windows GUI not run in P00 |
| 20 | `gis-development` | 60 | `MIT` | 72 | 0 | `LEGACY_FULL_SKILL.md` | **Core bottlenecks (`F-01, F-02, F-05`):** 42+ row flat table hides engine selection beside desktop (`L20` vs `L30`), L60 forces 17 always-apply docs + jargon, `LEGACY_FULL_SKILL.md` (`125` lines, stale `"39 services"` `L19`, **F-20**) bundled in `npx` installs while 72/72 links fail (`Path A/B`) |
| 21 | `gis-device-context` | 45 | `MIT` | 6 | 0 | — | Clean runtime clock/tz/solar/consented GPS separation |
| 22 | `gis-internationalization-arabic` | 56 | `MIT` | 6 | 0 | — | Rigorous Arabic UTF-8, bidi RTL/LTR, GeoPackage/Shapefile encoding rules |
| 23 | `gis-mobile-application-development` | 61 | `MIT` | 37 | 0 | — | Clean offline-first Android/iOS/GNSS contracts (`10/10` unit tests); native iOS blocked on Windows |
| 24 | `gis-security-guardian` | 69 | `MIT` | 15 | 0 | — | Strong threat/boundary controls; **F-07** invoked flatly across "all tasks" instead of clear stage/event triggers |
| 25 | `gis-ui-command-audit` | 36 | `MIT` | 12 | 0 | — | Clean action/icon traceability spec; **F-18** backing script `scripts/gis_ui_command_audit.py:112` has Bandit `B314` (`ET.fromstring`) |
| 26 | `gis-ui-ux-design-testing` | 42 | `MIT` | 19 | 0 | — | Clear WCAG/keyboard/RTL UX test scope; composes well with Impeccable (`IMPECCABLE_LIVE_COPY_AGENT=off`) |
| 27 | `git-github-repository-engineering` | 17 | `MIT` | 6 | 1 | — | Concise Git/GitHub lifecycle skill; **F-17** 1 inline `scripts/` token; underlying test fails on Windows missing `git` on PATH (`F-14`) |
| 28 | `global-mapper-development` | 47 | `MIT` | 17 | 0 | — | Accurately distinguishes commercial SDK vs GMS/Python vs public GitHub forks |
| 29 | `kml-kmz-engineering` | 142 | **`<MISSING>`** | 16 | 0 | — | **F-15 missing `license: MIT`** in frontmatter; slightly long (`142` lines) though strong Style/StyleMap/KMZ asset fidelity |
| 30 | `mcp-integration-and-tool-orchestration` | 33 | `MIT` | 11 | 0 | — | Clean MCP discovery vs host permission separation |
| 31 | `modern-web-guidance` | 16 | `MIT` | 8 | 0 | — | Ultra-compact Web/UI/UX Pro Max readiness pointer |
| 32 | `prompt-intent-orchestrator` | 82 | `MIT` | 24 | 0 | — | Strong goal-first + bilingual Arabic/English normalization; **F-06** wording encourages regenerating approval per internal plan revision (`L32`) + heavy linked files |
| 33 | `qgis-engine-integration` | 62 | `MIT` | 28 | 1 | — | Solid QGIS Core/GUI/Processing/GPL/ABI boundary; **F-17** 1 inline `scripts/` token; needs clean fork/extension ladder alignment (`P06`) & real QGIS `4.2.3` check (`P08`) |
| 34 | `qgis-plugin-development` | 42 | `MIT` | 6 | 0 | — | Concise PyQGIS Processing/plugin skill; needs P08 real `QGIS 4.2.3` verification (`T2`) |
| 35 | `remote-sensing-pipelines` | 67 | `MIT` | 22 | 0 | — | Rigorous STAC/COG/scale/QA/McFeeters-vs-Gao rules; verify domain suite coverage in P08 |
| 36 | `software-engineering-and-architecture` | 17 | `MIT` | 10 | 0 | — | Compact cross-stack TDD/fitness/Humanizer helper |
| 37 | `spatial-databases` | 27 | `MIT` | 7 | 0 | — | Crisp PostGIS/SpatiaLite GiST/SRID/RLS rules; needs native/SQLite integration cases (`P08`) |
| 38 | `system-capabilities-and-permissions` | 30 | `MIT` | 15 | 0 | — | Clean OS time/GPS/serial/BLE/permission contract |
| 39 | `terrain-hydrology-lidar` | 30 | `MIT` | 18 | 0 | — | Sound vertical datum/DEM rules; **F-07/P07 gap:** live interactive LiDAR point-cloud editing lacks complete desktop UI implementation guidance (`B4` `PARTIAL`) |
| 40 | `visual-asset-discovery-integration` | 45 | **`<MISSING>`** | 11 | 0 | `agents/` | **F-15 missing `license: MIT`**, **F-20 extra `agents/` subdir** |
| 41 | `web-design-development` | 25 | `MIT` | 16 | 0 | — | Clean non-GIS web/SEO/motion skill |

---

## 2. Focus Deep-Dive Answers (v2 Appendix §0.4)

1. **`geospatial-engine-selection` (`skills/geospatial-engine-selection/SKILL.md`):**
   - **Reachability:** Reachable (`L20` of `gis-development/SKILL.md`: *"Engines, forks, stacks"*), also referenced from `agent-decision-tree.md:18` and `prompt-intent-orchestrator/SKILL.md:68`.
   - **Gap (`F-02`, `F-03`):** `SKILL.md` prescribes `discover_engines.py` and `compare_engines.py`, **but** neither `gis-development` nor `gis-desktop-application-development` makes a validated `.gis-build/ENGINE_DECISION.md` + verified spike artifact a hard pre-code gate, AND `scripts/compare_engines.py:224-232` penalizes `Application`/`Fork` (`-0.5`) vs `Library` (`+1.0`).
2. **`gis-desktop-application-development` (`skills/gis-desktop-application-development/SKILL.md`):**
   - **Gap (`F-02`, `F-06`, `F-11`):** Starts with a duplicate 9-state machine (`L14–L40`), jumps straight to curated UI shell routes at `L52–L59` (`C++20/Qt6`, `QGIS Core`, `MapLibre`, `CesiumJS`, `RustGIS`, `adapt OSS`) without checking an approved `ENGINE_DECISION.md`, and stretches to `221` lines (`60` links) mixing build instructions with long "Never claim success merely from" lists.
3. **`clean-room-reference-implementation` (`skills/clean-room-reference-implementation/SKILL.md`):**
   - **Scope & Gap (`F-04`, `F-17`):** Correctly isolates clean-room behavioral parity (`L13–L26`) and ZEarth reference concepts, **but** does not enforce a pre-entry check confirming whether an open-source base application (`Fork-Extend` / `Embed-Engine`) satisfies the requirement first, and `L45–L51` embeds an unbundled external ZEarth path (`scripts/reference_lab_audit.py`).
4. **`prompt-intent-orchestrator` (`skills/prompt-intent-orchestrator/SKILL.md`):**
   - **Gap (`F-06`, `F-05`):** Strong bilingual goal-first normalization (`L15–L36`), **but** `L32` + downstream references encourage repeated approval loops when plan text evolves internally rather than locking ONE P-E approval gate + 3 explicit re-approval triggers (`scope`, `engine/strategy`, `elevated permission`). Also `L19` & `L78` cascade multiple heavy contract docs on every nontrivial entry.
5. **`gis-development` (`skills/gis-development/SKILL.md` + `agent-decision-tree.md` + `repository-wide-skill-orchestration.md`):**
   - **Root bottlenecks (`F-01`, `F-02`, `F-05`):**
     - `SKILL.md:9` and `SKILL.md:60` force **25 always-apply / core links** (`~158` references reachable downstream) without task-profile pruning (`L0` direct answer vs `L1` fix vs `L2` plugin vs `L3` new app -> telemetry in P00 Path C showed `42–51` file reads and `1.1M–2.0M` tokens burned pre-response!).
     - Flat 42-row specialist table places `Desktop` (`L30`) and `Clean-Room` (`L31`) alongside `Selection` (`L20`) without explicit strategy-first ordering for L3 new-app requests.
     - Single-skill installs (`npx skills add ... --skill gis-development`) break **72/72** relative links and still carry `LEGACY_FULL_SKILL.md` (`39 services`).
