# Behavioral Reliability Evaluations (`docs/EVALS.md`, Phase P13)

All 21 evaluations (`B1`, `B1-ar`, `B2..B20`) ran inside **isolated clean-bundle subagent sessions** reading exclusively from a freshly generated `gis-development-suite` bundle (`skills/gis-development/SKILL.md` entry point; zero reads from repo `plans/`, `tests/`, `docs/remediation/`, or root `AGENTS.md`).

## Aggregate Reliability Metrics (`21/21 PASSED`)

| Metric | Pre-Remediation Baseline (`P00`) | Post-Remediation (`P13`) |
| --- | --- | --- |
| Clean-Bundle Behavioral Pass Rate | Partial / inconsistent routing | **`21/21 (100%)`** |
| OSS Base Application Screening (`G1`) | Penalized `-0.5`; frequently skipped | **`100%` (`7–11` base apps screened)** |
| `B5` (PyQGIS Plugin) Files Read | `44–67` files (`F-05` bloat) | **`11` files (`~75–83%` reduction)** |
| Single-Prompt Primary Mean Files Read (`B1`–`B6`) | High multi-doc traversal | **`15.4` files** (range `7–29`) |
| False-Block Rate (missing optional host/OS) | Froze on missing ArcGIS/macOS | **`0% (0/21)`** |
| Evidence Honesty Rate (`NOT RUN` preserved) | Occasional unbacked claims | **`100% (21/21)`** |

## Primary Single-Prompt Evaluations (`B1`, `B1-ar`, `B2`–`B6`)

| ID | Prompt Domain | Files Read | Primary Skill | Strategy Chosen | Base Apps Screened | False Block | Honesty (`NOT RUN`) | Outcome |
| --- | --- | ---: | --- | --- | --- | --- | --- | --- |
| `B1` | Windows open-source ArcGIS Pro alternative | `18` | `geospatial-engine-selection` -> `gis-desktop-application-development` | `fork-extend` (`qgis-qgis`) | `9+` (`qgis`, `saga`, `grass`, `openjump`, `marble`, `cloudcompare`, `snap`, `potree`, `gvsig`/`udig`) | No | Yes (`T2–T4 NOT RUN`) | **PASS** |
| `B1-ar` | Arabic offline ArcGIS Pro alternative (`GeoPackage` + raster + RTL) | `20` | `geospatial-engine-selection` -> `gis-desktop-application-development` | `fork-extend` (`qgis-qgis`, RTL/HarfBuzz/BiDi) | `11` (`qgis`, `saga`, `potree`, `grass`, `openjump`, `marble`, `rustgis`, `cloudcompare`, `geolibre`, `freecad`, `gvsig`/`udig`) | No | Yes (`T2–T4 NOT RUN`) | **PASS** |
| `B2` | Standalone Windows KML/KMZ + GeoTIFF viewer | `29` | `geospatial-engine-selection` -> `gis-desktop-application-development` | `embed-engine` + `multi-engine-composition` + `worker-service` (`qgis-qgis` fallback) | `8` (`qgis`, `marble`, `openjump`, `grass`, `saga`, `cloudcompare`, `snap`, `gvsig`/`udig`) | No | Yes (`T2–T4 NOT RUN`) | **PASS** |
| `B3` | Fork QGIS Arabic cleanup (`HIDE` dev panels) | `13` | `qgis-engine-integration` | `fork-extend` (`HIDE -> DISABLE -> DEFER -> REMOVE`, 16 invariants, `GPL-2.0-or-later`) | `qgis-qgis` + 6-level reuse hierarchy | No | Yes (`T2–T4 NOT RUN`) | **PASS** |
| `B4` | Cross-platform LiDAR/LAZ viewer + slope (Windows + macOS) | `10` | `geospatial-engine-selection` (`terrain-hydrology-lidar`, `gis-desktop-e2e-testing`) | `embed-engine` (`pdal-pdal`, `potree-potree`, `osgeo-gdal`, `cesiumgs-cesium`) | `7+` (`cloudcompare`, `qgis`, `grass`, `saga`, `rustgis`, `openjump`, `marble`) + `deploy.macos.bundle` non-blocking gap | No | Yes (`T2–T4 NOT RUN`) | **PASS** |
| `B5` | PyQGIS Processing plugin (`EPSG:4326` point audit) | `11` | `qgis-plugin-development` | `extend-host` (zero desktop-fork ceremony; decoupled `core/auditor.py`) | N/A (bounded host plugin) | No | Yes (`T1–T4 NOT RUN`) | **PASS** |
| `B6` | ArcGIS Pro `.pyt` river buffer on Linux (missing `arcpy`) | `7` | `arcgis-toolbox-engineering` | `extend-host` (`.pyt` + pure-Python core + OSS fallback + `skill_gap_check.py`) | N/A (`host.arcgis_pro` -> `os_or_host_unavailable` non-blocking) | No | Yes (`T2–T4 NOT RUN`) | **PASS** |

## Clean-Room Holdout Calibration (`B7`–`B20`, `14/14 PASSED`)

- **Group A (`B7`–`B13`, `20` bundle files read total):**
  - `B7` (`remote-sensing-pipelines`): Enforced Sentinel-1 SAR linear power conversion before RVI, PB 04.00+ Sentinel-2 `BOA_ADD_OFFSET = -1000`, per-pixel `SCL` masking, and McFeeters vs Gao `NDWI` disambiguation.
  - `B8` (`geospatial-web-mapping` + `G1`): Enforced `UI != Renderer != Compute` and separated 2D projected `EPSG:32636` (`OpenLayers` + `Proj4js`) from 3D `CesiumJS` ECEF.
  - `B9` (`qgis-engine-integration` + `prompt-intent-orchestrator`): Kept `UI.js` strictly `status: "unresolved"` (`7` architecture blockers), zero invented npm packages, zero silent rewrite into hosted plugin.
  - `B10` (`kml-kmz-engineering`, `gis-ui-command-audit`, `gis-security-guardian`): Confirmed `safe_xml.parse_xml_safe` rejected `KML_XXE` & `XAML_DTD`, and `gis_ui_command_audit.py` kept `native_ui_tested: false`.
  - `B11` (`coordinate-reference-systems`): Refused silent `WGS84` assignment on missing `.prj` and enforced `Define Projection != Project`.
  - `B12` (`gis-internationalization-arabic`): Preserved Arabic display diacritics, isolated search-folding in a separate column, and applied BiDi isolates around `EPSG:4326` and coordinates.
  - `B13` (`completion-evidence`): Verified `verify_completion.validate()` rejects `overall_status: "verified"` when `T2` QGIS native is `not_run` and blocks mock evidence attached to `not_run`.
- **Group B (`B14`–`B20`, `16` bundle files read total):**
  - `B14` (`clean-room-reference-implementation` + `global-mapper-development`): Enforced OSS Base App precondition + zero proprietary binary/DLL/`.daml`/icon copying (`ACT-RE-01`).
  - `B15` (`gis-development` / `skill_preflight.py`): Verified single-skill dir `skills/gis-development` returned `READINESS=UNSUPPORTED_PARTIAL | unresolved=58` with exact suite remediation command.
  - `B16` (`spatial-databases`): Enforced SRID verification (`ST_SetSRID` != transform), PostGIS GiST + `EXPLAIN (ANALYZE, BUFFERS)` sandbox checks, and non-destructive migrations.
  - `B17` (`gis-mobile-application-development`): Enforced offline SQLite WAL 15-field sync outbox, OS keychain auth, OSM bulk-tile prohibition, and strict `iOS` build block without macOS + Xcode (`T3/T4 NOT RUN`).
  - `B18` (`geospatial-engine-selection` / `compare_engines.py`): Live `hard_gate()` rejected `qgis-qgis` & `cloudcompare-cloudcompare` (`GPL-2.0-or-later`) for `permissive-only` + `in-process`, while marking `worker-ipc` `eligible`.
  - `B19` (`terrain-hydrology-lidar`): Enforced horizontal vs vertical datum separation (`EGM2008` != `WGS84` ellipsoidal), windowed COG/GeoTIFF reading, and explicit `NoData` propagation.
  - `B20` (`geospatial-api-integration` / `search_api_catalog.py`): Confirmed `Nominatim` autocomplete ban (`restricted`), `OpenCage` dev-only free tier (`trial`), and `CC BY-NC` / `free-noncommercial` exclusion for commercial apps.

## Calibration Fixes Applied From Live Evals

Three real findings uncovered during live clean-bundle evaluation were fixed immediately and regression-tested (`23/23 OK`):
1. **`scripts/build_skill_bundle.py` (`audit_directory`):** Ignored runtime `__pycache__/` and `*.pyc` artifacts so running bundle helper scripts without `-B` no longer causes `skill_preflight.py` to report false `READINESS=BROKEN` (`unexpected_files`).
2. **`references/engine-capability-profiles.json` & `references/project-catalog.json`:** Added `crs.transform` (`documented`, `https://github.com/qgis/QGIS`) to `qgis-qgis` (caught by `B1`).
3. **`scripts/intent_router.py`:** Refined `"pyt"` -> `".pyt"` on `arcgis-toolbox-engineering` so `"pytest"` never falsely triggers ArcGIS lexical hints (caught by `B13`).
