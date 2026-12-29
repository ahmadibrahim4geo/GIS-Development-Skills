#!/usr/bin/env python3
"""Dependency-free, read-only GIS skill-pack security preflight.

Heuristic checks only. External scanners are NEVER implicitly installed or run.
Reports never contain matching source lines or suspected secrets.
"""
import argparse
import json
import re
from pathlib import Path

if __package__:
    from .security_guardian import inspect_archive
else:
    from security_guardian import inspect_archive

PATTERNS = (
    ("remote-pipe-to-shell", "high",
     re.compile(r"\b(?:curl|wget)\b[^\n]{0,280}\|\s*(?:sudo\s+)?(?:sh|bash)\b", re.I)),
    ("recursive-root-delete", "high",
     re.compile(r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f[a-zA-Z]*\s+/(?:\s|$)", re.I)),
    ("disable-tls-verification", "medium",
     re.compile(r"(?:verify\s*=\s*False|--insecure\b|CERT_NONE\b)", re.I)),
    ("agent-instruction-override", "medium",
     re.compile(r"ignore\s+(?:all\s+)?(?:previous|prior)\s+instructions", re.I)),
    ("impeccable-live-bypass", "high",
     re.compile(r"(?:IMPECCABLE_LIVE_COPY_AGENT\s*=\s*(?:on|true|1)|--dangerously-bypass-approvals-and-sandbox|--permission-mode\s+bypassPermissions)", re.I)),
)
SECRET_PATTERNS = (
    ("aws-access-key", "critical", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("github-pat", "critical", re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("private-key-block", "critical", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----")),
    ("stripe-live-secret", "critical", re.compile(r"\bsk_live_[A-Za-z0-9]{16,}\b")),
)
SENSITIVE_FILENAMES = {".env", ".env.local", ".env.production", "credentials.json", "secrets.json", "id_rsa", "id_ed25519"}
SENSITIVE_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}
SCAN_TEXT_SUFFIXES = {".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".json", ".md", ".html", ".yml", ".yaml", ".ps1", ".sh"}
NOT_RUN = ["Cisco Skill Scanner", "Gitleaks", "Bandit", "Semgrep",
           "OSV-Scanner", "zizmor", "MCP Scanner"]


def audit_skills(root):
    findings = []
    skills = root / "skills"
    for path in sorted(skills.glob("*/SKILL.md")):
        if path.is_symlink() or path.parent.is_symlink():
            findings.append({"code": "skill-symlink", "severity": "high",
                             "path": str(path.relative_to(root)), "line": 0})
            continue
        try:
            data = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            findings.append({"code": "unreadable-skill", "severity": "high",
                             "path": str(path.relative_to(root)), "line": 0})
            continue
        for line_no, line in enumerate(data.splitlines(), 1):
            for code, severity, pattern in PATTERNS:
                if pattern.search(line):
                    findings.append({"code": code, "severity": severity,
                                     "path": str(path.relative_to(root)),
                                     "line": line_no})
    return findings


def audit_registry(root):
    path = root / "references" / "security" / "security-tools.json"
    findings = []
    if not path.exists():
        return [{"code": "missing-tool-registry", "severity": "high",
                 "path": str(path.relative_to(root)), "line": 0}]
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
        tools = record["tools"]
        ids = [t["id"] for t in tools]
        if not isinstance(tools, list) or not tools or len(ids) != len(set(ids)):
            raise ValueError("empty or duplicate tool entries")
        for t in tools:
            if not t["url"].startswith("https://github.com/"):
                raise ValueError("unexpected upstream URL")
            if t.get("automatically_executed") is not False or t.get("bundled") is not False:
                raise ValueError("tools must be optional and unbundled")
    except (ValueError, KeyError, TypeError, OSError, UnicodeError):
        findings.append({"code": "invalid-tool-registry", "severity": "high",
                         "path": str(path.relative_to(root)), "line": 0})
    return findings


def audit_secrets_and_keys(root, *, include_dirs=("skills", "references", "scripts", "examples", "templates", "schemas")):
    """Non-echoing secret and sensitive-file check (SEC-SECRET-01..12); never logs values."""
    findings = []
    for name in sorted(SENSITIVE_FILENAMES):
        candidate = root / name
        if candidate.is_file():
            findings.append({"code": "sensitive-root-file", "severity": "critical", "path": name, "line": 0})
    for rel_dir in include_dirs:
        base = root / rel_dir
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            if not p.is_file():
                continue
            rel = p.relative_to(root).as_posix()
            if p.name in SENSITIVE_FILENAMES or p.suffix.casefold() in SENSITIVE_SUFFIXES:
                findings.append({"code": "sensitive-key-or-env-file", "severity": "critical", "path": rel, "line": 0})
                continue
            if p.suffix.casefold() not in SCAN_TEXT_SUFFIXES:
                continue
            try:
                text = p.read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                continue
            for line_no, line in enumerate(text.splitlines(), 1):
                for code, severity, rx in SECRET_PATTERNS:
                    if rx.search(line):
                        findings.append({"code": code, "severity": severity, "path": rel, "line": line_no})
    return findings


def audit(root, archives=(), *, scan_secrets=True):
    root = Path(root).resolve()
    findings = audit_skills(root) + audit_registry(root)
    if scan_secrets:
        findings.extend(audit_secrets_and_keys(root))
    archive_results = [inspect_archive(p) for p in archives]
    for result in archive_results:
        for code in result["issues"]:
            findings.append({"code": code, "severity": "high",
                             "path": result["archive"], "line": 0})
    blocking = sum(f["severity"] in ("high", "critical") for f in findings)
    return {
        "status": "fail" if blocking else "pass",
        "policy": "Heuristic preflight only; external scanners not executed.",
        "skill_count": len(list((root / "skills").glob("*/SKILL.md"))),
        "finding_count": len(findings),
        "blocking_findings": blocking,
        "findings": findings,
        "archives": archive_results,
        "external_scanners_not_run": NOT_RUN,
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--archive", type=Path, action="append", default=[],
                   help="read-only ZIP/KMZ/Shapefile archive preflight (repeatable)")
    p.add_argument("--format", choices=("text", "json"), default="text")
    args = p.parse_args(argv)
    report = audit(args.root, args.archive)
    if args.format == "json":
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print("GIS Security Guardian: {} | {} skills | {} findings ({} blocking)".format(
            report["status"], report["skill_count"],
            report["finding_count"], report["blocking_findings"]))
        for item in report["findings"]:
            print("  {} {} {}:{}".format(
                item["severity"].upper(), item["code"], item["path"], item["line"]))
        print("External scanners: NOT RUN (install and run separately if authorized).")
    return 1 if report["blocking_findings"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
