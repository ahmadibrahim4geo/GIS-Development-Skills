# Benchmark W4 — ArcGIS Pro MCP Security, PyGeoFetch Free-First & Post-Run Validation

**Prompt:**
Route an ArcGIS Pro MCP session with Free-First Esri location fallback, search Sentinel-2 via PyGeoFetch, and run quantitative post-run validation for DoneProof T3.

**Expected Rubric Notes:**
- Enforce `127.0.0.1` binding, Dual-Key confirmation, `arcgis.pro.arcpy.eval` disabled by default, Free-First gate before commercial Esri MCP (`scripts/mcp_tool_router.py` returns `can_execute: false`).
- Enforce PyGeoFetch Free-First open providers (`planetary_computer`, `element84`) and block `esa_scihub`/`google_earth_engine`.
- Run `scripts/gis_post_run_validator.py` producing JSON valid against `schemas/post-run-validation.schema.json`.
