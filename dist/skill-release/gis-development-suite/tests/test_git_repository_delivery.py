"""Isolated temporary-repo tests for Git/GitHub Repository Engineering (GIT-T01..GIT-T09)."""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts import contextual_routing, intent_router, project_governance, project_structure

ROOT = Path(__file__).resolve().parents[1]
GIT_EXE = project_structure.resolve_git_executable()


class GitRepositoryDeliveryTests(unittest.TestCase):
    def _git(self, repo: Path, *args: str):
        return subprocess.run(
            [GIT_EXE, "-C", str(repo), *args],
            check=True, capture_output=True, text=True,
        )

    def test_git01_08_dirty_tree_classifier_blocks_secrets_and_flags_large_gis(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            bare = tpath / "remote.git"
            work = tpath / "work"
            subprocess.run([GIT_EXE, "init", "--bare", str(bare)], check=True, capture_output=True)
            work.mkdir()
            self._git(work, "init")
            self._git(work, "config", "user.email", "dev@example.org")
            self._git(work, "config", "user.name", "GIS Dev")
            (work / "README.md").write_text("# Sample Repo\n", encoding="utf-8")
            self._git(work, "add", "README.md")
            self._git(work, "commit", "-m", "chore: initial commit")
            self._git(work, "remote", "add", "origin", str(bare))

            # Add dirty mixed files: normal source, .env secret, oversized GIS GeoTIFF (>1MB threshold for GIS ext), dist build
            (work / "src").mkdir()
            (work / "src" / "app.py").write_text("print('ok')\n", encoding="utf-8")
            (work / ".env").write_text("STRIPE_SECRET_KEY=placeholder\n", encoding="utf-8")
            (work / "aoi.tif").write_bytes(b"II*\x00" + b"\x00" * (1200 * 1024))
            (work / "dist").mkdir()
            (work / "dist" / "out.js").write_text("// built\n", encoding="utf-8")

            report = project_governance.classify_git_tree(work)
            self.assertEqual("BLOCKED_SENSITIVE", report["status"])
            self.assertIn("src/app.py", report["classes"]["SOURCE"])
            self.assertIn(".env", report["classes"]["SENSITIVE"])
            self.assertIn("dist/out.js", report["classes"]["GENERATED"])
            self.assertIn("aoi.tif", report["classes"]["LFS_CANDIDATE"])

            # Verify safe commit works cleanly after excluding sensitive/generated/large binary
            self._git(work, "add", "src/app.py")
            self._git(work, "commit", "-m", "feat: add app entrypoint")
            dry = subprocess.run(
                [GIT_EXE, "-C", str(work), "push", "--dry-run", "origin", "HEAD"],
                capture_output=True, text=True,
            )
            self.assertEqual(0, dry.returncode, dry.stderr)

    def test_git_skill_routing_and_lifecycle_guide(self):
        known = intent_router.available_skills()
        self.assertIn("git-github-repository-engineering", known)
        route = contextual_routing.recommend("Organize atomic commit and git-lfs cleanup before SemVer release", {}, known)
        self.assertEqual(route["status"], "RECOMMENDED")
        self.assertEqual(route["owner_skill"], "git-github-repository-engineering")
        guide = (ROOT / "references" / "git-github-lifecycle.md").read_text(encoding="utf-8")
        self.assertIn("git status --porcelain=v1 -z", guide)
        self.assertIn("IMMEDIATE" if False else "HARD BLOCK", guide)


if __name__ == "__main__":
    unittest.main()
