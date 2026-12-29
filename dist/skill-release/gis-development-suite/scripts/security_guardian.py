#!/usr/bin/env python3
"""Read-only ZIP/KMZ/Shapefile archive safety preflight (Python 3 standard library).

This guards archive *structure*, not member payload semantics. It never extracts.
"""
import argparse
from io import BytesIO
import json
import re
import stat
import zipfile
from pathlib import Path, PurePosixPath


def inspect_archive(path, *, max_files=1000, max_bytes=268435456,
                    max_member_bytes=134217728, max_ratio=200, payload=None):
    """Return a safe, redacted decision report; no extraction or writes."""
    path = Path(path)
    findings = []
    total = 0
    count = 0
    if min(max_files, max_bytes, max_member_bytes, max_ratio) <= 0:
        raise ValueError("limits must be positive")
    try:
        with zipfile.ZipFile(BytesIO(payload) if payload is not None else path, "r", allowZip64=True) as archive:
            members = archive.infolist()
            count = len(members)
            if count > max_files:
                findings.append("member-count-exceeded")
            seen = set()
            for info in members:
                raw = getattr(info, "orig_filename", info.filename)
                name = raw.replace("\\", "/")
                parts = PurePosixPath(name).parts
                if (
                    not raw or "\\" in raw or raw.startswith(("/", "\\"))
                    or "//" in raw
                    or (":" in parts[0] if parts else True)
                ):
                    findings.append("unsafe-path")
                if any(part in ("..", ".") for part in name.split("/")):
                    findings.append("path-traversal")
                if name in seen:
                    findings.append("duplicate-member")
                seen.add(name)
                mode = (info.external_attr >> 16) & 0xFFFF
                if stat.S_ISLNK(mode):
                    findings.append("symlink-member")
                if info.flag_bits & 1:
                    findings.append("encrypted-member")
                if info.file_size < 0 or info.compress_size < 0:
                    findings.append("invalid-size")
                if info.file_size > max_member_bytes:
                    findings.append("member-size-exceeded")
                if info.file_size > max_ratio * max(1, info.compress_size):
                    findings.append("compression-ratio-exceeded")
                total += info.file_size
                if total > max_bytes:
                    findings.append("expanded-size-exceeded")
                    break
    except (OSError, zipfile.BadZipFile, zipfile.LargeZipFile, ValueError) as exc:
        findings.append("invalid-or-unreadable-archive")
    return {
        "status": "pass" if not findings else "fail",
        "archive": path.name,
        "members_checked": count,
        "expanded_bytes_observed": total,
        "issues": sorted(set(findings)),
        "limits": {
            "max_files": max_files, "max_bytes": max_bytes,
            "max_member_bytes": max_member_bytes, "max_ratio": max_ratio,
        },
        "note": "Metadata/path screening only; payloads not parsed or extracted.",
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive", type=Path)
    p.add_argument("--max-files", type=int, default=1000)
    p.add_argument("--max-bytes", type=int, default=268435456)
    p.add_argument("--max-member-bytes", type=int, default=134217728)
    p.add_argument("--max-ratio", type=int, default=200)
    args = p.parse_args(argv)
    result = inspect_archive(args.archive, max_files=args.max_files,
                             max_bytes=args.max_bytes,
                             max_member_bytes=args.max_member_bytes,
                             max_ratio=args.max_ratio)
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "pass" else 1


MAGIC_SIGNATURES = {
    ".png": (b"\x89PNG\r\n\x1a\n",),
    ".pdf": (b"%PDF-",),
    ".zip": (b"PK\x03\x04", b"PK\x05\x06"),
    ".kmz": (b"PK\x03\x04", b"PK\x05\x06"),
    ".gpkg": (b"SQLite format 3\x00",),
    ".geojson": (b"{", b"["),
    ".json": (b"{", b"["),
    ".kml": (b"<",),
    ".svg": (b"<",),
}


def inspect_upload_candidate(filename, raw_bytes=b"", *, allowed_extensions=(".geojson", ".json", ".kml", ".kmz", ".gpkg", ".png", ".pdf", ".zip"), max_bytes=10 * 1024 * 1024):
    """Offline FILE-01..14 upload preflight: sanitizes filename, blocks double extensions & magic spoof."""
    issues = []
    if not isinstance(filename, str) or not filename.strip():
        return {"status": "fail", "safe_filename": "", "issues": ["empty-filename"]}
    clean = filename.strip().replace("\x00", "")
    if "/" in clean or "\\" in clean or ".." in clean or clean != filename.strip():
        issues.append("unsafe-filename-path")
    base = Path(clean).name
    suffixes = [s.casefold() for s in Path(base).suffixes]
    ext = suffixes[-1] if suffixes else ""
    if len(suffixes) > 1 and any(s in {".exe", ".bat", ".cmd", ".ps1", ".sh", ".php", ".js", ".mjs", ".vbs", ".dll"} for s in suffixes):
        issues.append("double-extension-blocked")
    if ext not in {e.casefold() for e in allowed_extensions}:
        issues.append("disallowed-extension")
    if len(raw_bytes) > max_bytes:
        issues.append("upload-size-exceeded")
    stripped = raw_bytes.lstrip()
    expected = MAGIC_SIGNATURES.get(ext, ())
    if expected and not any(stripped.startswith(sig) for sig in expected):
        issues.append("magic-byte-mismatch")
    if ext == ".svg" and re.search(rb"<\s*(?:script|foreignObject)\b|\bon[a-z]+\s*=|javascript:", stripped, re.I):
        issues.append("svg-active-script-blocked")
    return {
        "status": "pass" if not issues else "fail",
        "safe_filename": base,
        "extension": ext,
        "byte_count": len(raw_bytes),
        "issues": sorted(set(issues)),
    }


if __name__ == "__main__":
    raise SystemExit(main())
