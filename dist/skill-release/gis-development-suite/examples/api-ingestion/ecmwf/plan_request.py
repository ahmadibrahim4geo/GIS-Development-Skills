#!/usr/bin/env python3
"""Offline ECMWF / CDS weather request planner & size estimator (Plan 0012 · G3).

Validates product, variables, level, dates, and API bounding-box ordering
([north, west, south, east] for CDS/ECMWF) and estimates uncompressed raw byte
volume without issuing network requests or requiring API credentials.
"""

from __future__ import annotations

import argparse
from datetime import date, timedelta
import json
import math
from pathlib import Path
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
WEATHER_PRODUCTS_PATH = ROOT / "references" / "weather-products.json"


def load_weather_products(path: Path = WEATHER_PRODUCTS_PATH) -> dict[str, dict[str, Any]]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {p["product_id"]: p for p in data["products"]}


def _parse_iso_date(text: str) -> date:
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise ValueError(f"Invalid ISO date: {text}") from exc


def plan_cds_request(
    *,
    product_id: str,
    variables: list[str],
    start_date: str,
    end_date: str,
    area_nwse: list[float],
    hours: list[str] | None = None,
    pressure_levels: list[int] | None = None,
    ensemble_members: int = 1,
    bytes_per_value: int = 4,
    data_format: str = "netcdf",
    products_path: Path = WEATHER_PRODUCTS_PATH,
) -> dict[str, Any]:
    """Validate and preview an ECMWF/CDS request strictly offline (no download)."""
    products = load_weather_products(products_path)
    if product_id not in products:
        raise ValueError(f"Unknown weather product_id: {product_id}")
    product = products[product_id]

    if not variables:
        raise ValueError("At least one variable is required")
    known_vars = product.get("variables", {})
    unknown_vars = [v for v in variables if v not in known_vars]
    if unknown_vars:
        raise ValueError(f"Unknown variables for {product_id}: {unknown_vars}")

    d0 = _parse_iso_date(start_date)
    d1 = _parse_iso_date(end_date)
    if d1 < d0:
        raise ValueError("end_date must be >= start_date")

    if len(area_nwse) != 4 or not all(isinstance(v, (int, float)) and math.isfinite(v) for v in area_nwse):
        raise ValueError("area_nwse must be [north, west, south, east] finite numbers")
    north, west, south, east = [float(v) for v in area_nwse]
    if not (-90.0 <= south < north <= 90.0):
        raise ValueError(f"Invalid latitude bounds in [N,W,S,E]: north={north}, south={south}")
    if not (-180.0 <= west < east <= 180.0):
        raise ValueError(f"Invalid longitude bounds in [N,W,S,E]: west={west}, east={east}")

    if ensemble_members < 1:
        raise ValueError("ensemble_members must be >= 1")
    if bytes_per_value not in (2, 4, 8):
        raise ValueError("bytes_per_value must be 2, 4, or 8")

    day_count = (d1 - d0).days + 1
    dates = [(d0 + timedelta(days=i)).isoformat() for i in range(day_count)]
    step_h = int(product.get("temporal_step_hours", 1))
    selected_hours = hours or [f"{h:02d}:00" for h in range(0, 24, step_h)]
    for h in selected_hours:
        parts = h.split(":")
        if len(parts) != 2 or not (0 <= int(parts[0]) <= 23 and 0 <= int(parts[1]) <= 59):
            raise ValueError(f"Invalid UTC hour specification: {h}")

    res = float(product.get("spatial_resolution_deg", 0.25))
    n_lat = int(math.floor((north - south) / res)) + 1
    n_lon = int(math.floor((east - west) / res)) + 1
    n_levels = len(pressure_levels) if pressure_levels else 1
    n_times = day_count * len(selected_hours)
    n_cells = n_lat * n_lon
    total_values = n_cells * n_times * len(variables) * n_levels * ensemble_members
    est_raw_bytes = total_values * bytes_per_value

    return {
        "schema_version": "1.0",
        "kind": "ecmwf_request_preview",
        "mode": "plan_only",
        "network_called": False,
        "download_executed": False,
        "product_id": product_id,
        "service_id": product["service_id"],
        "product_class": product["product_class"],
        "request_payload": {
            "product_type": ["reanalysis"] if "reanalysis" in product_id else ["forecast"],
            "variable": list(variables),
            "date": dates if len(dates) <= 7 else [dates[0], "...", dates[-1]],
            "day_count": day_count,
            "time": selected_hours,
            "pressure_level": pressure_levels or [],
            "area": [north, west, south, east],
            "area_order": "north,west,south,east",
            "data_format": data_format,
        },
        "grid_estimate": {
            "resolution_deg": res,
            "n_lat": n_lat,
            "n_lon": n_lon,
            "cells_per_slice": n_cells,
            "time_steps": n_times,
            "variables": len(variables),
            "levels": n_levels,
            "ensemble_members": ensemble_members,
            "total_values": total_values,
            "bytes_per_value": bytes_per_value,
            "estimated_uncompressed_bytes": est_raw_bytes,
            "estimated_uncompressed_mib": round(est_raw_bytes / (1024.0 * 1024.0), 4),
            "size_estimate_disclaimer": (
                "Local uncompressed array estimate only; actual server-compressed GRIB/NetCDF transfer "
                "size, queue limits, and entitlement checks are verified solely by the remote server."
            ),
        },
        "variable_metadata": {v: known_vars[v] for v in variables},
        "requirements": {
            "credentials_required": product["service_id"] in ("copernicus-cds", "copernicus-ads"),
            "license_note": product["license_note"],
            "accumulation_rule": product["accumulation_rule"],
            "live_server_check": "NOT RUN",
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--product", default="reanalysis-era5-single-levels")
    parser.add_argument("--variable", action="append", required=True)
    parser.add_argument("--start-date", required=True)
    parser.add_argument("--end-date", required=True)
    parser.add_argument("--area", nargs=4, type=float, metavar=("NORTH", "WEST", "SOUTH", "EAST"), required=True)
    parser.add_argument("--data-format", default="netcdf")
    args = parser.parse_args(argv)
    try:
        preview = plan_cds_request(
            product_id=args.product,
            variables=args.variable,
            start_date=args.start_date,
            end_date=args.end_date,
            area_nwse=args.area,
            data_format=args.data_format,
        )
    except Exception as exc:
        print(json.dumps({"status": "ERROR", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(preview, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
