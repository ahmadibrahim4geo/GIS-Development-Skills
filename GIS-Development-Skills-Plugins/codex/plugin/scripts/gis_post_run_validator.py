#!/usr/bin/env python3
"""Quantitative Post-Run GIS Output Validator for DoneProof T3 Readback (Plan 0012 · Phase 5).

Clean-Room MIT implementation using Python standard library (with optional Shapely
geometry validation when installed). Compares before/input and after/output GeoJSON
files or structured layer summary JSON objects across 5 quantitative QA dimensions:
  1. Feature count delta (zero-output detection & unexpected drop/inflation)
  2. Spatial bbox overlap, CRS match & unit consistency
  3. NULL rate delta & unique-ID uniqueness delta
  4. Geometry validity delta, empty geometry count & sliver polygon ratio
  5. Schema drift (removed/added fields, field type changes, domain mismatches)

Emits deterministic JSON matching schemas/post-run-validation.schema.json with
verdict (PASS / WARN / FAIL), confidence_score (0-100), numeric anomalies, and next_actions.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Any

try:
    from shapely.geometry import shape as shapely_shape
except Exception:  # pragma: no cover - optional dependency
    shapely_shape = None


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _iter_coords(geom: dict[str, Any] | None):
    if not isinstance(geom, dict):
        return
    if geom.get("type") == "GeometryCollection":
        for g in geom.get("geometries") or []:
            yield from _iter_coords(g)
        return

    def walk(node: Any):
        if isinstance(node, (list, tuple)) and node and isinstance(node[0], (int, float)):
            yield float(node[0]), float(node[1])
        elif isinstance(node, (list, tuple)):
            for child in node:
                yield from walk(child)

    coords = geom.get("coordinates")
    if coords is not None:
        yield from walk(coords)


def _ring_area_perimeter(ring: list[list[float]]) -> tuple[float, float]:
    if len(ring) < 4:
        return 0.0, 0.0
    area = 0.0
    perim = 0.0
    for i in range(len(ring) - 1):
        x1, y1 = float(ring[i][0]), float(ring[i][1])
        x2, y2 = float(ring[i + 1][0]), float(ring[i + 1][1])
        area += (x1 * y2) - (x2 * y1)
        perim += math.hypot(x2 - x1, y2 - y1)
    return abs(area) / 2.0, perim


def _infer_type(val: Any) -> str:
    if val is None:
        return "null"
    if isinstance(val, bool):
        return "boolean"
    if isinstance(val, int):
        return "integer"
    if isinstance(val, float):
        return "number"
    if isinstance(val, str):
        return "string"
    if isinstance(val, list):
        return "array"
    if isinstance(val, dict):
        return "object"
    return type(val).__name__


def summarize_geojson(
    fc: dict[str, Any],
    *,
    id_field: str | None = None,
    crs: str | None = None,
    units: str | None = None,
    sliver_compactness_threshold: float = 0.05,
) -> dict[str, Any]:
    """Compute a normalized summary dict from a GeoJSON FeatureCollection."""
    if fc.get("type") != "FeatureCollection" or not isinstance(fc.get("features"), list):
        raise ValueError("Input must be a GeoJSON FeatureCollection")

    features = fc["features"]
    count = len(features)
    resolved_crs = crs
    if resolved_crs is None:
        if isinstance(fc.get("crs"), dict):
            resolved_crs = fc["crs"].get("properties", {}).get("name")
        elif "crs" in fc and fc["crs"] is None:
            resolved_crs = None
        else:
            resolved_crs = "EPSG:4326"
    resolved_units = units or (
        "degree" if resolved_crs and ("4326" in resolved_crs or "CRS84" in resolved_crs)
        else ("metre" if resolved_crs else "unknown")
    )

    minx = miny = math.inf
    maxx = maxy = -math.inf
    empty_count = 0
    invalid_count = 0
    polygon_count = 0
    sliver_count = 0
    field_types: dict[str, set[str]] = {}
    field_nulls: dict[str, int] = {}
    id_values: list[Any] = []

    for feat in features:
        props = feat.get("properties") or {}
        if isinstance(props, dict):
            for k, v in props.items():
                field_types.setdefault(k, set())
                field_nulls.setdefault(k, 0)
                if v is None:
                    field_nulls[k] += 1
                else:
                    field_types[k].add(_infer_type(v))
            if id_field:
                id_values.append(props.get(id_field))
        geom = feat.get("geometry")
        if not geom:
            empty_count += 1
            continue
        pts = list(_iter_coords(geom))
        if not pts:
            empty_count += 1
            continue
        for x, y in pts:
            minx, miny = min(minx, x), min(miny, y)
            maxx, maxy = max(maxx, x), max(maxy, y)
        gtype = geom.get("type")
        if shapely_shape is not None:
            shp = shapely_shape(geom)
            if shp.is_empty:
                empty_count += 1
                continue
            if not shp.is_valid:
                invalid_count += 1
            if gtype in ("Polygon", "MultiPolygon"):
                polygon_count += 1
                area, perim = float(shp.area), float(shp.length)
                compactness = (4.0 * math.pi * area / (perim * perim)) if perim > 0 else 0.0
                if compactness < sliver_compactness_threshold:
                    sliver_count += 1
        else:
            if gtype == "Polygon":
                polygon_count += 1
                rings = geom.get("coordinates") or []
                if not rings or len(rings[0]) < 4 or rings[0][0] != rings[0][-1]:
                    invalid_count += 1
                else:
                    area, perim = _ring_area_perimeter(rings[0])
                    compactness = (4.0 * math.pi * area / (perim * perim)) if perim > 0 else 0.0
                    if compactness < sliver_compactness_threshold:
                        sliver_count += 1

    all_fields = sorted(field_types.keys())
    null_rates = {
        k: round(field_nulls[k] / count, 6) if count else 0.0
        for k in all_fields
    }
    schema = {
        k: (sorted(field_types[k])[0] if len(field_types[k]) == 1 else ("mixed:" + ",".join(sorted(field_types[k])) if field_types[k] else "null"))
        for k in all_fields
    }
    non_null_ids = [v for v in id_values if v is not None]
    id_uniqueness = (
        round(len(set(non_null_ids)) / len(id_values), 6)
        if id_field and id_values
        else 1.0
    )

    return {
        "feature_count": count,
        "crs": resolved_crs,
        "units": resolved_units,
        "bbox": [minx, miny, maxx, maxy] if math.isfinite(minx) else None,
        "null_rates": null_rates,
        "id_field": id_field,
        "id_uniqueness": id_uniqueness,
        "invalid_geometry_count": invalid_count,
        "empty_geometry_count": empty_count,
        "sliver_ratio": round(sliver_count / polygon_count, 6) if polygon_count else 0.0,
        "schema": schema,
        "domains": fc.get("domains") or {},
    }


def _bbox_overlap_ratio(b1: list[float] | None, b2: list[float] | None) -> float | None:
    if not b1 or not b2 or len(b1) != 4 or len(b2) != 4:
        return None
    ix1, iy1 = max(b1[0], b2[0]), max(b1[1], b2[1])
    ix2, iy2 = min(b1[2], b2[2]), min(b1[3], b2[3])
    if ix2 < ix1 or iy2 < iy1:
        return 0.0
    inter_area = (ix2 - ix1) * (iy2 - iy1)
    a1 = max(0.0, (b1[2] - b1[0]) * (b1[3] - b1[1]))
    a2 = max(0.0, (b2[2] - b2[0]) * (b2[3] - b2[1]))
    if a1 == 0.0 and a2 == 0.0:
        # Point extents overlapping at identical coordinate
        return 1.0 if ix1 == ix2 and iy1 == iy2 else 0.0
    union = a1 + a2 - inter_area
    return round(inter_area / union, 6) if union > 0 else 0.0


def validate_post_run(
    before: dict[str, Any],
    after: dict[str, Any],
    *,
    operation_mode: str = "preserve_count",
    expected_crs: str | None = None,
    expected_units: str | None = None,
    max_inflation_ratio: float = 2.0,
    max_null_rate_delta: float = 0.10,
    max_sliver_ratio: float = 0.05,
    allow_schema_additions: bool = True,
    evidence_tier: str = "T3_OUTPUT_READBACK",
) -> dict[str, Any]:
    """Compare before/after GIS summaries across all 5 quantitative QA checks."""
    anomalies: list[dict[str, Any]] = []
    next_actions: list[str] = []
    score = 100

    def add_anomaly(code: str, severity: str, metric: str, expected: Any, observed: Any, message: str, penalty: int, action: str):
        nonlocal score
        anomalies.append({
            "code": code,
            "severity": severity,
            "metric": metric,
            "expected": expected,
            "observed": observed,
            "message": message,
        })
        score = max(0, score - penalty)
        if action not in next_actions:
            next_actions.append(action)

    # 1. Feature count delta
    b_cnt = int(before.get("feature_count", 0))
    a_cnt = int(after.get("feature_count", 0))
    count_delta = a_cnt - b_cnt
    count_ratio = (a_cnt / b_cnt) if b_cnt > 0 else (1.0 if a_cnt == 0 else math.inf)
    if a_cnt == 0 and b_cnt > 0:
        add_anomaly(
            "ZERO_OUTPUT", "FAIL", "feature_count", "> 0", 0,
            f"Output contains 0 features from {b_cnt} input features.", 50,
            "Inspect selection filters, CRS overlap, and geoprocessing extent before retrying on a copy.",
        )
    elif operation_mode == "preserve_count" and a_cnt != b_cnt:
        sev = "FAIL" if (a_cnt == 0 or count_ratio > max_inflation_ratio or count_ratio < 0.5) else "WARN"
        add_anomaly(
            "COUNT_MISMATCH", sev, "count_delta", 0, count_delta,
            f"Expected preserved count ({b_cnt}), observed {a_cnt} (delta={count_delta}).",
            30 if sev == "FAIL" else 15,
            "Verify join cardinality, dissolve keys, or dropped null geometries.",
        )
    elif b_cnt > 0 and count_ratio > max_inflation_ratio:
        add_anomaly(
            "UNEXPECTED_INFLATION", "FAIL", "count_ratio", f"<= {max_inflation_ratio}", round(count_ratio, 4),
            f"Output feature count inflated from {b_cnt} to {a_cnt} ({count_ratio:.2f}x).", 35,
            "Check for many-to-many spatial joins or duplicate input keys.",
        )

    # 2. Spatial bbox overlap, CRS match & unit consistency
    target_crs = expected_crs or before.get("crs")
    target_units = expected_units or before.get("units")
    crs_match = (after.get("crs") == target_crs) and bool(after.get("crs"))
    unit_match = (after.get("units") == target_units) and (after.get("units") not in (None, "unknown"))
    overlap = _bbox_overlap_ratio(before.get("bbox"), after.get("bbox")) if after.get("crs") == before.get("crs") else None

    if not after.get("crs"):
        add_anomaly(
            "MISSING_OUTPUT_CRS", "FAIL", "crs_match", target_crs or "defined CRS", None,
            "Output CRS is missing or unknown.", 40,
            "Assign or project into an explicit verified CRS (Define Projection != Project).",
        )
    elif not crs_match:
        add_anomaly(
            "CRS_MISMATCH", "FAIL", "crs_match", target_crs, after.get("crs"),
            f"Output CRS {after.get('crs')} does not match expected {target_crs}.", 35,
            "Verify projection step and datum transformation parameters.",
        )
    if not unit_match:
        add_anomaly(
            "UNIT_MISMATCH", "WARN", "unit_consistency", target_units, after.get("units"),
            f"Output units {after.get('units')} differ from expected {target_units}.", 15,
            "Confirm linear vs angular units before distance/area calculations.",
        )
    if overlap is not None and overlap == 0.0 and a_cnt > 0 and b_cnt > 0:
        add_anomaly(
            "BBOX_DISJOINT", "FAIL", "bbox_overlap", "> 0.0", 0.0,
            "Output bounding box has zero overlap with input extent in identical CRS.", 40,
            "Check for swapped lat/lon axis order, wrong hemisphere, or bad datum shift.",
        )

    # 3. NULL rate delta & ID uniqueness delta
    b_nulls = before.get("null_rates") or {}
    a_nulls = after.get("null_rates") or {}
    null_deltas = {}
    for field in sorted(set(b_nulls) & set(a_nulls)):
        delta = round(float(a_nulls[field]) - float(b_nulls[field]), 6)
        null_deltas[field] = delta
        if delta > max_null_rate_delta:
            sev = "FAIL" if delta >= 0.5 else "WARN"
            add_anomaly(
                "NULL_RATE_SPIKE", sev, f"null_rate_delta.{field}", f"<= {max_null_rate_delta}", delta,
                f"Field '{field}' NULL rate increased by {delta:.2%}.", 25 if sev == "FAIL" else 12,
                f"Inspect field mapping, join match keys, and calculation expressions for '{field}'.",
            )
    b_uniq = float(before.get("id_uniqueness", 1.0))
    a_uniq = float(after.get("id_uniqueness", 1.0))
    uniq_delta = round(a_uniq - b_uniq, 6)
    if a_uniq < b_uniq - 1e-6:
        sev = "FAIL" if a_uniq < 0.9 else "WARN"
        add_anomaly(
            "ID_UNIQUENESS_DROP", sev, "id_uniqueness_delta", 0.0, uniq_delta,
            f"Unique ID ratio dropped from {b_uniq:.4f} to {a_uniq:.4f}.", 30 if sev == "FAIL" else 15,
            "Deduplicate joined features or preserve primary key integrity.",
        )

    # 4. Geometry validity delta, empty geometries & sliver ratio
    b_inv = int(before.get("invalid_geometry_count", 0))
    a_inv = int(after.get("invalid_geometry_count", 0))
    inv_delta = a_inv - b_inv
    a_empty = int(after.get("empty_geometry_count", 0))
    a_sliver = float(after.get("sliver_ratio", 0.0))

    if inv_delta > 0:
        add_anomaly(
            "INVALID_GEOMETRY_INCREASE", "FAIL", "invalid_geometry_delta", "<= 0", inv_delta,
            f"Invalid geometries increased by {inv_delta} (before={b_inv}, after={a_inv}).", 30,
            "Run non-destructive geometry repair on a copy and compare area/count before and after.",
        )
    if a_empty > 0:
        add_anomaly(
            "EMPTY_GEOMETRIES", "WARN", "empty_geometry_count", 0, a_empty,
            f"Output contains {a_empty} empty/null geometries.", 15,
            "Filter or diagnose empty geometries produced by overlay/clip operations.",
        )
    if a_sliver > max_sliver_ratio:
        add_anomaly(
            "SLIVER_RATIO_HIGH", "WARN", "sliver_ratio", f"<= {max_sliver_ratio}", a_sliver,
            f"Output polygon sliver ratio is {a_sliver:.2%} (threshold {max_sliver_ratio:.2%}).", 12,
            "Review overlay tolerances or cluster tolerance settings to eliminate polygon slivers.",
        )

    # 5. Schema drift (fields, types, domains)
    b_schema = before.get("schema") or {}
    a_schema = after.get("schema") or {}
    removed_fields = sorted(set(b_schema) - set(a_schema))
    added_fields = sorted(set(a_schema) - set(b_schema))
    type_changes = {
        k: {"before": b_schema[k], "after": a_schema[k]}
        for k in sorted(set(b_schema) & set(a_schema))
        if b_schema[k] != a_schema[k]
    }
    b_domains = before.get("domains") or {}
    a_domains = after.get("domains") or {}
    domain_changes = {
        k: {"before": b_domains.get(k), "after": a_domains.get(k)}
        for k in sorted(set(b_domains) | set(a_domains))
        if b_domains.get(k) != a_domains.get(k)
    }

    if removed_fields:
        add_anomaly(
            "SCHEMA_FIELDS_REMOVED", "WARN", "schema_drift.removed_fields", [], removed_fields,
            f"Output dropped expected fields: {removed_fields}.", 15,
            "Verify field map / export schema preservation.",
        )
    if added_fields and not allow_schema_additions:
        add_anomaly(
            "SCHEMA_FIELDS_ADDED", "WARN", "schema_drift.added_fields", [], added_fields,
            f"Output introduced unexpected fields: {added_fields}.", 10,
            "Remove unintended temporary or join-prefix fields before export.",
        )
    if type_changes:
        add_anomaly(
            "SCHEMA_TYPE_DRIFT", "FAIL", "schema_drift.type_changes", {}, type_changes,
            f"Field data types changed unexpectedly: {type_changes}.", 25,
            "Fix field casting so downstream symbology, queries, and joins stay compatible.",
        )
    if domain_changes:
        add_anomaly(
            "DOMAIN_DRIFT", "WARN", "schema_drift.domain_changes", {}, domain_changes,
            f"Coded-value/range domains changed: {domain_changes}.", 10,
            "Confirm domain assignments remain intact in target geodatabase/GeoPackage.",
        )

    has_fail = any(a["severity"] == "FAIL" for a in anomalies)
    has_warn = any(a["severity"] == "WARN" for a in anomalies)
    verdict = "FAIL" if has_fail else ("WARN" if has_warn else "PASS")

    return {
        "schema_version": "1.0",
        "kind": "gis_post_run_validation",
        "evidence_tier": evidence_tier,
        "verdict": verdict,
        "confidence_score": int(score),
        "checks": {
            "count_delta": {
                "before": b_cnt,
                "after": a_cnt,
                "delta": count_delta,
                "ratio": round(count_ratio, 6) if math.isfinite(count_ratio) else None,
                "operation_mode": operation_mode,
            },
            "spatial_crs": {
                "crs_before": before.get("crs"),
                "crs_after": after.get("crs"),
                "crs_match": crs_match,
                "units_before": before.get("units"),
                "units_after": after.get("units"),
                "unit_consistency": unit_match,
                "bbox_overlap": overlap,
            },
            "attribute_integrity": {
                "null_rate_delta": null_deltas,
                "id_uniqueness_before": b_uniq,
                "id_uniqueness_after": a_uniq,
                "id_uniqueness_delta": uniq_delta,
            },
            "geometry_topology": {
                "invalid_before": b_inv,
                "invalid_after": a_inv,
                "invalid_geometry_delta": inv_delta,
                "empty_geometry_count": a_empty,
                "sliver_ratio": a_sliver,
            },
            "schema_drift": {
                "removed_fields": removed_fields,
                "added_fields": added_fields,
                "type_changes": type_changes,
                "domain_changes": domain_changes,
            },
        },
        "anomalies": anomalies,
        "next_actions": next_actions,
    }


def _load_input_summary(path: Path, id_field: str | None = None) -> tuple[dict[str, Any], str]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    digest = _sha256_file(path)
    if raw.get("type") == "FeatureCollection":
        return summarize_geojson(raw, id_field=id_field), digest
    if "feature_count" in raw:
        return raw, digest
    raise ValueError(f"Unsupported input JSON in {path} (expected GeoJSON FeatureCollection or layer summary JSON)")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", type=Path, required=True, help="Before/input GeoJSON or summary JSON")
    parser.add_argument("--after", type=Path, required=True, help="After/output GeoJSON or summary JSON")
    parser.add_argument("--id-field", type=str, default=None)
    parser.add_argument("--operation-mode", choices=("preserve_count", "transform", "filter", "aggregate"), default="preserve_count")
    parser.add_argument("--expected-crs", type=str, default=None)
    parser.add_argument("--expected-units", type=str, default=None)
    parser.add_argument("--evidence-tier", default="T3_OUTPUT_READBACK")
    args = parser.parse_args(argv)
    try:
        before_sum, before_sha = _load_input_summary(args.before, id_field=args.id_field)
        after_sum, after_sha = _load_input_summary(args.after, id_field=args.id_field)
        report = validate_post_run(
            before_sum,
            after_sum,
            operation_mode=args.operation_mode,
            expected_crs=args.expected_crs,
            expected_units=args.expected_units,
            evidence_tier=args.evidence_tier,
        )
        report["inputs"] = {
            "before_path": str(args.before),
            "before_sha256": before_sha,
            "after_path": str(args.after),
            "after_sha256": after_sha,
        }
    except Exception as exc:
        print(json.dumps({"verdict": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["verdict"] != "FAIL" else 1


if __name__ == "__main__":
    raise SystemExit(main())
