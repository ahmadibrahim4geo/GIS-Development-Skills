# Automated 6-Domain Geospatial Research Methodology (AreaGIS Standard)

> Implements Plan 01 §8 (`SCI-01..SCI-18`) integrating verified methodological insights from [Praddy-GByte/areagiskit](https://github.com/Praddy-GByte/areagiskit) (`8483508028e3e66c65f77c0a6abdf920cde15695`) under strict license & data isolation.

## 1. GPL-3.0-or-Later Section 7 & Data License Boundary (`SCI-05..07`)

1. **Zero GPL Source Copying:** Upstream AreaGIS Kit is `GPL-3.0-or-later` with GPL v3 Section 7 Additional Terms requiring attribution to **Pradeepika Kaushik** and forbidding reuse of `"AreaGIS Kit"` names, sub-kit names, and logos on modified distributions. This MIT repository never copies upstream GPL code—only independently authored standards, schemas, and preflight checks. Optional host invocation of an externally installed `areagiskit` package leaves the external GPL runtime separate and disclosable.
2. **Mandatory Non-Commercial Dataset Gate (`DATA_LICENSES.md`):**
   - **Commercial/Consultancy Studies:** Must **disable or replace** `Meta Relative Wealth Index (CC BY-NC 4.0)`, `GEM Global Seismic Hazard Map v2023.1 (CC BY-NC-SA 4.0)`, free `Open-Meteo` tier APIs, and `WDPA` restricted layers.
   - **Open Attribution Obligations:** Retain credits for Copernicus Sentinel/DEM/GFM/GLO-30, JRC GSW/GHSL, ESA WorldCover, ISRIC SoilGrids, NASA EOSDIS/POWER, USGS, and OSM ODbL 1.0 share-alike terms.

## 2. Scientific Integrity Across the 6 Study Domains (`SCI-01..18`)

- See [scientific-analysis-registry.json](scientific-analysis-registry.json) for exact per-domain inputs and mandatory verification gates across **`floodstudy`**, **`lulc`**, **`landslide`**, **`cropstudy`**, **`urbanstudy`**, and **`healthstudy`**.
- **Spatial & Geometric Foundations:** Validate AOI geometry in WGS84 (`EPSG:4326`), handle antimeridian crossings cleanly (`GIS-014`), warp metrics (area, density, slope, flow accumulation, zonal stats) only in explicit equal-area or appropriate conformal projected CRSs with documented linear units and vertical datums.
- **Sensor Calibration Integrity:** Enforce Landsat C2 SR (`0.0000275 * DN - 0.2`) and ST (`0.00341802 * DN + 149.0`), Sentinel-2 BOA `-1000` baseline shift checks, SAR linear power vs dB distinction, and explicit cloud/water QA masking before index math or classification.
- **Independent Validation:** Reject spatially autocorrelated random pixel train/test splits as validation proof; use independent validation datasets (`ESA WorldCover`, `Copernicus EMS`, `USDA CDL`, field points) or spatially blocked cross-validation.
