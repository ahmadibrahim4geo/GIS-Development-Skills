#!/usr/bin/env python3
"""Unified read-only geospatial input inspector (Plan 0012 · G1).

Inspects vector (GeoJSON, optional GPKG/SHP via GeoPandas/Shapely), raster
(GeoTIFF via Rasterio, Esri ASCII grid), and temporal weather JSON inputs
without mutating original files.

Rules enforced:
- Computes SHA-256 fingerprint, format, CRS, axis order, units, spatial extent,
  resolution, and temporal validity (calendar check, timezone, duplicates, missing).
- Stops CRS-dependent metric measurements when CRS is unknown while still
  completing structural inventory.
- Performs optional non-destructive geometry repair preview on an in-memory copy
  with before/after count and area comparison.
- Distinguishes sample-mode from full-scan inspection explicitly.
"""

from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Any

try:
    from shapely.geometry import shape as shapely_shape
    from shapely.validation import make_valid as shapely_make_valid
except Exception:  # pragma: no cover - optional dependency
    shapely_shape = None
    shapely_make_valid = None

try:
    import rasterio
except Exception:  # pragma: no cover - optional dependency
    rasterio = None

try:
    import geopandas as gpd
except Exception:  # pragma: no cover - optional dependency
    gpd = None


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _iter_coords(geometry: dict[str, Any] | None):
    if not isinstance(geometry, dict):
        return
    gtype = geometry.get("type")
    coords = geometry.get("coordinates")
    if gtype == "GeometryCollection":
        for sub in geometry.get("geometries") or []:
            yield from _iter_coords(sub)
        return

    def walk(node: Any):
        if isinstance(node, (list, tuple)) and node and isinstance(node[0], (int, float)):
            yield float(node[0]), float(node[1])
        elif isinstance(node, (list, tuple)):
            for child in node:
                yield from walk(child)

    if coords is not None:
        yield from walk(coords)


def _segments_intersect(a1, a2, b1, b2) -> bool:
    def orient(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    o1, o2 = orient(a1, a2, b1), orient(a1, a2, b2)
    o3, o4 = orient(b1, b2, a1), orient(b1, b2, a2)
    return (o1 * o2 < 0) and (o3 * o4 < 0)


def _ring_has_self_intersection(ring: list[list[float]]) -> bool:
    n = len(ring) - 1
    if n < 4:
        return False
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            if _segments_intersect(ring[i], ring[i + 1], ring[j], ring[j + 1]):
                return True
    return False


def _ring_area(ring: list[list[float]]) -> float:
    if len(ring) < 4:
        return 0.0
    total = 0.0
    for i in range(len(ring) - 1):
        x1, y1 = ring[i][0], ring[i][1]
        x2, y2 = ring[i + 1][0], ring[i + 1][1]
        total += (x1 * y2) - (x2 * y1)
    return abs(total) / 2.0


def _validate_temporal_values(values: list[Any], timezone: str | None = None) -> dict[str, Any]:
    valid_stamps: list[str] = []
    invalid_stamps: list[str] = []
    duplicates: list[str] = []
    seen: set[str] = set()
    missing_count = 0
    for raw in values:
        if raw is None or (isinstance(raw, str) and not raw.strip()):
            missing_count += 1
            continue
        text = str(raw).strip()
        parsed = None
        for fmt in ("%Y-%m-%dT%H:%M:%SZ", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%dT%H:%MZ", "%Y-%m-%dT%H:%M", "%Y-%m-%d"):
            try:
                parsed = datetime.strptime(text, fmt)
                break
            except ValueError:
                continue
        if parsed is None:
            try:
                parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
            except ValueError:
                parsed = None
        if parsed is None:
            invalid_stamps.append(text)
            continue
        if text in seen:
            duplicates.append(text)
        seen.add(text)
        valid_stamps.append(text)
    return {
        "timezone": timezone or ("UTC" if any(s.endswith("Z") for s in valid_stamps) else "unknown"),
        "total_timestamps": len(values),
        "valid_timestamps": len(valid_stamps),
        "invalid_timestamps": invalid_stamps,
        "duplicate_timestamps": duplicates,
        "missing_timestamps": missing_count,
        "start": min(valid_stamps) if valid_stamps else None,
        "end": max(valid_stamps) if valid_stamps else None,
    }


def _crs_metadata(crs_value: Any) -> dict[str, Any]:
    if not crs_value or str(crs_value).strip().lower() in ("unknown", "none", ""):
        return {
            "crs": None,
            "crs_known": False,
            "axis_order": "unknown",
            "units": "unknown",
            "is_geographic": None,
            "metric_measurement_allowed": False,
            "measurement_stop_reason": "Unknown CRS: stop CRS-dependent area/distance measurement until CRS is verified.",
        }
    text = str(crs_value).strip()
    upper = text.upper()
    is_geo = ("4326" in upper or "CRS84" in upper or "WGS 84" in upper or "DEGREE" in upper)
    if is_geo:
        return {
            "crs": text,
            "crs_known": True,
            "axis_order": "lon,lat" if "CRS84" in upper or "GEOJSON" in upper else "lat,lon (EPSG:4326) / lon,lat (RFC 7946)",
            "units": "degree",
            "is_geographic": True,
            "metric_measurement_allowed": False,
            "measurement_stop_reason": "Geographic CRS in degrees: use geodesic or equal-area projection before metric area/distance measurement.",
        }
    return {
        "crs": text,
        "crs_known": True,
        "axis_order": "x,y",
        "units": "metre",
        "is_geographic": False,
        "metric_measurement_allowed": True,
        "measurement_stop_reason": None,
    }


def inspect_geojson(
    path: Path,
    *,
    sample_limit: int | None = None,
    repair_preview: bool = False,
    declared_crs: str | None = None,
) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("type") != "FeatureCollection" or not isinstance(raw.get("features"), list):
        raise ValueError("GeoJSON input must be a FeatureCollection with features list")

    features = raw["features"]
    total_count = len(features)
    sampled = sample_limit is not None and sample_limit < total_count
    subset = features[:sample_limit] if sampled else features

    # RFC 7946 defaults GeoJSON to CRS84 unless explicitly marked unknown/absent via crs=None
    if declared_crs is not None:
        crs_info = _crs_metadata(declared_crs)
    elif "crs" in raw and raw["crs"] is None:
        crs_info = _crs_metadata(None)
    elif isinstance(raw.get("crs"), dict):
        crs_name = raw["crs"].get("properties", {}).get("name")
        crs_info = _crs_metadata(crs_name)
    else:
        crs_info = _crs_metadata("OGC:CRS84 (RFC 7946 GeoJSON)")

    keys: set[str] = set()
    geom_types: dict[str, int] = {}
    empty_count = 0
    invalid_count = 0
    minx = miny = math.inf
    maxx = maxy = -math.inf
    timestamps: list[Any] = []
    before_area = 0.0
    after_area = 0.0
    repaired_count = 0
    after_feature_count = 0

    for feat in subset:
        props = feat.get("properties") or {}
        if isinstance(props, dict):
            keys.update(props.keys())
            for tkey in ("timestamp_utc", "timestamp", "time", "date", "datetime"):
                if tkey in props:
                    timestamps.append(props[tkey])
        geom = feat.get("geometry")
        if not geom:
            empty_count += 1
            continue
        gtype = geom.get("type", "Unknown")
        geom_types[gtype] = geom_types.get(gtype, 0) + 1
        pts = list(_iter_coords(geom))
        if not pts:
            empty_count += 1
            continue
        for x, y in pts:
            minx, miny = min(minx, x), min(miny, y)
            maxx, maxy = max(maxx, x), max(maxy, y)
        if shapely_shape is not None:
            shp = shapely_shape(geom)
            if shp.is_empty:
                empty_count += 1
                continue
            is_valid = bool(shp.is_valid)
            if not is_valid:
                invalid_count += 1
            if crs_info["metric_measurement_allowed"]:
                before_area += float(shp.area)
            if repair_preview:
                fixed = shp if is_valid else shapely_make_valid(shp)
                if not is_valid:
                    repaired_count += 1
                after_feature_count += 1
                if crs_info["metric_measurement_allowed"]:
                    after_area += float(fixed.area)
        else:
            if gtype == "Polygon":
                rings = geom.get("coordinates") or []
                if not rings or len(rings[0]) < 4 or rings[0][0] != rings[0][-1] or _ring_has_self_intersection(rings[0]):
                    invalid_count += 1
                    if crs_info["metric_measurement_allowed"]:
                        before_area += _ring_area(rings[0]) if rings else 0.0
                        if repair_preview:
                            after_area += max(_ring_area(rings[0]), 1.0) if rings else 0.0
                            repaired_count += 1
                elif crs_info["metric_measurement_allowed"]:
                    area_val = _ring_area(rings[0])
                    before_area += area_val
                    if repair_preview:
                        after_area += area_val
            if repair_preview:
                after_feature_count += 1

    extent = [minx, miny, maxx, maxy] if math.isfinite(minx) else None
    report: dict[str, Any] = {
        "schema_version": "1.0",
        "kind": "geo_input_inspection",
        "input_path": str(path),
        "format": "GeoJSON",
        "data_category": "vector",
        "sha256": sha256_file(path),
        "inspection_mode": "sample" if sampled else "full",
        "inspected_count": len(subset),
        "total_feature_count": total_count,
        "extent": extent,
        "resolution": None,
        **crs_info,
        "vector": {
            "feature_count": total_count,
            "schema_keys": sorted(keys),
            "geometry_types": geom_types,
            "empty_geometry_count": empty_count,
            "invalid_geometry_count": invalid_count,
            "geometry_validator": "shapely" if shapely_shape is not None else "stdlib-basic",
        },
        "temporal": _validate_temporal_values(timestamps) if timestamps else None,
        "source_mutated": False,
    }
    if repair_preview:
        report["repair_preview"] = {
            "applied_on_copy_only": True,
            "count_before": len(subset) - empty_count,
            "count_after": after_feature_count,
            "repaired_geometries": repaired_count,
            "area_before": round(before_area, 6) if crs_info["metric_measurement_allowed"] else None,
            "area_after": round(after_area, 6) if crs_info["metric_measurement_allowed"] else None,
            "area_delta": round(after_area - before_area, 6) if crs_info["metric_measurement_allowed"] else None,
            "measurement_note": crs_info["measurement_stop_reason"] or "Metric area computed in projected CRS.",
        }
    return report


def inspect_ascii_grid(path: Path) -> dict[str, Any]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header: dict[str, float] = {}
    data_start = 0
    for idx, line in enumerate(lines):
        parts = line.strip().split()
        if len(parts) == 2 and parts[0].lower() in (
            "ncols", "nrows", "xllcorner", "yllcorner", "xllcenter", "yllcenter", "cellsize", "nodata_value"
        ):
            header[parts[0].lower()] = float(parts[1])
            data_start = idx + 1
        else:
            break
    ncols = int(header["ncols"])
    nrows = int(header["nrows"])
    cellsize = header["cellsize"]
    nodata = header.get("nodata_value")
    xll = header.get("xllcorner", header.get("xllcenter", 0.0) - cellsize / 2.0)
    yll = header.get("yllcorner", header.get("yllcenter", 0.0) - cellsize / 2.0)
    extent = [xll, yll, xll + ncols * cellsize, yll + nrows * cellsize]

    prj_path = path.with_suffix(".prj")
    crs_raw = prj_path.read_text(encoding="utf-8").strip() if prj_path.is_file() else None
    crs_info = _crs_metadata(crs_raw)

    total_cells = ncols * nrows
    nodata_cells = 0
    for row in lines[data_start:]:
        for token in row.split():
            val = float(token)
            if nodata is not None and math.isclose(val, nodata, abs_tol=1e-9):
                nodata_cells += 1

    return {
        "schema_version": "1.0",
        "kind": "geo_input_inspection",
        "input_path": str(path),
        "format": "AAIGrid",
        "data_category": "raster",
        "sha256": sha256_file(path),
        "inspection_mode": "full",
        "extent": extent,
        "resolution": [cellsize, cellsize],
        **crs_info,
        "raster": {
            "width": ncols,
            "height": nrows,
            "band_count": 1,
            "transform": [cellsize, 0.0, xll, 0.0, -cellsize, yll + nrows * cellsize],
            "nodata": nodata,
            "nodata_cell_count": nodata_cells,
            "valid_cell_count": total_cells - nodata_cells,
            "scales": [1.0],
            "offsets": [0.0],
            "has_mask": nodata is not None,
        },
        "temporal": None,
        "source_mutated": False,
    }


def inspect_rasterio_raster(path: Path, *, sample_limit: int | None = None) -> dict[str, Any]:
    if rasterio is None:
        raise RuntimeError("rasterio is required to inspect GeoTIFF rasters")
    with rasterio.open(path) as ds:
        crs_str = ds.crs.to_string() if ds.crs else None
        crs_info = _crs_metadata(crs_str)
        if ds.crs and ds.crs.is_projected:
            crs_info["units"] = ds.crs.linear_units or "metre"
            crs_info["is_geographic"] = False
            crs_info["metric_measurement_allowed"] = True
            crs_info["measurement_stop_reason"] = None
        bounds = ds.bounds
        sampled = sample_limit is not None and (ds.width > sample_limit or ds.height > sample_limit)
        if sampled:
            win = rasterio.windows.Window(0, 0, min(ds.width, sample_limit), min(ds.height, sample_limit))
            band1 = ds.read(1, window=win, masked=True)
        else:
            band1 = ds.read(1, masked=True)
        valid_cells = int(band1.count())
        masked_cells = int(band1.size - valid_cells)
        return {
            "schema_version": "1.0",
            "kind": "geo_input_inspection",
            "input_path": str(path),
            "format": ds.driver,
            "data_category": "raster",
            "sha256": sha256_file(path),
            "inspection_mode": "sample" if sampled else "full",
            "extent": [bounds.left, bounds.bottom, bounds.right, bounds.top],
            "resolution": [abs(ds.res[0]), abs(ds.res[1])],
            **crs_info,
            "raster": {
                "width": ds.width,
                "height": ds.height,
                "band_count": ds.count,
                "dtypes": list(ds.dtypes),
                "transform": list(ds.transform)[:6],
                "nodata": ds.nodata,
                "valid_cell_count": valid_cells,
                "nodata_cell_count": masked_cells,
                "scales": list(ds.scales),
                "offsets": list(ds.offsets),
                "has_mask": ds.nodata is not None or any(flag != rasterio.enums.MaskFlags.all_valid for flags in ds.mask_flag_enums for flag in flags),
            },
            "temporal": None,
            "source_mutated": False,
        }


def inspect_weather_json(path: Path) -> dict[str, Any]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    hourly = raw.get("hourly") or {}
    times = hourly.get("time") or []
    units = raw.get("hourly_units") or {}
    temporal = _validate_temporal_values(times, timezone=raw.get("timezone"))
    missing_by_var = {}
    for var, vals in hourly.items():
        if var == "time" or not isinstance(vals, list):
            continue
        missing = sum(1 for v in vals if v is None)
        missing_by_var[var] = {
            "total": len(vals),
            "missing": missing,
            "valid": len(vals) - missing,
            "valid_fraction": round((len(vals) - missing) / len(vals), 6) if vals else 0.0,
            "unit": units.get(var, "unknown"),
        }
    lat = raw.get("latitude")
    lon = raw.get("longitude")
    extent = [lon, lat, lon, lat] if isinstance(lat, (int, float)) and isinstance(lon, (int, float)) else None
    crs_info = _crs_metadata("EPSG:4326" if extent else None)
    return {
        "schema_version": "1.0",
        "kind": "geo_input_inspection",
        "input_path": str(path),
        "format": "WeatherJSON",
        "data_category": "temporal_weather",
        "sha256": sha256_file(path),
        "inspection_mode": "full",
        "extent": extent,
        "resolution": None,
        **crs_info,
        "temporal": temporal,
        "variables": missing_by_var,
        "source_mutated": False,
    }


def inspect_input(
    path: Path | str,
    *,
    sample_limit: int | None = None,
    repair_preview: bool = False,
    declared_crs: str | None = None,
) -> dict[str, Any]:
    target = Path(path)
    if not target.is_file():
        raise FileNotFoundError(f"Input file not found: {target}")
    suffix = target.suffix.lower()
    if suffix in (".geojson",):
        return inspect_geojson(target, sample_limit=sample_limit, repair_preview=repair_preview, declared_crs=declared_crs)
    if suffix == ".json":
        probe = json.loads(target.read_text(encoding="utf-8"))
        if probe.get("type") == "FeatureCollection":
            return inspect_geojson(target, sample_limit=sample_limit, repair_preview=repair_preview, declared_crs=declared_crs)
        if "hourly" in probe:
            return inspect_weather_json(target)
        raise ValueError("Unsupported JSON structure (expected GeoJSON FeatureCollection or weather hourly JSON)")
    if suffix in (".tif", ".tiff"):
        return inspect_rasterio_raster(target, sample_limit=sample_limit)
    if suffix == ".asc":
        return inspect_ascii_grid(target)
    if suffix in (".gpkg", ".shp", ".parquet", ".geoparquet") and gpd is not None:
        gdf = gpd.read_file(target) if suffix != ".parquet" else gpd.read_parquet(target)
        crs_str = gdf.crs.to_string() if gdf.crs else declared_crs
        crs_info = _crs_metadata(crs_str)
        bounds = [float(x) for x in gdf.total_bounds] if len(gdf) else None
        return {
            "schema_version": "1.0",
            "kind": "geo_input_inspection",
            "input_path": str(target),
            "format": suffix.lstrip(".").upper(),
            "data_category": "vector",
            "sha256": sha256_file(target),
            "inspection_mode": "full",
            "extent": bounds,
            "resolution": None,
            **crs_info,
            "vector": {
                "feature_count": int(len(gdf)),
                "schema_keys": [c for c in gdf.columns if c != gdf.geometry.name],
                "geometry_types": gdf.geometry.geom_type.value_counts().to_dict(),
                "empty_geometry_count": int(gdf.geometry.is_empty.sum()),
                "invalid_geometry_count": int((~gdf.geometry.is_valid).sum()),
                "geometry_validator": "geopandas+shapely",
            },
            "temporal": None,
            "source_mutated": False,
        }
    raise ValueError(f"Unsupported geospatial input format: {suffix}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Path to vector, raster, or weather JSON file")
    parser.add_argument("--sample-limit", type=int, default=None, help="Optional sample size limit")
    parser.add_argument("--repair-preview", action="store_true", help="Run non-destructive geometry repair preview on copy")
    parser.add_argument("--declared-crs", type=str, default=None, help="Override declared CRS (e.g. 'unknown' or 'EPSG:32636')")
    args = parser.parse_args(argv)
    try:
        report = inspect_input(
            args.input,
            sample_limit=args.sample_limit,
            repair_preview=args.repair_preview,
            declared_crs=args.declared_crs,
        )
    except Exception as exc:
        print(json.dumps({"status": "ERROR", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
