#!/usr/bin/env python3
"""Verify installed or source GIS Development Skills completeness, links, anchors, and integrity.

Reuses scripts/build_skill_bundle.py for bundle integrity and Markdown anchor
extraction and scripts/validate_skill_pack.py for frontmatter checks. Detects
partial single-skill installs, broken relative links, dangling heading anchors,
self-repo GitHub links inside installable skills, and tampered bundle manifests.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Any
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
MD_ANY_LINK_RE = re.compile(r"!?\[([^\]]*)\]\(([^)]+)\)")
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")
CODE_REL_RE = re.compile(r"`(\.\.?/[^\s`]+)`")
CODE_ROOT_RE = re.compile(r"`((?:scripts|references|templates|schemas)/[^\s`]+)`")
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
SELF_REPO_RE = re.compile(
    r"^https?://(?:www\.)?github\.com/ahmadibrahim4geo/GIS-Development-Skills(?:/|$)",
    re.I,
)


def _load_sibling_module(module_name: str, filename: str):
    path = Path(__file__).resolve().with_name(filename)
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load sibling helper: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_BUNDLE = _load_sibling_module("_preflight_bundle_helper", "build_skill_bundle.py")
_PACK = _load_sibling_module("_preflight_pack_helper", "validate_skill_pack.py")


def _split_target(raw: str) -> tuple[str, str]:
    value = raw.strip()
    if value.startswith("<") and ">" in value:
        value = value[1 : value.index(">")]
    else:
        value = value.split(maxsplit=1)[0]
    path_part, _, fragment = value.partition("#")
    return unquote(path_part.split("?", 1)[0]), unquote(fragment)


def _is_placeholder(raw: str) -> bool:
    return any(tok in raw for tok in ("<", ">", "*", "{", "}", "$", "..."))


def probe_skill_file(
    skill_md: Path,
    installed_root: Path,
    *,
    include_code: bool = True,
    check_anchors: bool = True,
    require_license: bool = True,
) -> dict[str, Any]:
    """Audit YAML frontmatter, Markdown links, inline paths, anchors, and URLs for one SKILL.md."""
    skill_md = skill_md.resolve()
    installed_root = installed_root.resolve()
    text = skill_md.read_text(encoding="utf-8-sig")
    anchors_cache: dict[Path, set[str]] = {}

    frontmatter_errors = _PACK.validate_frontmatter(skill_md, require_license=require_license)
    records: list[dict[str, Any]] = []
    counts = {
        "resolved": 0,
        "unresolved": 0,
        "external_url": 0,
        "self_repo_external_url": 0,
        "anchor_missing": 0,
        "escapes_installed_root": 0,
        "frontmatter_errors": len(frontmatter_errors),
    }

    def _classify(kind: str, line_no: int, raw: str, base_dir: Path) -> None:
        raw_clean = raw.strip().strip("<>").strip("'\"")
        if not raw_clean:
            return
        if raw_clean.startswith(("http://", "https://", "mailto:")):
            is_self = bool(SELF_REPO_RE.match(raw_clean))
            counts["external_url"] += 1
            if is_self:
                counts["self_repo_external_url"] += 1
            records.append(
                {
                    "kind": kind,
                    "line": line_no,
                    "target": raw_clean,
                    "status": "unresolved" if is_self else "external-url",
                    "reason": "self-repo-external-url" if is_self else None,
                    "self_repo": is_self,
                }
            )
            if is_self:
                counts["unresolved"] += 1
            return
        if raw_clean.startswith(("data:",)):
            return
        if raw_clean.startswith("//") or (SCHEME_RE.match(raw_clean) and not raw_clean.startswith(("./", "../"))):
            counts["unresolved"] += 1
            records.append(
                {
                    "kind": kind,
                    "line": line_no,
                    "target": raw_clean,
                    "status": "unresolved",
                    "reason": "unsupported-scheme",
                }
            )
            return

        rel_target, fragment = _split_target(raw_clean)
        if not rel_target:
            dest = skill_md
        elif rel_target.startswith("/"):
            counts["unresolved"] += 1
            records.append(
                {
                    "kind": kind,
                    "line": line_no,
                    "target": raw_clean,
                    "status": "unresolved",
                    "reason": "absolute-path",
                }
            )
            return
        else:
            dest = (base_dir / rel_target).resolve()

        if not dest.is_relative_to(installed_root):
            counts["unresolved"] += 1
            counts["escapes_installed_root"] += 1
            records.append(
                {
                    "kind": kind,
                    "line": line_no,
                    "target": raw_clean,
                    "status": "unresolved",
                    "reason": "escapes-installed-root",
                    "resolved_path": str(dest),
                }
            )
            return

        if not dest.exists():
            counts["unresolved"] += 1
            records.append(
                {
                    "kind": kind,
                    "line": line_no,
                    "target": raw_clean,
                    "status": "unresolved",
                    "reason": "missing-target",
                    "resolved_path": str(dest),
                }
            )
            return

        if check_anchors and fragment and dest.is_file() and dest.suffix.casefold() == ".md":
            if dest not in anchors_cache:
                anchors_cache[dest] = _BUNDLE.markdown_anchors(dest)
            if fragment not in anchors_cache[dest]:
                counts["unresolved"] += 1
                counts["anchor_missing"] += 1
                records.append(
                    {
                        "kind": kind,
                        "line": line_no,
                        "target": raw_clean,
                        "status": "unresolved",
                        "reason": "missing-anchor",
                        "resolved_path": str(dest),
                    }
                )
                return

        counts["resolved"] += 1
        records.append(
            {
                "kind": kind,
                "line": line_no,
                "target": raw_clean,
                "status": "resolved",
                "resolved_path": str(dest.relative_to(installed_root).as_posix()),
            }
        )

    for line_no, line in enumerate(text.splitlines(), 1):
        for match in MD_LINK_RE.finditer(line):
            _classify("markdown_link", line_no, match.group(2), skill_md.parent)
        if include_code:
            plain = MD_ANY_LINK_RE.sub(" ", line)
            for match in CODE_REL_RE.finditer(plain):
                _classify("code_rel_path", line_no, match.group(1), skill_md.parent)
            for match in CODE_ROOT_RE.finditer(plain):
                token = match.group(1)
                if not _is_placeholder(token):
                    _classify("code_root_path", line_no, token, installed_root)

    return {
        "skill_file": str(skill_md),
        "installed_root": str(installed_root),
        "frontmatter_errors": frontmatter_errors,
        "counts": counts,
        "records": records,
    }


def _resolve_installation(target: Path, installed_root_override: Path | None, all_skills: bool) -> dict[str, Any]:
    target = target.resolve()
    if target.is_file() and target.suffix.casefold() == ".zip":
        return {"mode": "zip", "path": target}
    if target.is_dir():
        root = (installed_root_override or target).resolve()
        skills = sorted((target / "skills").glob("*/SKILL.md"))
        if (target / "bundle-manifest.json").is_file() and (target / "SKILL.md").is_file():
            entry_files = [target / "SKILL.md"] + (skills if all_skills else [])
            return {"mode": "bundle", "root": root, "skills": entry_files, "has_shared": True}
        if (target / "skills" / "gis-development" / "SKILL.md").is_file() and (target / "references").is_dir():
            entry_files = skills if all_skills else [target / "skills" / "gis-development" / "SKILL.md"]
            return {"mode": "source-or-suite", "root": root, "skills": entry_files, "has_shared": True}
        if skills and (all_skills or (target / "references").is_dir()):
            return {
                "mode": "source-or-suite" if (target / "references").is_dir() else "skills-collection",
                "root": root,
                "skills": skills,
                "has_shared": (target / "references").is_dir(),
            }
        if (target / "SKILL.md").is_file():
            has_shared = (root / "references").is_dir() and (root / "scripts").is_dir()
            entry_files = [target / "SKILL.md"]
            if all_skills and skills:
                entry_files = entry_files + skills
            return {
                "mode": "suite-dir" if has_shared else "single-skill-dir",
                "root": root,
                "skills": entry_files,
                "has_shared": has_shared,
            }
        raise FileNotFoundError(f"Could not locate SKILL.md under {target}")
    if target.is_file():
        root = (installed_root_override or target.parent).resolve()
        has_shared = (root / "references").is_dir() and (root / "scripts").is_dir()
        return {
            "mode": "file-in-suite" if has_shared else "single-skill-file",
            "root": root,
            "skills": [target],
            "has_shared": has_shared,
        }
    raise FileNotFoundError(f"Target does not exist: {target}")


def run_preflight(
    target: Path,
    *,
    installed_root: Path | None = None,
    all_skills: bool = False,
    include_code: bool = True,
    check_anchors: bool = True,
    check_bundle: bool = True,
) -> dict[str, Any]:
    """Run complete install preflight on a source repo, unpacked bundle, single skill, or ZIP archive."""
    resolved = target.resolve()
    if resolved.is_file() and resolved.suffix.casefold() == ".zip":
        with tempfile.TemporaryDirectory(prefix="gis-preflight-", dir=resolved.parent) as tmp:
            tmp_root = Path(tmp)
            try:
                with zipfile.ZipFile(resolved, "r") as archive:
                    for member in archive.infolist():
                        member_path = Path(member.filename)
                        if not member.is_dir() and (member_path.is_absolute() or ".." in member_path.parts):
                            return {
                                "status": "FAIL",
                                "readiness": "BROKEN",
                                "mode": "zip",
                                "error": f"Unsafe archive member: {member.filename}",
                                "totals": {"files_probed": 0, "unresolved": 1},
                                "remediation": "Rebuild archive with python scripts/build_skill_bundle.py",
                            }
                    archive.extractall(tmp_root)
            except (OSError, zipfile.BadZipFile) as exc:
                return {
                    "status": "FAIL",
                    "readiness": "BROKEN",
                    "mode": "zip",
                    "error": str(exc),
                    "totals": {"files_probed": 0, "unresolved": 1},
                    "remediation": "Verify the ZIP archive path and SHA-256 digest.",
                }
            suite_root = tmp_root / _BUNDLE.BUNDLE_NAME
            inner = suite_root if suite_root.is_dir() else tmp_root
            report = run_preflight(
                inner,
                installed_root=inner,
                all_skills=all_skills,
                include_code=include_code,
                check_anchors=check_anchors,
                check_bundle=check_bundle,
            )
            report["archive"] = str(resolved)
            return report

    try:
        plan = _resolve_installation(resolved, installed_root, all_skills)
    except FileNotFoundError as exc:
        return {
            "status": "FAIL",
            "readiness": "BROKEN",
            "mode": "missing",
            "error": str(exc),
            "totals": {"files_probed": 0, "unresolved": 1},
            "remediation": "Point preflight to a source checkout, unpacked gis-development-suite/, or bundle ZIP.",
        }

    root = plan["root"]
    require_license = (root / "references" / "repository-manifest.json").is_file()
    bundle_audit = None
    bundle_identity = None
    bundle_error = None
    if check_bundle and (root / "bundle-manifest.json").is_file():
        try:
            bundle_audit = _BUNDLE.audit_directory(root)
            bundle_identity = _BUNDLE.bundle_identity(root)
        except (_BUNDLE.BundleError, OSError, json.JSONDecodeError) as exc:
            bundle_error = str(exc)

    file_reports = [
        probe_skill_file(
            sf,
            root,
            include_code=include_code,
            check_anchors=check_anchors,
            require_license=require_license,
        )
        for sf in plan["skills"]
    ]

    totals = {
        "files_probed": len(file_reports),
        "resolved": sum(r["counts"]["resolved"] for r in file_reports),
        "unresolved": sum(r["counts"]["unresolved"] for r in file_reports),
        "external_url": sum(r["counts"]["external_url"] for r in file_reports),
        "self_repo_external_url": sum(r["counts"]["self_repo_external_url"] for r in file_reports),
        "anchor_missing": sum(r["counts"]["anchor_missing"] for r in file_reports),
        "escapes_installed_root": sum(r["counts"]["escapes_installed_root"] for r in file_reports),
        "frontmatter_errors": sum(r["counts"]["frontmatter_errors"] for r in file_reports),
    }

    if bundle_error is not None or totals["frontmatter_errors"] > 0:
        readiness = "BROKEN"
    elif not plan["has_shared"] and (totals["escapes_installed_root"] > 0 or totals["unresolved"] > 0):
        readiness = "UNSUPPORTED_PARTIAL"
    elif totals["unresolved"] > 0:
        readiness = "BROKEN"
    else:
        readiness = "READY"

    status = "PASS" if readiness == "READY" else "FAIL"
    remediation = (
        None
        if status == "PASS"
        else (
            "Partial single-skill install detected; shared references/, scripts/, and sibling skills are missing. "
            "Install the complete gis-development-suite bundle (`python scripts/build_skill_bundle.py --output-dir "
            "dist/skill-release` or release `gis-development-suite.zip`) and re-run `python scripts/skill_preflight.py`."
            if readiness == "UNSUPPORTED_PARTIAL"
            else "Inspect unresolved paths, frontmatter errors, or bundle integrity failures listed in this report."
        )
    )
    return {
        "status": status,
        "readiness": readiness,
        "mode": plan["mode"],
        "installed_root": str(root),
        "source_commit": bundle_identity.get("source_commit") if bundle_identity else _BUNDLE.source_commit(root),
        "bundle_identity": bundle_identity,
        "bundle_audit": bundle_audit,
        "bundle_error": bundle_error,
        "totals": totals,
        "remediation": remediation,
        "files": file_reports,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "target",
        nargs="?",
        type=Path,
        default=ROOT,
        help="Path to SKILL.md, installed root directory, bundle directory, or .zip archive (default: repo root)",
    )
    parser.add_argument("--root", dest="target_flag", type=Path, default=None, help="Alias for positional target path")
    parser.add_argument("--installed-root", type=Path, default=None, help="Explicit root boundary for link resolution")
    parser.add_argument("--all-skills", action="store_true", help="Probe all skills/*/SKILL.md under target")
    parser.add_argument("--no-code", action="store_true", help="Skip inline code path checks")
    parser.add_argument("--no-anchors", action="store_true", help="Skip Markdown heading fragment checks")
    parser.add_argument("--no-bundle-check", action="store_true", help="Skip bundle-manifest integrity checks")
    parser.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)

    target = args.target_flag or args.target
    report = run_preflight(
        target,
        installed_root=args.installed_root,
        all_skills=args.all_skills,
        include_code=not args.no_code,
        check_anchors=not args.no_anchors,
        check_bundle=not args.no_bundle_check,
    )

    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        totals = report.get("totals", {})
        print(
            f"READINESS={report['readiness']} | status={report['status']} | mode={report.get('mode')} | "
            f"files={totals.get('files_probed', 0)} | resolved={totals.get('resolved', 0)} | "
            f"unresolved={totals.get('unresolved', 0)} | anchors_missing={totals.get('anchor_missing', 0)} | "
            f"frontmatter_errors={totals.get('frontmatter_errors', 0)} | source_commit={report.get('source_commit')}"
        )
        if report.get("bundle_error"):
            print(f"  BUNDLE ERROR: {report['bundle_error']}")
        if report.get("error"):
            print(f"  ERROR: {report['error']}")
        for item in report.get("files", []):
            for err in item.get("frontmatter_errors", []):
                print(f"  FRONTMATTER ERROR: {err}")
            for bad in item.get("records", []):
                if bad["status"] == "unresolved":
                    print(f"  UNRESOLVED [{item['skill_file']}] L{bad['line']}: {bad['target']} ({bad.get('reason')})")
        if report.get("remediation"):
            print(f"  REMEDIATION: {report['remediation']}")
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
