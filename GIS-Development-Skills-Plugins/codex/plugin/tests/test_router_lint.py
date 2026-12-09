"""Router simplification, progressive disclosure, glossary, and depth routing lint tests (P03)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

from scripts import audit_skill_graph
from scripts import intent_router
from scripts import validate_skill_pack

ROOT = Path(__file__).resolve().parents[1]


class RouterLintTests(unittest.TestCase):
    def test_router_concise_size_rules_and_strategy_gate_ordering(self):
        router_path = ROOT / "skills" / "gis-development" / "SKILL.md"
        text = router_path.read_text(encoding="utf-8")
        lines = text.splitlines()
        self.assertLessEqual(len(lines), 120)
        self.assertLess(len(text), 5500)

        rules_block = text.split("## Core Rules", 1)[1].split("## Pipeline", 1)[0]
        rule_items = re.findall(r"^\d+\.\s+", rules_block, re.M)
        self.assertGreaterEqual(len(rule_items), 3)
        self.assertLessEqual(len(rule_items), 5)

        self.assertIn("Strategy Gate (`G1`)", text)
        self.assertIn("Requires" if "Requires" in text else "`G1` first", text)
        self.assertLess(
            text.index("geospatial-engine-selection/SKILL.md"),
            text.index("gis-desktop-application-development/SKILL.md"),
        )
        self.assertNotIn("## Rules (always apply)", text)
        self.assertIn("references/gis-skill-index.md", text)
        self.assertIn("references/glossary.md", text)

    def test_glossary_and_skill_index_complete(self):
        glossary = (ROOT / "references" / "glossary.md").read_text(encoding="utf-8")
        for term in ("UI.js", "AAREF", "L0–L5", "I0–I4", "P-A .. P-H", "G1 / G2 / G3", "T0–T4", "DoneProof", "Impeccable #1", "Humanizer", "Decision Capsule"):
            self.assertIn(term, glossary)

        index_text = (ROOT / "references" / "gis-skill-index.md").read_text(encoding="utf-8")
        ids = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(41, len(ids))
        for slug in ids:
            self.assertIn(slug, index_text, f"Skill missing from gis-skill-index.md: {slug}")

        self.assertEqual([], validate_skill_pack.check_links(ROOT / "skills" / "gis-development" / "SKILL.md", ROOT, include_code=True, check_anchors=True, reject_self_repo_url=True))
        self.assertEqual([], audit_skill_graph.audit(ROOT)["issues"])

    def test_depth_profile_routing_l0_through_l4(self):
        cases = [
            ("L1_kml", "Fix KML StyleMap icon loss during roundtrip export", "kml-kmz-engineering"),
            ("L2_qgis", "Create a PyQGIS processing plugin to clip polygons cleanly", "qgis-plugin-development"),
            ("L3_desktop", "Build a standalone Windows GIS desktop application for KML, GeoTIFF, and shapefile with an embedded map viewer", "gis-desktop-application-development"),
            ("L4_fork", "Fork QGIS, strip unnecessary menus/panels, keep core processing tools cleanly", "qgis-engine-integration"),
        ]
        for label, prompt, expected_skill in cases:
            with self.subTest(case=label):
                proc = subprocess.run(
                    [sys.executable, str(ROOT / "scripts" / "intent_router.py"), "--text", prompt, "--format", "json"],
                    capture_output=True, text=True, check=True, cwd=ROOT,
                )
                payload = json.loads(proc.stdout)
                self.assertIn(expected_skill, payload["suggested_skills"], payload)


if __name__ == "__main__":
    unittest.main()
