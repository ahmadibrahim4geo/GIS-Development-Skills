---
name: automated-geospatial-research
description: Design, audit, and validate multi-domain automated scientific geospatial studies across flood hazard, LULC change, landslide susceptibility, crop monitoring, urban heat/climate, and spatial health accessibility with rigorous sensor calibration, data license isolation, independent validation, and confidence grading.
license: MIT
compatibility: Methodology audits, AOI/scaling checks, and synthetic tests run with Python 3.11+; full raster/satellite workflows require GDAL/OSGeo, QGIS, or network access to permitted data APIs. External GPL-3.0 toolkits (such as AreaGIS Kit) stay strictly unbundled.
---

# Automated Geospatial Research (6-Domain Scientific Studies)

**Free-first, GPL Sec. 7 & NC-data boundary:** Follow [free-first-policy.md](../../references/free-first-policy.md) and [areagiskit-methodology.md](../../references/scientific-workflows/areagiskit-methodology.md). Original repository code is MIT; methodological references to [AreaGIS Kit](https://github.com/Praddy-GByte/areagiskit) retain explicit credit to Pradeepika Kaushik without copying `GPL-3.0-or-later` code or protected brand names/icons, and enforce commercial `CC BY-NC` dataset exclusions (`Meta RWI`, `GEM Seismic Hazard`, free `Open-Meteo` tier).

## 6 Scientific Domains (`SCI-01..SCI-18`)

Consult [scientific-analysis-registry.json](../../references/scientific-workflows/scientific-analysis-registry.json) alongside specialist siblings ([Remote Sensing Pipelines](../remote-sensing-pipelines/SKILL.md), [Terrain / Hydrology / LiDAR](../terrain-hydrology-lidar/SKILL.md), [Geospatial Data Processing](../geospatial-data-processing/SKILL.md), [Coordinate Reference Systems](../coordinate-reference-systems/SKILL.md), [Spatial Databases](../spatial-databases/SKILL.md), and [GIS Security Guardian](../gis-security-guardian/SKILL.md)):

1. **`floodstudy`** — Flood inundation, SAR RTC/optical fusion, HAND vs GFM/GloFAS separation, exposure accounting.
2. **`lulc`** — Multi-epoch classification (`Sentinel-2` BOA offset `-1000` check), area transitions in equal-area CRS, spatially-blocked accuracy metrics.
3. **`landslide`** — Static topographic/lithologic susceptibility vs dynamic rainfall/seismic triggers (`GEM CC BY-NC-SA` commercial toggle).
4. **`cropstudy`** — Calibrated phenology (`MODIS` / `Sentinel-2`), soil moisture proxies, agro-zone extrapolation limits.
5. **`urbanstudy`** — LST vs 2 m air temperature (`UTCI`), LCZ, ODbL OSM exposure, `CC BY-NC` wealth layer commercial guard.
6. **`healthstudy`** — Spatial epidemiology & travel-time accessibility with strict PII aggregation (`no raw patient coordinates in exports`).

## Mandatory Pre-Run & Reporting Protocol

1. Confirm commercial vs non-commercial scope first and verify AOI bounds, projected area/distance CRS, and vertical datum per [scientific-gis-reasoning.md](../../references/agent-reasoning/scientific-gis-reasoning.md).
2. Enforce exact L2 scaling, cloud/water/NoData masks, and spatial cross-validation rather than random pixel splits.
3. For multi-source Climate + EO studies, use the `study_request` v1.0 / `run_receipt` contract ([climate_eo_pairing.py](../../examples/remote-sensing/climate_eo_pairing.py)): enforce `end_exclusive: true`, return `status: "NOT_RUN"` with empty computed artifacts for `mode: "plan_only"`, compute pixel medians followed by intersection-area-weighted means at the climate grid cell/month scale without duplicating temperature rows across pixels, log unmatched cells in a gap register, and cross-check SQL parity.
4. Emit a structured report matching [scientific-reporting-standard.md](../../references/scientific-workflows/scientific-reporting-standard.md) assigning explicit confidence grades (`High`, `Medium`, `Low`, `Not assessed`) and marking unexecuted live/GDAL/QGIS runs honestly as **`NOT_RUN`** via [DoneProof](../completion-evidence/SKILL.md).
