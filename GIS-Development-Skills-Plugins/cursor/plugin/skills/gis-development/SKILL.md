---
name: gis-development
description: Route GIS tasks to ArcGIS, QGIS, raster, remote sensing, KML, desktop, web and API specialists with verifiable tests.
license: MIT
---

# GIS Development — Agent Router

**Core:** [Free-first](../../references/free-first-policy.md) · [DEM](../../examples/terrain-slope/README.md) · [STAC](../../examples/stac-offline/README.md) · [Contract](../../references/repository-wide-skill-orchestration.md) · [Intent](../prompt-intent-orchestrator/SKILL.md) · [Route tree](../../references/agent-decision-tree.md) · [Effort](../../references/portable-execution-guidance.md) · [UI.js](../../references/ui-engine-architecture-contract.md) (rendering != analysis).

## Choose specialists

| Task | Read first |
| --- | --- |
| ArcMap 10.x | [Toolbox](../arcgis-toolbox-engineering/SKILL.md) · [Legacy](../../references/arcmap-legacy.md) |
| ArcPy / PYT | [Toolbox](../arcgis-toolbox-engineering/SKILL.md) |
| ArcGIS Pro SDK / C# | [Pro](../../references/arcgis-pro.md) · [Code](../gis-code-discovery/SKILL.md) |
| Global Mapper | [Global Mapper](../global-mapper-development/SKILL.md) |
| QGIS plugin / algorithm | [Plugin](../qgis-plugin-development/SKILL.md) |
| Engines, forks, stacks | [Selection](../geospatial-engine-selection/SKILL.md) |
| QGIS engine | [Engine](../qgis-engine-integration/SKILL.md) |
| PostGIS / SpatiaLite | [Spatial DB](../spatial-databases/SKILL.md) |
| Raster / vector / GDAL | [Data Proc](../geospatial-data-processing/SKILL.md) |
| Remote sensing | [Pipelines](../remote-sensing-pipelines/SKILL.md) |
| 6-domain science (AreaGIS) | [Research](../automated-geospatial-research/SKILL.md) |
| Web 2D/3D, MapLibre, Cesium | [Web GIS](../geospatial-web-mapping/SKILL.md) |
| Web UI, SEO, ANIM, Impeccable #1 | [Web Design](../web-design-development/SKILL.md) |
| Git, PRs, SemVer, GitHub | [Git/GitHub](../git-github-repository-engineering/SKILL.md) |
| HTML / browser UI | [Modern Web](../modern-web-guidance/SKILL.md) + UI/UX Pro Max |
| Standalone CAD/GIS | [Desktop](../gis-desktop-application-development/SKILL.md) |
| Clean-room reference parity | [Clean-Room](../clean-room-reference-implementation/SKILL.md) |
| Android/iOS, GNSS, offline | [Mobile](../gis-mobile-application-development/SKILL.md) |
| Commands / dead controls | [Cmd Audit](../gis-ui-command-audit/SKILL.md) |
| Windows UI / WebView2 / MSI | [Desktop E2E](../gis-desktop-e2e-testing/SKILL.md) |
| Provenance / missing layers | [Data Flow](../gis-data-flow-diagnostics/SKILL.md) |
| Images, logos, icons | [Visual Assets](../visual-asset-discovery-integration/SKILL.md) |
| SDK snippets / examples | [Code Discovery](../gis-code-discovery/SKILL.md) |
| Architecture fitness, TDD, Humanizer | [SWE/Arch](../software-engineering-and-architecture/SKILL.md) |
| UI/UX, keyboard, a11y | [UI/UX](../gis-ui-ux-design-testing/SKILL.md) |
| External data discovery | [Discovery](../geospatial-data-discovery/SKILL.md) |
| Directories / STAC | [Catalogs](../geospatial-data-catalogs/SKILL.md) |
| GIS AI agents | [Agents](../geospatial-ai-agents/SKILL.md) |
| Architecture diagrams | [Arch Viz](../gis-architecture-visualization/SKILL.md) (cond.) |
| MCP / native tool fallback | [MCP](../mcp-integration-and-tool-orchestration/SKILL.md) |
| DEM, hydrology, LiDAR | [Terrain](../terrain-hydrology-lidar/SKILL.md) |
| Security, untrusted inputs | [Security](../gis-security-guardian/SKILL.md) (all tasks) |
| GIS HTTP APIs | [API](../geospatial-api-integration/SKILL.md) |
| Geocoding | [API](../geospatial-api-integration/SKILL.md) · [Providers](../../references/geocoding-place-search.md) |
| Gazetteer / labels | [Gazetteer](../../references/world-gazetteer-reference-layer.md) |
| WKID / CRS / vertical datum | [CRS](../coordinate-reference-systems/SKILL.md) |
| Symbology / map layout | [Cartography](../gis-cartography-symbology/SKILL.md) |
| OS permissions, sensors | [Permissions](../system-capabilities-and-permissions/SKILL.md) |
| Device time / GPS / sun | [Device Context](../gis-device-context/SKILL.md) |
| KML/KMZ, Earth, Wayback | [KML](../kml-kmz-engineering/SKILL.md) · [Earth](../../references/google-earth-pro-engineering.md) · [Timeline](../../references/historical-imagery-timeline.md) |

[Planner](../../project-wizard.html) · [Arabic i18n](../gis-internationalization-arabic/SKILL.md) · [QA](../../docs/PERFORMANCE_RELIABILITY.md).

## Rules (always apply)

[MCP](../../references/mcp-integration-workflow.md) preflight; [contract](../../references/repository-wide-skill-orchestration.md), [matrix](../../references/orchestration/skill-activation-matrix.json), [evidence](../../references/software-engineering/activation-evidence-contract.md), [AAREF](../../references/agent-reasoning/adaptive-controller.md), [science](../../references/agent-reasoning/scientific-gis-reasoning.md), [GIS](../../references/gis-development-full-guidance.md), [security](../gis-security-guardian/SKILL.md); verify via [DoneProof](../completion-evidence/SKILL.md), [T0–T4](../../templates/GIS_ACCEPTANCE_REPORT.md), [validator](../../scripts/validate_evidence.py), [sec](../../references/geospatial-security.md), [perf](../../references/geospatial-performance.md), [sources](../../references/gis-software-source-registry.md), [antipatterns](../../references/gis-antipatterns.md), [preflight](../../references/project-governance-workflow.md).
