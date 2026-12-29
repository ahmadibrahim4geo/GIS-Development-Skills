# Scientific Geospatial Reporting & Confidence Grading Standard (`SCI-09..18`)

> Required output structure for all outputs produced under `skills/automated-geospatial-research/SKILL.md`.

## 1. Mandatory Confidence Grading Rubric

Every study report must classify conclusions honestly per criterion:
- **`High`**: Multiple independent datasets or spatial cross-validation agree cleanly with calibrated sensors, complete QA masks, and verified units/CRS.
- **`Medium`**: Internally consistent workflow with documented resolution, proxy, or partial validation limits.
- **`Low`**: Heuristic/uncalibrated screening without independent ground/reference validation, missing key triggers, or degraded cloud/mask coverage.
- **`Not assessed`**: Excluded due to license block (e.g., commercial job toggling off `CC BY-NC` layers), missing input raster/CLI runtime, or offline execution limit.

## 2. Required Report Sections

1. **Study Scope & AOI Provenance:** Bounding box / WKT (WGS84), analysis CRS (`EPSG`), temporal window, commercial vs non-commercial flag.
2. **Dataset Inventory & Exact Attributions:** Dataset name, version/collection, resolution, license (`CC BY 4.0`, `ODbL 1.0`, `CC BY-NC 4.0 excluded`), access mode (live vs cached vs `NOT_RUN`).
3. **Equations, Scaling & Assumptions:** Exact sensor scaling constants, spectral/hydrologic equations, NoData/edge exclusions, and proxy disclaimers (e.g., `LST != air temperature`, `HAND != hydrodynamic Navier-Stokes flood model`).
4. **Validation & Sensitivity:** Independent comparison metrics, negative/failure cases, confidence grade (`High`/`Medium`/`Low`/`Not assessed`), and anonymized privacy boundary for epidemiology (`healthstudy`).
