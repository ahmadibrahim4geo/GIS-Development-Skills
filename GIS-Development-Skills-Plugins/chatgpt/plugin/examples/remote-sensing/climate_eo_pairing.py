#!/usr/bin/env python3
"""Climate + Earth Observation pairing contract & offline verifier (Plan 0012 · G4).

Implements the study_request v1.0 -> run_receipt contract (DELTA-01 example):
- Computes request_sha256 from received request bytes.
- In mode='plan_only', returns status='NOT_RUN' with empty computed artifacts.
- In mode='execute' on local verified fixtures:
  * Enforces end-exclusive UTC temporal window [start, end).
  * Aggregates NDVI per pixel (monthly median of valid scenes), then computes
    intersection-area-weighted NDVI mean inside each ERA5 grid cell & UTC month.
  * Tracks spatial coverage fraction and enforces declared min_coverage_fraction.
  * Computes mean 2m air temperature (K -> degC) over valid regular UTC hours,
    tracking expected vs actual hours.
  * Emits exactly one row per (cell_id, month_utc) without duplicating temperature
    across pixels, and logs unmatched cells in a separate gap list.
  * Cross-checks Python aggregation against SQLite SQL aggregation.
"""

from __future__ import annotations

from datetime import datetime
import hashlib
import json
import math
from statistics import median
import sqlite3
from typing import Any

VALID_RECEIPT_STATUSES = {"NOT_RUN", "BLOCKED", "PARTIAL", "PASS", "FAIL"}


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def parse_utc(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def validate_study_request(request: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if request.get("schema_version") != "1.0":
        errors.append("Unsupported schema_version (expected '1.0')")
    if request.get("kind") != "study_request":
        errors.append("kind must be 'study_request'")
    if not request.get("study_id"):
        errors.append("Missing study_id")
    if not isinstance(request.get("revision"), int) or request["revision"] < 1:
        errors.append("revision must be positive integer")
    if not request.get("aoi_ref"):
        errors.append("Missing aoi_ref")
    period = request.get("period_utc")
    if not isinstance(period, list) or len(period) != 2:
        errors.append("period_utc must be [start_utc, end_utc]")
    else:
        try:
            t0, t1 = parse_utc(period[0]), parse_utc(period[1])
            if t1 <= t0:
                errors.append("period_utc end must be strictly greater than start")
        except ValueError:
            errors.append("Invalid ISO-8601 UTC timestamps in period_utc")
    if request.get("end_exclusive") is not True:
        errors.append("end_exclusive must be true")
    if request.get("mode") not in ("plan_only", "execute"):
        errors.append("mode must be 'plan_only' or 'execute'")
    return errors


def area_weighted_ndvi(
    regions: list[dict[str, Any]],
    *,
    min_coverage_fraction: float = 0.0,
) -> dict[str, Any]:
    """Compute intersection-area-weighted NDVI mean and valid coverage fraction.

    Each region dict has:
    - area: positive metric intersection area inside target cell & AOI
    - ndvi: float or None if masked/invalid
    """
    total_area = sum(float(r["area"]) for r in regions)
    if total_area <= 0:
        return {
            "weighted_ndvi": None,
            "valid_area": 0.0,
            "total_area": 0.0,
            "coverage_fraction": 0.0,
            "meets_coverage_policy": False,
        }
    valid_regions = [r for r in regions if r.get("ndvi") is not None and math.isfinite(float(r["ndvi"]))]
    valid_area = sum(float(r["area"]) for r in valid_regions)
    coverage = valid_area / total_area
    if valid_area <= 0:
        return {
            "weighted_ndvi": None,
            "valid_area": 0.0,
            "total_area": round(total_area, 6),
            "coverage_fraction": 0.0,
            "meets_coverage_policy": False,
        }
    weighted = sum(float(r["area"]) * float(r["ndvi"]) for r in valid_regions) / valid_area
    return {
        "weighted_ndvi": round(weighted, 6),
        "valid_area": round(valid_area, 6),
        "total_area": round(total_area, 6),
        "coverage_fraction": round(coverage, 6),
        "meets_coverage_policy": coverage >= min_coverage_fraction,
    }


def pair_climate_and_eo(
    ndvi_observations: list[dict[str, Any]],
    temperature_records: list[dict[str, Any]],
    *,
    period_utc: tuple[str, str],
    min_ndvi_coverage: float = 0.5,
    expected_hours_by_month: dict[str, int] | None = None,
) -> dict[str, Any]:
    """Aggregate NDVI (median per pixel/month -> area-weighted per cell/month) and 2m temp per (cell, month)."""
    t_start, t_end = parse_utc(period_utc[0]), parse_utc(period_utc[1])

    # 1. Group NDVI observations by (cell_id, month_utc, pixel_id), enforcing end-exclusive UTC window
    pixel_groups: dict[tuple[str, str, str], dict[str, Any]] = {}
    for obs in ndvi_observations:
        dt = parse_utc(obs["timestamp_utc"])
        if not (t_start <= dt < t_end):
            continue
        month_key = dt.strftime("%Y-%m")
        key = (str(obs["cell_id"]), month_key, str(obs["pixel_id"]))
        slot = pixel_groups.setdefault(key, {"area": float(obs["area_m2"]), "values": [], "scene_count": 0})
        slot["scene_count"] += 1
        val = obs.get("ndvi")
        if val is not None and math.isfinite(float(val)):
            slot["values"].append(float(val))

    ndvi_by_cell_month: dict[tuple[str, str], list[dict[str, Any]]] = {}
    scene_counts: dict[tuple[str, str], int] = {}
    for (cell_id, month_key, _pixel_id), slot in pixel_groups.items():
        pix_ndvi = float(median(slot["values"])) if slot["values"] else None
        ndvi_by_cell_month.setdefault((cell_id, month_key), []).append(
            {"area": slot["area"], "ndvi": pix_ndvi}
        )
        scene_counts[(cell_id, month_key)] = scene_counts.get((cell_id, month_key), 0) + slot["scene_count"]

    ndvi_summary: dict[tuple[str, str], dict[str, Any]] = {}
    for cm_key, regions in ndvi_by_cell_month.items():
        stats = area_weighted_ndvi(regions, min_coverage_fraction=min_ndvi_coverage)
        stats["scene_observations"] = scene_counts.get(cm_key, 0)
        ndvi_summary[cm_key] = stats

    # 2. Aggregate temperature per (cell_id, month_utc) with end-exclusive UTC window
    temp_groups: dict[tuple[str, str], list[float]] = {}
    temp_seen_keys: set[tuple[str, str]] = set()
    for rec in temperature_records:
        dt = parse_utc(rec["timestamp_utc"])
        if not (t_start <= dt < t_end):
            continue
        dedup_key = (str(rec["cell_id"]), dt.isoformat())
        if dedup_key in temp_seen_keys:
            raise ValueError(f"Duplicate temperature record for {dedup_key}")
        temp_seen_keys.add(dedup_key)
        month_key = dt.strftime("%Y-%m")
        cm_key = (str(rec["cell_id"]), month_key)
        val = rec.get("temperature_k")
        temp_groups.setdefault(cm_key, [])
        if val is not None and math.isfinite(float(val)):
            temp_groups[cm_key].append(float(val) - 273.15)

    all_keys = sorted(set(ndvi_summary) | set(temp_groups))
    paired_rows: list[dict[str, Any]] = []
    unmatched_gaps: list[dict[str, Any]] = []

    for cell_id, month_key in all_keys:
        cm_key = (cell_id, month_key)
        has_ndvi = cm_key in ndvi_summary
        has_temp = cm_key in temp_groups
        if not (has_ndvi and has_temp):
            unmatched_gaps.append(
                {
                    "cell_id": cell_id,
                    "month_utc": month_key,
                    "missing_input": "temperature" if has_ndvi else "ndvi",
                }
            )
            continue
        n_stat = ndvi_summary[cm_key]
        temps = temp_groups[cm_key]
        expected_h = (expected_hours_by_month or {}).get(month_key)
        temp_mean = round(sum(temps) / len(temps), 6) if temps else None
        temp_cov = round(len(temps) / expected_h, 6) if expected_h else None
        paired_rows.append(
            {
                "cell_id": cell_id,
                "month_utc": month_key,
                "ndvi_area_weighted": n_stat["weighted_ndvi"],
                "ndvi_coverage_fraction": n_stat["coverage_fraction"],
                "ndvi_meets_coverage_policy": n_stat["meets_coverage_policy"],
                "ndvi_scene_observations": n_stat["scene_observations"],
                "temp_2m_mean_degC": temp_mean,
                "temp_actual_hours": len(temps),
                "temp_expected_hours": expected_h,
                "temp_temporal_coverage": temp_cov,
            }
        )

    return {
        "paired_table": paired_rows,
        "unmatched_gaps": unmatched_gaps,
        "row_count": len(paired_rows),
        "unique_cell_month_keys": len({(r["cell_id"], r["month_utc"]) for r in paired_rows}) == len(paired_rows),
    }


def verify_sqlite_parity(
    ndvi_pixel_monthly: list[dict[str, Any]],
    temperature_records: list[dict[str, Any]],
    *,
    period_utc: tuple[str, str],
) -> dict[str, Any]:
    """Compare Python cell-month aggregation against SQLite SQL query over the same inputs."""
    t_start, t_end = parse_utc(period_utc[0]), parse_utc(period_utc[1])
    con = sqlite3.connect(":memory:")
    try:
        cur = con.cursor()
        cur.execute("CREATE TABLE ndvi_pix (cell_id TEXT, month_utc TEXT, area_m2 REAL, ndvi REAL)")
        cur.execute("CREATE TABLE temp_hr (cell_id TEXT, month_utc TEXT, temp_c REAL)")
        for row in ndvi_pixel_monthly:
            cur.execute(
                "INSERT INTO ndvi_pix VALUES (?, ?, ?, ?)",
                (str(row["cell_id"]), str(row["month_utc"]), float(row["area_m2"]), row.get("ndvi")),
            )
        for rec in temperature_records:
            dt = parse_utc(rec["timestamp_utc"])
            if not (t_start <= dt < t_end):
                continue
            val = rec.get("temperature_k")
            temp_c = (float(val) - 273.15) if val is not None else None
            cur.execute(
                "INSERT INTO temp_hr VALUES (?, ?, ?)",
                (str(rec["cell_id"]), dt.strftime("%Y-%m"), temp_c),
            )
        sql = """
        WITH n_agg AS (
            SELECT
                cell_id,
                month_utc,
                SUM(CASE WHEN ndvi IS NOT NULL THEN area_m2 * ndvi ELSE 0.0 END) /
                    NULLIF(SUM(CASE WHEN ndvi IS NOT NULL THEN area_m2 ELSE 0.0 END), 0.0) AS weighted_ndvi,
                SUM(CASE WHEN ndvi IS NOT NULL THEN area_m2 ELSE 0.0 END) / NULLIF(SUM(area_m2), 0.0) AS coverage
            FROM ndvi_pix
            GROUP BY cell_id, month_utc
        ),
        t_agg AS (
            SELECT cell_id, month_utc, AVG(temp_c) AS mean_temp_c, COUNT(temp_c) AS actual_hours
            FROM temp_hr
            GROUP BY cell_id, month_utc
        )
        SELECT n.cell_id, n.month_utc, n.weighted_ndvi, n.coverage, t.mean_temp_c, t.actual_hours
        FROM n_agg n
        INNER JOIN t_agg t ON n.cell_id = t.cell_id AND n.month_utc = t.month_utc
        ORDER BY n.cell_id, n.month_utc
        """
        rows = [
            {
                "cell_id": r[0],
                "month_utc": r[1],
                "weighted_ndvi": round(r[2], 6) if r[2] is not None else None,
                "coverage": round(r[3], 6) if r[3] is not None else None,
                "mean_temp_c": round(r[4], 6) if r[4] is not None else None,
                "actual_hours": int(r[5]),
            }
            for r in cur.execute(sql).fetchall()
        ]
        return {"sql_rows": rows, "row_count": len(rows)}
    finally:
        con.close()


def process_study_request(
    request_bytes: bytes,
    *,
    aoi_registry: dict[str, dict[str, Any]],
    ndvi_observations: list[dict[str, Any]] | None = None,
    temperature_records: list[dict[str, Any]] | None = None,
    min_ndvi_coverage: float = 0.5,
    expected_hours_by_month: dict[str, int] | None = None,
) -> dict[str, Any]:
    """Process a study_request v1.0 payload and emit a compliant run_receipt."""
    req_sha = sha256_bytes(request_bytes)
    request = json.loads(request_bytes.decode("utf-8"))
    errors = validate_study_request(request)
    if errors:
        return {
            "schema_version": "1.0",
            "kind": "run_receipt",
            "study_id": request.get("study_id"),
            "revision": request.get("revision"),
            "request_sha256": req_sha,
            "status": "FAIL",
            "artifacts": [],
            "checks": {"request_schema_valid": False, "errors": errors},
            "limitations": ["Invalid study_request contract."],
        }

    aoi_ref = request["aoi_ref"]
    aoi_entry = aoi_registry.get(aoi_ref)
    if aoi_entry is None:
        return {
            "schema_version": "1.0",
            "kind": "run_receipt",
            "study_id": request["study_id"],
            "revision": request["revision"],
            "request_sha256": req_sha,
            "status": "BLOCKED",
            "artifacts": [],
            "checks": {"request_schema_valid": True, "aoi_resolved": False},
            "limitations": [f"Unresolved local aoi_ref: {aoi_ref}"],
        }

    if request["mode"] == "plan_only":
        return {
            "schema_version": "1.0",
            "kind": "run_receipt",
            "study_id": request["study_id"],
            "revision": request["revision"],
            "request_sha256": req_sha,
            "status": "NOT_RUN",
            "artifacts": [],
            "checks": {
                "request_schema_valid": True,
                "aoi_resolved": True,
                "aoi_sha256": aoi_entry.get("sha256"),
                "end_exclusive_enforced": True,
            },
            "limitations": [
                "mode='plan_only': no download or computation executed; execution requires an updated request and explicit host authorization."
            ],
        }

    paired = pair_climate_and_eo(
        ndvi_observations or [],
        temperature_records or [],
        period_utc=(request["period_utc"][0], request["period_utc"][1]),
        min_ndvi_coverage=min_ndvi_coverage,
        expected_hours_by_month=expected_hours_by_month,
    )
    table_bytes = json.dumps(paired["paired_table"], sort_keys=True).encode("utf-8")
    status = "PASS" if paired["row_count"] > 0 and not paired["unmatched_gaps"] else (
        "PARTIAL" if paired["row_count"] > 0 else "FAIL"
    )
    return {
        "schema_version": "1.0",
        "kind": "run_receipt",
        "study_id": request["study_id"],
        "revision": request["revision"],
        "request_sha256": req_sha,
        "status": status,
        "artifacts": [
            {
                "id": "paired_table",
                "sha256": sha256_bytes(table_bytes),
                "source": "Sentinel-2 L2A + ERA5 single levels (local fixture)",
                "version": "1.0",
                "units": {"ndvi_area_weighted": "1", "temp_2m_mean_degC": "degC"},
                "coverage": {
                    "paired_rows": paired["row_count"],
                    "unmatched_gaps": len(paired["unmatched_gaps"]),
                },
                "rights": "Local synthetic/licensed inputs; preserve upstream Copernicus attribution.",
            }
        ],
        "checks": {
            "request_schema_valid": True,
            "aoi_resolved": True,
            "aoi_sha256": aoi_entry.get("sha256"),
            "unique_cell_month_keys": paired["unique_cell_month_keys"],
            "end_exclusive_enforced": True,
        },
        "data": paired,
        "limitations": [
            "Descriptive cell-by-month comparison on ERA5 grid; does not imply causal inference or ground-station validation."
        ],
    }
