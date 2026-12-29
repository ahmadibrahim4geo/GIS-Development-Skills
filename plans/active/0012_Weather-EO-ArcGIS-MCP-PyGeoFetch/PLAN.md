# Plan 0012 — Weather/EO/Detection Expansion (`G1–G6`, `C1–C5`) & ArcGIS MCP / PyGeoFetch / Post-Run Validation (`P1–P5`)

- **Baseline:** `v0.5.0` at `d924a0ba7264597961bfd5add0b260f071a8c60f`
- **Source Plans:**
  1. `D:\My Software\Skills\GIS_DEVELOPMENT_SKILLS_PLAN_AR.md` (`G1–G6` + carry-over closures `C1–C5`)
  2. `D:\My Software\Skills\GIS_DEVELOPMENT_SKILLS_ARCGIS_MCP_PYGEOFETCH_PLAN_AR.md` (`Phase 1–5`)
- **Governance:** Canonical sources only (`AGENTS.md`), Free-First policy, Clean-Room license boundaries, DoneProof `T0–T4` honesty, no unauthorized external push/publish.

## Phase Checklist

| Track | Phase | Deliverable Summary |
|---|---|---|
| Plan 1 | `G1` | Bilingual contextual routing for Weather/EO/Detection/Studies + negation preservation + `scripts/inspect_geo_input.py` + strict calendar validation in `weather_to_geojson.py` |
| Plan 1 | `G2` | `examples/remote-sensing/ndvi_window.py` (windowed & chunked GeoTIFF NDVI, Sentinel-2 L2A PB 04.00+ offset guard, SCL mask, readback) + `tests/test_ndvi_window.py` |
| Plan 1 | `G3` | `copernicus-cds` update, `references/weather-products.json` (FK-checked), `examples/api-ingestion/ecmwf/plan_request.py` & `read_fields.py` + `tests/test_weather_fields.py` |
| Plan 1 | `G4` | `examples/remote-sensing/climate_eo_pairing.py` (`study_request` v1.0 / `run_receipt` contract, DELTA-01 area-weighted NDVI + UTC temperature pairing, SQLite parity) + `tests/test_climate_eo_pairing.py` |
| Plan 1 | `G5` | `examples/remote-sensing/detection_evaluation.py` (cross-tile IoU dedup with audit log, 1:1 ground-truth P/R/F1, UNEVALUATED mode without GT) + `tests/test_detection_evaluation.py` |
| Plan 1 | `C1–C5` & `G6` | Diversified `run_3000_scenarios.py`, `evals/prompts/B7..B20` + new prompts, `FINDINGS_REGISTER.md` closures, `--commercial-ok` filter & catalog backfill, live QGIS `.qgs`/`.qgz` roundtrip + `MainWindow.ui`, security scans & 7-platform plugin rebuild |
| Plan 2 | `P1` | Quarantine `danmaps/gis-agent-skills` (`0007`/`EXT-081`), audit all 5 sources in `upstream-license-audit.md`, `gis-software-source-registry.md`, `approved-service-hosts.json` |
| Plan 2 | `P2` | `mcp-capability-registry.json` v1.1 (+8 capabilities), `mcp_tool_router.py` v1.1 support, ArcGIS Pro & Esri Free-First routing examples + `tests/test_mcp_arcgis_routing.py`, Security Guardian rules |
| Plan 2 | `P3` | Clean-Room MIT `templates/arcgis-pro-mcp-bridge.pyt` (Dual-Key Gate, `127.0.0.1`, Deterministic Tool Parity) + `references/arcpy-safety-and-audit-checklist.md` + `arcgis-toolbox-engineering` updates |
| Plan 2 | `P4` | `PyGeoFetch` integration in `free-geospatial-apis.json`/`.md`, `geospatial-data-discovery`, `geospatial-api-integration`, `remote-sensing-pipelines`, `examples/pygeofetch-stac-pipeline/` |
| Plan 2 | `P5` | `scripts/gis_post_run_validator.py` + `schemas/post-run-validation.schema.json` + DoneProof T3 integration + `tests/test_post_run_validation.py` + 7-platform plugin rebuild |
