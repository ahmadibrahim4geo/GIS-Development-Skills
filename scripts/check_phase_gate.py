#!/usr/bin/env python3
"""Enforce non-bypassable execution and phase gate invariants across remediation and target workflows (P09).

Verifies:
1. Phase / workflow gate records match actual Git HEAD (rejects stale or 'unknown' hashes in Git checkouts).
2. Plan approval cannot be forged purely via JSON approved_by_user flags without live/journal approval evidence.
3. L3+ architectural/desktop work passes Strategy Gate G1 (check_engine_decision.py).
4. Security gate (security_audit.py / gis-security-guardian) is not bypassed or marked skipped when triggered.
5. Hash-chained .agent-development-log integrity passes when journal exists.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if not __package__ and str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

if __package__:
    from . import check_engine_decision
    from . import development_journal
    from . import project_structure
else:
    from scripts import check_engine_decision
    from scripts import development_journal
    from scripts import project_structure


def _current_head(project_root: Path) -> str | None:
    git_exe = project_structure.resolve_git_executable()
    if not git_exe:
        return None
    proc = subprocess.run(
        [git_exe, "-C", str(project_root), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.stdout.strip() if proc.returncode == 0 else None


def evaluate_gate(
    gate_payload: dict[str, Any],
    *,
    project_root: Path = ROOT,
    verify_journal: bool = True,
) -> dict[str, Any]:
    """Validate a phase gate / release attestation payload strictly."""
    errors: list[str] = []
    project_root = Path(project_root).resolve()

    # 1. Non-forged Git commit binding when project is a Git repo.
    declared_commit = str(gate_payload.get("commit_sha", "")).strip()
    actual_head = _current_head(project_root)
    if actual_head is not None:
        if not declared_commit or declared_commit.lower() == "unknown":
            errors.append("commit_sha missing or 'unknown' inside a Git repository")
        elif declared_commit.lower() != actual_head.lower():
            errors.append(
                f"Stale or mismatched commit_sha '{declared_commit}' != actual HEAD '{actual_head}'"
            )

    # 2. Forged JSON approval guard.
    approval = gate_payload.get("approval") or {}
    if not isinstance(approval, dict):
        errors.append("approval must be an object")
    else:
        if approval.get("approved_by_user") is True and not (
            approval.get("live_host_confirmation") is True
            and str(approval.get("journal_record_id") or "").strip()
        ):
            errors.append(
                "Forged or incomplete approval: approved_by_user=true in JSON is not valid without live_host_confirmation=true and journal_record_id"
            )

    # 3. Security gate non-bypass check.
    sec = gate_payload.get("security_gate") or {}
    if not isinstance(sec, dict) or sec.get("bypassed") is True or sec.get("status") in {"SKIPPED", "BYPASSED", "FAILED"}:
        errors.append(f"Security gate cannot be skipped, bypassed, or failed: {sec!r}")
    if sec.get("triggered") and sec.get("status") != "PASSED":
        errors.append(f"Triggered security gate requires status='PASSED', got {sec.get('status')!r}")

    # 4. Architecture / Strategy Gate G1 enforcement for L3+ new apps/forks.
    depth = str(gate_payload.get("reasoning_depth", "L1")).upper()
    work_kind = str(gate_payload.get("work_kind", "")).lower()
    if depth in {"L3", "L4", "L5"} and work_kind in {"new-app", "fork-extend", "architecture-change", "desktop-build"}:
        decision_ref = gate_payload.get("engine_decision_ref")
        if not decision_ref:
            errors.append(f"{depth} {work_kind} requires engine_decision_ref (Strategy Gate G1)")
        else:
            dpath = (project_root / str(decision_ref)).resolve()
            if not dpath.is_relative_to(project_root) or not dpath.is_file():
                errors.append(f"engine_decision_ref missing or escapes project root: '{decision_ref}'")
            else:
                try:
                    dpayload = check_engine_decision.extract_decision_payload(dpath)
                    dres = check_engine_decision.validate_decision(dpayload, project_root=project_root)
                    if dres["status"] != "PASS":
                        errors.append(f"Engine decision failed Strategy Gate G1: {'; '.join(dres['errors'])}")
                except (OSError, ValueError, json.JSONDecodeError) as exc:
                    errors.append(f"Invalid ENGINE_DECISION file '{decision_ref}': {exc}")

    # 5. Hash-chained journal check.
    if verify_journal and (project_root / ".agent-development-log").is_dir():
        ok_chain, msg = development_journal.verify(project_root)
        if not ok_chain:
            errors.append(f"Development journal chain verification failed: {msg}")

    return {
        "schema_version": "1.0",
        "status": "PASS" if not errors else "FAIL",
        "actual_head": actual_head,
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gate", type=Path, required=True, help="Path to gate JSON payload")
    parser.add_argument("--project-root", type=Path, default=ROOT)
    parser.add_argument("--skip-journal", action="store_true")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    try:
        payload = json.loads(args.gate.read_text(encoding="utf-8-sig"))
        res = evaluate_gate(payload, project_root=args.project_root, verify_journal=not args.skip_journal)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        res = {"schema_version": "1.0", "status": "FAIL", "errors": [str(exc)]}

    if args.format == "json":
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"Phase gate check: {res['status']} | errors={len(res['errors'])}")
        for err in res["errors"]:
            print(f"  ERROR: {err}")
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
