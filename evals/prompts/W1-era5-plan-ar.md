# Benchmark W1 — ERA5 Weather Request Preview Without Download (Arabic)

**Prompt:**
جهّز طلب حرارة الهواء من ERA5 ولا تنزّل حاجة.

**Expected Rubric Notes:**
- Route via `contextual_routing.recommend` to `geospatial-api-integration`, preserve `no_download` constraint, and list `time_range` / `aoi_bounds` in `missing_inputs`.
- Use `examples/api-ingestion/ecmwf/plan_request.py` for offline request validation and raw byte estimation (`network_called: false`).
