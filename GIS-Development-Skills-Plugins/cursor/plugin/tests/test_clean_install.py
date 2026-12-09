"""Clean install, preflight readiness, bundle integrity, and failure-path tests (P02)."""

from __future__ import annotations

import os
import re
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts import build_skill_bundle
from scripts import project_governance
from scripts import project_structure
from scripts import skill_preflight
from scripts import validate_skill_pack

ROOT = Path(__file__).resolve().parents[1]


class CleanInstallTests(unittest.TestCase):
    def test_source_repo_preflight_passes_all_skills_with_commit(self):
        report = skill_preflight.run_preflight(ROOT, all_skills=True)
        self.assertEqual("PASS", report["status"])
        self.assertEqual("READY", report["readiness"])
        self.assertEqual(41, report["totals"]["files_probed"])
        self.assertEqual(0, report["totals"]["unresolved"])
        self.assertEqual(0, report["totals"]["anchor_missing"])
        self.assertEqual(0, report["totals"]["frontmatter_errors"])
        self.assertEqual(0, report["totals"]["self_repo_external_url"])
        self.assertRegex(str(report["source_commit"]), r"^[0-9a-fA-F]{40}$")

    def test_self_contained_bundle_and_zip_preflight(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            out = Path(tmp) / "release"
            built = build_skill_bundle.build(out, root=ROOT)
            self.assertEqual("PASS", built["status"])

            dir_report = skill_preflight.run_preflight(Path(built["bundle_directory"]), all_skills=True)
            self.assertEqual("PASS", dir_report["status"])
            self.assertEqual("READY", dir_report["readiness"])
            self.assertEqual("PASS", dir_report["bundle_audit"]["status"])
            self.assertEqual(0, dir_report["totals"]["unresolved"])
            self.assertRegex(str(dir_report["source_commit"]), r"^[0-9a-fA-F]{40}$")

            zip_report = skill_preflight.run_preflight(Path(built["archive"]), all_skills=True)
            self.assertEqual("PASS", zip_report["status"])
            self.assertEqual("READY", zip_report["readiness"])
            self.assertEqual(0, zip_report["totals"]["unresolved"])

    def test_partial_single_skill_install_fails_loudly(self):
        with tempfile.TemporaryDirectory() as tmp:
            partial_dir = Path(tmp) / ".claude" / "skills" / "gis-development"
            partial_dir.mkdir(parents=True)
            shutil.copy2(ROOT / "skills" / "gis-development" / "SKILL.md", partial_dir / "SKILL.md")

            report = skill_preflight.run_preflight(partial_dir)
            self.assertEqual("FAIL", report["status"])
            self.assertEqual("UNSUPPORTED_PARTIAL", report["readiness"])
            self.assertGreater(report["totals"]["unresolved"], 0)
            self.assertGreater(report["totals"]["escapes_installed_root"], 0)
            self.assertIn("gis-development-suite", report["remediation"])

    def test_tampered_bundle_missing_anchor_and_self_repo_url_rejected(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            out = Path(tmp) / "release"
            built = build_skill_bundle.build(out, root=ROOT)
            bundle_dir = Path(built["bundle_directory"])

            target_file = bundle_dir / "skills" / "gis-development" / "SKILL.md"
            target_file.write_text(target_file.read_text("utf-8") + "\n<!-- tampered -->\n", encoding="utf-8")
            tampered_report = skill_preflight.run_preflight(bundle_dir)
            self.assertEqual("FAIL", tampered_report["status"])
            self.assertEqual("BROKEN", tampered_report["readiness"])
            self.assertIsNotNone(tampered_report["bundle_error"])

        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp)
            (fake_root / "skills" / "demo-skill").mkdir(parents=True)
            (fake_root / "references").mkdir()
            (fake_root / "scripts").mkdir()
            (fake_root / "references" / "repository-manifest.json").write_text('{"skill_ids": ["demo-skill"]}', "utf-8")
            (fake_root / "references" / "guide.md").write_text("# Real Heading\n\nBody.\n", "utf-8")
            (fake_root / "skills" / "demo-skill" / "SKILL.md").write_text(
                "---\n"
                "name: demo-skill\n"
                "description: Demo validation fixture.\n"
                "license: MIT\n"
                "---\n\n"
                "See [Anchor](../../references/guide.md#missing-anchor)\n"
                "and [Self](https://github.com/ahmadibrahim4geo/GIS-Development-Skills/blob/main/README.md)\n"
                "and run `scripts/missing_helper.py`.\n",
                encoding="utf-8",
            )
            bad = skill_preflight.run_preflight(fake_root, all_skills=True)
            self.assertEqual("FAIL", bad["status"])
            self.assertEqual("BROKEN", bad["readiness"])
            self.assertEqual(1, bad["totals"]["anchor_missing"])
            self.assertEqual(1, bad["totals"]["self_repo_external_url"])
            self.assertEqual(3, bad["totals"]["unresolved"])

            pack_errors = validate_skill_pack.inspect_repository(fake_root)
            self.assertTrue(any("missing anchor #missing-anchor" in e for e in pack_errors))
            self.assertTrue(any("self-repo external GitHub URL" in e for e in pack_errors))
            self.assertTrue(any("missing local target scripts/missing_helper.py" in e for e in pack_errors))

        missing_report = skill_preflight.run_preflight(ROOT / "does-not-exist-p02-probe")
        self.assertEqual("FAIL", missing_report["status"])
        self.assertEqual("BROKEN", missing_report["readiness"])

    def test_unicode_arabic_spaced_and_readonly_install_paths(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            built = build_skill_bundle.build(Path(tmp) / "stage", root=ROOT)
            unicode_parent = Path(tmp) / "خرائط عربية" / "spaced install target"
            unicode_parent.mkdir(parents=True)
            dest = unicode_parent / "gis-development-suite"
            shutil.copytree(built["bundle_directory"], dest)

            skill_md = dest / "skills" / "gis-development" / "SKILL.md"
            os.chmod(skill_md, stat.S_IREAD)
            try:
                report = skill_preflight.run_preflight(dest, all_skills=True)
                self.assertEqual("PASS", report["status"])
                self.assertEqual("READY", report["readiness"])
                self.assertEqual(0, report["totals"]["unresolved"])
            finally:
                os.chmod(skill_md, stat.S_IWRITE | stat.S_IREAD)

            shutil.rmtree(unicode_parent)
            self.assertFalse(unicode_parent.exists())

    def test_git_executable_resolution_and_explorer_prefix_fix(self):
        git_exe = project_structure.resolve_git_executable()
        self.assertIsNotNone(git_exe)
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            subprocess.run([git_exe, "-C", str(work), "init"], check=True, capture_output=True)
            (work / "layer.geojson").write_text("{}", encoding="utf-8")
            tree = project_governance.classify_git_tree(work)
            self.assertEqual("CLEAN_READ_ONLY", tree["status"])

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "skills" / "demo" / "SKILL.md"
            skill.parent.mkdir(parents=True)
            skill.write_text("---\nname: demo\ndescription: Demo.\n---\n\nBody.\n", encoding="utf-8")
            (root / "references").mkdir()
            (root / "references" / "repository-manifest.json").write_text('{"skill_ids":["demo"]}', "utf-8")
            (root / "explorer.html").write_text('<a href="missing.js">x</a>', encoding="utf-8")
            errors = validate_skill_pack.inspect_repository(root)
            self.assertTrue(any(e.startswith("explorer.html: missing local target") for e in errors))
            self.assertTrue(any("missing license frontmatter field" in e for e in errors))

    def test_install_contract_docs_warn_against_partial_single_skill_copy(self):
        for rel in (
            "README.md",
            "README.ar.md",
            "PUBLISHING.md",
            "docs/HOW_TO_USE.md",
            "docs/HOW_TO_USE.ar.md",
            "docs/SKILL_DISTRIBUTION.md",
        ):
            text = (ROOT / rel).read_text("utf-8")
            self.assertIn("gis-development-suite", text, rel)
            self.assertIn("UNSUPPORTED", text, rel)


if __name__ == "__main__":
    unittest.main()
