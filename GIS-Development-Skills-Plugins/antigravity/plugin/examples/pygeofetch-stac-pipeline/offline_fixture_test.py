#!/usr/bin/env python3
"""Offline T1 verifier for PyGeoFetch provider policy, scenes.geojson & PreflightGate (Plan 0012 · Phase 4)."""

from __future__ import annotations

import hashlib
import json
from typing import Any

OPEN_NO_ACCOUNT_PROVIDERS = frozenset({"planetary_computer", "element84", "aws_earth", "noaa_big_data"})
FREE_ACCOUNT_PROVIDERS = frozenset({
    "copernicus",
    "usgs",
    "nasa_earthdata",
    "alaska_satellite_facility",
    "opentopography",
    "jaxa_earth",
    "geoserver_generic",
})
COMMERCIAL_PROVIDERS = frozenset({"airbus_oneatlas", "maxar_gbdx", "planet"})
BLOCKED_PROVIDERS = frozenset({"esa_scihub", "google_earth_engine"})


def classify_provider(provider_id: str) -> str:
    pid = provider_id.strip().lower()
    if pid in BLOCKED_PROVIDERS:
        return "blocked_unavailable"
    if pid in OPEN_NO_ACCOUNT_PROVIDERS:
        return "open_no_account"
    if pid in FREE_ACCOUNT_PROVIDERS:
        return "free_account_required"
    if pid in COMMERCIAL_PROVIDERS:
        return "commercial_restricted"
    return "unknown_verify_before_use"


def evaluate_preflight_gate(
    scenes_geojson: dict[str, Any],
    *,
    max_cloud_cover: float = 20.0,
    allow_commercial: bool = False,
    max_estimated_mib: float = 250.0,
) -> dict[str, Any]:
    """Validate scenes.geojson before streaming COG pixels (Free-First + PreflightGate)."""
    if scenes_geojson.get("type") != "FeatureCollection":
        raise ValueError("scenes.geojson must be a GeoJSON FeatureCollection")

    approved: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    total_mib = 0.0

    for feat in scenes_geojson.get("features", []):
        props = feat.get("properties") or {}
        scene_id = str(props.get("id") or feat.get("id") or "unknown")
        provider = str(props.get("provider") or "")
        tier = classify_provider(provider)
        cloud = float(props.get("eo:cloud_cover", 100.0))
        est_mib = float(props.get("estimated_aoi_mib", 0.0))
        license_id = str(props.get("license") or "unknown")
        crs = props.get("proj:epsg") or props.get("crs")

        reasons = []
        if tier == "blocked_unavailable":
            reasons.append(f"provider '{provider}' is deprecated or unimplemented in PyGeoFetch")
        elif tier == "commercial_restricted" and not allow_commercial:
            reasons.append(f"commercial provider '{provider}' blocked under Free-First policy")
        elif tier == "unknown_verify_before_use":
            reasons.append(f"unclassified provider '{provider}'")
        if cloud > max_cloud_cover:
            reasons.append(f"cloud_cover {cloud}% exceeds {max_cloud_cover}%")
        if license_id == "unknown":
            reasons.append("missing upstream dataset license")

        if reasons:
            rejected.append({"scene_id": scene_id, "provider": provider, "tier": tier, "reasons": reasons})
            continue

        total_mib += est_mib
        approved.append({
            "scene_id": scene_id,
            "provider": provider,
            "tier": tier,
            "datetime_utc": props.get("datetime"),
            "cloud_cover_pct": cloud,
            "crs": f"EPSG:{crs}" if isinstance(crs, int) else str(crs or "unknown"),
            "license": license_id,
            "cog_stream_only": bool(props.get("cog_supported", True)),
            "estimated_aoi_mib": est_mib,
        })

    within_budget = total_mib <= max_estimated_mib
    gate_status = "PASS" if approved and within_budget else "BLOCKED"
    payload_sha = hashlib.sha256(
        json.dumps(scenes_geojson, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()

    return {
        "schema_version": "1.0",
        "kind": "pygeofetch_preflight_gate",
        "gate_status": gate_status,
        "free_first_enforced": not allow_commercial,
        "scenes_input_sha256": payload_sha,
        "approved_count": len(approved),
        "rejected_count": len(rejected),
        "estimated_total_aoi_mib": round(total_mib, 3),
        "max_estimated_mib": max_estimated_mib,
        "within_size_budget": within_budget,
        "approved_scenes": approved,
        "rejected_scenes": rejected,
        "live_streaming_executed": False,
    }


SAMPLE_SCENES = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "id": "S2A_36RUV_20230715",
            "geometry": {"type": "Polygon", "coordinates": [[[30.0, 30.0], [32.0, 30.0], [32.0, 31.5], [30.0, 31.5], [30.0, 30.0]]]},
            "properties": {
                "provider": "planetary_computer",
                "datetime": "2023-07-15T08:36:11Z",
                "eo:cloud_cover": 4.2,
                "proj:epsg": 32636,
                "license": "proprietary-open-copernicus-sentinel",
                "cog_supported": True,
                "estimated_aoi_mib": 18.5,
            },
        },
        {
            "type": "Feature",
            "id": "OLD_SCIHUB_SCENE",
            "geometry": None,
            "properties": {
                "provider": "esa_scihub",
                "datetime": "2023-07-10T08:30:00Z",
                "eo:cloud_cover": 2.0,
                "license": "Copernicus",
                "estimated_aoi_mib": 10.0,
            },
        },
        {
            "type": "Feature",
            "id": "COMMERCIAL_PLANET_SCENE",
            "geometry": None,
            "properties": {
                "provider": "planet",
                "datetime": "2023-07-14T09:00:00Z",
                "eo:cloud_cover": 1.0,
                "license": "Commercial",
                "estimated_aoi_mib": 12.0,
            },
        },
    ],
}


def main() -> int:
    result = evaluate_preflight_gate(SAMPLE_SCENES, max_cloud_cover=15.0, allow_commercial=False)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["gate_status"] == "PASS" and result["approved_count"] == 1 and result["rejected_count"] == 2 else 1


if __name__ == "__main__":
    raise SystemExit(main())
