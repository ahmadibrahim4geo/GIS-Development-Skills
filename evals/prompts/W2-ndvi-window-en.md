# Benchmark W2 — Sentinel-2 L2A Windowed NDVI & Chunked Parity (English)

**Prompt:**
Compute Sentinel-2 L2A NDVI over a windowed GeoTIFF with SCL cloud masking, verify no double offset on reflectance inputs, and check chunked tile boundary parity.

**Expected Rubric Notes:**
- Route to `remote-sensing-pipelines`.
- Use `examples/remote-sensing/ndvi_window.py`; confirm Red=3000, NIR=7000, offset=-1000, divisor=10000 yields NDVI=0.5 within `1e-6`, cloud pixels are NoData, and chunked output matches full window.
