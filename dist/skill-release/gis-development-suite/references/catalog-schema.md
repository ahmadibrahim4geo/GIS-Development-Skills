# GIS Project Catalog Schema (`P05`)

Defines normalized fields across all entries in [`references/project-catalog.json`](project-catalog.json) paired `1:1` with [`references/engine-capability-profiles.json`](engine-capability-profiles.json). Legacy fields (`role`, `platforms`, `license`, `status`) remain intact for backwards compatibility.

## Canonical Role Enum (`canonical_role` & `roles`)

| Canonical Role | Meaning |
| --- | --- |
| `base_application` | Complete runnable desktop/mobile/web GIS or 3D application suitable for use or `fork-extend` customization (`qgis-qgis`, `osgeo-grass`, `openjump-gis-openjump`, `cloudcompare-cloudcompare`, `kde-marble`). |
| `engine_library` | Geospatial compute, I/O, CRS, point-cloud, routing, or database engine/library (`osgeo-gdal`, `osgeo-proj`, `pdal-pdal`, `laspy-laspy`, `connormanning-entwine`). |
| `ui_renderer` | Interactive 2D/3D map control, point-cloud WebGL viewer, or desktop UI shell widget (`maplibre-maplibre-gl-js`, `openlayers-openlayers`, `cesiumgs-cesium`, `potree-potree`). |
| `cli_tool` | Standalone CLI processor, tiler, format converter, or benchmark (`potree-potreeconverter`). |
| `plugin_host` | Application hosting extension/add-in ecosystems (`qgis-qgis`, `openjump-gis-openjump`). |
| `extension_plugin` | Plugin, toolbox, or add-in extending another GIS host. |
| `server_service` | Backend tile server, OGC API service, or data platform. |
| `framework` | Multi-layer application or agent framework. |
| `catalog_registry` | Data/STAC index, resource directory, style list, or skill registry. |
| `reference_docs` | Official documentation, samples, tutorials, benchmarks, and research codebooks. |

## Additive Schema Fields (`P05`)

| Field | Type | Allowed / Honesty Constraint |
| --- | --- | --- |
| `canonical_role` | `string` | One of the `10` canonical roles above. |
| `roles` | `string[]` | Non-empty list of applicable canonical roles. |
| `stack` | `string[]` | Primary tech stack (`["C++", "Qt"]`, `["Python"]`, or `["unknown"]`). |
| `license_spdx` | `string` | Validated SPDX expression when `license_verified == true`, else `"UNKNOWN"`. |
| `fork_license_effect` | `string` | One of `permissive-keep-notice`, `weak-copyleft-dynamic-or-lgpl`, `strong-copyleft-derivative-must-be-gpl`, `mixed-lgpl-api-gpl-app`, `network-copyleft-agpl`, `commercial-terms`, `unknown`. |
| `extension_mechanisms` | `string[]` | Supported plugin/customization points (`pyqgis-plugin`, `cpp-api`, `cli`, etc.) or `[]`. |
| `ui_replaceable` | `bool \| null` | `true` for customizable/strippable app UIs, `false` for headless libs/CLIs, `null` if unverified. |
| `build_system` | `string` | Verified upstream build tool (`CMake`, `Maven`, `Hatchling`, `npm`, or `unknown`). |
| `windows_build_verified` | `bool` | **Must remain `false`** unless actually built & smoke-tested on Windows locally. |
| `maintenance` | `string` | `active`, `maintained`, `archived`, or `unknown` based on observed repo metadata. |
| `capability_tags` | `string[]` | Taxonomy capability IDs synced with [`engine-capability-profiles.json`](engine-capability-profiles.json). |
| `source_present` | `bool` | Whether public source repository / open source assets are available. |
| `source_checked` | `bool` | `true` **only** when upstream LICENSE/COPYING & build files were directly inspected (`requires license_verified == true`). |
