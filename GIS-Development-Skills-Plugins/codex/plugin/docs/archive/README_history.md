# Archived README Release Chronicle (Historical Only)

> **Archival Notice:** This document preserves historical release sections moved out of `README.md` and `README.ar.md` during Phase P11 documentation compression. Numbers inside dated sections reflect historical snapshots at those milestones; see [`docs/generated/COUNTS.md`](../generated/COUNTS.md) and [`CHANGELOG.md`](../../CHANGELOG.md) for current live inventory.

---

## English Release Chronicle (2026-10 to 2026-12)

## Universal Desktop CAD/GIS & Geoprocessing Engineering Standards (November 2026)

This repository now provides a unified, production-grade engineering standard for building native desktop CAD/GIS applications, geoprocessing tools, and AI copilot systems, incorporating specifications from 78 open-source repositories, 7 industry benchmarks, interactive prototypes, and local software projects:
- **Native Architecture & Dark CAD UX**: C++20/Qt6 widgets, 64-bit double precision, Camera-Relative Local Render Origin shifting, SARibbon contextual tabs, Qt Advanced Docking System panels, QtPropertyBrowser, and locked metric scales (1:500–1:5000). See [native desktop architecture](../../references/native-cad-gis-desktop-architecture.md).
- **Parametric Hierarchy & Topology**: 8-layer spatial data hierarchy, relational DAG cascading engine, ASAM OpenDRIVE clothoids and road cross-sections (Streetmix style), polygon triangulation with holes (`earcut.hpp`), setbacks (`Clipper2`), and 4 subsurface utilities (sanitary, stormwater with gully spacing, water, electrical). See [parametric spatial modeling](../../references/urban-hierarchy-parametric-modeling.md).
- **Multi-Physics Engineering Simulation**: Astronomical solar position and shadow projection (Ladybug concepts), stormwater runoff D8 hydrology and roadway gully spacing (SmartGully patterns), and microscopic traffic simulation (Eclipse SUMO XML). See [simulation engines](../../references/urban-simulation-engines.md).
- **Reversible AI Copilot & Export Studio**: Mandatory `QUndoStack` / `QUndoCommand` reversibility (`Ctrl+Z`), strict C++ JSON Schema validation (`pboettch/json-schema-validator`), selection context awareness, ISO A0–A4 true-scale plotting (`Smart Plot PDF`), 3D flythrough cameras (`Contour`), and vector roundtrips (GPKG, DXF, glTF, CityJSON, IFC 4.3). See [reversible CAD copilot](../../references/reversible-cad-ai-copilot.md) and [export studio](../../references/urban-export-studio.md).
- **Token Optimization & Context Memory**: Ponytail (pre-coding), Caveman (surgical patches), Token Optimizer (cleanup), and modular 5-file `context/` directory architecture. See [token optimization triad](../../references/token-optimization-triad.md) and [context memory architecture](../../references/agent-context-memory-architecture.md).
- **Comprehensive Registry & Audit**: [urban design source registry](../../references/urban-design-source-registry.json) (78 repositories), [sources guide](../../references/urban-design-sources.md), and [competency coverage](../../references/urban-design-competency-coverage.md).

## Architecture & Workflow Visualization — Archify (27 October 2026)

Use the [shared visualization specialist](../../skills/gis-architecture-visualization/SKILL.md) through the main GIS router for diagram explanations, reviewed multi-component designs, cross-component diagnosis or structural changes. The agent chooses it when useful, keeps the domain owner, discovers the external Archify runtime and returns editable JSON + interactive HTML with real check evidence. Simple isolated edits and text-only requests skip diagrams.

Ask: “Explain my project's architecture as an interactive diagram; show responsibilities and command/data paths, and distinguish proposed, source-reviewed and runtime-observed claims.” [Invocation/runtime guide](../../references/archify-integration.md) · [interactive declared-workflow example](../../examples/architecture-visualization/skill-routing.html) · [draft handoff](../../examples/architecture-visualization/plan.example.json). Original integration guidance is MIT; reviewed Archify 3.2.0 uses Apache-2.0/component terms. Runtime/browser availability and incomplete upstream Arabic RTL support are explicit. Diagram checks do not prove native GIS execution.

## Clean-Room Reference Development — ZEarth pilot (26 October 2026)

The [Clean-Room Reference Implementation specialist](../../skills/clean-room-reference-implementation/SKILL.md) now routes observation of permitted reference software into implementation-neutral specifications, independent code, measurable tests, and provenance/licensing approval. It is connected to the [GIS domain router](../../skills/gis-development/SKILL.md) and the offline [intent router](../../scripts/intent_router.py). See the [ZEarth 12-role source evidence lab](https://github.com/ahmadibrahim4geo/Z-EARTH/tree/main/docs/google-earth-reference), [comparison matrix](https://github.com/ahmadibrahim4geo/Z-EARTH/blob/main/docs/google-earth-reference/FEATURE_PARITY_MATRIX.md), and [cloud feature implementation](https://github.com/ahmadibrahim4geo/Z-EARTH/blob/main/src/ZEarth.Globe/Assets/cloud-layer.js). Source-audit roles and CI checks are not independent AI workers or runtime parity proofs. Native Windows evidence is still required for rendering and commands.

## MCP Tool Orchestration — optional AI agent execution adapters (26 October 2026)

The new [MCP Integration & Tool Orchestration skill](../../skills/mcp-integration-and-tool-orchestration/SKILL.md) lets the reviewed GIS plan route **declared capabilities** to host-discovered MCP servers or authorized native tools, with least-privilege side-effect scopes, explicit fallback and blocked states. [Architecture and command/data flow](../../references/mcp-integration-workflow.md) · [capability taxonomy](../../references/mcp-capability-registry.json) · [offline candidate router](../../scripts/mcp_tool_router.py) · [fictional example](../../examples/mcp-tool-routing/README.md). Integrates with Intent → GIS Router → MCP candidates → Security/host permissions → domain execution → native readback/DoneProof → Journal. **No MCP server or GIS runtime is installed or tested by this skill; a JSON candidate is not permission or execution evidence.**

```bash
python scripts/mcp_tool_router.py --plan examples/mcp-tool-routing/plan.example.json --inventory examples/mcp-tool-routing/inventory.example.json
python scripts/intent_router.py --plan examples/mcp-tool-routing/plan.example.json --workflow --mcp-inventory examples/mcp-tool-routing/inventory.example.json --format json
```

## GIS Mobile Application Development

Use the [standalone Android/iOS Mobile GIS skill](../../skills/gis-mobile-application-development/SKILL.md) with [architecture](../../references/mobile-gis-architecture.md), [offline edit and conflict-safe synchronization](../../references/mobile-gis-offline-sync.md), [secure sign-in/session handling](../../references/mobile-gis-authentication.md), and the [device testing matrix](../../references/mobile-gis-device-test-matrix.md). The [Project Wizard](../../project-wizard.html) now routes mobile workflows and captures Android/iOS, offline and authentication choices. The deterministic [offline T1 fixture](../../examples/mobile-gis/README.md) is not a tested mobile binary or successful hardware GNSS/login flow.

## GIS Software & Source Code Registry — 26 October 2026

The [GIS source code selection guide](../../references/gis-software-source-registry.md) routes developers to complete **desktop, web and mobile GIS applications**, reusable rendering/processing engines, spatial servers and scientific libraries. The existing [searchable project catalog](../../references/project-catalog.json) is the **single machine-readable source of truth** (464 curated GitHub repositories paired 1:1 with engine capability profiles); browse its live entries via the [bilingual Explorer](../../explorer.html#catalog). A public URL or preliminary license metadata is not a build, deployment or license audit: confirm upstream source permissions, exact versions and native tests before reuse.

A practical development skill and curated reference hub for building reliable ArcGIS tools, QGIS plugins, 2D/3D mapping experiences, desktop applications, and geospatial data workflows.

**New QGIS Engine Integration:** [specialist skill](../../skills/qgis-engine-integration/SKILL.md) · [official QGIS architecture and upstream repositories](../../references/qgis-engine-integration.md) · [native PyQGIS GeoPackage smoke test](../../examples/qgis-engine/README.md). Covers Core/GUI/Processing/3D/Server and optional cross-platform processing adapters without imposing a renderer; native execution and distribution require separate tests and license review.

<table width="100%">
  <tr>
    <td align="center" valign="top" width="16%">
      <a href="../../skills/arcgis-toolbox-engineering/SKILL.md"><img src="assets/readme-tools.svg" alt="" width="48" height="48"><br><strong>GIS Tools</strong></a><br>
      <sub>ArcGIS, QGIS<br>and Python tools</sub>
    </td>
    <td align="center" valign="top" width="16%">
      <a href="../../references/free-geospatial-apis.md"><img src="assets/readme-apis.svg" alt="" width="48" height="48"><br><strong>Geospatial APIs</strong></a><br>
      <sub>Datasets and<br>web services</sub>
    </td>
    <td align="center" valign="top" width="16%">
      <a href="../../skills/gis-development/SKILL.md"><img src="assets/readme-development.svg" alt="" width="48" height="48"><br><strong>Development</strong></a><br>
      <sub>Skills, examples<br>and templates</sub>
    </td>
    <td align="center" valign="top" width="16%">
      <a href="../../skills/geospatial-web-mapping/SKILL.md"><img src="assets/readme-maps.svg" alt="" width="48" height="48"><br><strong>Maps & 3D</strong></a><br>
      <sub>2D/3D mapping<br>and visualization</sub>
    </td>
    <td align="center" valign="top" width="16%">
      <a href="../../skills/gis-desktop-application-development/SKILL.md"><img src="assets/readme-desktop.svg" alt="" width="48" height="48"><br><strong>Desktop Apps</strong></a><br>
      <sub>Standalone GIS<br>applications</sub>
    </td>
    <td align="center" valign="top" width="16%">
      <a href="references"><img src="assets/readme-guides.svg" alt="" width="48" height="48"><br><strong>Guides & References</strong></a><br>
      <sub>Curated resources<br>and best practices</sub>
    </td>
  </tr>
</table>

<p align="center"><strong>41 installable GIS skills</strong> · <strong>464 curated geospatial references</strong> · <strong>53 public API sources</strong> · <strong>26 curated data repositories</strong></p>

<p align="center">
  <a href="../../README.ar.md">العربية</a> ·
  <a href="../../skills/gis-development/SKILL.md">Install the core skill</a> ·
  <a href="../../references/project-catalog.json">Explore project catalog</a> ·
  <a href="../../CONTRIBUTING.md">Contribute</a> ·
  <a href="https://ahmadibrahim4geo.github.io/GIS-Development-Skills/">Project website ↗</a>
</p>

## End-to-end ownership and publication checks — 26 October 2026

**41 installable skills; one accountable specialist per task.** The complete handoff is: **original prompt → reviewed goal/criteria → GIS Router + domain owner → Security preflight → authorized execution → command/data/native tests → DoneProof evidence vs original plan → Development Journal → user delivery**. [Responsibility matrix](../../references/repository-wide-skill-orchestration.md), [release readiness audit](../../docs/RELEASE_READINESS_AUDIT_2026-10-26.md) and [publishing checklist](../../PUBLISHING.md) explain what each component actually does.

For control handlers use [UI Command Audit](../../skills/gis-ui-command-audit/SKILL.md); for import → engine → render → save/export → readback use [GIS Data Flow Diagnostics](../../skills/gis-data-flow-diagnostics/SKILL.md). Native desktop/mobile tests are separate. Skill instructions do **not** grant OS permissions, run agents or make unobserved work real.

```bash
python scripts/audit_skill_graph.py
python scripts/build_manifest.py --check
python -m unittest discover -s tests -v
# Only after real tests and an original reviewed plan:
python scripts/verify_completion.py report.json --plan reviewed-plan.json --require-verified
```

The final checker confirms report/plan **consistency**, not that logs or external side effects are genuine. T2–T4 remain NOT RUN unless real host/runtime evidence exists.

## DoneProof — Evidence Before Completion (26 October 2026)

[DoneProof](../../skills/completion-evidence/SKILL.md) is a cross-cutting skill that maps **each acceptance criterion** to fresh, current-revision observed evidence before claiming work done, fixed, merged or sent. Its [stdlib report checker](../../scripts/verify_completion.py) validates JSON consistency **not genuine tool execution**. See the [protocol](../../references/doneproof-verification-protocol.md), [example](../../templates/doneproof.example.json) and [OpenAI Skill Creator / Superpowers review](../../references/skill-creator-superpowers-review.md). GIS T0–T4 evidence requirements remain unchanged.

## Agent Development Journal & Project Memory — 25 October 2026

The new [Agent Development Journal skill](../../skills/agent-development-journal/SKILL.md) adds project-local **numbered reports** for every user requirement, implementation milestone, revision, cancellation and verification. Its [offline Python journal tool](../../scripts/development_journal.py) creates immutable linked JSON records and generated Markdown reports/INDEX.md/STATE.md in each target project's `.agent-development-log/`. See [recovery and lifecycle](../../references/agent-development-journal-guide.md), [external skills comparison](../../references/agent-memory-skill-references.md) and [offline example](../../examples/development-journal/README.md).

Reviewed inspirations: [Planning with Files](https://github.com/OthmanAdi/planning-with-files), [Superpowers](https://github.com/obra/superpowers), [GitHub Spec Kit](https://github.com/github/spec-kit), without copying their hooks or tools. The **hosting agent must invoke the logger** at action checkpoints; it does not automatically monitor processes, execute code or reverse Git commits.

## Four GIS UI quality engineering skills — 26 October 2026

The repository includes **41 installable GIS specialist skills**, including four independent but interoperable quality workflows:

- [GIS UI Command Audit](../../skills/gis-ui-command-audit/SKILL.md): inspect menu/Ribbon/icon declarations and command bindings with a [read-only offline scanner](../../scripts/gis_ui_command_audit.py).
- [GIS Desktop E2E Testing](../../skills/gis-desktop-e2e-testing/SKILL.md): native Windows UI Automation and WebView2 acceptance workflow, with real-host T3/T4 evidence required.
- [GIS Data Flow Diagnostics](../../skills/gis-data-flow-diagnostics/SKILL.md): track import → CRS → engine → scene → save/export/readback using an [offline synthetic trace checker](../../scripts/gis_data_flow_diagnostics.py).
- [GIS UI/UX Design & Testing](../../skills/gis-ui-ux-design-testing/SKILL.md): accessible layouts, RTL/LTR, real functional controls, high DPI and visual/usability tests.

The [shared ownership and data contract](../../references/gis-ui-quality-coordination.md) carries stable command and trace IDs across specialists. The [upstream tools guide](../../references/gis-ui-quality-upstream-sources.md) identifies actual open-source source repositories; no upstream software is bundled or claimed native-tested. [Project Wizard](../../project-wizard.html) can optionally route a draft plan through one/all four without bypassing security.

## Goal-first prompt → GIS workflow (26 October 2026)

A GIS development prompt now has a dedicated **goal → outcomes → acceptance → specialist routing → security preflight → ordered execution → verification** path. The [offline workflow compiler](../../scripts/intent_router.py) converts an AI-reviewed JSON plan into a deterministic **nonexecuting** blueprint, and the [bilingual Project Wizard](../../project-wizard.html) can capture the intended user goal and observable success criteria and export a **draft JSON plan** that the offline compiler can validate (without executing it). Read the [shared contract](../../references/repository-wide-skill-orchestration.md) and [intent guide](../../references/intent-orchestration-workflow.md). The AI host must still interpret the request, obtain actual permission, invoke real tools and report real results.

## Prompt Intent & Execution Orchestrator — 25 October 2026

The new [installable orchestration skill](../../skills/prompt-intent-orchestrator/SKILL.md) converts informal Arabic/English requests into explicit, testable requirements and task dependencies. Users review, edit and approve each plan revision before implementation. The agent then selects [existing GIS specialists](../../skills/gis-development/SKILL.md), actual available tools, [GIS Security Guardian](../../skills/gis-security-guardian/SKILL.md), and T0–T4 acceptance tests.

Read the [workflow contract](../../references/intent-orchestration-workflow.md), [ZEarth example plan](../../examples/intent-orchestrator/README.md) and [offline JSON validator / keyword hints](../../scripts/intent_router.py). The helper is **not** an AI model, does not authenticate user approval and does not execute GIS software; native behavior still requires host tests.

## Google Earth Pro engineering and historical imagery — 2026-10-25

The [Google Earth Pro engineering reference](../../references/google-earth-pro-engineering.md) extracts practical, independently implementable features from the historical [Google Earth Blog](https://www.gearthblog.com/): Places drag/drop and bulk actions, NetworkLink/Region/LOD, KML/KMZ fidelity, tours, elevation profiles and raster overlays. The dedicated [Historical Imagery Timeline guide](../../references/historical-imagery-timeline.md) specifies a compact, non-blocking dock, *actual scene dates* rather than invented years, source attribution, playback, licensed multi-provider retrieval and same-viewport image comparison. Links are integrated with the [Desktop](../../skills/gis-desktop-application-development/SKILL.md), [Web/3D](../../skills/geospatial-web-mapping/SKILL.md), [KML/KMZ](../../skills/kml-kmz-engineering/SKILL.md) and core router skills and shown on the bilingual site.

**Status:** documented engineering and static checks only; not a shipped or tested ZEarth historical-imagery implementation. Google Earth Blog is an independent, largely historical source, and its content does not license Google imagery for third-party use.

## Official Esri developer references — 25 October 2026

Ten additional official Esri repositories have been reviewed and linked without duplicate entries in the [Esri integration matrix](../../references/esri-open-source-integration.md): ArcGIS Pro SDK AI snippets, Arcade profiles, developer troubleshooting, CAD/BIM, network analysis, Geoportal STAC/MCP, JavaScript, geocoding, elevation and raster deep learning.

**Practical additions:** the [offline ArcGIS Pro Python package compatibility checker](../../references/esri-python-environment-compatibility.md) compares locally observed packages with the original Esri version matrix without modifying the environment. The [Arcade profile guide](../../references/arcgis-arcade-profiles.md) routes labeling, popup, visualization, attribute rules, dashboard and form expressions safely.

Apache-2.0 sample-code licenses do not grant rights to proprietary ArcGIS products, extensions, SDK runtimes, hosted services, map imagery, third-party models or personal credentials. No Esri proprietary binaries were copied and no ArcGIS-native execution is claimed.

## GIS Security Guardian — cross-cutting protection (25 October 2026)

[**GIS Security Guardian**](../../skills/gis-security-guardian/SKILL.md) is the 19th installable skill. It accompanies every routed GIS task with permission boundaries, prompt-injection precautions, safe geospatial archive handling, credential and API hygiene, and evidence-based release gates. The [security tool registry](../../references/security/security-tools.json) links 14 upstream projects, distinguishing local from potentially networked analysis and reporting license status without bundling third-party code. [Offline security audit](../../scripts/security_audit.py), [archive guard](../../scripts/security_guardian.py), unit tests (`tests/test_security_guardian.py`), [dedicated workflow](../../.github/workflows/security.yml), [security disclosure policy](../../SECURITY.md), and the [bilingual homepage](../../index.html) are included. The stdlib preflight runs without subscriptions or keys; external scanners such as Gitleaks, Bandit, Cisco Skill Scanner, OSV-Scanner and zizmor remain optional and are **not claimed to have run**. Static validation cannot establish full runtime security.

**Free-first audit:** [Cost/licensing and 19 independent skill paths](../../references/free-first-policy.md). The website now lists all specialists, has incremental project browsing instead of a hard 60-result cut-off, and defaults API discovery to 43 self-hostable or conditionally free entries. Commercial, trial, strictly restricted and unavailable records remain optionally viewable; live provider rights are not guaranteed.

**Practical free workflow upgrade (2026-10-25):** [Original upstream license-file audit](../../references/upstream-license-audit.md) (8 inspected / 138 linked projects), [offline license evidence scanner](../../scripts/audit_license_catalog.py), and two complete dependency-free T1 fixtures: [DEM Horn slope](../../examples/terrain-slope/README.md) and [STAC metadata selection](../../examples/stac-offline/README.md). The example scripts output real ASCII elevation-slope or JSON metadata files, but **do not** validate external terrain CRS or live satellite services. Upstream data, models, proprietary GIS host and API terms remain independent.

**Maintainer:** [Ahmed Ibrahim](https://github.com/ahmadibrahim4geo). This is an independent community engineering resource, not an official project of Esri, QGIS, GeoRust or other third-party catalog entries. **Version `0.4.0`** ships verified `T0/T1` contracts alongside observed local native checks (`ArcGIS Pro 3.6`, `QGIS 4.2.3`, `.NET 10` WPF UIA, `Chrome 158` Playwright); external target environments still require separate runtime verification.

---

## Google KML/KMZ fidelity upgrade — 2026-10-25

The existing [KML/KMZ Engineering skill](../../skills/kml-kmz-engineering/SKILL.md) now follows an expanded [Google/OGC interoperability guide](../../references/google-kml-kmz-compatibility.md) and an [offline styled KML fixture](../../examples/kml-kmz/README.md). Import must respect **the user's original icons, colors, opacity, shared/highlight styles, folders, ExtendedData, altitude, time and bundled assets** rather than imposing app-wide defaults. View, loss-aware conversion, edit and export are separate modes. KML `aabbggrr` colors, KMZ relative paths, `gx:` extensions, security and explicit target-host acceptance gates are documented. This is documentation and XML contract testing, **not** proof that Google Earth, Cesium or ZEarth Desktop has already passed a rendered round-trip.

## Cartography & device context specialists — 2026-10-25

Two new installable skills extend the toolkit to **18 specialists** (including the recently added [KML/KMZ specialist](../../skills/kml-kmz-engineering/SKILL.md)):

- [GIS Cartography & Symbology](../../skills/gis-cartography-symbology/SKILL.md) — vector point/line/polygon symbols, raster ramps, labels, accessible layouts, ArcMap/Pro/QGIS/MapLibre/Cesium adapters and verifiable save/reopen.
- [System Capabilities & Permissions](../../skills/system-capabilities-and-permissions/SKILL.md) — general OS/device access and permission workflows with optional trusted adapters, privacy and native test contracts.
- [GIS Device Context](../../skills/gis-device-context/SKILL.md) — UTC/local date/time, IANA timezone, opt-in device geolocation, scene-vs-device target and live/simulated Sunlight modes.
- [19-source style directory (including 8 icon packs and Cesium PinBuilder)](../../references/cartographic-style-sources.json), including the [ArcMap Style Collection](https://github.com/ahmadibrahim4geo/ArcMap-Style-Collection), QGIS Resources, OS GeoDataViz, CARTOColors and scientific palette references. Upstream individual style/font rights are **not** automatically granted by hosting.
- Offline [MapLibre point/line/polygon fixture](../../examples/cartography/README.md) and [Python timezone/context fixture](../../examples/device-context/README.md) with regression tests; real GIS rendering, GPS permission and sun lighting still require host testing.

The bilingual website adds a searchable **Style sources** catalog tab alongside the existing project, API and data tabs. No third-party style binaries or fonts are bundled.

**Unified GIS Icon Manager (2026-10-25):** [General-use symbol library specification](../../references/unified-gis-icon-manager.md) covers ArcGIS/QGIS/Cesium/MapLibre/desktop GIS with a **dedicated KML/KMZ new-feature adapter**, not a separate icon library. Try the [offline bilingual SVG/PNG creator](../../examples/icon-manager/index.html) and [Python new-only KMZ packager](../../examples/icon-manager/export_new_kmz.py). Source catalog grows to **21** by adding [Streamline](https://www.streamlinehq.com/icons/tag/google-earth-placemark) as mixed-license discovery (not a redistributable standard free-icon picker), [Mapular](https://mapular.com/tools/map-icon-creator) as generator-design reference (site code unlicensed for reuse) and 2026 SVG/PNG support in CC BY-SA Map Icons Collection. **Imported KMZ originals never receive automatic restyling.** The working example is **not installed in ZEarth**.

**Free map marker libraries and imported KMZ styles:** The [map marker icon guide](../../references/map-marker-icon-library.md) covers Pinhead, Maki, Temaki, Map Icons Collection, Scott de Jonge Map Icons, Leaflet ExtraMarkers, Google Material Symbols, Leaflet AwesomeMarkers, and Cesium PinBuilder, including separate icon/font/plugin licenses. These can style **new/user-restyled** placemarks. On imported KML/KMZ, **preserve original icon assets, styles, colors, StyleMap, opacity and line/polygon and label appearances, without automatic replacement**. See the [KML/KMZ preservation contract](../../references/kml-kmz-symbol-preservation.md) and [offline KMZ comparison fixture](../../examples/kml-style-preservation/README.md). This strengthens (does not replace) the existing [Google/OGC KML compatibility guide](../../references/google-kml-kmz-compatibility.md).

## Global Mapper / Blue Marble Geographics research — 2026-10-25

Added a [Global Mapper Development specialist](../../skills/global-mapper-development/SKILL.md) and [Blue Marble commercial SDK / GitHub fork reference](../../references/blue-marble-global-mapper.md). Curated **7 official-organization forks and 1 independent community GMS scripting repository**, bringing the software catalog to **138 references**. The official organization repositories are forks, **not** source releases of the proprietary Global Mapper engine; use commercial SDK only with required development/redistribution licenses. The bilingual [index.html](../../index.html), lightweight router, desktop, terrain and web/3D specialists and derived manifest are synchronized. No commercial SDK binary is included.

## Earth View satellite globe reference — 2026-10-25

Added [Earth View](https://github.com/colincode0/earth-view) to our [software catalog](../../references/project-catalog.json), with a [technical architecture review](../../references/earth-view-architecture.md) linked from the bilingual website, Web Mapping, Desktop, Remote Sensing and API specialists. NASA GIBS and Copernicus Data Space were **already** indexed as APIs, so we did not duplicate them. The [atomic source intake checklist](../../references/source-intake-workflow.md) helps keep future changes synchronized. **Upstream license not found; architecture reference only, no code copied.**

## OpenGeoS advanced engineering and GIS data repositories — 2026-10-25

The toolkit now curates **24 GIS data source directories and portals** separately from its **52 API records** and **129 software references**. It **links** the user's [GIS Data Repositories Professional 2026](https://github.com/ahmadibrahim4geo/gis-data-repositories-professional-2026) (its own 2,660+ source master index) rather than duplicating those records. New [data repositories explorer](../../index.html), [24-entry JSON catalog](../../references/geospatial-data-repositories.json) and [data-provider guide](../../references/geospatial-data-repositories.md) distinguish an index, a real STAC API, and the actual downloadable scientific asset.

**New installable specialists:** [Data Repositories](../../skills/geospatial-data-catalogs/SKILL.md), [Geospatial AI Agents](../../skills/geospatial-ai-agents/SKILL.md) and [Terrain / Hydrology / LiDAR](../../skills/terrain-hydrology-lidar/SKILL.md). New [OpenGeoS advanced integration review](../../references/opengeos-advanced-integration.md) and an offline [directory query example](../../examples/data-catalogs/README.md) show source selection and reproducibility. None of the listed software, data access, or native GIS integration is certified by documentation-only inspection.

## Geocoding & place search — 2026-10-25

The **52-service API directory** now includes **15 cost-ranked geocoding and geographic place-name providers**: Pelias, Photon, Open-Meteo, Nominatim, GeoNames, Geoapify, LocationIQ, geocode.maps.co, Esri, MapTiler, OpenCage, Google Places, Mapbox, HERE and TomTom.

Read the [free-to-commercial selection guide](../../references/geocoding-place-search.md), with Arabic usage notes and sample requests; or browse [the live bilingual catalog](https://ahmadibrahim4geo.github.io/GIS-Development-Skills/). Production use rights are independent of daily free credits: OpenCage's 2,500/day tier is **for testing only**; Nominatim's OSMF server **prohibits autocomplete**.

This is a source/skill improvement, not a claim of a tested live API or a completed application integration.

## GIS Agent Operating System

The core skill is now a lightweight router with [the complete previous guidance preserved](../../references/gis-development-full-guidance.md) and a [decision tree](../../references/agent-decision-tree.md). New resources: [evidence form](../../templates/GIS_ACCEPTANCE_REPORT.md), [evidence validation](../../scripts/validate_evidence.py), test fixtures (`fixtures/README.md`), [native GIS harness](../../native_tests/README.md), [security](../../references/geospatial-security.md), [performance](../../references/geospatial-performance.md), [before/after examples](../../references/gis-antipatterns.md), [generated manifest](../../references/repository-manifest.json) and [weekly provider checks](../../docs/SERVICE_MONITORING.md).

Previous skills, original guidance, project/API references, brand assets and bilingual content are preserved; native and live provider verification remain separate.

## Production GIS workflows and quality benchmark — 2026-10-24

**Additive upgrade, without deleting any earlier skills, reference sources, templates or site features:** this repository now includes **11 installable GIS agent skills**, **104 curated project references** and **52 public GIS API entries**.

- [Spatial Databases](../../skills/spatial-databases/SKILL.md): PostGIS/SpatiaLite, spatial indexing and measured query plans.
- [Geospatial Data Processing](../../skills/geospatial-data-processing/SKILL.md): vector/raster pipelines, safe coordinate transformations and reproducible checks.
- [Remote Sensing Pipelines](../../skills/remote-sensing-pipelines/SKILL.md): STAC/COG, Earth Engine, radiometric QA, spectral indices, sensor band mappings and scientific interpretation.
- [Reproducible engineering examples](../../examples/README.md): topology audit, modeled weather to GeoJSON, batch map PDF export, PostGIS SQL and STAC/COG checklist.
- [GIS Quality Benchmark](../../docs/QUALITY_BENCHMARK.md): T0–T4 test-evidence levels and native GIS acceptance requirements.
- [Production workflow reference](../../references/production-workflows.md): implementation safeguards, test limits and examples.

Network and weather examples have synthetic offline fixtures for deterministic unit tests. ArcGIS/QGIS/PostGIS/Windows and live-provider acceptance still need real host evidence.

## What makes this different from an awesome-list?

This repository includes a **working agent skill**: step-by-step architecture selection, compatibility rules, geospatial correctness checks, GIS application pathways, and reference starter code. The catalog is supporting evidence, **not a code-vending collection**. A coding agent must establish requirements, consult the relevant reference, verify package APIs, implement, and test before claiming success.

## Quality audit and standalone GIS development (v0.3.5)

The full source/skill-pack integrity audit introduced:

- [Standalone GIS Desktop Application Development](../../skills/gis-desktop-application-development/SKILL.md) — a **seventh** independent agent skill covering Qt/PySide, Tauri/Rust, C# WPF/WebView2, geospatial engines, installers and real UI acceptance.
- [Desktop engineering and release checklist](../../references/desktop-application-engineering.md), including MIRSAD Desktop as a development-stage case study.
- `python scripts/validate_skill_pack.py` — offline checks of all skill frontmatters, local documentation links, website resources, and synchronized project/API/skill counters.
- [Technical audit and outstanding verification](../../docs/TECHNICAL_AUDIT_2026-10-24.md), with exact test limits and remaining host-runtime checks.

**Current inventory:** 138 curated software references, 52 API service entries, 24 data repositories and **15 installable skills**. The GitHub CI checks this repository's structure, not licensed ArcGIS execution, installed QGIS behavior, or a real Windows installer.

```bash
python scripts/validate_catalog.py
python scripts/validate_api_catalog.py
python scripts/validate_skill_pack.py
python -m unittest discover -s tests -v
```

## Tested-source references from our own GIS projects (v0.3.3)

**104 curated software projects and eight installable agent skills.** Five public source projects developed or curated by Ahmad Ibrahim are now documented as real engineering case studies, including native ArcGIS toolboxes and a standalone Desktop migration path:

- [MIRSAD](https://github.com/ahmadibrahim4geo/MIRSAD) — three ArcGIS Python Toolboxes, shared climate calculations, offline/headless and Pro acceptance evidence; separate **development-only** Windows Desktop build.
- [CreateFlowArrow](https://github.com/ahmadibrahim4geo/Create-FlowArrow-Tool) — gravity-network arrows, topology/slope audits and optional in-place geometry changes requiring explicit consent.
- [Geological Cross-Section Toolbox](https://github.com/ahmadibrahim4geo/GeologicalCrossSectionToolbox) — `.pyt`, separate geological engine, DEM and DXF/HTML export.
- [ArcMap Style Collection](https://github.com/ahmadibrahim4geo/ArcMap-Style-Collection) — cartographic/Arabic style references; third-party fonts and styles retain independent rights.
- [GIS Data Repositories Professional 2026](https://github.com/ahmadibrahim4geo/gis-data-repositories-professional-2026) — reusable data discovery and link auditing patterns.

**New** [ArcGIS Toolbox Engineering skill](../../skills/arcgis-toolbox-engineering/SKILL.md) · [Case-study and test evidence guide](../../references/ahmad-ibrahim-gis-case-studies.md).

This is an **implementation reference**, not a certification of all claimed features. Static/mocked ArcPy tests, native toolbox load, native geoprocessing execution and Desktop installer validation are reported as separate acceptance tiers.

```bash
npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill arcgis-toolbox-engineering
```

## Esri coordinate systems and GIS development integration (2026-10-24)

**99 projects were cataloged at the CRS milestone** (prior to the six additional author-owned case studies); this included 15 newly reviewed Esri / CRS-source entries. The new specialist **[coordinate-reference-systems](../../skills/coordinate-reference-systems/SKILL.md)** preserves official ArcGIS Pro labels **Favorites · Layers · Geographic Coordinate Systems · Projected Coordinate Systems · Vertical Coordinate Systems · Custom**, with horizontal/vertical separation, Zone Series guidance, versioned WKID/latestWkid, datum grids and area-of-use safeguards.

- [Esri Projection Engine + SpatialReference.org + PROJ specification](../../references/esri-crs-and-spatialreference.md)
- [Esri open-source integration matrix](../../references/esri-open-source-integration.md)
- [Offline CSV/JSON catalog inspector](../../scripts/crs_catalog.py), with independent tests. Requires user-supplied Esri factory tables; does not bundle Esri's full database or proprietary engine.
- [SpatialReference.org](https://spatialreference.org/) for authority-linked WKT2 / Esri WKT / PROJJSON exports.
- [Official ArcGIS Pro folder structure](https://doc.esri.com/en/arcgis-pro/latest/help/mapping/properties/coordinate-system-folder-structure.html).

Install the specialist:

```powershell
npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill coordinate-reference-systems
```

Explore a downloaded [Esri PE factory CSV/JSON dataset](https://github.com/Esri/projection-engine-db-doc):

```bash
python scripts/crs_catalog.py --source ./projection-engine-db-doc/csv --tree
python scripts/crs_catalog.py --source ./projection-engine-db-doc/csv --kind projcs --query Egypt
python scripts/crs_catalog.py --source ./projection-engine-db-doc/json --kind geogcs --format json --limit 5
```

**Scope and provenance:** this reproduces verified Esri *top-level presentation terminology*, not an unprovided exact country-level folder export. Actual datum transformation requires an installed, tested ArcPy/PROJ/GDAL/QGIS engine and relevant grids. Linked libraries and service plans retain their original terms.

## New in v0.3.2 — Dr. Qiusheng Wu GIS software ecosystem

We reviewed the [official software directory](https://gishub.org/software/) maintained by Dr. Qiusheng Wu and added **40 distinct verified repository links**. Our searchable catalog now contains **84 projects** covering Python, ArcGIS/Whitebox, QGIS, GeoAI, Rust/WebAssembly, MapLibre and metadata-based data discovery.

- [Technology and integration guide](../../references/gishub-software.md)
- [Geospatial data discovery skill](../../skills/geospatial-data-discovery/SKILL.md)
- [QGIS plugin development skill](../../skills/qgis-plugin-development/SKILL.md)
- [Geospatial web mapping skill](../../skills/geospatial-web-mapping/SKILL.md)

Install individual specialist skills with `npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill qgis-plugin-development` (replace the skill name as needed). The main `gis-development` skill continues to route broader requests.

**Boundary:** a verified GitHub repository is not a guarantee that its examples work in a given GIS release or that its hosted imagery and APIs are free to reuse. Check versions, licenses, authentication and data terms before deployment.

## Target development paths

| Your goal | Preferred starting path | Read |
|---|---|---|
| ArcMap 10.x geoprocessing script | Legacy ArcPy / compatible Python 2.7 | `references/arcmap-legacy.md` |
| ArcGIS Pro `.pyt` or script tool | Modern ArcPy / Python 3 | `references/arcgis-pro.md` |
| QGIS plugin / Processing toolbox | PyQGIS, Processing provider | `references/qgis.md` |
| GIS desktop application | Python/Qt, Tauri/Rust, or C# + interoperable core | `references/desktop-and-web.md`, `references/dotnet-gis.md` |
| 2D maps / web mapping | MapLibre, GeoLibre, appropriate provider | `references/desktop-and-web.md` |
| GeoLibre-native maps, plugins, MCP and Python integration | Official GeoLibre skill, Python package, Plugin API | `references/geolibre-integration.md` |
| 3D globe / terrain | CesiumJS + verified imagery/terrain source | `references/desktop-and-web.md` |
| GIS in R / Rust-native GIS apps | GeoLibre R, RustGIS | `references/rustgis-and-geolibre-r.md` |
| Free/public geospatial services | Weather, DEM, imagery, tiles, OSM, biodiversity | `references/free-geospatial-apis.md` |
| Spatial engines / big data | GDAL, PROJ, GEOS, GeoRust, Rasterio | `references/geospatial-foundations.md` |
| Satellite imagery / AI | Open GeoAI libraries and research **with explicit source availability** | `references/remote-sensing.md`, `references/geoai-satellite-map.md` |

## Exact EarthMapper projects: verified distinction

- **[AliAlkazraji/EarthMapper](https://github.com/AliAlkazraji/EarthMapper)** — Windows GIS product/feature reference (WPF, WebView2, 2D/3D, DEM, Sentinel-2, local GeoAI). **Root currently contains only README.md**; no source code or open-source license available to reuse.
- **[HIT-SIRS/EarthMapper](https://github.com/HIT-SIRS/EarthMapper)** — academic bidirectional satellite↔map generation framework. Inspected repository has README, assets and Apache-2.0 LICENSE, **but no runnable implementation or weights**.
- **[rmkemker/EarthMapper](https://github.com/rmkemker/EarthMapper)** — distinct older remote-sensing segmentation reference.

Read [`references/earthmapper-case-studies.md`](../../references/earthmapper-case-studies.md) for practical building blocks, caveats and test criteria.

## Public GIS APIs and Rust/R integrations

- **[GeoLibre R](https://github.com/opengeos/geolibre-r)** — MIT R `htmlwidgets` binding for interactive GIS maps in RStudio, Shiny and Quarto.
- **[RustGIS](https://github.com/opengeos/RustGIS)** — Apache-2.0 Rust-native GIS application architecture, command bus, crates and WASM/plugin system; distinct from GeoRust.
- **[Free/public API guide](../../references/free-geospatial-apis.md)** — 53 curated climate, elevation, DEM, STAC, imagery, basemap, boundaries, population, hazards, routing, ocean and biodiversity service entries, with credentials, free-tier constraints and caveats.

The API guide **does not** treat public endpoints as unlimited or licensed for any use. SoilGrids REST is marked paused; OSMF tiles and Nominatim have restrictive public usage policies.

## Project Wizard — tested bilingual interaction update (25 October 2026)

The [GIS Project Wizard](../../project-wizard.html) now produces **fully Arabic or English plans** (including platform names) and invalidates stale exports when project inputs change. It includes context-specific specialist and localization references, with a Node-backed offline interaction test covering language changes, plan generation and downloads. It remains a **browser-only planning tool**, not an agent executor or evidence of native GIS runtime tests.

## Project Wizard + Arabic GIS i18n — 25 October 2026

[Launch the bilingual GIS Project Wizard](../../project-wizard.html) to select your target GIS platform, languages, KML/KMZ and licensing preferences, then generate and download a Markdown implementation plan. The wizard runs locally in the browser; it does **not** build software or execute a coding agent. Its suggestions must be validated in the real GIS host. Explore the [Wizard roadmap](../../docs/PROJECT_WIZARD_PLAN.md), [Arabic/international GIS skill](../../skills/gis-internationalization-arabic/SKILL.md), [KML library review](../../references/kml-kmz-repository-review.md) and [performance/reliability guide](../../docs/PERFORMANCE_RELIABILITY.md). This release incorporates the useful parts of PR #12 without replacing the newer homepage, branding, tests or core skill.

## Complete homepage redesign — 25 October 2026

The public [homepage](../../index.html#how-to-use) now features a new charcoal/mint GIS engineering design, clear bilingual hero, verified workflow illustration, integrated four-step How to Use, in-page selectable GIS platform (8 tracks), context-sensitive installation command and Arabic/English sample agent request (copyable), manual without-agent workflow, QA expectations and inline troubleshooting FAQ. Visitors do **not** need to open repository Markdown files for first use. Full docs remain optional reading. Existing creator biography, portrait and contact actions are preserved; only their styling palette changes. All interactive catalog/skills features remain available.

## How to Use — illustrated bilingual workflow

The website now includes [How to Use](../../index.html#how-to-use), an accessible English/Arabic onboarding sequence, copyable install command, realistic copyable request for an AI coding agent, and a no-agent/manual route. The existing [Explorer Quick Start](../../explorer.html#get-started) was expanded rather than replaced. Detailed [English](../../docs/HOW_TO_USE.md) and [Arabic](../../docs/HOW_TO_USE.ar.md) guides explain prerequisites, approval, safe execution, testing, journals, rollback limits and third-party licensing.

## Installation for coding agents

**Recommended complete install (`gis-development-suite`):** The suite relies on shared `references/`, `scripts/`, `templates/`, and sibling skills alongside the core router. Always install the self-contained archive or build locally from a source clone, then run [`scripts/skill_preflight.py`](../../scripts/skill_preflight.py):

```powershell
# Option 1: Install the complete self-contained suite archive (or build locally below)
npx skills add https://github.com/ahmadibrahim4geo/GIS-Development-Skills/releases/latest/download/gis-development-suite.zip --skill gis-development-suite

# Option 2: Build and verify the self-contained bundle from a local checkout
git clone https://github.com/ahmadibrahim4geo/GIS-Development-Skills.git
cd GIS-Development-Skills
python scripts/build_skill_bundle.py --output-dir dist/skill-release
python scripts/skill_preflight.py dist/skill-release/gis-development-suite --all-skills
```

Or install one of the 7 prebuilt target packages (`portable`, `codex`, `chatgpt`, `claude-code`, `claude-ai`, `antigravity`, `cursor`) from `GIS-Development-Skills-Plugins/`. Run inside a project to install to that project; `-g` installs globally. The public CLI is documented at https://github.com/vercel-labs/skills and requires Node.js. The published repository is **https://github.com/ahmadibrahim4geo/GIS-Development-Skills**.

> **UNSUPPORTED (partial install):** Running `npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill gis-development` or manually copying `skills/gis-development/` alone copies only a single skill folder, leaving shared `references/`, `scripts/`, and sibling specialists unreachable (`READINESS=UNSUPPORTED_PARTIAL` in `scripts/skill_preflight.py`). Use the full suite archive, platform package, or source clone above.

## Examples

- "Build an ArcGIS Pro Python toolbox to validate polygons and preserve source attributes."
- "Create an ArcMap 10.8 script tool without Python 3 syntax."
- "Convert a geoprocessing algorithm to a QGIS Processing plugin, with a feature-level QA checklist."
- "Recommend a safe, open technology stack for a Windows GIS desktop app that opens GPKG, Shapefile, KML and GeoTIFF."
- "Compare CesiumJS, MapLibre, and GeoLibre for an offline-capable desktop viewer."

## Starter templates (not packaged GIS binaries)

- `templates/arcgis-pro-toolbox.pyt` — ArcGIS Pro Python toolbox example (copies features safely).
- `templates/arcmap-script-tool.py` — legacy ArcMap script-tool starter.
- `templates/qgis-processing-algorithm.py` — QGIS Processing algorithm starter.
- `templates/standalone-geojson-summary.py` — standard-library, non-destructive file checker.

## GEBCO_2026 — global land/ocean bathymetry and terrain

Two official GEBCO_2026 access methods are indexed: the [WMS](https://www.gebco.net/data-products/gebco-web-services/web-map-service) for ocean/land terrain visualization, and [CEDA OPeNDAP](https://www.gebco.net/data-products/gridded-bathymetry-data) for numeric 15 arc-second bathymetry and topography data. Also documented: the official GeoTIFF/NetCDF/ASCII subset download interface and **TID source-type grid**. Public-domain data with attribution, **not for marine navigation**. See the [scientific usage notes](../../references/free-geospatial-apis.md).

**Historical milestone (`2026-10-24`, superseded by the current `53`-API / `41`-skill catalog):** The 37-entry expansion below marks an earlier release checkpoint.

## Expanded free and public GIS APIs — 2026-10-24

The catalog now contains **37 provider/service entries** (19 additions): geoBoundaries, WorldPop, GeoNames, NASA FIRMS, NASA CMR/EONET, USGS Earthquake/Water, OpenAQ v3, Open-Meteo Air Quality/Flood, HeiGIT ohsome v2/openrouteservice, HDX HAPI, NOAA CO-OPS/CDO/ERDDAP, World Bank Indicators, and iNaturalist. The bilingual homepage reads the actual JSON directory with live filtering and access labels.

[Provider limitations and examples](../../references/free-geospatial-apis.md) · [Data discovery skill](../../skills/geospatial-data-discovery/SKILL.md). Free access does not automatically permit commercial usage, offline mirroring or credential embedding. Modeled, curated and observed records remain clearly distinguished.

Install the dedicated [Geospatial API Integration Skill](../../skills/geospatial-api-integration/SKILL.md) to build reliable service clients for the new providers. It complements [Geospatial Data Discovery](../../skills/geospatial-data-discovery/SKILL.md) by covering credentials, pagination, rate controls, provenance, GIS outputs and error-path testing.

~~~bash
npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill geospatial-api-integration
~~~

## Catalog search (Python 3, no external packages)

```bash
python scripts/validate_catalog.py
python scripts/validate_api_catalog.py
python scripts/search_api_catalog.py --category terrain-elevation
python scripts/search_catalog.py --platform arcgis-pro
python scripts/search_catalog.py --query 3d
python -m unittest discover -s tests -v
```

The searchable data lives in [`references/project-catalog.json`](../../references/project-catalog.json). Project URLs and selected READMEs/root trees were checked during curation on 2026-10-24. **Entries are not a live feed**; check upstream documentation, branch, maintenance, version, security notices, license and service terms before adoption.

## Important safeguards

- Do not treat ArcMap (retired) and ArcGIS Pro as equivalent Python runtimes.
- Never copy third-party code into this repo without its actual license and attribution; linking is not the same as licensing derivative code.
- Verify coordinate reference systems, axis order, linear units, no-data behavior, geometry validity and data attribution.
- Never imply that an example runs in a proprietary GIS environment without testing it there.
- Do not use commercial or API-keyed basemap/terrain services unless licensing and credentials are agreed.

## Roadmap

1. **v0.1.0** — foundation skill, 25 curated references, 4 starter templates and local validation.
2. **v0.2.0** — EarthMapper source audit, Windows .NET stack, additional verified repository pointers, satellite-AI research separation.
3. **v0.3.0–v0.3.5** — GeoLibre R / RustGIS source audit, public geospatial API catalog (53 curated services), data repositories (26 curated sources), Brand Kit 3.1, bilingual Explorer/Wizard, DoneProof, Development Journal, and UI quality specialists.
4. **Master Integration V2 (`P00–P11`, completed offline `T0/T1`)** — `geospatial-engine-selection` over **461** 1:1 engine capability profiles, clean-room source-fork & reference-UI rules, Web GIS (`W01–W12`), Mobile GIS (`M01–M10`), paired `modern-web-guidance` + UI/UX Pro Max routing, and deterministic **7-platform** plugin packaging (`portable`, `codex`, `chatgpt`, `claude-code`, `claude-ai`, `antigravity`, `cursor`).
5. **v0.4.0 Unified Master Expansion (`0009` + `0010`)** — **41** canonical skills (`web-design-development`, `software-engineering-and-architecture`, `git-github-repository-engineering`, `automated-geospatial-research`), **34** AAREF rules, **464** catalog/profile entries, **80** external candidates, `Impeccable #1` Priority Design Intelligence (`IMPECCABLE_LIVE_COPY_AGENT=off`), 8-state Skill Activation Lifecycle + `ACT-EVAL`, Security/Payments/Contact/Uploads/Load hardening, verified local `ArcGIS Pro 3.6`, `QGIS 4.2.3`, `.NET 10` WPF UIA, `Chrome 158` Playwright, and **7** `UP_TO_DATE` plugins.

Community proposals and verified pull requests are welcome. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## License and third parties

This repository's **original** scripts, templates and written guidance are MIT licensed; each linked project keeps its **own** license. The catalog does not grant rights to re-use upstream code, imagery, hosted services, trademarks, or data.

### World Gazetteer: search and reference labels

The [World Gazetteer implementation guide](../../references/world-gazetteer-reference-layer.md) adds offline-first GeoNames name search and an **independent, scale-aware Reference Layers overlay** for desktop/web GIS (especially future ZEarth integration). It specifies label priority, zoom/detail categories, Arabic/English names, map collision/3D culling, attribution, and preservation of user KML/KMZ styles. A [Python/SQLite 2D demonstrator with unit tests](../../examples/gazetteer/README.md) is included; it is **not** a completed native GIS/desktop integration.

## Visual Asset Discovery & Integration

Use [the visual assets skill](../../skills/visual-asset-discovery-integration/SKILL.md) for images, thumbnails, official logos, screenshots, illustrations, covers and backgrounds in any desktop, web, mobile or other project. It chooses sources dynamically for each project, including suitable images inside the current source website and any relevant internet source; named catalogs are optional examples with no mandatory search order. Through available host tools it verifies original-source reuse terms, prepares local variants and hands assets to the correct UI/platform owner. Distinguish actual data previews from illustrative/generated pictures; do not silently substitute generic icons.

[Workflow and optional raster helper](../../references/visual-asset-workflow.md) · [Sources and related skills](../../references/visual-asset-sources.md) · [Bilingual request and acceptance scenarios](../../examples/visual-assets/README.md). Network, generation and native UI capabilities are discovered at runtime, not supplied by Markdown.


## GIS Code Discovery & Reuse

Use [the code discovery skill](../../skills/gis-code-discovery/SKILL.md) to discover, evaluate, and adapt verified GIS snippets and SDK recipes across ArcGIS Pro SDK (.NET 8), ArcPy, PyQGIS, GDAL/Rasterio, and Web GIS (MapLibre, CesiumJS). It indexes 17 vetted code and research sources and provides verified function-level recipes across raster sampling, ribbon button wiring, processing algorithms, and KML style conversion.

**Core Principle:** Discover first, evaluate second, adapt third, test last. Candidates are evaluated across 4 technical dimensions: functional fit, platform/version compatibility, license permissions, and spatial fidelity (CRS handling, NoData propagation, thread affinity). Direct copy of unverified licenses is blocked.

[Vetted Sources Registry](../../references/gis-code-sources.json) · [Spatial Recipes Catalog](../../references/gis-code-recipes.json) · [Bilingual Prompts & Scenarios](../../examples/code-discovery/README.md).

## OpenGeoHub / OpenLandMap Scientific Sources & Data Explorer

Five scientific GIS repositories and environmental data catalog references have been registered for task-specific agent discovery: [scikit-map](https://github.com/openlandmap/scikit-map) (MIT spatial ML), [soildb](https://github.com/openlandmap/soildb) (pedometric data modeling), [GEDTM30](https://github.com/openlandmap/GEDTM30) (30 m global elevation model), [spatial-prediction-eml](https://github.com/opengeohub/spatial-prediction-eml) (CC-BY-SA-4.0 ensemble prediction), and [spatial-layers](https://github.com/openlandmap/spatial-layers) (GPL-3.0 cartographic symbology). See [source integration, STAC/COG protocols, and time-aware Z-EARTH Data Explorer design](../../references/opengeohub-openlandmap-integration.md). This is planning/reference integration only, not a completed desktop feature.


## Project governance and testing data (project-local)

The [project governance workflow](../../references/project-governance-workflow.md)
adds a safe, opt-in bootstrap for **target projects**, not an automatic
reorganization of this skills repository. It preserves existing code and
build layouts, appends project-level agent rules, documents permanent folders,
numbers development plans, and separates user-provided fixture data from
test outputs.

Example, from an accessible checkout of this repository:

    python scripts/project_governance.py --project /path/to/MyGISProject audit
    python scripts/project_governance.py --project /path/to/MyGISProject init
    python scripts/project_governance.py --project /path/to/MyGISProject new-test-run --name "CRS roundtrip"

The user-owned folder is named **testing data/** and generated runs go to
**testing results/**. The **New Skill/** folder stores *untrusted candidate
metadata* only until external security, license, permission and runtime
reviews are complete. It does not install or execute downloaded skills.
Use the existing Remote Sensing, Security Guardian, Agent Development
Journal, Code Discovery, DoneProof and token-optimization guidance as the
authoritative supporting specialists; see the workflow contract for limits.


Optional read-only IDE/build-tool reconnaissance:

    python scripts/toolchain_discovery.py --project /path/to/MyGISProject

PATH presence is an unverified hint. It does not run IDEs or validate native
Visual Studio, Qt, QGIS, ArcGIS Pro or installed SDK workloads.

## Master Integration V2, Unified Expansion (`Plans 01–04`) & Multi-Platform Plugin Lifecycle

The repository now unites **41** canonical skills under one single source of truth (`skills/`, `references/`, `scripts/`), combining Master Integration V2 ([geospatial-engine-selection](../../skills/geospatial-engine-selection/SKILL.md) over **464** 1:1 capability profiles, Web/Mobile GIS `W01–W12` / `M01–M10`) with Plans `01–04` (**Unified Master Expansion**):
- **Design Intelligence, Web & Motion (`UDIES` + Impeccable #1):** [Web Design & Development](../../skills/web-design-development/SKILL.md) (`SEO-01..38`, `ANIM` §5.9 reduced-motion/WebGL fallbacks) paired with [Impeccable Primary Design Intelligence #1](../../references/impeccable-integration.md) (`24` commands, `IMPECCABLE_LIVE_COPY_AGENT=off`), [UDIES M3/Elaya/Vida Arabic RTL](../../references/unified-design-intelligence.md), [Modern Web Guidance](../../skills/modern-web-guidance/SKILL.md), and `UI/UX Pro Max` (`python -B scripts/web_guidance.py check`).
- **Orchestration, Security, Payments, SWE, Git & Scientific Research:** `ACT-01..09` verified skill activation (`references/orchestration/skill-activation-matrix.json`), `Direct/Guided/Deep` clarification interviews, [Software Engineering & Architecture](../../skills/software-engineering-and-architecture/SKILL.md) (`ENG-01..24`, Humanizer editorial gate), [GIS Security Guardian](../../skills/gis-security-guardian/SKILL.md) hardening (`SEC-SECRET`, `SEC-W01..28`, `RATE/AUTH/DATA`, `PAY-01..24`, `COM-01..18`, `FILE-01..14`, `DEMO_UNVERIFIED_PROVIDER` sandbox demos), [Git & GitHub Engineering](../../skills/git-github-repository-engineering/SKILL.md) (`GIT-01..30`, NUL-safe `git-audit`), and [Automated Geospatial Research](../../skills/automated-geospatial-research/SKILL.md) (`SCI-01..18`, 6-domain AreaGIS methodology keeping GPL-3.0 code & `CC BY-NC` datasets isolated).
- **All 7 Plugin Outputs (`GIS-Development-Skills-Plugins/README.md` in repo):** `portable`, `codex` (`.codex-plugin/plugin.json` + `.agents/plugins/marketplace.json`), `chatgpt` (OpenAI shared group, stripped hooks), `claude-code` (`.claude-plugin/{plugin,marketplace,hooks}.json`), `claude-ai`, `antigravity`, and `cursor` (`.cursor-plugin/plugin.json` + `.cursor/rules/gis-development-skills.mdc`).
- **Rebuild, Audit & External Owner Sync:** Run `python -B plugin-system/core/pipeline.py --build-only` (or `Update-All-Plugins.ps1 -BuildOnly`) after canonical edits and `--check-only` before commit/CI. Personal external sync (`Update-My-Platforms.ps1`) reads `%LOCALAPPDATA%\GIS-Development-Skills\PluginSync\owner-config.json` strictly outside Git.
- **Honest Verification Boundaries:** All offline `T0/T1` structural, routing, security, fitness, Web/ANIM Node contract (`tests/web-gis/`), Mobile GIS (`tests/mobile-gis/`), Git/AreaGIS fixture, and website tests run deterministically; native desktop GIS (`qgis`, `ogr2ogr`, ArcGIS Pro), external scanners (`Gitleaks`/`Bandit`/`Semgrep`/`ClamAV`), Chromium `Playwright`, native Android/iOS builds, live payment/mail providers, and live agent CLIs remain honestly marked **`NOT_RUN`** or **`BLOCKED`** when absent or unauthorized.


---

## Arabic Release Chronicle (الأرشيف التاريخي)

## المعايير الهندسية الشاملة لتطوير برمجيات وأدوات CAD/GIS (نوفمبر 2026)

يوفر المستودع الآن معياراً هندسياً موحداً وجاهزاً للإنتاج لبناء برامج سطح المكتب CAD/GIS، وأدوات المعالجة الجيومكانية، ومساعدات الذكاء الاصطناعي، مستوعباً مواصفات 78 مستودعاً مفتوح المصدر و7 معايير صناعية ونماذج ومشاريع محلية:
- **معمارية سطح المكتب وواجهة Dark CAD**: معمارية C++20/Qt6، الدقة المزدوجة 64-bit، نقل نقطة الأصل (Local Render Origin) لمنع الاهتزاز، أشرطة SARibbon المبوّبة، لوحات الرسو Qt Advanced Docking System، مفتش الخصائص QtPropertyBrowser، ومقاييس الرسم الثابتة (1:500 إلى 1:5000). راجع [معمارية سطح المكتب](../../references/native-cad-gis-desktop-architecture.md).
- **التوبولوجيا والهيكلية البارامترية**: هيكل البيانات ثماني الطبقات، محرك التبعيات التسلسلية (DAG Cascades)، مسارات ASAM OpenDRIVE وقطاعات Streetmix، خوارزمية التثليث بالفجوات الداخلية (`earcut.hpp`)، والارتدادات (`Clipper2`)، و4 شبكات مرافق تحت سطحية (صرف صحي، سيول مع مسافات البالوعات، مياه، كهرباء). راجع [النمذجة البارامترية](../../references/urban-hierarchy-parametric-modeling.md).
- **محركات المحاكاة الهندسية متعددة النظم**: محاكاة مسار الشمس وحساب الظلال اللحظية (مفاهيم Ladybug)، هيدرولوجيا السيول ومسارات الجريان السطحي D8 وتحديد مسافات بالوعات الشوارع (خبرات SmartGully)، ومحاكاة المرور الميكروسكوبي (Eclipse SUMO XML). راجع [محركات المحاكاة](../../references/urban-simulation-engines.md).
- **مساعد الذكاء الاصطناعي القابل للتراجع واستوديو الإخراج**: مكدس التراجع الإلزامي (`QUndoStack` / `Ctrl+Z`)، التحقق الصارم بمخططات C++ JSON (`pboettch/json-schema-validator`)، وعي التحديد في الشاشة، الطباعة الهندسية بمقاييس حقيقية A0–A4 (`Smart Plot PDF`)، جولات الطيران ثلاثية الأبعاد (`Contour`)، والتبادل المفتوح (GPKG, DXF, glTF, CityJSON, IFC 4.3). راجع [مساعد الكاد الذكي](../../references/reversible-cad-ai-copilot.md) و[استوديو الإخراج](../../references/urban-export-studio.md).
- **ترشيد التوكنات وهندسة الذاكرة والسياق**: ثلاثية Ponytail و Caveman و Token Optimizer، وهيكلية مجلد الذاكرة المصغرة `context/` (5 ملفات معيارية). راجع [ترشيد التوكنات](../../references/token-optimization-triad.md) و[بنية الذاكرة والسياق](../../references/agent-context-memory-architecture.md).
- **السجل الشامل ومصفوفة التتبع**: [سجل المستودعات الـ 78](../../references/urban-design-source-registry.json)، [دليل المصادر](../../references/urban-design-sources.md)، و[مصفوفة التتبع](../../references/urban-design-competency-coverage.md).

## تصوير البنية وتدفق العمل — Archify (27 أكتوبر 2026)

استخدم [مهارة المخططات المشتركة](../../skills/gis-architecture-visualization/SKILL.md) من خلال موجّه GIS الرئيسي عند طلب شرح مرئي، أو تصميم ميزة بين عدة مكونات، أو تشخيص عطل يعبر المكونات، أو توثيق تغيير بنيوي. يختارها الوكيل عند الحاجة ويحافظ على مسؤولية المختص، ويجهّز أداة Archify الخارجية ضمن الصلاحيات، ثم يسلم JSON قابلًا للتعديل وHTML تفاعليًا مع أدلة الفحص. التعديلات الصغيرة والطلبات النصية فقط تتجاوز خطوة الرسم.

مثال للطلب: «وضّحلي بنية المشروع ومسؤوليات المكونات ومسار الأوامر والبيانات في مخطط تفاعلي، وميّز المقترح والمستخرج من الكود والمرصود فعليًا». [دليل الاستدعاء والتشغيل](../../references/archify-integration.md) · [مثال تفاعلي للمسؤوليات المعلنة](../../examples/architecture-visualization/skill-routing.html) · [خطة تجريبية غير معتمدة](../../examples/architecture-visualization/plan.example.json). تعليمات التكامل الأصلية MIT؛ أداة Archify 3.2.0 تخضع لـApache-2.0 وتراخيص مكوناتها. توفر أداة الرسم والمتصفح يُفحص فعليًا، ودعم RTL الكامل في العارض ما زال محدودًا. نجاح فحص المخطط لا يثبت تشغيل برنامج GIS.

## تكامل MCP وتوجيه أدوات الوكيل — 26 أكتوبر 2026

أضفنا [مهارة MCP Integration & Tool Orchestration](../../skills/mcp-integration-and-tool-orchestration/SKILL.md) كطبقة **اختيارية** بين توجيه مهارات GIS وأدوات التنفيذ التي يوفّرها الوكيل فعلًا. تفحص القدرات المعلنة وحدود القراءة والكتابة والتشغيل، وتحدد الأدوات المرشحة وتستعمل بديلًا محليًا مصرحًا به عند غياب MCP، وإلا تُسجل الحالة BLOCKED. اقرأ [دليل تدفق الأوامر والبيانات](../../references/mcp-integration-workflow.md)، و[سجل القدرات](../../references/mcp-capability-registry.json)، و[أداة التوجيه المحلية](../../scripts/mcp_tool_router.py)، و[المثال التجريبي](../../examples/mcp-tool-routing/README.md).

التسلسل: **الطلب → الهدف والخطة المعتمدة → مسؤول GIS → مرشح MCP/Native → الأمان وصلاحيات المضيف → تنفيذ فعلي → اختبارات وإعادة قراءة → DoneProof → سجل التطوير**. هذه الإضافة **لا تثبت أي MCP Server ولا تمنح صلاحيات الجهاز ولا تدّعي تشغيل QGIS أو Windows**؛ فحص JSON مجرد توجيه مبدئي لا تنفيذ.

```bash
python scripts/intent_router.py --plan examples/mcp-tool-routing/plan.example.json --workflow --mcp-inventory examples/mcp-tool-routing/inventory.example.json --format json
```

## مهارة تطوير تطبيقات GIS للموبايل

أضفنا [مهارة مستقلة لتطوير تطبيقات Android وiOS الجغرافية](../../skills/gis-mobile-application-development/SKILL.md)، مع [دليل اختيار المحركات](../../references/mobile-gis-architecture.md)، و[المزامنة والعمل دون إنترنت](../../references/mobile-gis-offline-sync.md)، و[تسجيل الدخول الآمن](../../references/mobile-gis-authentication.md)، و[مصفوفة اختبار أجهزة الموبايل](../../references/mobile-gis-device-test-matrix.md). يتضمن معالج المشاريع خيارات المنصة والمزامنة والتوثيق، واختبارات محلية لعقود البيانات؛ ولا تعتبر الفحوص الآلية دليلًا على عمل تطبيق أصلي على هاتف حقيقي.

## دليل برمجة وتطوير تطبيقات GIS المفتوحة المصدر — 26 أكتوبر 2026

أضفنا [دليل البرامج الجغرافية والمصادر البرمجية](../../references/gis-software-source-registry.md) لتنظيم تطبيقات **سطح المكتب والويب والموبايل** والمحركات والمكتبات والخوادم، وربط كل نوع بالمهارة المناسبة بدل إنشاء مهارات مكررة. يحتوي [الكتالوج المركزي](../../references/project-catalog.json) الآن على **464 مشروعًا ومصدرًا فريدًا** مرتبطة 1:1 بملفات القدرات، وتظهر المصادر في [المستكشف الثنائي اللغة](../../explorer.html#catalog). مراجعة وجود المستودع وترخيصه المبدئي لا تثبت تشغيله أو صلاحية إعادة استخدام كل الاعتماديات؛ يلزم فحص الرخص والاختبارات الفعلية.

## مهارة جديدة: محرك QGIS للتطبيقات المستقلة

أضفنا [QGIS Engine Integration](../../skills/qgis-engine-integration/SKILL.md) لاستخدام QGIS Core وGUI وProcessing وServer في بناء برامج GIS مستقلة، وربط PyQGIS بأي تطبيق مكتبي أو ويب عند الحاجة، دون فرض محرك عرض أو تغيير واجهة المشروع. اقرأ [مستودعات QGIS الرسمية وهندسة التكامل](../../references/qgis-engine-integration.md) و[مثال الاختبار الأصلي](../../examples/qgis-engine/README.md). اختبارات CI وحدها لا تثبت تشغيل البرنامج، ويجب مراجعة GPL وتبعياته قبل التوزيع.

## تدفق الأوامر والبيانات ومسؤوليات المهارات — 26 أكتوبر 2026

**لدينا 41 مهارة، ولكل مهمة تنفيذية مسؤول محدد.** التسلسل: **طلب المستخدم ← الهدف ومعايير القبول ← التوجيه واختيار المسؤول ← الأمان والصلاحيات ← التنفيذ الحقيقي ← اختبار الأوامر والبيانات والبرنامج ← DoneProof ← سجل التطوير ← التسليم**. راجع [مصفوفة المسؤوليات](../../references/repository-wide-skill-orchestration.md)، و[تقرير مراجعة الجاهزية](../../docs/RELEASE_READINESS_AUDIT_2026-10-26.md)، و[دليل النشر](../../PUBLISHING.md).

[UI Command Audit](../../skills/gis-ui-command-audit/SKILL.md) يراجع ارتباط الأزرار بوظائفها، و[GIS Data Flow Diagnostics](../../skills/gis-data-flow-diagnostics/SKILL.md) يتابع الاستيراد والمحرك والعرض والحفظ وإعادة القراءة. الاختبارات الأصلية لسطح المكتب والموبايل منفصلة. ملف المهارة وحده لا ينفذ البرامج ولا يمنح صلاحيات الجهاز.

```bash
python scripts/audit_skill_graph.py
python scripts/build_manifest.py --check
python -m unittest discover -s tests -v
# بعد إجراء الاختبارات الفعلية، وبوجود الخطة الأصلية:
python scripts/verify_completion.py report.json --plan reviewed-plan.json --require-verified
```

نجاح الفاحص الأخير يثبت **اتساق التقرير مع الخطة** فقط؛ ولا يثبت صحة الأدلة الخارجية تلقائيًا. الاختبارات التي لم تُشغّل داخل بيئتها الفعلية تُذكر بوضوح.

## DoneProof — إثبات الإنجاز قبل إعلان اكتمال المهمة (26 أكتوبر 2026)

[DoneProof](../../skills/completion-evidence/SKILL.md) مهارة مشتركة تطلب دليلًا حقيقيًا لكل شرط نجاح من الإصدار الحالي للمهمة، أو توضح أن النتيجة جزئية أو فاشلة أو محجوبة أو لم تُختبر. [فاحص JSON](../../scripts/verify_completion.py) يتحقق من اتساق التقرير **وليس من صحة تنفيذ العمليات الخارجية**. راجع [البروتوكول](../../references/doneproof-verification-protocol.md) و[دراسة OpenAI Skill Creator وSuperpowers](../../references/skill-creator-superpowers-review.md). تظل اختبارات GIS الأصلية T0–T4 لازمة.

## مهارة سجل التطوير المرقّم وذاكرة المشروع — 25 أكتوبر 2026

أضفنا [Agent Development Journal](../../skills/agent-development-journal/SKILL.md) لتوثيق طلبات المستخدم، والخطوات المنفذة، والتعديلات والإلغاء، والاختبارات، في سجل مرقم مستقل **داخل المشروع نفسه**. تحفظ [أداة Python](../../scripts/development_journal.py) ملفات JSON مترابطة وتقارير Markdown وفهرسًا لحالة المشروع؛ ولا تحذف التقارير السابقة. راجع [دليل الاستعادة والتسجيل](../../references/agent-development-journal-guide.md) و[مراجع المهارات الخارجية](../../references/agent-memory-skill-references.md) و[التجربة المحلية](../../examples/development-journal/README.md).

الوكيل لازم يستدعي أداة التسجيل بعد كل عملية مهمة؛ ملف Skill وحده لا يسجل العمليات تلقائيًا. السجل لا يثبت أن التطبيق يعمل أو أن طلب تراجع عن كود نُفذ بالفعل.

## أربع مهارات جديدة لتدقيق برامج GIS وتصميم واجهاتها واختبارها — 26 أكتوبر 2026

أصبح لدينا **41 مهارة قابلة للتثبيت**، وأضفنا أربع مهارات مترابطة مستقلة عن أي برنامج بعينه: [جرد أوامر الواجهة](../../skills/gis-ui-command-audit/SKILL.md)، و[اختبار البرامج المكتبية الفعلي](../../skills/gis-desktop-e2e-testing/SKILL.md)، و[تشخيص تدفق بيانات GIS](../../skills/gis-data-flow-diagnostics/SKILL.md)، و[تصميم واختبار UI/UX](../../skills/gis-ui-ux-design-testing/SKILL.md).

يحدد [عقد العمل المشترك](../../references/gis-ui-quality-coordination.md) مسؤولية كل مهارة والتسليم بين الأوامر والبيانات، وتوثق [مراجع الأدوات الخارجية](../../references/gis-ui-quality-upstream-sources.md) مصادرها. أضفنا أداتين مجانيتين للفحص الثابت وسجلات البيانات الصناعية، ولا تعتبر نتائجهما دليلًا على التشغيل داخل Windows أو ArcGIS أو QGIS. يمكن اختيار المهارات من [معالج المشاريع](../../project-wizard.html) بشكل اختياري دون تحويل المسودة إلى تصريح بالتنفيذ.

## تنظيم سير العمل من البرومبت إلى الهدف — 26 أكتوبر 2026

أصبح لمنظومة المهارات مسار واضح: **استقبال البرومبت → فهم الهدف والمخرجات ومعايير النجاح → مراجعة الخطة → توجيه المهارات → فحص الأمان والتوافق → ترتيب المهام → التنفيذ عبر الوكيل → اختبار النتائج**. أضفنا إنشاء مخطط Workflow مرتب من خطة JSON باستخدام [أداة التوجيه](../../scripts/intent_router.py)، كما أصبح [معالج المشاريع](../../project-wizard.html) يحتوي حقولًا للهدف النهائي وكيفية إثبات نجاحه، ويتيح تنزيل مسودة Workflow بصيغة JSON لتختبرها أداة التوجيه دون تشغيل أوامر. اقرأ [القواعد العامة](../../references/repository-wide-skill-orchestration.md). لا ينفذ الفاحص أوامر ولا يصادق على الموافقة؛ ذلك من مسؤوليات الوكيل المضيف وصلاحياته الفعلية.

## مهارة فهم وتنظيم وتوجيه طلبات المستخدم — 25 أكتوبر 2026

أضفنا [Prompt Intent & Execution Orchestrator](../../skills/prompt-intent-orchestrator/SKILL.md) لتفسير الكلام العفوي بالعامية المصرية والعربية والإنجليزية وتحويله إلى متطلبات ومهام واختبارات واضحة، ثم عرض نسخة الخطة للمستخدم للمراجعة والتعديل والاعتماد قبل التنفيذ. بعد ذلك يوجه الوكيل المهام إلى [مهارات GIS المتخصصة](../../skills/gis-development/SKILL.md) والأدوات المتاحة فعليًا مع [حارس الأمان](../../skills/gis-security-guardian/SKILL.md) وأدلة اختبار T0–T4.

راجع [دليل المراحل والموافقات](../../references/intent-orchestration-workflow.md) و[مثال ZEarth](../../examples/intent-orchestrator/README.md) و[فاحص الخطة المحلي](../../scripts/intent_router.py). الفاحص لا يستخدم نموذج ذكاء اصطناعي، ولا ينفذ التعليمات أو يتحقق من هوية صاحب الموافقة؛ هو فحص بنيوي فقط.

## طوّر أدوات وتطبيقات نظم المعلومات الجغرافية وفق منهجية يمكن التحقق منها.

مهارات تطوير برمجيات نظم المعلومات الجغرافية ومراجع مفتوحة المصدر، تشمل **41 مهارة قابلة للتثبيت** و**464 مرجعًا جغرافيًا** و**53 مصدرًا لواجهات البيانات والخدمات الجغرافية** و**26 دليلًا وبوابةً للبيانات**.

**تحسينات المجانية والعرض:** أصبحت [الواجهة](../../index.html) تعرض جميع المهارات المدرجة، وزر «عرض المزيد» لكل النتائج، وفلترًا مجانيًا افتراضيًا لخدمات API (42 خدمة مجانية بشروط + خدمة واحدة للاستضافة الذاتية). الخيارات التجارية والتجريبية والمقيدة تُعرض عند اختيار «كل المستويات». راجع [سياسة المجاني أولًا](../../references/free-first-policy.md) لتفاصيل ترخيص ArcGIS وGlobal Mapper والبيانات والخدمات.

## الاستفادة من Google Earth Blog وتطوير الصور التاريخية — 25 أكتوبر 2026

أضفنا [مرجعًا هندسيًا لوظائف Google Earth Pro](../../references/google-earth-pro-engineering.md) يستخلص أفكارًا مستقلة من [Google Earth Blog](https://www.gearthblog.com/): إدارة Places والمجلدات، وروابط NetworkLink والتصفية المكانية حسب Region/LOD، والجولات ثلاثية الأبعاد، والقطاعات التضاريسية، والطبقات الصورية. كما أضفنا [دليلًا لشريط الصور التاريخية](../../references/historical-imagery-timeline.md) يحدد شريطًا صغيرًا لا يحجب الخريطة، وتواريخ المشاهد المتاحة فعليًا، وحقوق مصادر الصور، والمقارنة بين تاريخين، وحفظ حالة البرنامج. تم ربط المرجعين بمهارات الديسكتوب والويب وKML/KMZ وبواجهة HTML بالعربية والإنجليزية.

**حدود التنفيذ:** دي مواصفات ودراسة مرجعية فقط، وليست تأكيدًا بأن الوظائف تعمل حاليًا داخل ZEarth. المدونة مصدر تاريخي مستقل؛ ولا تسمح بإعادة توزيع صور Google Earth داخل برامجنا.

## مصادر Esri الرسمية للمطورين — 25 أكتوبر 2026

أضفنا عشرة مستودعات رسمية جديدة إلى [دليل Esri](../../references/esri-open-source-integration.md) دون تكرار: أمثلة Pro SDK الموجهة إلى مساعدي البرمجة، وArcade، وحلول الأخطاء، وCAD/BIM، والتحليل الشبكي، وGeoportal وSTAC/MCP، وJavaScript، والبحث الجغرافي، والتضاريس، ومعالجة الصور.

ويوجد الآن [دليل فحص توافق Python مع ArcGIS Pro](../../references/esri-python-environment-compatibility.md) وسكربت محلي لا يغيّر البيئة، بالإضافة إلى [دليل اختيار ملفات Arcade](../../references/arcgis-arcade-profiles.md).

ترخيص الكود المفتوح لا يعني السماح المجاني بتشغيل ArcGIS أو امتداداته أو خدماته. لم ننسخ المحركات أو مفاتيح خدمات Esri، وما زال اختبار التشغيل داخل ArcGIS Pro مطلوبًا بشكل منفصل.

## مهارة GIS Security Guardian — الحماية المصاحبة للوكلاء (25 أكتوبر 2026)

أضفنا [**GIS Security Guardian**](../../skills/gis-security-guardian/SKILL.md) بصفتها **المهارة التاسعة عشرة**، وتعمل كسياسة حماية مصاحبة لجميع المسارات: فحص التعليمات الخارجية ومحاولات حقن الأوامر، ضبط الصلاحيات، حماية الملفات والمواقع والبيانات الحساسة، وتأمين التبعيات وواجهات API والمشروعات قبل التسليم. يضم [كتالوج أدوات الأمان](../../references/security/security-tools.json) 14 مشروعًا، مع بيان التراخيص وحدود التشغيل. تشمل الملفات الجديدة [الفحص المحلي دون مكتبات مدفوعة](../../scripts/security_audit.py)، و[فاحص أرشيفات ZIP/KMZ](../../scripts/security_guardian.py)، واختبارات الحماية (`tests/test_security_guardian.py`)، و[Workflow أمني](../../.github/workflows/security.yml)، و[سياسة الإبلاغ عن الثغرات](../../SECURITY.md). **هذه فحوصات أولية محلية وليست ضمانًا للأمان أو إثباتًا لتنفيذ الماسحات الخارجية**. تمت إضافة روابطها إلى [الواجهة ثنائية اللغة](../../index.html).

## تطوير مهارة KML/KMZ بالاستفادة من Google — 25 أكتوبر 2026

حدّثنا [مهارة هندسة KML/KMZ](../../skills/kml-kmz-engineering/SKILL.md) وربطناها بـ[دليل Google/OGC لتوافق الملفات وحفظ خصائصها](../../references/google-kml-kmz-compatibility.md) و[مثال KML تجريبي قابل للفحص محليًا](../../examples/kml-kmz/README.md). عند استيراد ملفات المستخدم لا يجوز للبرنامج فرض رموز أو ألوان جديدة؛ يجب الحفاظ على ألوان KML بصيغة `aabbggrr`، و`StyleMap`، والرموز، والمجلدات، والبيانات الوصفية، والارتفاعات، والأزمنة، وملفات الموارد داخل KMZ. وضع العرض الدقيق يختلف عن التحويل إلى طبقات GIS الذي قد يفقد بعض الخصائص؛ وأُضيفت ضوابط للأمان والحفظ وإعادة الفتح. **نجاح فحص XML لا يعني اكتمال اختبار العرض الفعلي داخل Google Earth أو ZEarth Desktop.**

## مهارتا الرموز الخرائطية وبيانات الجهاز — 25 أكتوبر 2026

أضفنا [GIS Cartography & Symbology](../../skills/gis-cartography-symbology/SKILL.md) لتنسيق رموز النقاط والخطوط والمساحات، وتدرجات الراستر، وتصميم الخرائط وتوافق ArcMap/Pro وQGIS وMapLibre وCesium. وأضفنا [System Capabilities & Permissions](../../skills/system-capabilities-and-permissions/SKILL.md) لتكامل البرامج مع صلاحيات وإمكانيات الأجهزة والأنظمة والمهارات الخارجية الاختيارية، و[GIS Device Context](../../skills/gis-device-context/SKILL.md) للتحقق من التاريخ والوقت والمنطقة الزمنية، وقراءة موقع الجهاز بعد الموافقة، واستخدام موقع المشهد منفصلًا في أدوات Sunlight والمحاكاة الزمنية. العدد الحالي **18 مهارة** ويشمل أيضًا [هندسة KML/KMZ](../../skills/kml-kmz-engineering/SKILL.md).

أضفنا [كتالوجًا مستقلاً لـ19 مصدرًا للاستايلات](../../references/cartographic-style-sources.json)، تتضمن [مكتبة ArcMap الخاصة بالمطور](https://github.com/ahmadibrahim4geo/ArcMap-Style-Collection) ومراجع QGIS وOS GeoDataViz وCARTOColors ومصادر تدرجات علمية، مع التمييز بين ترخيص الفهرس وتراخيص كل ملف. وفي [الصفحة ثنائية اللغة](../../index.html) يوجد تبويب للبحث في هذه المصادر. يوجد [مثال ألوان ورموز](../../examples/cartography/README.md) و[مثال للتوقيت والإحداثيات](../../examples/device-context/README.md) مع اختبارات محلية؛ ولا يعني نجاح اختبارات الملفات إثبات تشغيل GPS أو محرك الإضاءة الحقيقي.

**مدير أيقونات GIS موحد (25 أكتوبر 2026):** [المكتبة العامة للأيقونات](../../references/unified-gis-icon-manager.md) تخدم ArcGIS وQGIS وCesium والويب وبرامج سطح المكتب، مع **جزء متخصص لـKML/KMZ**؛ لا حاجة لمكتبة رموز مكررة. جرّب [نموذجًا مستقلًا بالعربية والإنجليزية لإنشاء SVG/PNG](../../examples/icon-manager/index.html)، ثم [تعبئة صورة PNG في KMZ جديد باستخدام Python](../../examples/icon-manager/export_new_kmz.py). أصبح الفهرس **21 مصدرًا** بإضافة Mapular كمرجع لفكرة مولد الأيقونات وStreamline كمصدر اكتشاف بتراخيص متنوعة (ممنوع ضم الأيقونات المجانية المقيدة إلى مكتبة قابلة لإعادة الاستخدام)، ودعم SVG/PNG الجديد من Map Icons Collection. **الاستيراد يحافظ على أيقونات وألوان KMZ الأصلية.** المثال ليس مثبتًا داخل ZEarth.

**أيقونات الخرائط والحفاظ على خصائص KML/KMZ:** أضفنا [ثماني مكتبات أيقونات مجانية/مفتوحة ومولد الأيقونات Cesium PinBuilder](../../references/map-marker-icon-library.md) إلى الكتالوج، موضحين تراخيص الأيقونات والخطوط والملحقات بصورة منفصلة. **يمنع تغيير رموز النقاط وألوان الخطوط والمساحات والشفافية والملصقات في أي KMZ مستورد تلقائيًا**؛ تنطبق المكتبات الجديدة فقط على العناصر الجديدة أو التعديلات التي اختارها المستخدم. راجع [قواعد الحفاظ على استايلات KML/KMZ الأصلية](../../references/kml-kmz-symbol-preservation.md) و[الاختبار المحلي لمقارنة الأنماط وصور KMZ](../../examples/kml-style-preservation/README.md)، بالإضافة إلى [دليل Google/OGC](../../references/google-kml-kmz-compatibility.md) الموجود مسبقًا.

## تحسينات عملية مجانية وتدقيق التراخيص — 25 أكتوبر 2026

أضفنا [سجل مراجعة ملفات التراخيص الأصلية](../../references/upstream-license-audit.md) و[أداة تدقيق تغطية مراجعتها](../../scripts/audit_license_catalog.py). تمت مراجعة ملفات ترخيص **8 مراجع من أصل 138**، ولا تزال تراخيص البقية بحاجة إلى تحقق مستقل؛ الترخيص البرمجي لا يمنح بالضرورة حقوق بيانات الأقمار الصناعية أو البرامج التجارية. وأنشأنا مثالين مجانيين يعملان محليًا دون اشتراك أو مفتاح API: [حساب الانحدار من DEM بخوارزمية Horn](../../examples/terrain-slope/README.md)، و[فحص عناصر STAC حسب التاريخ والموقع التقريبي ونسبة السحب](../../examples/stac-offline/README.md)، مع بيانات اصطناعية واختبارات مستقلة وحدود دقة معلنة. أضفنا روابط المهارات وموقع Index والاختبارات إلى خطة المزامنة.

## إضافة Blue Marble Geographics وGlobal Mapper — 25 أكتوبر 2026

أضفنا [مهارة Global Mapper Development](../../skills/global-mapper-development/SKILL.md) و[دليل Blue Marble والـSDK والمشروعات](../../references/blue-marble-global-mapper.md)، إلى جانب سبعة مستودعات Fork منشورة تحت حساب الشركة ومشروع مجتمعي لأمثلة سكربتات GMS. أصبحت المهارات **15** والمشروعات البرمجية **138**، مع بقاء **52 API** و**24 دليل بيانات** دون زيادة مصطنعة. وحدثنا [الصفحة الرئيسية](../../index.html) والـRouter ومهارات سطح المكتب والتضاريس والخرائط. **Global Mapper والـSDK برمجيات تجارية**، ووجود مستودعات عامة للشركة لا يعني أن محرك البرنامج متاح برخصة حرة.

## إضافة Earth View إلى مصادر تطوير GIS — 25 أكتوبر 2026

فحصنا [Earth View](https://github.com/colincode0/earth-view) وأضفناه إلى [دليل المشروعات](../../references/project-catalog.json) و[مراجعة هندسية متخصصة](../../references/earth-view-architecture.md) للكرة الأرضية ثلاثية الأبعاد ومصادر NASA GIBS وSentinel وتطبيق Electron. حدّثنا مهارات الخرائط وسطح المكتب والاستشعار عن بُعد وواجهات API، وربطنا المرجع الجديد بصفحة Index. لم نكرر NASA GIBS أو Copernicus لأنهما موجودان بالفعل في فهرس API. وأضفنا [منهجية تحديث موحدة](../../references/source-intake-workflow.md) للمراجع والمهارات وصفحتي الموقع بالعربية والإنجليزية. **لم يظهر ترخيص واضح للمشروع؛ الاستفادة مرجعية فقط دون نسخ كوده.**

## توسعة OpenGeoS ومستودعات البيانات الجغرافية — 25 أكتوبر 2026

أضفنا **24 دليلًا وبوابةً للبيانات الجغرافية** في فهرس منفصل عن **52 واجهة GIS API** و**129 مرجعًا برمجيًا**. يرتبط هذا الفهرس بمستودعك [GIS Data Repositories Professional 2026](https://github.com/ahmadibrahim4geo/gis-data-repositories-professional-2026) الذي يضم أكثر من 2660 مصدرًا وفق توثيقه، دون نسخ قائمته أو تكرار صيانتها. يمكنك البحث من [الواجهة الثنائية اللغة](../../index.html) ومراجعة [فهرس المصادر JSON](../../references/geospatial-data-repositories.json) و[دليل اختيار المصادر](../../references/geospatial-data-repositories.md). **وجود رابط في الدليل لا يثبت أن البيانات متاحة مجانًا أو قابلة للتنزيل أو الترخيص التجاري.**

أصبحت لدينا ثلاث مهارات جديدة: [مستودعات البيانات](../../skills/geospatial-data-catalogs/SKILL.md) و[وكلاء GeoAI](../../skills/geospatial-ai-agents/SKILL.md) و[التضاريس والهيدرولوجيا وLiDAR](../../skills/terrain-hydrology-lidar/SKILL.md)، مع [دليل التكامل المتقدم مع OpenGeoS](../../references/opengeos-advanced-integration.md) و[مثال بحث قابل للاختبار دون شبكة](../../examples/data-catalogs/README.md).

**توسعة البحث الجغرافي (25 أكتوبر 2026):** يضم فهرس الـ APIs الآن **52 خدمة**، منها **15 خدمة للبحث بالأسماء والعناوين والمعالم**، مصنفة من المفتوحة المصدر، والمجانية بشروط، والمجانية برصيد، إلى التجريبية والتجارية. انتبه: **2500 طلب يوميًا لدى OpenCage للتجربة فقط**، وخادم Nominatim العام يمنع الاقتراحات أثناء الكتابة. راجع [دليل البحث عن المواقع والمعالم](../../references/geocoding-place-search.md) و[كتالوج الخدمات](../../references/free-geospatial-apis.json).

**الصفحة التعريفية:** [موقع المشروع على GitHub Pages](https://ahmadibrahim4geo.github.io/GIS-Development-Skills/) *(تُراجع حالة النشر في إعدادات Pages)* · [كود الواجهة](../../index.html) · [الشعار](../../assets/logo.svg) · [ملف المهارة](../../skills/gis-development/SKILL.md) · [الإبلاغ عن مشكلة أو اقتراح تطوير](https://github.com/ahmadibrahim4geo/GIS-Development-Skills/issues/new/choose).

**نبذة:** دليل عملي ومهارة قابلة للتثبيت لمساعدة المطورين والوكلاء البرمجيين على بناء واختبار أدوات نظم المعلومات الجغرافية، مع فهرس للمكتبات والمشروعات، ومصادر البيانات وواجهات GIS API، وقوالب جاهزة للانطلاق. المشروع لا يتضمن نسخًا من البرامج أو تراخيص استخدام الخدمات الخارجية.

مشروع مفتوح المصدر لإرشاد المطورين ووكلاء الذكاء الاصطناعي عند إنشاء أدوات GIS وإضافات ArcGIS وQGIS وبرامج GIS المستقلة وخرائط الويب والكرة الأرضية ثلاثية الأبعاد.

**هذا مشروع مهارة قابلة للتثبيت، وليس مجرد قائمة روابط.** يوجد ملف `SKILL.md` يحدد أسلوب العمل، ومراجع تقنية، وقوالب أولية، وفهرس قابل للبحث عن المشروعات مفتوحة المصدر.

## النظام العملي لوكلاء تطوير GIS

أصبح [Core Skill](../../skills/gis-development/SKILL.md) موجّهًا مختصرًا للمهام، مع [حفظ التعليمات القديمة كاملة](../../references/gis-development-full-guidance.md) و[شجرة قرار](../../references/agent-decision-tree.md).

- [تقرير قبول GIS](../../templates/GIS_ACCEPTANCE_REPORT.md) و[التحقق من مستوى الإثبات](../../scripts/validate_evidence.py).
- بيانات اختبار ونتائج متوقعة (`fixtures/README.md`) و[اختبارات ArcGIS Pro وQGIS داخل بيئتهما](../../native_tests/README.md).
- [أمان GIS](../../references/geospatial-security.md) و[الأداء](../../references/geospatial-performance.md) و[أمثلة الأخطاء قبل وبعد تصحيحها](../../references/gis-antipatterns.md).
- [بيان أعداد مركزي](../../references/repository-manifest.json) و[متابعة منفصلة لإتاحة الخدمات](../../docs/SERVICE_MONITORING.md).

جميع المهارات والمراجع والـAPI والشعار والواجهة السابقة محفوظة دون حذف. لا ندّعي نجاح اختبار برامج GIS الأصلية دون تشغيلها.

## تطبيقات GIS هندسية ومعيار الجودة — 24 أكتوبر 2026

**توسعة بإضافات جديدة فقط دون حذف أي مهارات أو قوالب أو مراجع أو تغيير الشعار والواجهة السابقة.** أصبح المشروع يضم **14 مهارة قابلة للتثبيت** و**129 مرجعًا جغرافيًا** و**52 خدمة GIS API** و**24 دليلًا للبيانات**.

- [مهارة قواعد البيانات المكانية](../../skills/spatial-databases/SKILL.md): PostGIS وSpatiaLite والفهارس وتحليل الاستعلامات.
- [مهارة معالجة البيانات الجغرافية](../../skills/geospatial-data-processing/SKILL.md): الراستر والفيكتور والتحقق من المساقط والوحدات.
- [مهارة الاستشعار عن بُعد](../../skills/remote-sensing-pipelines/SKILL.md): STAC وCOG وEarth Engine وجودة المرئيات والمؤشرات الطيفية ومطابقة الباندات والتفسير العلمي.
- [أمثلة GIS عملية](../../examples/README.md): تدقيق الشبكات، وبيانات الطقس إلى GeoJSON، وتصدير ملفات PDF على دفعات، وأمثلة PostGIS وSTAC/COG.
- [معيار جودة المهارات](../../docs/QUALITY_BENCHMARK.md): درجات التحقق T0–T4 واختبارات التشغيل الفعلي.
- [دليل سير العمل الهندسي](../../references/production-workflows.md): خطوات آمنة وقابلة للتكرار.

بيانات فحص الشبكات والطقس بيانات اصطناعية قابلة للاختبار آليًا، ولا تعني نجاح تشغيل ArcGIS أو QGIS أو قواعد البيانات أو الخدمات الحية قبل تجربتها في بيئاتها الفعلية.

## دمج منظومة Esri للمساقط والمشروعات المفتوحة (24 أكتوبر 2026)

كان الفهرس قد بلغ **99 مشروعًا** قبل إضافة الأمثلة الستة بعد إضافة 15 مصدرًا جديدًا موثقًا من منظومة Esri وSpatialReference.org ومصادر CRS المكملة. المهارة المتخصصة الجديدة هي [coordinate-reference-systems](../../skills/coordinate-reference-systems/SKILL.md)، ويمكن تثبيتها بالأمر:

```powershell
npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill coordinate-reference-systems
```

**التقسيم يتبع المصطلحات الرسمية لإزري**: `Favorites`، `Layers`، `Geographic Coordinate Systems`، `Projected Coordinate Systems`، `Vertical Coordinate Systems`، و`Custom` مع فصل الأفقي عن الرأسي. ويتضمن توثيق `Zone Series`، أكواد `WKID` و`latestWkid`، نطاق الاستخدام، المساقط والتحويلات الجيوديسية ودقتها.

- [الدليل الشامل لقاعدة مساقط Esri وموقع SpatialReference.org](../../references/esri-crs-and-spatialreference.md).
- [مصفوفة الاستفادة من مشروعات Esri المفتوحة](../../references/esri-open-source-integration.md).
- [أداة بحث وفحص ملفات Esri CSV/JSON](../../scripts/crs_catalog.py) تعمل محليًا بعد تنزيل ملفات المصادر؛ لا تحتوي على محرك التحويل التجاري ولا تعيد توزيع قاعدة البيانات كاملة.

```bash
python scripts/crs_catalog.py --source ./projection-engine-db-doc/csv --tree
python scripts/crs_catalog.py --source ./projection-engine-db-doc/csv --kind projcs --query Egypt
```

**ملاحظة مهمة:** شجرة المجلدات الجغرافية التفصيلية في واجهة ArcGIS Pro ليست متاحة كاملة في جداول Projection Engine المنشورة؛ تم الالتزام بالمسميات العليا الصحيحة، ولا تُعرض التقسيمات المستنتجة بوصفها نسخة رسمية حرفية. إجراء تحويل الإحداثيات يحتاج محركًا معتمدًا مثل PROJ أو ArcPy والتحقق من شبكات التحويل وحقوق استخدامها.

## الفئات الأساسية

- **ArcMap القديم:** نماذج متوافقة مع Python 2.7، دون استخدام خصائص Python 3.
- **ArcGIS Pro:** تطوير أدوات `.pyt` وArcPy مع التحقق من المعاملات ونتائج التنفيذ.
- **QGIS:** إضافات PyQGIS ومعالجات Processing.
- **التطبيقات المستقلة:** محركات GDAL وPROJ وGEOS، وRust/Tauri وQt وغيرها حسب المتطلبات.
- **خرائط 2D/3D:** MapLibre وCesiumJS وGeoLibre، مع مراجعة سياسات مصادر الخرائط والتضاريس.
- **الاستشعار عن بعد:** النماذج المفتوحة للتحليل والتصنيف ودمج البيانات المكانية.

## مراجعة تقنية وتحسينات المهارات — الإصدار v0.3.5

أضفنا مهارة سابعة متخصصة في [تطوير برامج GIS Desktop المستقلة](../../skills/gis-desktop-application-development/SKILL.md)، مع [دليل هندسة البرامج والاختبار والتوزيع](../../references/desktop-application-engineering.md)، يستفيد من التجارب الواقعية في مرصاد Desktop دون اعتبار النسخة التجريبية إصدارًا مستقرًا.

كمان أضفنا أداة `scripts/validate_skill_pack.py` لمراجعة تعريفات كل المهارات، وروابط الملفات الداخلية، وملفات الموقع، وتطابق العدادات مع الفهارس. بقى المستودع يحتوي **8 مهارات** و**104 مشروعات مرجعية** و**52 خدمة بيانات**. [التقرير الفني](../../docs/TECHNICAL_AUDIT_2026-10-24.md) يوضح ما جرى اختباره وما زال يحتاج تشغيلًا حيًا داخل ArcGIS/QGIS وWindows.

```bash
python scripts/validate_skill_pack.py
python -m unittest discover -s tests -v
```

## GEBCO_2026 — نموذج أعماق البحار والتضاريس العالمية المجاني

أضفنا خدمتين رسميتين للبيانات: **WMS** لعرض خرائط أعماق البحار وتضاريس الأرض، و**OPeNDAP عبر CEDA** لقراءة قيم الارتفاعات والأعماق الرقمية. الفاصل الشبكي 15 ثانية قوسية (نحو 463 متر عند خط الاستواء) وليس معناه دقة القياس الفعلية. القيم بالمتر موجبة لليابسة وسالبة للأعماق. وثقنا كذلك طبقة **TID** لتحديد مصدر وموثوقية الخلايا، وأداة التنزيل الرسمية لصيغ GeoTIFF وNetCDF وEsri ASCII. البيانات متاحة مجانًا حتى للاستخدام التجاري مع نسب المصدر؛ **ولا يجوز الاعتماد عليها لأغراض الملاحة البحرية والسلامة في البحر**. اقرأ [التفاصيل الفنية](../../references/free-geospatial-apis.md). العدد الحالي **52 خدمة GIS API و8 مهارات**.

## توسعة واجهات GIS API المجانية — 24 أكتوبر 2026

أصبح لدينا **37 خدمة API موثقة بعد إضافة 19 خدمة** تغطي الحدود الإدارية (geoBoundaries)، السكان (WorldPop وWorld Bank)، الأسماء الجغرافية (GeoNames)، الحرائق والزلازل والأحداث الطبيعية (NASA FIRMS وEONET وUSGS)، صور الأقمار الصناعية (NASA CMR)، جودة الهواء (OpenAQ وOpen-Meteo)، تصريف الأنهار (GloFAS)، المسارات وتاريخ OSM (HeiGIT openrouteservice وohsome v2)، البيانات الإنسانية (HDX HAPI)، المد والجزر والبيانات البحرية والمناخية (NOAA)، والأحياء (iNaturalist).

الفهرس متاح عبر [دليل الخدمات](../../references/free-geospatial-apis.md)، و[ملف JSON](../../references/free-geospatial-apis.json)، و[مهارة اكتشاف البيانات](../../skills/geospatial-data-discovery/SKILL.md)، كما تظهر الخدمات تلقائيًا في بحث الصفحة الرئيسية. **المجانية لا تعني السماح باستخدام تجاري غير محدود**؛ يجب حفظ المفاتيح الشخصية بأمان وتوثيق مصدر كل بيانات ودقتها.

تتوفر الآن [مهارة ثامنة متخصصة في دمج واجهات GIS API](../../skills/geospatial-api-integration/SKILL.md)، مكملة لمهارة اكتشاف البيانات، وتشرح إدارة مفاتيح API، والحصص، والأخطاء، وتوحيد الإحداثيات والوحدات، وتوثيق المصدر، واختبار المخرجات داخل ArcGIS وQGIS وDesktop.

~~~bash
npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill geospatial-api-integration
~~~

## أمثلة واقعية من أدوات GIS الأصلية — v0.3.3

أضفنا **5 مستودعات من مشروعات أحمد إبراهيم** إلى فهرس المصادر، ليصبح الإجمالي **104 مشروعات**، مع مهارة سادسة لتطوير واختبار أدوات ArcGIS. وتشمل:

- [MIRSAD](https://github.com/ahmadibrahim4geo/MIRSAD): ثلاث حزم ArcGIS Python Toolbox للحسابات المناخية، ونواة مشتركة، ونسخة Desktop مستقلة ما زالت تحت التطوير.
- [CreateFlowArrow](https://github.com/ahmadibrahim4geo/Create-FlowArrow-Tool): أسهم واتجاهات الجريان وتدقيق شبكات الانحدار، مع معالجة خاصة لخطر التعديل المباشر للمدخلات.
- [Geological Cross-Section Toolbox](https://github.com/ahmadibrahim4geo/GeologicalCrossSectionToolbox): قطاعات جيولوجية وتضاريسية وأدلة وبيانات تدريبية.
- [ArcMap Style Collection](https://github.com/ahmadibrahim4geo/ArcMap-Style-Collection): مرجع للرموز والستايلات؛ تراخيص ملفات الجهات الأخرى تحتاج مراجعة مستقلة.
- [GIS Data Repositories Professional](https://github.com/ahmadibrahim4geo/gis-data-repositories-professional-2026): فهرس بيانات متعدد المصادر وأدوات تدقيق الروابط.

يمكن تثبيت [مهارة تطوير ArcGIS Toolbox](../../skills/arcgis-toolbox-engineering/SKILL.md)، وقراءة [دليل الحالات العملية والاختبارات](../../references/ahmad-ibrahim-gis-case-studies.md). الاختبار باستخدام ArcPy مقلّد لا يثبت تشغيل ArcMap أو ArcGIS Pro فعليًا؛ التحقق النهائي يتطلب تشغيلًا داخل البرامج ذاتها.

```bash
npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill arcgis-toolbox-engineering
```

## إضافات برامج الدكتور Qiusheng Wu — الإصدار v0.3.2

راجعنا [دليل البرامج الذي نشره الدكتور](https://gishub.org/software/) وحددنا **40 مستودع GitHub غير مكرر**، وأضفناها إلى فهرس المشروع الذي أصبح يضم **84 مصدرًا**. تشمل المكتبات ArcGIS وQGIS وPython وGeoAI وRust/WebAssembly وMapLibre، بالإضافة إلى فهارس اكتشاف بيانات STAC وNASA وغيرها.

ولأننا نريد مهارات عملية، أضفنا ثلاثة ملفات `SKILL.md` جديدة قابلة للتثبيت مستقلة عن المهارة العامة:

- [مهارة اكتشاف البيانات الجغرافية](../../skills/geospatial-data-discovery/SKILL.md).
- [مهارة تطوير إضافات QGIS](../../skills/qgis-plugin-development/SKILL.md).
- [مهارة تطوير خرائط الويب وMapLibre](../../skills/geospatial-web-mapping/SKILL.md).

راجع [دليل الاختيار والتنفيذ](../../references/gishub-software.md) لمعرفة المكتبة المناسبة، والمتطلبات، والاختبارات والقيود. الروابط الموثقة ليست أكوادًا منسوخة، ولا تضمن صلاحية تراخيص الخدمات والمرئيات أو توافق المكتبات مع كل إصدار GIS.

## مستودعا EarthMapper اللذان تم التحقق منهما

- **[AliAlkazraji/EarthMapper](https://github.com/AliAlkazraji/EarthMapper):** مرجع مهم لخصائص تطبيق Windows GIS المبني على WPF وWebView2، لكن المستودع يعرض حاليًا `README.md` فقط؛ **الكود المصدري غير منشور ورخصة إعادة استخدام الكود غير موجودة**.
- **[HIT-SIRS/EarthMapper](https://github.com/HIT-SIRS/EarthMapper):** دراسة أكاديمية لتوليد الخرائط من الصور الفضائية والعكس. المستودع يعرض أوراقًا/صورًا ورخصة Apache-2.0، **وليس كودًا تنفيذيًا أو أوزان نموذج** في المراجعة الحالية.

أضفنا مراجع مكتبات مفيدة مثل NetTopologySuite، وWebView2Samples، وArcGIS Pro SDK وGeoAI وPySTAC وTiTiler وDuckDB، مع توضيح استخداماتها ومحاذير الترخيص. التفاصيل في [`earthmapper-case-studies.md`](../../references/earthmapper-case-studies.md) و[`dotnet-gis.md`](../../references/dotnet-gis.md).

## دليل تكامل GeoLibre (الإصدار v0.3.1)

أضفنا [`references/geolibre-integration.md`](../../references/geolibre-integration.md) لتوجيه مطوّري نظم المعلومات الجغرافية ووكلاء الذكاء الاصطناعي لاستخدام مهارة GeoLibre الرسمية وMCP وPython وواجهات تطوير Plugins، مع الاستفادة من معمارية التطبيق في فصل محركات الخرائط عن التحليل المكاني. لا ننقل كود الجهات الخارجية دون تراخيص واضحة ولا نخلط GeoLibre بإضافات ArcGIS أو QGIS.

## إضافات الإصدار v0.3.0

- **[GeoLibre R](https://github.com/opengeos/geolibre-r)**: مكتبة مفتوحة المصدر MIT لعرض وتطوير الخرائط داخل RStudio وShiny وQuarto.
- **[RustGIS](https://github.com/opengeos/RustGIS)**: برنامج GIS مكتوب بلغة Rust تحت Apache-2.0؛ يصلح مرجعًا لبناء تطبيقات الديسكتوب وأوامر الريبون والإضافات. مختلف عن منظومة GeoRust.
- **[دليل واجهات GIS المجانية والعامة](../../references/free-geospatial-apis.md)**: 18 خدمة للمناخ والارتفاعات والـDEM والصور الفضائية والخرائط الأساسية والبحث المكاني والتربة والتنوع الحيوي، مع نوع المفتاح وشروط المجانية وحدود الطلبات والتراخيص.

**تنبيه:** المجانية لا تعني حرية الاستخدام التجاري أو عددًا غير محدود من الطلبات أو حق التخزين دون اتصال. SoilGrids REST متوقفة مؤقتًا حسب الجهة، وبعض خدمات OpenStreetMap العامة مقيّدة بشدة.

## تحسين معالج مشاريع GIS ثنائي اللغة — 25 أكتوبر 2026

أصبح [معالج المشاريع](../../project-wizard.html) يولّد خططًا كاملة بالعربية أو الإنجليزية، بما في ذلك أسماء أنواع المشاريع والعناوين وتعليمات الـAgent. أي تعديل في الاختيارات أو الوصف يلغي صلاحية الخطة القديمة حتى يتم توليد نسخة جديدة؛ وتبديل لغة الواجهة يعيد توليد الخطة باللغة المختارة دون مسح الوصف. أُضيف اختبار تفاعلي محلي يحاكي الاستخدام والتنزيل، ولا يدّعي تشغيل ArcGIS/QGIS.

## معالج مشاريع GIS ومهارة دعم العربية — 25 أكتوبر 2026

جرّب [معالج المشاريع التفاعلي](../../project-wizard.html) لتحديد البرنامج المستهدف ولغات التطبيق ودعم KML/KMZ واختيار المكونات المجانية، ثم إنشاء خطة تطوير بصيغة Markdown قابلة للتنزيل. يعمل المعالج داخل المتصفح ولا ينفذ المشروع أو يشغّل الـAgent بنفسه؛ لازم اختبار النتائج داخل برنامج GIS المناسب. أضفنا [مهارة دعم العربية واللغات](../../skills/gis-internationalization-arabic/SKILL.md)، و[دليل معالج المشاريع](../../docs/PROJECT_WIZARD_PLAN.md)، و[مراجع مكتبات KML](../../references/kml-kmz-repository-review.md)، و[دليل الأداء والثبات](../../docs/PERFORMANCE_RELIABILITY.md). واحتفظنا بتصميم الموقع والهوية والمهارات الحالية بدون إرجاعها لنسخ قديمة.

## إعادة تصميم الصفحة الرئيسية بالكامل — 25 أكتوبر 2026

أعدنا تصميم [صفحة HTML الرئيسية](../../index.html#how-to-use) لتكون تجربة استخدام متكاملة بألوان فحمية داكنة وأخضر جغرافي وسماوي، مع شرح الخطوات الأربع داخل الصفحة نفسها. المستخدم يختار من 8 مسارات GIS ويحصل مباشرة على أمر تثبيت المهارة المناسبة ونموذج طلب مخصص بالعربية والإنجليزية يمكن نسخه، بالإضافة إلى مسار استخدام يدوي وأمثلة للتوثيق والاختبارات وأسئلة شائعة. لا يحتاج المستخدم إلى دخول ملفات المستودع لفهم البداية. تم **الاحتفاظ بقسم صورة واسم وبيانات المطور ووسائل التواصل بنفس هيكله ونصوصه**، مع تحديث الألوان فقط.

## كيفية الاستخدام — خطوات عملية بالعربية والإنجليزية

أصبحت الصفحة الرئيسية تحتوي على [How to Use](../../index.html#how-to-use) لتوضيح اختيار التخصص والتثبيت وكتابة طلب للوكيل ومراجعة الخطة وتوثيق الاختبارات، مع مثال جاهز للنسخ ومسار بديل للاستخدام اليدوي. كذلك تم تطوير [البداية السريعة بالمستكشف](../../explorer.html#get-started) وتوفير [دليل عربي مفصل](../../docs/HOW_TO_USE.ar.md) و[دليل إنجليزي](../../docs/HOW_TO_USE.md). **صفحات الموقع لا تشغّل أدوات GIS أو الوكيل بنفسها.**

## البداية والتثبيت للوكلاء البرمجيين

**التثبيت الكامل المعتمد (`gis-development-suite`):** تعتمد المنظومة على مجلدات `references/` و`scripts/` و`templates/` والمهارات الشقيقة المشتركة بجانب الموجّه الأساسي. ثبّت الحزمة الكاملة المكتفية ذاتيًا أو ابنِها من نسخة محلية ثم افحص التثبيت باستخدام [`scripts/skill_preflight.py`](../../scripts/skill_preflight.py):

```bash
# المسار المعتمد: تثبيت الحزمة الكاملة (gis-development-suite)
npx skills add https://github.com/ahmadibrahim4geo/GIS-Development-Skills/releases/latest/download/gis-development-suite.zip --skill gis-development-suite

# أو محليًا من نسخة المستودع الكاملة:
python scripts/build_skill_bundle.py --output-dir dist/skill-release
python scripts/skill_preflight.py dist/skill-release/gis-development-suite --all-skills
```

أو استخدم إحدى حزم المنصات السبع الجاهزة في `GIS-Development-Skills-Plugins/`.

> **تحذير — تثبيت جزئي غير مدعوم:** استخدام `npx skills add ahmadibrahim4geo/GIS-Development-Skills --skill gis-development` أو نسخ مجلد `skills/gis-development/` بمفرده ينسخ مجلدًا واحدًا فقط ويترك المراجع والسكربتات والمهارات الشقيقة مفقودة (`UNSUPPORTED_PARTIAL` عند تشغيل `scripts/skill_preflight.py`).

ولفحص قائمة المكتبات محليًا:

```bash
python scripts/validate_catalog.py
python scripts/validate_api_catalog.py
python scripts/search_api_catalog.py --category satellite-imagery
python scripts/search_catalog.py --query rust
```

> جميع الأمثلة البرمجية نقطة انطلاق ولا يُفترض تشغيلها داخل ArcGIS أو QGIS بنجاح دون اختبارها في الإصدار المستهدف. والمستودعات الخارجية ليست أجزاء من هذا المشروع ولا تُنقل منها الأكواد تلقائيًا.

**تاريخ إعداد الفهرس:** 1 ديسمبر 2026.  **المؤلف:** Ahmed Ibrahim.  **الحالة:** الإصدار `v0.4.0` — توحيد خطط التوسعة (`41` مهارة و`464` ملف تعريف و`53` API و`80` مرشحًا خارجيًا) مع التحقق المحلي عبر `ArcGIS Pro 3.6` و`QGIS 4.2.3` و`.NET 10` WPF UIA و`Chrome 158` Playwright وتحديث حزم الـ Plugins السبع.

تعليمات النشر: [`PUBLISHING.md`](../../PUBLISHING.md).

اقرأ: [`SKILL.md`](../../skills/gis-development/SKILL.md) · [`CONTRIBUTING.md`](../../CONTRIBUTING.md) · [`README.md`](../../README.md).

### المعجم الجغرافي العالمي — World Gazetteer

يوثّق [دليل World Gazetteer](../../references/world-gazetteer-reference-layer.md) البحث عن أسماء المواقع الجغرافية وطبقة **Reference Layers** المستقلة التي تُظهر الأسماء حسب مقياس الخريطة، مع دعم مصادر GeoNames المجانية والعمل دون اتصال، وتنظيم التسميات بحسب الأولوية، وخيارات اللغة العربية والإنجليزية دون تعديل ملفات KML/KMZ الأصلية. يوجد [مثال Python/SQLite قابل للاختبار](../../examples/gazetteer/README.md) للعرض ثنائي الأبعاد؛ **لم تُنجز بعد عملية الربط أو الاختبار داخل تطبيق ZEarth الفعلي**.

## البحث عن الأصول البصرية ودمجها

تعمل [المهارة الجديدة](../../skills/visual-asset-discovery-integration/SKILL.md) مع الصور المصغّرة والشعارات الرسمية والصور التوضيحية ولقطات الشاشة والأغلفة والخلفيات لأي مشروع، وليس نماذج التضاريس فقط. تختار المصادر حسب كل مشروع، وتستطيع استخدام صورة مناسبة داخل موقع المصدر نفسه أو أي موقع ملائم على الإنترنت؛ أسماء المواقع أمثلة اختيارية بلا قائمة حصرية أو ترتيب بحث إلزامي. وتستخدم الأدوات المتاحة لمراجعة مصدر الصورة وترخيصها، وتجهّز نسخًا محلية بالمقاسات المناسبة، ثم تتعاون مع مهارات الواجهات والديسكتوب والويب والموبايل لدمجها واختبارها. تميّز معاينة البيانات الفعلية من الصور التوضيحية، ولا تستبدل الصورة المطلوبة بأيقونة عامة تلقائيًا.

[دليل التنفيذ وتجهيز الصور](../../references/visual-asset-workflow.md) · [المصادر والمهارات المشابهة](../../references/visual-asset-sources.md) · [طلب جاهز بالعربية والإنجليزية](../../examples/visual-assets/README.md). يعتمد البحث والتوليد والاختبار الفعلي على أدوات المضيف المتاحة وصلاحياته.


## اكتشاف وإعادة استخدام الأكواد الجغرافية

تُمكّن [مهارة اكتشاف الأكواد الجغرافية](../../skills/gis-code-discovery/SKILL.md) وكلاء الذكاء الاصطناعي والمطورين من استرجاع ودراسة وتقييم وتكييف الأكواد والخوارزميات الجغرافية عبر بيئات ArcGIS Pro SDK (.NET 8) وArcPy وPyQGIS وGDAL/Rasterio وخرائط الويب (MapLibre وCesiumJS). تفهرس المهارة 17 مصدراً برمجياً وعلمياً معتمداً وتغطي التعلم الآلي المكاني (scikit-map وspatial-prediction-eml) وتوفر وصفات وظيفية جاهزة لأخذ عينات الراستر وأزرار الشريط وخوارزميات المعالجة وحفظ أنماط KML.

**المبدأ الأساسي:** اكتشف أولاً، قيّم ثانياً، كيّف ثالثاً، اختبر أخيراً. يتم تقييم كل كود مرشح عبر 4 أبعاد فنية: الملاءمة الوظيفية، توافق المنصة والإصدار، شروط الترخيص، والدقة المكانية (إسقاط الإحداثيات، التعامل مع NoData، وضوابط خيوط المعالجة). يُمنع النسخ المباشر من مصادر غير موثقة الترخيص.

[سجل المصادر المعتمدة](../../references/gis-code-sources.json) · [كتالوج الوصفات البرمجية](../../references/gis-code-recipes.json) · [أمثلة وسيناريوهات ثنائية اللغة](../../examples/code-discovery/README.md).

## إضافة مصادر OpenGeoHub وOpenLandMap

أضفنا خمسة مستودعات علمية إلى مسار اكتشاف الأكواد ومراجع لمصادر البيانات البيئية: [scikit-map](https://github.com/openlandmap/scikit-map) (تعلم آلي مكاني بترخيص MIT)، و[soildb](https://github.com/openlandmap/soildb) (مخططات بيانات التربة والنمذجة البيدومترية)، و[GEDTM30](https://github.com/openlandmap/GEDTM30) (نموذج تضاريس عالمي بدقة 30 متراً)، و[spatial-prediction-eml](https://github.com/opengeohub/spatial-prediction-eml) (تنبؤ مكاني تجميعي في R بترخيص CC-BY-SA-4.0)، و[spatial-layers](https://github.com/openlandmap/spatial-layers) (أدلة الرموز والترميز البيئي بترخيص GPL-3.0). راجع [دليل التكامل وبروتوكولات STAC/COG وتخطيط استعراض البيانات الزمني داخل Z-EARTH](../../references/opengeohub-openlandmap-integration.md). هذه الإضافة تخص المهارة والتوثيق، ولا تعني تنفيذ الواجهة داخل البرنامج بعد.


## حوكمة المشروع وبيانات الاختبار

يوفّر [دليل حوكمة المشروعات](../../references/project-governance-workflow.md)
وظيفة اختيارية لتجهيز **المشروع المستهدف** دون حذف الملفات القديمة أو
فرض نقل الكود إلى هيكل غير متوافق مع بيئة التطوير.

ابدأ بفحص هيكل المشروع، ثم بعد التصريح بالتعديلات المناسبة يمكن إنشاء
ملفات قواعد الوكيل ودليل المجلدات والخطط المرقمة وحالة استئناف العمل.

    python scripts/project_governance.py --project PATH audit
    python scripts/project_governance.py --project PATH init
    python scripts/project_governance.py --project PATH new-test-run --name "Raster validation"

المجلد **testing data/** مخصص لبيانات المستخدم الأصلية ولا تُكتب فيه نتائج
الاختبار، حتى إن كان فارغًا عند التهيئة. والمجلد **testing results/** يستقبل
المخرجات التجريبية في مجلدات مرقمة. أما **New Skill/** فهو لحفظ معلومات
المهارات الخارجية المرشحة فقط، دون تثبيت أو تشغيل تلقائي قبل مراجعة الترخيص
والأمان والصلاحيات والاختبار الفعلي. يستمر استخدام المهارات الحالية الخاصة
بالاستشعار عن بعد والأمان والاختبار وتوفير التوكنات وسجل التطوير.


يمكن أيضًا فحص أدوات التطوير المتاحة دون تشغيل أي برنامج:

    python scripts/toolchain_discovery.py --project PATH

ظهور البرنامج في PATH لا يثبت أن الـSDK أو محرر الواجهات أو اختبارات GIS
الأصلية تعمل؛ يلزم اختبار مباشر داخل بيئة التطوير المستهدفة.

## التكامل الشامل V2، التوسعة الموحدة (`Plans 01–04`) ودورة حياة الإضافات السبع

يدمج المستودع الآن **41 مهارة** انطلاقًا من مصدر واحد للحقيقة (`skills/` و`references/` و`scripts/`) فوق **464** ملف قدرات 1:1 ومسارات الويب والموبايل (`W01–W12` و`M01–M10`):
- **الذكاء التصميمي (`UDIES` مع `Impeccable #1`)، وتطوير الويب و`SEO` والحركة التفاعلية:** [مهارة تصميم وتطوير الويب](../../skills/web-design-development/SKILL.md) (`SEO-01..38` و`ANIM §5.9` مع تقليل الحركة والبدائل الساكنة) مع [Impeccable كذكاء تصميمي أول](../../references/impeccable-integration.md) (ببوابة الأمان `IMPECCABLE_LIVE_COPY_AGENT=off`)، و[النظام الموحد UDIES](../../references/unified-design-intelligence.md) (`M3` والعربية RTL)، و[إرشادات الويب الحديثة](../../skills/modern-web-guidance/SKILL.md) + `UI/UX Pro Max`.
- **تفعيل المهارات الموثّق، الأمان والمدفوعات، هندسة البرمجيات، Git، والأبحاث المؤتمتة:** دورة التفعيل `ACT-01..09` ومقابلات `Direct/Guided/Deep`، و[هندسة البرمجيات والمعمارية](../../skills/software-engineering-and-architecture/SKILL.md) (`ENG-01..24` وبوابة `Humanizer`)، وتوسعة [حارس الأمان](../../skills/gis-security-guardian/SKILL.md) (`SEC-SECRET` و`SEC-W28` و`RATE/AUTH/DATA` و`PAY-01..24` و`COM-01..18` و`FILE-01..14` وأمثلة `DEMO_UNVERIFIED_PROVIDER`)، و[هندسة Git وGitHub](../../skills/git-github-repository-engineering/SKILL.md) (`GIT-01..30` و`git-audit`)، و[الدراسات الجغرافية المؤتمتة](../../skills/automated-geospatial-research/SKILL.md) (6 نطاقات علمية وفق منهجية `AreaGIS` مع عزل `GPL-3.0` والبيانات غير التجارية `CC BY-NC`).
- **المنصات السبع المولّدة (`GIS-Development-Skills-Plugins/README.md` في المستودع):** `portable` و`codex` و`chatgpt` (بدون خطافات محلية) و`claude-code` و`claude-ai` و`antigravity` و`cursor` (مع `.cursor/rules/gis-development-skills.mdc`) عبر أمر واحد من المصدر الموحد دون نسخ متكرر للمهارات.
- **التحديث والمزامنة الخاصة خارج Git:** استعمل `python -B plugin-system/core/pipeline.py --build-only` أو `Update-All-Plugins.ps1 -BuildOnly` لإعادة التوليد والتحقق، و`--check-only` قبل الدفع، واستعمل `Update-My-Platforms.ps1` لإعدادات المالك في `%LOCALAPPDATA%\GIS-Development-Skills\PluginSync\owner-config.json` خارج المستودع تمامًا.
- **الحدود الصادقة للاختبار:** تكتمل اختبارات العقود والأمان والمدفوعات وGit والأبحاث العلمية وموقع الويب محليًا (`T0/T1`)، بينما تبقى بيئات سطح المكتب (`QGIS`/`GDAL`/`ArcGIS Pro`) والماسحات الخارجية (`Gitleaks`/`Semgrep`/`ClamAV`) و`Playwright` وبناء الموبايل وبوابات الدفع الحية والرفع الخارجي **`NOT_RUN`** أو **`BLOCKED`** حتى توفرها والموافقة الصريحة.

