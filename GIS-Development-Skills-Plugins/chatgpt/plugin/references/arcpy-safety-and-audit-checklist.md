# ArcPy Safety, Dry-Run, Project Audit & AGOL Publish Checklist (Clean-Room MIT)

**Provenance:** Original MIT engineering reference for `arcgis-toolbox-engineering` (Plan 0012 · Phase 3). Clean-Room design inspired by operational GIS QA workflows without copying external source text.

---

## 1. Pre-Execution ArcPy Planning (`arcpy-plan`)

Before writing or running any ArcPy script or `.pyt` tool:
1. **Ground against actual inputs:** Inspect real layer paths, geometry types, field names/types, nullability, domains, spatial reference (WKID + horizontal/vertical datum + linear units), and row counts (`arcpy.Describe`, `arcpy.ListFields`, `arcpy.management.GetCount`).
2. **Declare side effects:** Classify whether the run is read-only, creates a new output feature class/raster, or edits an existing geodatabase.
3. **Never guess missing CRS or units:** If `spatialReference.name == "Unknown"`, stop CRS-dependent buffer/area/distance steps and confirm the true coordinate system before `DefineProjection` vs `Project`.
4. **Plan environment isolation:** List every `arcpy.env` property modified (`workspace`, `scratchWorkspace`, `overwriteOutput`, `extent`, `mask`, `snapRaster`, `outputCoordinateSystem`, `cellSize`).

---

## 2. Mandatory ArcPy Safety Gates

- **`dry_run=True` by default:** Scripts and mutating `.pyt` tools default to a preview mode that validates paths, schemas, CRS, and estimated outputs without modifying files.
- **No raw source mutation:** Never set `output_path == input_path` and keep `arcpy.env.overwriteOutput = False` unless explicitly authorized on a disposable scratch copy.
- **Snapshot and restore `arcpy.env`:** Always wrap environment overrides in `try ... finally` so exceptions never leak modified workspace, mask, or CRS settings into the user's ArcGIS Pro session.
- **Dual-Key Confirmation for MCP-triggered writes:** Require both a host/server write toggle (`allow_writes_checkbox=True`) AND a per-call `confirm=True` argument. Keep arbitrary `execute_arcpy_code` disabled by default.
- **Emit `run_receipt.json`:** Record `tool_name`, `timestamp_utc`, `mode` (`dry_run` vs `execute_write`), `status`, `parameters_sha256`, input/output paths (without credentials), and ArcGIS Pro / Python version.
- **T3 Post-Run Readback:** Validate every generated output independently with `scripts/gis_post_run_validator.py` against `schemas/post-run-validation.schema.json`.

---

## 3. ArcGIS Pro Project Audit Checklist (`.aprx`)

Inspect `.aprx` projects via `arcpy.mp.ArcGISProject` read-only before delivery or handoff:
1. **Broken data sources:** Enumerate `aprx.listBrokenDataSources()` across all maps and layouts; resolve or report every broken layer path explicitly.
2. **CRS & transformation mismatches:** Compare each map's spatial reference against every constituent layer's CRS and check whether datum transformations are explicitly declared.
3. **Schema & geodatabase locks:** Check for `.lock` files or active edit sessions in File Geodatabases / Enterprise SDE connections before running schema-altering tools (`AddField`, `AlterField`, `Delete`).
4. **Layer & symbology compatibility:** Verify field references in label expressions, Arcade scripts, definition queries, and graduated symbology match existing schema types and ranges.
5. **Layout & map surround hygiene:** Check scale bars, north arrows, legend items, dynamic text, and Arabic/RTL label rendering where bilingual outputs are required.

---

## 4. ArcGIS Online (AGOL) Pre-Publish & Living Atlas Checklist

Before publishing hosted feature/tile layers to ArcGIS Online or consuming ArcGIS Living Atlas layers:
1. **Credentials & privacy:** Confirm no secrets, tokens, or PII (raw personal coordinates/names) are embedded in attributes, metadata, or service definitions; authenticate through ArcGIS Pro sign-in or environment/keychain stores only.
2. **Commercial & credit disclosure (`Free-First`):** Disclose hosted storage, tile generation, geocoding, enrichment, and routing credit consumption before running publishing or Location Platform calls.
3. **Geometry & schema hygiene:** Run `CheckGeometry` / `RepairGeometry` on a copy, verify unique non-null object IDs, remove temporary join prefixes, and confirm domains/subtypes are valid for hosted feature services.
4. **CRS & web tiling compatibility:** Confirm Web Mercator (`EPSG:3857`) or declared WGS84 (`EPSG:4326`) projection expectations and verify datum transformation accuracy over the AOI.
5. **Living Atlas suitability check:** Verify item authoritativeness, update cadence, geographic coverage, resolution, scale limits, subscriber/premium credit requirements, and redistribution rights before embedding a Living Atlas layer into an analysis or public app.
6. **Honest T0–T4 reporting:** Mark static `.pyt` syntax and headless mock tests as `T0/T1`; only mark ArcGIS Pro execution (`T2/T3`) or published AGOL/Portal checks as `PASS` when executed directly on an authorized ArcGIS host (`native_tests/arcgis_pro_acceptance.py`).
