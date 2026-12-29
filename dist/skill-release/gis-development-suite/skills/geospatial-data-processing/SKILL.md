---
name: geospatial-data-processing
description: Build robust standalone GIS vector and raster processing pipelines with GDAL, GeoPandas, Shapely, Rasterio, PROJ, topology and batch QA, portable paths, data provenance and deterministic tests.
license: MIT
---

# Geospatial Data Processing

**Free-first default:** Follow [no-cost GIS workflow and licensing policy](../../references/free-first-policy.md). Do not silently require paid GIS execution, LLM/API credits or expiring trials. Disclose vendor-license limits and offer a separately tested analogous free route where feasible.

Use for open-source independent processing. Complement, do **not replace**, [ArcGIS Toolbox Engineering](../arcgis-toolbox-engineering/SKILL.md), [QGIS development](../qgis-plugin-development/SKILL.md), and the [core router](../gis-development/SKILL.md).

## Reproducible, no-cost raster test

[Horn's 3×3 DEM slope example](../../examples/terrain-slope/README.md) demonstrates a complete no-key/local raster input → grid calculation → ASCII output and provenance workflow. It is restricted to small projected ASCII grids; for large rasters route to GDAL/GRASS/QGIS and test vertical unit/NoData behavior independently.

## Required workflow
1. Identify Python, OS, GDAL/GEOS/PROJ and dependent package versions. Create project-scoped environments; avoid untested pip/Conda binary mixing.
2. Run unified read-only input inspection (`scripts/inspect_geo_input.py`) to record SHA-256 fingerprint, format, known CRS/axis order, units, spatial extent, resolution, temporal validity (calendar check, timezone, duplicate timestamps, missing-value impact), attribute field names, empty or invalid geometries, and raster transform/NoData/scale/offset. Stop CRS-dependent metric measurements when CRS is unknown while completing inventory.
3. Isolate deterministic calculations from UI and GIS-host adapters. Use `pathlib`, explicit options and testable modules; forbid machine-specific paths.
4. Check real datum transformations, not merely SRID label equality; never buffer or measure metric areas in longitude/latitude degrees as if they were metres.
5. Check invalid/empty/multipart geometries, perform geometry repair only on a copy with before/after count and area comparison, verify numeric stability, raster masks, nodata and resampling; use windowed/streaming reads for large datasets.
6. For local weather/climate files (GRIB/NetCDF/ECMWF fields via `examples/api-ingestion/ecmwf/read_fields.py`), separate forecast-cycle accumulations within the same cycle and ensemble member, record source unit conversions (`K -> °C`, `m -> mm`), and never replace missing hours with zero.
7. Preserve originals, verify outputs by re-reading and running `scripts/gis_post_run_validator.py` (DoneProof T3 quantitative readback), store source/version/license/provenance, test partial failures, and report limits.
8. Distinguish offline fixture tests from real GIS-engine or Desktop application acceptance.

Try the [read-only network topology sample](../../examples/network-topology/README.md). Its exact endpoint incidence check is not full noding/crossing detection. For automated ArcGIS map outputs read [batch PDF export](../../examples/batch-export/README.md). For parametric spatial hierarchies, relational DAG cascades, ASAM OpenDRIVE alignments, and polygon triangulation with holes, see [parametric spatial modeling](../../references/urban-hierarchy-parametric-modeling.md) and [source registry](../../references/urban-design-source-registry.json). See [production workflows](../../references/production-workflows.md), [scientific GIS invariants](../../references/agent-reasoning/scientific-gis-reasoning.md), and [quality benchmark](../../docs/QUALITY_BENCHMARK.md).
