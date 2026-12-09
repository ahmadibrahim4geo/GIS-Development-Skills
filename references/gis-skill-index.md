# GIS Development Skills — Complete Directory (`41` Skills)

Use [skills/gis-development/SKILL.md](../skills/gis-development/SKILL.md) as the compact router. Load only the domain owner(s) needed for the active task (`1` primary owner per capability per [ownership-matrix.json](orchestration/ownership-matrix.json)). Consult [glossary.md](glossary.md) for shorthand definitions (`UI.js`, `AAREF`, `DoneProof`, `T0–T4`).

## 1. Core Orchestration & Governance (`5` skills)

| Skill | Owner Scope | When Triggered |
| --- | --- | --- |
| [`gis-development`](../skills/gis-development/SKILL.md) | Suite router & 8-stage coordinator (`P-A..P-H`) | Entry point for every GIS request |
| [`prompt-intent-orchestrator`](../skills/prompt-intent-orchestrator/SKILL.md) | Goal capture, `L0–L5` depth, dependency planning & `G2` intake | `L2+` or ambiguous/multi-step requests |
| [`gis-security-guardian`](../skills/gis-security-guardian/SKILL.md) | Security gates, untrusted input checks, secrets, network/install safety | Event-triggered on untrusted GIS/code files, installs, APIs, packaging, release |
| [`completion-evidence`](../skills/completion-evidence/SKILL.md) | DoneProof acceptance verification & `T0–T4` truthfulness (`G3`) | Before any completion, fix, merge, or release claim |
| [`agent-development-journal`](../skills/agent-development-journal/SKILL.md) | Append-only hash-chained project development log | Substantial multi-step work & phase handoffs |

## 2. Architecture, Engine Strategy & Code Discovery (`4` skills)

| Skill | Owner Scope | When Triggered |
| --- | --- | --- |
| [`geospatial-engine-selection`](../skills/geospatial-engine-selection/SKILL.md) | `G1` strategy gate, Base App vs Engine Library choice, license & stack scoring | New apps, architecture selection, forks, stack replacement |
| [`clean-room-reference-implementation`](../skills/clean-room-reference-implementation/SKILL.md) | Spec-driven clean-room UI/workflow design (checking OSS alternatives first) | Behavioral parity with proprietary or external reference software |
| [`gis-code-discovery`](../skills/gis-code-discovery/SKILL.md) | Discover, evaluate license/version fit, and adapt SDK snippets & recipes | Snippet lookup, cookbook algorithms |
| [`software-engineering-and-architecture`](../skills/software-engineering-and-architecture/SKILL.md) | Refactoring, modularity fitness, TDD, systematic debugging, doc clarity | Cross-module engineering & code health |

## 3. Desktop, QGIS, ArcGIS & Global Mapper (`7` skills)

| Skill | Owner Scope | When Triggered |
| --- | --- | --- |
| [`gis-desktop-application-development`](../skills/gis-desktop-application-development/SKILL.md) | Desktop GIS app shell/rendering implementation (`Qt6`/`WPF`/`.NET` after `G1`) | Implementing desktop GIS apps after strategy approval |
| [`qgis-engine-integration`](../skills/qgis-engine-integration/SKILL.md) | Embed QGIS Core/Processing/Server or audit QGIS source fork cleanup | QGIS-backed desktop engines, source forks |
| [`qgis-plugin-development`](../skills/qgis-plugin-development/SKILL.md) | PyQGIS plugins, Processing algorithms, dock/ribbon widgets | Extending QGIS itself inside Python plugins |
| [`arcgis-toolbox-engineering`](../skills/arcgis-toolbox-engineering/SKILL.md) | ArcGIS Pro `.pyt`/ArcPy (`Python 3`) & legacy ArcMap (`Python 2.7`) tools | ArcGIS Desktop/Pro toolboxes & QA |
| [`global-mapper-development`](../skills/global-mapper-development/SKILL.md) | Global Mapper `.gms`, Python automation, SDK integration bounds | Global Mapper scripting & SDK tasks |

## 4. Web, Mobile, KML/KMZ & Localization (`7` skills)

| Skill | Owner Scope | When Triggered |
| --- | --- | --- |
| [`geospatial-web-mapping`](../skills/geospatial-web-mapping/SKILL.md) | 2D/3D MapLibre, OpenLayers, Leaflet, CesiumJS web maps | Interactive web/WebView2 mapping |
| [`modern-web-guidance`](../skills/modern-web-guidance/SKILL.md) | Paired HTML/browser UI accessibility & responsive verification | Standalone HTML or browser frontends |
| [`web-design-development`](../skills/web-design-development/SKILL.md) | Impeccable `#1` design, `UDIES` UX scoring, SEO, `ANIM` motion | Non-GIS or landing/product web design |
| [`gis-mobile-application-development`](../skills/gis-mobile-application-development/SKILL.md) | Offline-first Android/iOS field GIS, GNSS, sync & auth | Mobile GIS apps & device verification |
| [`kml-kmz-engineering`](../skills/kml-kmz-engineering/SKILL.md) | KML/KMZ style/icon/folder/gx preservation & round-trip fidelity | Importing, editing, rendering, exporting KML/KMZ |
| [`gis-internationalization-arabic`](../skills/gis-internationalization-arabic/SKILL.md) | Arabic RTL/BiDi UI, UTF-8 shapefile/GPKG attributes, map labels | Bilingual RTL/LTR UI & Arabic geodata |
| [`visual-asset-discovery-integration`](../skills/visual-asset-discovery-integration/SKILL.md) | Verified icons, logos, thumbnails, brand & media licensing | Requested UI visuals & icons |

## 5. Spatial Data, CRS, Cartography, RS & AI (`10` skills)

| Skill | Owner Scope | When Triggered |
| --- | --- | --- |
| [`geospatial-data-processing`](../skills/geospatial-data-processing/SKILL.md) | GDAL/GeoPandas/Rasterio/Shapely vector & raster batch pipelines | Data conversion, overlay, clipping, QA |
| [`coordinate-reference-systems`](../skills/coordinate-reference-systems/SKILL.md) | EPSG/PROJ definitions, datum transforms, units, vertical datums | CRS reprojection vs assignment, height units |
| [`remote-sensing-pipelines`](../skills/remote-sensing-pipelines/SKILL.md) | STAC, COG, Earth Engine, cloud masks, band scaling, indices | Satellite/climate raster workflows |
| [`automated-geospatial-research`](../skills/automated-geospatial-research/SKILL.md) | 6-domain scientific GIS studies (flood, LULC, landslide, crop, urban, health) | Scientific modeling & reproducible studies |
| [`terrain-hydrology-lidar`](../skills/terrain-hydrology-lidar/SKILL.md) | DEM, slope, watersheds, contours, bathymetry, LiDAR/PDAL | Elevation, hydrology & point-cloud tasks |
| [`spatial-databases`](../skills/spatial-databases/SKILL.md) | PostGIS/SpatiaLite schema, GiST/R-Tree indexes, migrations, EXPLAIN | Spatial SQL databases |
| [`geospatial-data-catalogs`](../skills/geospatial-data-catalogs/SKILL.md) | Dataset directories, STAC metadata, coverage & license checks | Selecting verified geodata portals |
| [`geospatial-data-discovery`](../skills/geospatial-data-discovery/SKILL.md) | Choosing fit-for-purpose open datasets & API providers | Finding data sources by extent/resolution/license |
| [`geospatial-api-integration`](../skills/geospatial-api-integration/SKILL.md) | Production adapters for free/public REST, OGC, routing & climate APIs | Live API integration with quotas & keys |
| [`gis-cartography-symbology`](../skills/gis-cartography-symbology/SKILL.md) | Renderers, color ramps, labels, style specs, print layouts | Cartographic styling & accessible colors |

## 6. UI Quality, System Context, MCP & Repo Lifecycle (`8` skills)

| Skill | Owner Scope | When Triggered |
| --- | --- | --- |
| [`gis-architecture-visualization`](../skills/gis-architecture-visualization/SKILL.md) | Interactive HTML architecture/workflow diagrams (Archify) | Explicit diagram requests or cross-component reviews |
| [`gis-ui-command-audit`](../skills/gis-ui-command-audit/SKILL.md) | Menu/ribbon/shortcut inventory & dead-control diagnostics | Auditing existing desktop/web UI commands |
| [`gis-data-flow-diagnostics`](../skills/gis-data-flow-diagnostics/SKILL.md) | Import -> CRS -> engine -> render -> save -> readback tracing | Diagnosing layer/state/corruption bugs |
| [`gis-desktop-e2e-testing`](../skills/gis-desktop-e2e-testing/SKILL.md) | Real Windows/Qt/WebView2 UI Automation & installer verification | Running/designing desktop runtime E2E tests |
| [`gis-ui-ux-design-testing`](../skills/gis-ui-ux-design-testing/SKILL.md) | Accessible GIS interface ergonomics, keyboard, RTL/LTR & visual checks | UI/UX reviews & accessibility audits |
| [`gis-device-context`](../skills/gis-device-context/SKILL.md) | Normalized system clock/timezone, solar angle & consented location | Time/sunlight/location-aware simulation |
| [`system-capabilities-and-permissions`](../skills/system-capabilities-and-permissions/SKILL.md) | Cross-platform least-privilege permissions (`GPS`, files, serial, BLE, camera) | Device hardware/permission requests |
| [`mcp-integration-and-tool-orchestration`](../skills/mcp-integration-and-tool-orchestration/SKILL.md) | Discovering host MCP/native tools, schema validation & fallback routing | Multi-tool agent orchestration via MCP |
| [`git-github-repository-engineering`](../skills/git-github-repository-engineering/SKILL.md) | Working-tree audit, secret/LFS guards, atomic commits, PRs & releases | Git status, staging, commits, releases |
| [`geospatial-ai-agents`](../skills/geospatial-ai-agents/SKILL.md) | Safe auditable PyQGIS/STAC/GeoAI agent workflows & confirmation gates | Building autonomous GIS agents |
