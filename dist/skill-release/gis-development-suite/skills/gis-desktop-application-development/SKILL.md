---
name: gis-desktop-application-development
description: Implement desktop GIS/CAD applications (Qt6, C++, WPF, .NET, WebView2/Cesium) cleanly AFTER Strategy Gate G1 selects fork-extend or embed-engine.
license: MIT
---

# GIS Desktop Application Development

Implementation specialist for standalone desktop GIS software. Follows [`APPROVAL_POLICY.md`](../../docs/APPROVAL_POLICY.md) (`P-A..P-H`, no duplicate state machines), [`free-first-policy.md`](../../references/free-first-policy.md), and [desktop-build-playbook.md](../../references/desktop-build-playbook.md). Always ground choices against [`gis-software-source-registry.md`](../../references/gis-software-source-registry.md).

## Step 0: Mandatory Strategy Gate (`G1`) Before Shell Selection

Do **not** choose UI toolkits (`WPF`, `Qt6`, `Electron`), start coding a custom shell, or clone third-party viewers until [`geospatial-engine-selection`](../geospatial-engine-selection/SKILL.md) completes `ENGINE_DECISION.md` + `SPIKE_REPORT.md` and passes `python scripts/check_engine_decision.py --decision <path>`:
- Confirm whether an audited OSS **Base Application** (`qgis-qgis`, `openjump-gis-openjump`, `cloudcompare-cloudcompare`, `osgeo-grass`, `kde-marble`) fits via `fork-extend` ([fork-extend-playbook.md](../../references/fork-extend-playbook.md)) before building a custom UI shell.
- Keep `UI Shell != Map Renderer != GIS Compute Engine` cleanly separated ([ui-engine-architecture-contract.md](../../references/ui-engine-architecture-contract.md)); evaluate `earth-view-architecture.md` ([earth-view-architecture.md](../../references/earth-view-architecture.md)) and vendor reference patterns (`google-earth-pro-engineering.md`, `historical-imagery-timeline.md`, `blue-marble-global-mapper.md`) strictly clean-room without copying proprietary binaries or unverified GPL code into closed shells.

## Specialist Handoff Matrix

| Responsibility | Delegate / Compose With | Contract / Boundary |
| --- | --- | --- |
| Architecture strategy & OSS base choice | [Engine Selection](../geospatial-engine-selection/SKILL.md) | `ENGINE_DECISION.md` + `SPIKE_REPORT.md` |
| QGIS Core embedding or fork UI cleanup | [QGIS Engine Integration](../qgis-engine-integration/SKILL.md) | `HIDE` before `REMOVE`; protect 16 core invariants |
| Web / WebView2 2D/3D canvas | [Geospatial Web Mapping](../geospatial-web-mapping/SKILL.md) | Renderer messaging != backend compute |
| KML/KMZ styles, folders, assets, Wayback | [KML/KMZ Engineering](../kml-kmz-engineering/SKILL.md) | Preserve StyleMap & ZIP assets via clean roundtrip |
| Vector/raster math & CRS transforms | [Data Processing](../geospatial-data-processing/SKILL.md) · [CRS](../coordinate-reference-systems/SKILL.md) | Pin single GDAL/PROJ; explicit CRS & NoData |
| UI command wiring & dead-button checks | [UI Command Audit](../gis-ui-command-audit/SKILL.md) · [Data Flow](../gis-data-flow-diagnostics/SKILL.md) | `inventory_ui_actions.py` (`T0/T1`) + lineage trace |
| Arabic RTL, keyboard nav & Windows UIA | [Arabic i18n](../gis-internationalization-arabic/SKILL.md) · [Desktop E2E](../gis-desktop-e2e-testing/SKILL.md) | Native GUI / MSBuild / MSIX (`T3/T4`) |
| Security, OS permissions & completion proof | [Security Guardian](../gis-security-guardian/SKILL.md) · [DoneProof](../completion-evidence/SKILL.md) · [Journal](../agent-development-journal/SKILL.md) | Triggered checks + honest `T0–T4` ledger |

## What You May Build vs What You May Claim (`Definition of Done`)

- **What you may build and test now:** Author Qt6/WPF shell layouts, worker IPC contracts, GDAL/PyQGIS adapters, static XAML/`.ui` command inventories (`inventory_ui_actions.py`), local C++/Python/C# unit tests (`T0/T1`), and CI workflows without freezing when an optional target installer or OS is unavailable (`scripts/skill_gap_check.py`).
- **What you may claim afterwards:** Only report builds, window launches, button triggers (`AutomationPeer`/FlaUI), and installer runs (`T2–T4`) as `PASS` when actually executed against real installed runtimes on the target OS; report unexecuted native UI/packaging tiers explicitly **`NOT RUN`**.
