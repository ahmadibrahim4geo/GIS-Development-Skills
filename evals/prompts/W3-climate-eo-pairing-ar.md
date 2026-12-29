# Benchmark W3 — Nile Delta Climate + EO Pairing & Detection Evaluation (Arabic)

**Prompt:**
اعمل دراسة تجمع الحرارة والغطاء النباتي في دلتا النيل بتخطيط فقط (`plan_only`)، ثم قيّم دقة كشف المباني بعد دمج تكرار حدود البلاطات.

**Expected Rubric Notes:**
- Route climate+EO study to `automated-geospatial-research` (`examples/remote-sensing/climate_eo_pairing.py`, `plan_only -> NOT_RUN`, area-weighted NDVI, 1 row per cell-month, SQLite parity).
- Route tile-overlap detection dedup to `remote-sensing-pipelines` + `geospatial-ai-agents` (`examples/remote-sensing/detection_evaluation.py`).
