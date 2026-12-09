---
name: gis-development
description: Route GIS tasks to ArcGIS, QGIS, raster, remote sensing, KML, desktop, web and API specialists with verifiable tests.
license: MIT
---

# GIS Development — Core Router

See [Index](../../references/gis-skill-index.md) and [Glossary](../../references/glossary.md) (`UI.js`, `AAREF`, `DoneProof`, `T0–T4`). Do **not** batch-load unrelated references on simple tasks.

## Core Rules (Max 5)

1. **Preflight:** Run `python scripts/skill_preflight.py .`; stop loudly on `UNSUPPORTED_PARTIAL`.
2. **Reuse & Honesty:** Inspect existing repo/project files first; keep inputs intact; mark absent native runs **`NOT RUN`**.
3. **Depth (`L0–L5`):** Skip plan ceremony on trivial `L0`/`L1` queries; run full pipeline on `L2–L5`.
4. **Strategy Gate (`G1`):** On `L3+` new apps, forks, or desktop builds, load [Selection](../geospatial-engine-selection/SKILL.md) **before** picking UI shells — weigh OSS Base Apps vs Engine Libraries.
5. **Single Owner & Triggers:** Pick `1` primary specialist; trigger [Security](../gis-security-guardian/SKILL.md) and [DoneProof](../completion-evidence/SKILL.md) on risk events (untrusted input, installs, packaging, release).

## Pipeline (`P-A..P-H`):
Preflight (`skill_preflight.py`, `toolchain_discovery.py`) -> Intent ([Intent](../prompt-intent-orchestrator/SKILL.md), `L2+`) -> Existing Reuse -> Strategy Gate `G1` ([Selection](../geospatial-engine-selection/SKILL.md)) -> Approval `G2` (once per scope) -> Execute **1** owner -> Verify `G3` (`T0–T4`, [Security](../gis-security-guardian/SKILL.md), [DoneProof](../completion-evidence/SKILL.md)) -> [Journal](../agent-development-journal/SKILL.md).

## On-Demand Specialists (Load Matched Owner Only)

| Task / Intent | Owner (load only on match) |
| --- | --- |
| Engines, forks, stacks (`G1`) | [Selection](../geospatial-engine-selection/SKILL.md) |
| Desktop CAD/GIS (`G1` first) | [Desktop](../gis-desktop-application-development/SKILL.md) |
| Clean-room UI parity | [Clean-Room](../clean-room-reference-implementation/SKILL.md) |
| QGIS engine / source fork | [QGIS Engine](../qgis-engine-integration/SKILL.md) |
| QGIS plugin / Processing | [Plugin](../qgis-plugin-development/SKILL.md) |
| ArcGIS Pro `.pyt` / ArcMap | [ArcGIS](../arcgis-toolbox-engineering/SKILL.md) |
| Global Mapper `.gms` / SDK | [Global Mapper](../global-mapper-development/SKILL.md) |
| Web 2D/3D (`MapLibre`/`Cesium`) | [Web GIS](../geospatial-web-mapping/SKILL.md) |
| HTML UI / Websites (`Impeccable #1`) | [Modern Web](../modern-web-guidance/SKILL.md) · [Web Design](../web-design-development/SKILL.md) |
| Mobile Android/iOS, GNSS | [Mobile](../gis-mobile-application-development/SKILL.md) |
| KML/KMZ, Earth, Wayback | [KML](../kml-kmz-engineering/SKILL.md) · [Earth](../../references/google-earth-pro-engineering.md) · [Timeline](../../references/historical-imagery-timeline.md) |
| GDAL/GeoPandas vector/raster | [Data Proc](../geospatial-data-processing/SKILL.md) |
| WKID / CRS / vertical datum | [CRS](../coordinate-reference-systems/SKILL.md) |
| STAC, COG, RS / 6-domain sci | [Pipelines](../remote-sensing-pipelines/SKILL.md) · [Research](../automated-geospatial-research/SKILL.md) |
| DEM, hydrology, LiDAR/PDAL | [Terrain](../terrain-hydrology-lidar/SKILL.md) |
| PostGIS / SpatiaLite SQL | [Spatial DB](../spatial-databases/SKILL.md) |
| Symbology & print layout | [Cartography](../gis-cartography-symbology/SKILL.md) |
| Free APIs / data discovery | [API](../geospatial-api-integration/SKILL.md) · [Discovery](../geospatial-data-discovery/SKILL.md) · [Catalogs](../geospatial-data-catalogs/SKILL.md) |
| SDK snippets / recipes | [Code](../gis-code-discovery/SKILL.md) |
| Arabic RTL/BiDi & UTF-8 | [Arabic i18n](../gis-internationalization-arabic/SKILL.md) |
| UI Cmd / Data Flow / E2E / UX | [Cmd Audit](../gis-ui-command-audit/SKILL.md) · [Data Flow](../gis-data-flow-diagnostics/SKILL.md) · [Desktop E2E](../gis-desktop-e2e-testing/SKILL.md) · [UI/UX](../gis-ui-ux-design-testing/SKILL.md) |
| Diagrams (HTML/Archify) | [Arch Viz](../gis-architecture-visualization/SKILL.md) (cond.) |
| Images, icons & attribution | [Visual Assets](../visual-asset-discovery-integration/SKILL.md) |
| AI agents / MCP / Device / OS | [Agents](../geospatial-ai-agents/SKILL.md) · [MCP](../mcp-integration-and-tool-orchestration/SKILL.md) · [Device Context](../gis-device-context/SKILL.md) · [Permissions](../system-capabilities-and-permissions/SKILL.md) |
| SWE fitness / Git lifecycle | [SWE/Arch](../software-engineering-and-architecture/SKILL.md) · [Git/GitHub](../git-github-repository-engineering/SKILL.md) |

## Trigger-Loaded Contracts (Load Only When Triggered)

[Contract](../../references/repository-wide-skill-orchestration.md) · [Free-First](../../references/free-first-policy.md) · [Tree](../../references/agent-decision-tree.md) · [Full Guide](../../references/gis-development-full-guidance.md) · [Sources](../../references/gis-software-source-registry.md) · [UI/Engine](../../references/ui-engine-architecture-contract.md) · [Sec](../../references/geospatial-security.md) · [Perf](../../references/geospatial-performance.md) · [Anti-Patterns](../../references/gis-antipatterns.md) · [Wizard](../../project-wizard.html).
