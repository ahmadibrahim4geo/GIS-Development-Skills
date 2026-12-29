#!/usr/bin/env python3
"""Inspect capability and host runtime gaps without freezing non-blocking work (P07).

Separates covered capabilities, host-dependent capabilities (providing safe T0/T1
authoring paths and OSS fallbacks without claiming native T2-T4 passes), and
true capability/OS gaps requiring an explicit SKILL_GAP record.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if not __package__ and str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

if __package__:
    from . import discover_engines
    from . import toolchain_discovery
else:
    from scripts import discover_engines
    from scripts import toolchain_discovery

CAP_MAP_PATH = ROOT / "references" / "capability-map.json"
TAXONOMY_PATH = ROOT / "references" / "engine-capability-taxonomy.json"

PREFIX_OWNERS = (
    ("crs.", "coordinate-reference-systems"),
    ("geodesy.", "coordinate-reference-systems"),
    ("io.kml", "kml-kmz-engineering"),
    ("export.kml", "kml-kmz-engineering"),
    ("io.pointcloud", "terrain-hydrology-lidar"),
    ("terrain.", "terrain-hydrology-lidar"),
    ("hydrology.", "terrain-hydrology-lidar"),
    ("io.", "geospatial-data-processing"),
    ("vector.", "geospatial-data-processing"),
    ("geometry.", "geospatial-data-processing"),
    ("topology.", "geospatial-data-processing"),
    ("raster.", "geospatial-data-processing"),
    ("rs.", "remote-sensing-pipelines"),
    ("eo.", "remote-sensing-pipelines"),
    ("render.2d", "geospatial-web-mapping"),
    ("render.3d", "geospatial-web-mapping"),
    ("render.globe", "geospatial-web-mapping"),
    ("render.", "gis-cartography-symbology"),
    ("cartography.", "gis-cartography-symbology"),
    ("cad.", "gis-desktop-application-development"),
    ("bim.", "gis-desktop-application-development"),
    ("city.", "geospatial-engine-selection"),
    ("ui.", "gis-desktop-application-development"),
    ("db.", "spatial-databases"),
    ("service.", "geospatial-api-integration"),
    ("routing.", "geospatial-api-integration"),
    ("network.", "geospatial-data-processing"),
    ("plugin.", "qgis-plugin-development"),
    ("offline.", "geospatial-data-processing"),
    ("runtime.", "geospatial-data-processing"),
    ("packaging.", "gis-desktop-e2e-testing"),
    ("deploy.", "gis-desktop-e2e-testing"),
    ("sdk.", "gis-code-discovery"),
    ("simulation.", "geospatial-engine-selection"),
)


def _load_taxonomy_caps() -> set[str]:
    doc = json.loads(TAXONOMY_PATH.read_text(encoding="utf-8"))
    out: set[str] = set()
    for dom in doc.get("domains", {}).values():
        caps = dom.get("capabilities", [])
        out.update(caps if isinstance(caps, list) else caps.keys())
    return out


def _resolve_taxonomy_fallback(cid: str, taxonomy_caps: set[str]) -> dict[str, Any] | None:
    if cid not in taxonomy_caps:
        return None
    owner = next((sk for pref, sk in PREFIX_OWNERS if cid.startswith(pref)), "gis-development")
    return {
        "owner_skill": owner,
        "support_status": "FULL",
        "offline_authoring_tier": "T1",
        "native_precondition": None,
        "fallback_alternatives": ["open-source catalog candidates"],
        "non_blocking_work": f"Author and test '{cid}' implementation against offline fixtures via {owner}.",
    }


def _detect_host_capabilities(target_os_list: list[str], host_os: str, offline_only: bool, query: str) -> list[str]:
    low = query.casefold()
    detected: list[str] = []
    if "macos" in target_os_list or "macos" in low or "dmg" in low:
        detected.append("deploy.macos.bundle")
    if "linux" in target_os_list or "appimage" in low or "flatpak" in low:
        detected.append("deploy.linux.package")
    if "windows" in target_os_list or "msi" in low or "exe" in low or "windows" in low:
        detected.append("deploy.windows.clean-machine")
    if any(k in low for k in ("arcgis pro", "arcpy", ".pyt", "arcmap")):
        detected.append("host.arcgis_pro")
    if "qgis" in low or "pyqgis" in low:
        detected.append("host.qgis_desktop")
    if "global mapper" in low or ".gms" in low:
        detected.append("host.global_mapper")
    if any(k in low for k in ("ios", "xcode", "swift")):
        detected.append("mobile.ios")
    if "cityengine" in low or "cga" in low:
        detected.append("city.building.procedural")
    if any(k in low for k in ("lidar", "las", "laz", "copc", "point cloud", "potree", "cloudcompare")):
        detected.extend(["io.pointcloud.laz", "render.3d.pointcloud"])
    if offline_only and any(k in low for k in ("api", "online", "live tile", "remote service", "basemap service")):
        detected.append("service.external_live_api")
    return sorted(set(detected))


def check_gaps(
    *,
    query: str = "",
    capabilities: list[str] | None = None,
    target_os: list[str] | None = None,
    host_os: str | None = None,
    installed_hosts: set[str] | None = None,
    offline_only: bool = False,
    project_dir: Path | None = None,
) -> dict[str, Any]:
    """Classify covered vs host-gated vs unsupported capabilities for a request."""
    cap_doc = json.loads(CAP_MAP_PATH.read_text(encoding="utf-8"))
    cap_map: dict[str, dict[str, Any]] = cap_doc["capabilities"]
    taxonomy_caps = _load_taxonomy_caps()

    norm_host_os = (host_os or ("windows" if sys.platform.startswith("win") else ("macos" if sys.platform == "darwin" else "linux"))).casefold()
    norm_targets = [x.casefold() for x in (target_os or []) if x.strip()]
    installed = {x.casefold() for x in (installed_hosts or set())}

    inferred = discover_engines.extract_bilingual_capabilities(query) if query.strip() else []
    extra = _detect_host_capabilities(norm_targets, norm_host_os, offline_only, query)
    requested = sorted({*(capabilities or []), *inferred, *extra})

    covered: list[dict[str, Any]] = []
    partial_or_blocked: list[dict[str, Any]] = []
    unknown_gaps: list[dict[str, Any]] = []
    non_blocking_actions: list[str] = []
    blocked_claims: list[str] = []

    for cid in requested:
        info = cap_map.get(cid) or _resolve_taxonomy_fallback(cid, taxonomy_caps)
        if info is None:
            unknown_gaps.append({
                "capability": cid,
                "blocker_class": "unmapped_capability",
                "reason": f"Capability '{cid}' is not mapped in capability-map.json; verify catalog or file ADR/SKILL_GAP.",
            })
            continue

        precond = info.get("native_precondition")
        entry = {
            "capability": cid,
            "owner_skill": info["owner_skill"],
            "offline_authoring_tier": info["offline_authoring_tier"],
            "fallback_alternatives": info.get("fallback_alternatives", []),
            "non_blocking_work": info.get("non_blocking_work"),
        }

        host_missing = False
        reason = None
        if cid == "deploy.macos.bundle" and norm_host_os != "macos":
            host_missing = True
            reason = f"macOS packaging requires macOS host + Xcode codesign (current host OS: {norm_host_os})."
        elif cid == "deploy.linux.package" and norm_host_os != "linux":
            host_missing = True
            reason = f"Native Linux package verification requires Linux runner (current host OS: {norm_host_os})."
        elif cid == "mobile.ios" and norm_host_os != "macos":
            host_missing = True
            reason = f"iOS Simulator/Xcode build requires macOS host (current host OS: {norm_host_os})."
        elif cid == "host.arcgis_pro" and "arcgis_pro" not in installed:
            host_missing = True
            reason = "Licensed ArcGIS Pro installation not confirmed on current host; offline authoring only unless verified."
        elif cid == "host.global_mapper" and "global_mapper" not in installed:
            host_missing = True
            reason = "Commercial Global Mapper installation not confirmed on current host."
        elif cid == "service.external_live_api" and offline_only:
            host_missing = True
            reason = "Offline mode disables live remote API calls; use local mock/STAC fixtures instead."
        elif info["support_status"] == "PARTIAL" or precond:
            # Partial / conditional capability where static or local tooling still allows progress
            if precond and precond.startswith("qgis") and "qgis" in installed:
                host_missing = False
            elif precond and precond == "windows-msbuild-or-installer-toolchain" and norm_host_os == "windows":
                host_missing = False
            elif precond and precond not in installed:
                host_missing = True
                reason = f"Runtime precondition '{precond}' not verified on active host."

        if host_missing or info["support_status"] in {"EXTERNAL_RUNTIME_REQUIRED"}:
            entry["blocker_class"] = "os_or_host_unavailable"
            entry["reason"] = reason or f"Requires external runtime precondition '{precond}'."
            partial_or_blocked.append(entry)
            if info.get("non_blocking_work"):
                non_blocking_actions.append(info["non_blocking_work"])
            blocked_claims.append(f"{cid}: {entry['reason']} -> mark T2-T4 NOT RUN")
        else:
            covered.append(entry)
            if info.get("non_blocking_work"):
                non_blocking_actions.append(info["non_blocking_work"])

    toolchain_report = None
    if project_dir is not None and project_dir.is_dir():
        toolchain_report = toolchain_discovery.audit(project_dir)

    if unknown_gaps:
        coverage = "UNSUPPORTED_GAP"
    elif partial_or_blocked:
        coverage = "PARTIAL_WITH_GAPS"
    else:
        coverage = "COVERED"

    return {
        "schema_version": "1.0",
        "host_os": norm_host_os,
        "target_os": norm_targets,
        "coverage": coverage,
        "requested_capabilities": requested,
        "covered_capabilities": covered,
        "host_or_partial_gaps": partial_or_blocked,
        "unknown_gaps": unknown_gaps,
        "non_blocking_actions": sorted(set(non_blocking_actions)),
        "blocked_runtime_claims": blocked_claims,
        "requires_gap_report": coverage != "COVERED",
        "gap_template_ref": "templates/SKILL_GAP.template.md",
        "toolchain_audit": toolchain_report,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="", help="Natural language requirement")
    parser.add_argument("--capability", action="append", default=[], help="Explicit capability ID")
    parser.add_argument("--target-os", action="append", default=[], help="Target OS (windows, linux, macos, web)")
    parser.add_argument("--host-os", default=None, help="Override host OS (windows, linux, macos)")
    parser.add_argument("--installed-host", action="append", default=[], help="Verified installed runtimes on host (e.g. qgis, arcgis_pro)")
    parser.add_argument("--offline", action="store_true", help="Offline mode check (blocks remote API execution claims)")
    parser.add_argument("--project", type=Path, default=None, help="Optional project directory for toolchain discovery")
    parser.add_argument("--format", choices=("json", "text"), default="text")
    args = parser.parse_args(argv)

    caps = [c.strip() for raw in args.capability for c in raw.split(",") if c.strip()]
    res = check_gaps(
        query=args.query,
        capabilities=caps,
        target_os=args.target_os,
        host_os=args.host_os,
        installed_hosts=set(args.installed_host),
        offline_only=args.offline,
        project_dir=args.project,
    )
    if args.format == "json":
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(
            f"Skill Gap Check: coverage={res['coverage']} | host_os={res['host_os']} | "
            f"covered={len(res['covered_capabilities'])} | host_gaps={len(res['host_or_partial_gaps'])} | "
            f"unknown_gaps={len(res['unknown_gaps'])}"
        )
        for gap in res["host_or_partial_gaps"]:
            print(f"  HOST_GAP [{gap['capability']}] ({gap['owner_skill']}): {gap['reason']}")
        for ugap in res["unknown_gaps"]:
            print(f"  UNKNOWN_GAP [{ugap['capability']}]: {ugap['reason']}")
        if res["non_blocking_actions"]:
            print("  Non-blocking actions allowed now:")
            for act in res["non_blocking_actions"]:
                print(f"    - {act}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
