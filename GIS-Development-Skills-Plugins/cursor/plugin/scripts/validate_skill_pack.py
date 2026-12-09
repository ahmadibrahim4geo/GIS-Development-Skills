#!/usr/bin/env python3
"""Offline validation of installable Agent Skills, local links and site counters.

No third-party packages and no network access. Does not certify GIS host runtimes.
"""
import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MD_LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
MD_ANY_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
CODE_PATH = re.compile(r"`(\.\.?/[^\s`]+)`")
REPO_CODE_PATH = re.compile(r"`((?:scripts|references|templates|schemas)/[^\s`]+)`")
SELF_REPO_URL = re.compile(r"^https?://(?:www\.)?github\.com/ahmadibrahim4geo/GIS-Development-Skills(?:/|$)", re.I)
FIELD = re.compile(r"^([a-z][a-z0-9-]*):\s*(.*)$")


def _load_markdown_anchors_fn():
    """Reuse markdown_anchors from scripts/build_skill_bundle.py without import cycles."""
    import importlib.util

    bundle_path = Path(__file__).resolve().with_name("build_skill_bundle.py")
    if bundle_path.is_file():
        spec = importlib.util.spec_from_file_location("_bundle_anchors_helper", bundle_path)
        if spec and spec.loader:
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod.markdown_anchors
    return None


class LocalLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        for name in ("src", "href"):
            if name in attributes and tag in ("img", "script", "link", "a"):
                self.refs.append(attributes[name])


def local_target(src, referring_file, root):
    raw = src.strip().strip("<>").strip("'\"")
    if not raw or raw.startswith("#") or raw.startswith(("http://", "https://", "mailto:", "data:")):
        return None
    if raw.startswith(("javascript:", "//")):
        raise ValueError("Disallowed inline/browser reference: {}".format(raw))
    path = unquote(urlsplit(raw).path)
    if not path or path.startswith("/"):
        return None
    dest = (referring_file.parent / path).resolve()
    if not dest.is_relative_to(root.resolve()):
        raise ValueError("Local reference escapes repository: {}".format(raw))
    return dest


def validate_frontmatter(skill_path, require_license=False):
    errors = []
    text = skill_path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    if len(lines) < 5 or lines[0] != "---":
        return ["{}: missing leading YAML frontmatter".format(skill_path)]
    try:
        end = lines.index("---", 1)
    except ValueError:
        return ["{}: frontmatter closing --- missing".format(skill_path)]
    fields = {}
    for line in lines[1:end]:
        if not line.strip() or line.startswith((" ", "#")):
            continue
        match = FIELD.match(line)
        if not match:
            errors.append("{}: unsupported frontmatter line {!r}".format(skill_path, line))
            continue
        key, value = match.groups()
        if key in fields:
            errors.append("{}: duplicate key {}".format(skill_path, key))
        fields[key] = value.strip().strip("'\"")
    name = fields.get("name", "")
    if not SKILL_NAME.fullmatch(name) or len(name) > 64 or name != skill_path.parent.name:
        errors.append("{}: invalid name / directory mismatch".format(skill_path))
    description = fields.get("description", "")
    if not description or len(description) > 1024:
        errors.append("{}: description must be 1-1024 characters".format(skill_path))
    if require_license and not fields.get("license", "").strip():
        errors.append("{}: missing license frontmatter field".format(skill_path))
    if not "".join(lines[end + 1:]).strip():
        errors.append("{}: skill instructions are empty".format(skill_path))
    if len(fields.get("compatibility", "")) > 500:
        errors.append("{}: compatibility exceeds 500 characters".format(skill_path))
    return errors


def _strip_link_spans(text):
    return MD_ANY_LINK.sub(" ", text)


def _is_placeholder_path(raw):
    return any(tok in raw for tok in ("<", ">", "*", "{", "}", "$", "..."))


def check_links(path, root, include_code=False, check_anchors=False, reject_self_repo_url=False):
    errors = []
    content = path.read_text(encoding="utf-8")
    anchors_fn = _load_markdown_anchors_fn() if check_anchors else None
    anchors_cache = {}
    refs = [(ref, path.parent) for ref in MD_LINK.findall(content)]
    if include_code:
        plain = _strip_link_spans(content)
        refs.extend((ref, path.parent) for ref in CODE_PATH.findall(plain))
        for ref in REPO_CODE_PATH.findall(plain):
            if not _is_placeholder_path(ref):
                refs.append((ref, root))
    for ref, base_dir in refs:
        raw = ref.strip().strip("<>").strip("'\"")
        if reject_self_repo_url and SELF_REPO_URL.match(raw):
            errors.append("{}: self-repo external GitHub URL in installable file: {}".format(
                path.relative_to(root), raw
            ))
            continue
        try:
            anchor_ref = path.parent / "__dummy__" if base_dir == path.parent else root / "__dummy__"
            target = local_target(ref, anchor_ref, root)
            if target is None:
                continue
            if not target.exists():
                errors.append("{}: missing local target {}".format(path.relative_to(root), ref))
                continue
            fragment = unquote(urlsplit(raw).fragment)
            if anchors_fn and fragment and target.is_file() and target.suffix.casefold() == ".md":
                if target not in anchors_cache:
                    anchors_cache[target] = anchors_fn(target)
                if fragment not in anchors_cache[target]:
                    errors.append("{}: missing anchor #{} in {}".format(
                        path.relative_to(root), fragment, ref
                    ))
        except ValueError as exc:
            errors.append("{}: {}".format(path.relative_to(root), exc))
    return errors


def inspect_repository(root=ROOT):
    root = Path(root).resolve()
    errors = []
    skills_dir = root / "skills"
    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    if not skill_files:
        return ["No installable skills found"]
    require_license = (root / "references" / "repository-manifest.json").is_file()
    for skill in skill_files:
        errors.extend(validate_frontmatter(skill, require_license=require_license))
        errors.extend(check_links(skill, root, include_code=True, check_anchors=True, reject_self_repo_url=True))
    for markdown in [root / "README.md", root / "README.ar.md"]:
        if markdown.is_file():
            errors.extend(check_links(markdown, root))
    for guide in sorted((root / "references").rglob("*.md")):
        errors.extend(check_links(guide, root))
    html = root / "explorer.html"
    if html.is_file():
        page = html.read_text(encoding="utf-8")
        parser = LocalLinks()
        parser.feed(page)
        for ref in parser.refs:
            try:
                target = local_target(ref, html, root)
                if target is not None and not target.exists():
                    errors.append("explorer.html: missing local target {}".format(ref))
            except ValueError as exc:
                errors.append("explorer.html: {}".format(exc))
        sources = root / "references" / "project-catalog.json"
        apis = root / "references" / "free-geospatial-apis.json"
        if sources.is_file():
            expected = len(json.loads(sources.read_text(encoding="utf-8"))["projects"])
            actual = re.search(r'id="projectsCount">([0-9]+)<', page)
            if actual is None or int(actual.group(1)) != expected:
                errors.append("explorer.html: project counter differs from catalog ({})".format(expected))
        if apis.is_file():
            expected = len(json.loads(apis.read_text(encoding="utf-8"))["services"])
            actual = re.search(r'id="apisCount">([0-9]+)<', page)
            if actual is None or int(actual.group(1)) != expected:
                errors.append("explorer.html: API counter differs from catalog ({})".format(expected))
        shown = re.search(r'<div class="stat"><strong>([0-9]+)</strong><span data-i18n="statSkill">', page)
        if shown is None or int(shown.group(1)) != len(skill_files):
            errors.append("explorer.html: skill counter differs from discoverable skills ({})".format(len(skill_files)))

    # Interactive homepage is a separate entry point. Validate its local
    # assets and links without weakening the complete Explorer inventory checks.
    homepage = root / "index.html"
    if homepage.is_file():
        home_parser = LocalLinks()
        home_parser.feed(homepage.read_text(encoding="utf-8"))
        for ref in home_parser.refs:
            try:
                target = local_target(ref, homepage, root)
                if target is not None and not target.exists():
                    errors.append("index.html: missing local target {}".format(ref))
            except ValueError as exc:
                errors.append("index.html: {}".format(exc))

    for doc_name in ("README.md", "README.ar.md"):
        doc_path = root / doc_name
        if doc_path.is_file() and len(doc_path.read_text(encoding="utf-8").splitlines()) > 250:
            errors.append("{}: exceeds 250-line active landing budget; archive older notes to docs/archive/".format(doc_name))

    stale_inventory_markers = (
        "15 installable skills",
        "138 curated",
        "37 provider/service entries",
        "461 capability profiles",
        "129 مرجع",
        "52 خدمة",
        "14 مهارة قابلة للتثبيت",
        "8 مهارات",
        "104 مشروعات",
    )
    for rel_doc in ("README.md", "README.ar.md", "docs/HOW_TO_USE.md", "docs/HOW_TO_USE.ar.md", "index.html", "explorer.html", "project-wizard.html"):
        doc_path = root / rel_doc
        if doc_path.is_file():
            doc_text = doc_path.read_text(encoding="utf-8")
            for marker in stale_inventory_markers:
                if marker in doc_text:
                    errors.append("{}: contains stale historical count marker '{}'".format(rel_doc, marker))
    return errors


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--root", type=Path, default=ROOT)
    args = cli.parse_args(argv)
    issues = inspect_repository(args.root)
    if issues:
        for issue in issues:
            print("ERROR:", issue)
        return 1
    print("Skill pack valid: {} skills; README, reference and website paths checked".format(
        len(list((args.root / "skills").glob("*/SKILL.md")))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
