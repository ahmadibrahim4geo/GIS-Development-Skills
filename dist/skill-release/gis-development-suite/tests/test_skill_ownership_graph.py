"""P01 unit and negative tests for canonical ownership matrix, typed graph, and license metadata."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import audit_skill_graph  # noqa: E402


class CanonicalOwnershipGraphTests(unittest.TestCase):
    def test_canonical_repo_ownership_graph_passes(self):
        res = audit_skill_graph.audit(ROOT)
        self.assertTrue(res["valid"], res["issues"])
        self.assertEqual(41, res["skills"])
        self.assertGreaterEqual(res["ownership_capabilities"], 41)
        self.assertGreaterEqual(res["typed_graph_edges"], 45)

    def test_all_canonical_skills_have_license_and_no_extra_legacy_file(self):
        for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
            text = skill_md.read_text("utf-8-sig")
            self.assertIn("\nlicense: MIT", text, f"Missing license: MIT in {skill_md}")
        self.assertFalse((ROOT / "skills" / "gis-development" / "LEGACY_FULL_SKILL.md").exists())
        self.assertTrue((ROOT / "docs" / "archive" / "LEGACY_FULL_SKILL.md").is_file())

    def test_missing_license_frontmatter_and_execution_cycle_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel in (
                "AGENTS.md",
                "references/repository-manifest.json",
                "references/free-first-policy.md",
                "references/repository-wide-skill-orchestration.md",
                "references/orchestration/ownership-matrix.json",
                "scripts/intent_router.py",
                "skills/gis-development/SKILL.md",
            ):
                dst = root / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / rel, dst)
            for sm in (ROOT / "skills").glob("*/SKILL.md"):
                dst = root / "skills" / sm.parent.name / "SKILL.md"
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.exists():
                    shutil.copyfile(sm, dst)

            # Inject missing license in one skill + cycle in execution invoke edges
            target_sm = root / "skills" / "kml-kmz-engineering" / "SKILL.md"
            target_sm.write_text(
                "---\nname: kml-kmz-engineering\ndescription: Test skill\n---\n\nBody\n",
                encoding="utf-8",
            )
            mpath = root / "references" / "orchestration" / "ownership-matrix.json"
            mdata = json.loads(mpath.read_text("utf-8"))
            mdata["graph_edges"].append({
                "from": "skill:completion-evidence",
                "to": "skill:prompt-intent-orchestrator",
                "edge_type": "invoke",
                "terminates": False,
            })
            mpath.write_text(json.dumps(mdata), encoding="utf-8")

            res = audit_skill_graph.audit(root)
            self.assertFalse(res["valid"])
            self.assertTrue(any("license metadata" in i and "kml-kmz-engineering" in i for i in res["issues"]), res["issues"])
            self.assertTrue(any("unbounded execution cycle" in i for i in res["issues"]), res["issues"])


if __name__ == "__main__":
    unittest.main()
