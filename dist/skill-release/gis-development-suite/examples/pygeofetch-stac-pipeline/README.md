# PyGeoFetch Federated STAC & COG Streaming Pipeline (Offline T1 Example)

This example demonstrates the **Free-First** workflow for [PyGeoFetch](https://pygeofetch.readthedocs.io/) (`EOCoreINT/pygeofetch`, MIT, v2.7.4.5) integrated into `geospatial-data-discovery`, `geospatial-api-integration`, and `remote-sensing-pipelines`.

## Standard Free-First Workflow

1. **Environment preflight:** `pygeofetch doctor` (confirm optional package/GDAL/rasterio availability).
2. **Provider triage (22 providers, 20 active):**
   - **Open no-account (Free-First default):** `planetary_computer`, `element84`, `aws_earth`, `noaa_big_data`
   - **Free with account/token:** `copernicus`, `usgs`, `nasa_earthdata`, `alaska_satellite_facility`, `opentopography`, `jaxa_earth`, `geoserver_generic`
   - **Commercial (restricted — explicit authorization + cost disclosure required):** `airbus_oneatlas`, `maxar_gbdx`, `planet`
   - **Blocked / unavailable:** `esa_scihub` (decommissioned), `google_earth_engine` (unimplemented in PyGeoFetch)
3. **Decoupled search:** `pygeofetch search run --config pipeline.example.yaml --output scenes.geojson`
4. **PreflightGate:** Validate AOI coverage, cloud fraction, provider tier, estimated bytes, and scene licenses BEFORE streaming pixels.
5. **COG AOI Streaming:** Stream only the AOI window from Cloud Optimized GeoTIFF assets, compute indices or SAR/InSAR products, and preserve full provenance (underlying provider license, scene ID, acquisition timestamp, cloud cover, CRS, SHA-256).

## Offline T1 Verification

```powershell
python -B examples/pygeofetch-stac-pipeline/offline_fixture_test.py
```

Offline fixture tests verify provider classification, `PreflightGate` rules, `scenes.geojson` parsing, and provenance tracking (`T1`). Live network retrieval remains **`NOT RUN`** unless executed against an authorized remote endpoint.
