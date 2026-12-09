#!/usr/bin/env python3
"""Validate ENGINE_DECISION and SPIKE_REPORT compliance for Strategy Gate G1 (P04).

Accepts either a JSON file or a Markdown file containing a fenced ```json block
(such as templates/ENGINE_DECISION.example.md or .gis-build/ENGINE_DECISION.md).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
VALID_STRATEGIES = {"extend-host", "configure-host", "fork-extend", "embed-engine", "compose-multi", "build-new"}
VALID_POLICIES = {"permissive-only", "lgpl-dynamic-ok", "oss-compatible", "gpl-ok", "commercial-host-explicit"}
VALID_BOUNDARIES = {
    "host-plugin",
    "source-fork-copyleft",
    "dynamic-shared",
    "static-permissive",
    "subprocess-worker",
    "http-ipc",
    "commercial-eula",
}
PLACEHOLDER_RE = re.compile(r"\b(?:TBD|TODO|FIXME|PLACEHOLDER)\b|<[^>\n]+>", re.I)
STRONG_COPYLEFT_RE = re.compile(r"\b(?:A?GPL)(?:-\d|\b)", re.I)


def extract_decision_payload(path: Path) -> dict[str, Any]:
    """Load decision JSON directly or from the first ```json fenced block in Markdown."""
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.casefold() == ".json":
        data = json.loads(text)
    else:
        match = re.search(r"```json\s*\n(.*?)\n```", text, re.S)
        if not match:
            raise ValueError(f"{path}: missing ```json decision block")
        data = json.loads(match.group(1))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: decision payload must be a JSON object")
    return data


def _has_placeholder(val: Any) -> bool:
    if isinstance(val, str):
        return bool(PLACEHOLDER_RE.search(val))
    if isinstance(val, list):
        return any(_has_placeholder(x) for x in val)
    if isinstance(val, dict):
        return any(_has_placeholder(v) for v in val.values())
    return False


def validate_decision(
    data: dict[str, Any],
    *,
    project_root: Path = ROOT,
    check_spike_ref: bool = True,
) -> dict[str, Any]:
    """Enforce P04 non-compensable feature, license compatibility, base-app evaluation, and spike rules."""
    errors: list[str] = []
    required = (
        "schema_version",
        "decision_id",
        "goal",
        "strategy",
        "selected_candidates",
        "rejected_alternatives",
        "critical_features",
        "base_apps_considered",
        "license_compatibility",
        "spike_report",
    )
    for key in required:
        if key not in data:
            errors.append(f"Missing required field: {key}")

    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be '1.0'")

    if _has_placeholder(data):
        errors.append("Decision contains unresolved template placeholder (TBD/TODO/<...>)")

    strategy = data.get("strategy")
    if strategy not in VALID_STRATEGIES:
        errors.append(f"Unsupported strategy '{strategy}'; expected one of {sorted(VALID_STRATEGIES)}")

    selected = data.get("selected_candidates") or []
    rejected = data.get("rejected_alternatives") or []
    if not isinstance(selected, list) or not selected:
        errors.append("selected_candidates must contain at least 1 candidate")
        selected = []
    if not isinstance(rejected, list):
        errors.append("rejected_alternatives must be a list")
        rejected = []

    critical = list(data.get("critical_features") or [])
    if not critical:
        errors.append("critical_features must list at least 1 non-compensable requirement")

    covered_critical: set[str] = set()
    for idx, cand in enumerate(selected):
        if not isinstance(cand, dict):
            errors.append(f"selected_candidates[{idx}] must be an object")
            continue
        if not str(cand.get("project_id", "")).strip():
            errors.append(f"selected_candidates[{idx}] missing project_id")
        missing = cand.get("critical_features_missing") or []
        if missing:
            errors.append(
                f"Non-compensable critical feature failure on '{cand.get('project_id')}': missing {missing}"
            )
        lic = str(cand.get("license_spdx", "")).strip()
        if not lic or lic.casefold() in {"unknown", "none", "unverified"}:
            errors.append(f"selected_candidates[{idx}] has missing/unverified license_spdx: '{lic}'")
        covered_critical.update(cand.get("critical_features_supported") or [])

    uncovered = [feat for feat in critical if feat not in covered_critical]
    if uncovered:
        errors.append(f"High score cannot override missing critical feature(s): {uncovered}")

    # Alternatives requirement (>= 2 total evaluated unless genuine scarcity rationale is documented).
    single_rationale = str(data.get("single_candidate_rationale") or "").strip()
    if len(selected) + len(rejected) < 2 and len(single_rationale) < 15:
        errors.append(
            "Must evaluate at least 2 distinct alternatives (selected + rejected >= 2) or provide single_candidate_rationale (>= 15 chars)"
        )

    # OSS Base Application check before Embed-Engine / Compose-Multi / Build-New.
    base_check = data.get("base_apps_considered") or {}
    checked_apps = base_check.get("checked_candidates") if isinstance(base_check, dict) else None
    why_base = str(base_check.get("why_base_app_selected_or_unsuitable", "")).strip() if isinstance(base_check, dict) else ""
    if strategy in {"fork-extend", "embed-engine", "compose-multi", "build-new"}:
        if not isinstance(checked_apps, list) or not checked_apps:
            errors.append(f"Strategy '{strategy}' requires base_apps_considered.checked_candidates non-empty")
        if len(why_base) < 15:
            errors.append(
                f"Strategy '{strategy}' requires concrete base_apps_considered.why_base_app_selected_or_unsuitable (>= 15 chars)"
            )

    # License compatibility check.
    lic_compat = data.get("license_compatibility") or {}
    policy = lic_compat.get("policy")
    boundary = lic_compat.get("boundary")
    if policy not in VALID_POLICIES:
        errors.append(f"Invalid license_compatibility.policy: '{policy}'")
    if boundary not in VALID_BOUNDARIES:
        errors.append(f"Invalid license_compatibility.boundary: '{boundary}'")
    if lic_compat.get("compatible") is not True:
        errors.append("license_compatibility.compatible must be true")
    for cand in selected:
        lic = str(cand.get("license_spdx", ""))
        if policy == "permissive-only" and STRONG_COPYLEFT_RE.search(lic) and boundary not in {"subprocess-worker", "http-ipc"}:
            errors.append(
                f"License incompatibility: '{cand.get('project_id')}' ({lic}) violates policy 'permissive-only' under boundary '{boundary}'"
            )

    # Proof-of-concept spike report check.
    spike = data.get("spike_report") or {}
    spike_status = spike.get("status") if isinstance(spike, dict) else None
    report_ref = str(spike.get("report_ref", "")).strip() if isinstance(spike, dict) else ""
    if strategy in {"fork-extend", "embed-engine", "compose-multi", "build-new"}:
        if spike_status != "PASSED":
            errors.append(f"Strategy '{strategy}' requires spike_report.status == 'PASSED' (observed '{spike_status}')")
    elif spike_status == "FAILED":
        errors.append("Spike status FAILED blocks proceeding until Strategy Gate G1 revises selection")
    if not report_ref:
        errors.append("spike_report.report_ref must reference the SPIKE_REPORT document")
    elif check_spike_ref:
        ref_path = (project_root / report_ref).resolve()
        if not ref_path.is_relative_to(project_root.resolve()) or not ref_path.is_file():
            errors.append(f"spike_report.report_ref missing or escapes root: '{report_ref}'")
        elif spike_status == "PASSED":
            spike_text = ref_path.read_text(encoding="utf-8", errors="replace")
            if re.search(r"\*\*Verdict:\*\*\s*FAILED", spike_text, re.I):
                errors.append(f"Contradictory verdict inside referenced spike report '{report_ref}' (FAILED != PASSED)")

    return {
        "schema_version": "1.0",
        "status": "PASS" if not errors else "FAIL",
        "decision_id": data.get("decision_id"),
        "strategy": strategy,
        "selected_count": len(selected),
        "rejected_count": len(rejected),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--decision", type=Path, required=True, help="Path to ENGINE_DECISION.md or JSON file")
    parser.add_argument("--project-root", type=Path, default=ROOT, help="Base project directory for resolving spike_report.report_ref")
    parser.add_argument("--skip-ref-file", action="store_true", help="Skip filesystem check on spike_report.report_ref")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    try:
        payload = extract_decision_payload(args.decision)
        res = validate_decision(payload, project_root=args.project_root, check_spike_ref=not args.skip_ref_file)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        res = {"schema_version": "1.0", "status": "FAIL", "errors": [str(exc)]}

    if args.format == "json":
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"Engine decision check: {res['status']} | id={res.get('decision_id')} | strategy={res.get('strategy')}")
        for err in res["errors"]:
            print(f"  ERROR: {err}")
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
