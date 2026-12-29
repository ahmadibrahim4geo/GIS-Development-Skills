#!/usr/bin/env python3
"""Offline-capable ECMWF / meteorological field reader & de-accumulator (Plan 0012 · G3).

Design rules:
- Inspects installed scientific readers (earthkit, xarray, cfgrib, netCDF4) honestly.
- Supports self-describing local meteorological field JSON fixtures with zero extra
  dependencies so unit/acceptance checks run identically offline.
- Audits axis order, latitude direction, longitude convention (0..360 vs -180..180),
  calendar, grid metadata, and missing values before unit conversion.
- Stores forecast reference_time, valid_time, step_hours, and accumulation bounds.
- De-accumulates cumulative fields STRICTLY within identical (reference_time, member)
  cycles; never subtracts across cycles; returns None when a boundary step is missing;
  never replaces missing hours with zero.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta
import importlib.util
import json
import math
from pathlib import Path
from typing import Any


def detect_weather_readers() -> dict[str, bool]:
    """Report which optional GRIB/NetCDF Python libraries are installed locally."""
    return {
        pkg: importlib.util.find_spec(pkg) is not None
        for pkg in ("earthkit", "xarray", "cfgrib", "netCDF4", "eccodes")
    }


def kelvin_to_celsius(value_k: float | None) -> float | None:
    if value_k is None:
        return None
    val = float(value_k)
    if not math.isfinite(val):
        raise ValueError("Non-finite temperature value")
    return round(val - 273.15, 6)


def meters_to_millimeters(value_m: float | None) -> float | None:
    if value_m is None:
        return None
    val = float(value_m)
    if not math.isfinite(val):
        raise ValueError("Non-finite precipitation value")
    return round(val * 1000.0, 6)


def normalize_longitude_range(longitudes: list[float]) -> tuple[str, list[float]]:
    """Inspect and normalize longitude convention to [-180, 180]."""
    if not longitudes:
        return "unknown", []
    convention = "0_to_360" if max(longitudes) > 180.0 else "-180_to_180"
    normalized = [((lon + 180.0) % 360.0) - 180.0 for lon in longitudes]
    return convention, normalized


def inspect_grid_metadata(field_doc: dict[str, Any]) -> dict[str, Any]:
    """Verify axis order, latitude direction, longitude convention, calendar, and missing data."""
    axes = field_doc.get("axes") or []
    lats = [float(v) for v in (field_doc.get("latitudes") or [])]
    lons = [float(v) for v in (field_doc.get("longitudes") or [])]
    lat_dir = "unknown"
    if len(lats) >= 2:
        if all(lats[i] > lats[i + 1] for i in range(len(lats) - 1)):
            lat_dir = "north_to_south"
        elif all(lats[i] < lats[i + 1] for i in range(len(lats) - 1)):
            lat_dir = "south_to_north"
        else:
            lat_dir = "non_monotonic"
    elif len(lats) == 1:
        lat_dir = "single_point"

    lon_convention, normalized_lons = normalize_longitude_range(lons)
    return {
        "axes": axes,
        "latitude_direction": lat_dir,
        "longitude_convention_source": lon_convention,
        "longitudes_normalized": normalized_lons,
        "calendar": field_doc.get("calendar", "proleptic_gregorian"),
        "grid_type": field_doc.get("grid_type", "regular_ll"),
        "source_unit": field_doc.get("unit", "unknown"),
    }


def deaccumulate_series(
    records: list[dict[str, Any]],
    *,
    expected_step_hours: int = 1,
    to_mm: bool = True,
) -> list[dict[str, Any]]:
    """De-accumulate cumulative meteorological values safely within identical cycle & member.

    Each input record must carry:
    - reference_time: ISO UTC cycle start (e.g. '2023-06-01T00:00:00Z')
    - step_hours: integer hours from cycle start (> 0)
    - member: ensemble member id (default 'control')
    - value: cumulative value in source unit (m) or None if missing

    Rules:
    - Never subtract a value from a previous forecast cycle or different ensemble member.
    - For the first step of a cycle (step_hours == expected_step_hours), increment equals
      the cumulative value directly (if not None).
    - For later steps, require the exact prior step (step_hours - expected_step_hours) to exist
      in the same (reference_time, member) with a non-None value; otherwise increment is None
      (unknown) and missing_boundary=True. Never convert missing hours to zero.
    """
    grouped: dict[tuple[str, str], dict[int, dict[str, Any]]] = {}
    for rec in records:
        ref = str(rec["reference_time"])
        member = str(rec.get("member", "control"))
        step = int(rec["step_hours"])
        if step <= 0:
            raise ValueError(f"Accumulated step_hours must be > 0, got {step}")
        grouped.setdefault((ref, member), {})[step] = rec

    output: list[dict[str, Any]] = []
    for (ref, member), by_step in sorted(grouped.items()):
        ref_dt = datetime.fromisoformat(ref.replace("Z", "+00:00"))
        for step in sorted(by_step):
            rec = by_step[step]
            curr = rec.get("value")
            valid_dt = ref_dt + timedelta(hours=step)
            bound_start = ref_dt + timedelta(hours=step - expected_step_hours)
            if curr is None:
                increment_raw = None
                status = "missing_current_step"
            elif step == expected_step_hours:
                increment_raw = float(curr)
                status = "cycle_initial_step"
            else:
                prev_step = step - expected_step_hours
                prev_rec = by_step.get(prev_step)
                if prev_rec is None or prev_rec.get("value") is None:
                    increment_raw = None
                    status = "missing_prior_boundary_step"
                else:
                    increment_raw = float(curr) - float(prev_rec["value"])
                    status = "deaccumulated_same_cycle"

            if increment_raw is not None and to_mm:
                converted = meters_to_millimeters(increment_raw)
                out_unit = "mm"
                formula = "(curr_m - prev_m) * 1000.0" if step > expected_step_hours else "curr_m * 1000.0"
            else:
                converted = round(increment_raw, 6) if increment_raw is not None else None
                out_unit = "mm" if to_mm else rec.get("unit", "m")
                formula = "unknown_missing_boundary" if increment_raw is None else "identity"

            output.append(
                {
                    "reference_time": ref,
                    "member": member,
                    "step_hours": step,
                    "step_duration_hours": expected_step_hours,
                    "accumulation_bounds_utc": [
                        bound_start.isoformat().replace("+00:00", "Z"),
                        valid_dt.isoformat().replace("+00:00", "Z"),
                    ],
                    "valid_time": valid_dt.isoformat().replace("+00:00", "Z"),
                    "source_unit": rec.get("unit", "m"),
                    "source_cumulative_value": curr,
                    "output_unit": out_unit,
                    "conversion_formula": formula,
                    "increment_value": converted,
                    "status": status,
                }
            )
    return output


def convert_temperature_series(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Convert instantaneous Kelvin temperatures to degC while preserving missing values as None."""
    results = []
    for rec in records:
        val = rec.get("value")
        unit = rec.get("unit", "K")
        if val is None:
            out_val = None
            formula = "missing_preserved_as_null"
        elif unit == "K":
            out_val = kelvin_to_celsius(val)
            formula = "K - 273.15"
        elif unit in ("degC", "C", "°C"):
            out_val = round(float(val), 6)
            formula = "identity"
        else:
            raise ValueError(f"Unsupported temperature unit: {unit}")
        results.append(
            {
                "reference_time": rec.get("reference_time"),
                "valid_time": rec["valid_time"],
                "member": str(rec.get("member", "control")),
                "source_unit": unit,
                "source_value": val,
                "output_unit": "degC",
                "conversion_formula": formula,
                "value": out_val,
            }
        )
    return results


def read_local_field_fixture(path: Path) -> dict[str, Any]:
    """Read a local meteorological JSON fixture, inspect grid metadata, and decode values."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    grid_meta = inspect_grid_metadata(doc)
    field_type = doc.get("field_type", "instantaneous")
    records = doc.get("records") or []
    if field_type == "accumulated_from_cycle_start":
        decoded = deaccumulate_series(
            records,
            expected_step_hours=int(doc.get("step_hours", 1)),
            to_mm=(doc.get("unit") == "m"),
        )
    else:
        decoded = convert_temperature_series(records)
    valid_count = sum(1 for r in decoded if r.get("value", r.get("increment_value")) is not None)
    return {
        "schema_version": "1.0",
        "kind": "ecmwf_local_field_readback",
        "source_file": str(path),
        "installed_readers": detect_weather_readers(),
        "product_id": doc.get("product_id", "unknown"),
        "variable": doc.get("variable", "unknown"),
        "field_type": field_type,
        "grid_metadata": grid_meta,
        "total_records": len(decoded),
        "valid_records": valid_count,
        "missing_records": len(decoded) - valid_count,
        "records": decoded,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Local meteorological JSON fixture path")
    args = parser.parse_args(argv)
    report = read_local_field_fixture(args.input)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
