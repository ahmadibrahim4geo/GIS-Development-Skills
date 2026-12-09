"""Capability gap detector and non-blocking workflow tests (P07)."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

from scripts import skill_gap_check

ROOT = Path(__file__).resolve().parents[1]


class SkillGapCheckTests(unittest.TestCase):
    def test_b4_lidar_macos_gap_from_windows_is_partial_with_non_blocking_actions(self):
        res = skill_gap_check.check_gaps(
            query="Build an interactive LiDAR LAZ point cloud viewer with Windows and macOS installers",
            target_os=["windows", "macos"],
            host_os="windows",
        )
        self.assertEqual("PARTIAL_WITH_GAPS", res["coverage"])
        self.assertTrue(res["requires_gap_report"])
        gap_caps = {g["capability"] for g in res["host_or_partial_gaps"]}
        self.assertIn("deploy.macos.bundle", gap_caps)
        self.assertGreaterEqual(len(res["non_blocking_actions"]), 2)
        self.assertTrue(any("NOT RUN" in c for c in res["blocked_runtime_claims"]))

    def test_missing_arcgis_pro_host_offers_qgis_gdal_fallback_without_freezing_pyt_authoring(self):
        res = skill_gap_check.check_gaps(
            query="Build an ArcGIS Pro Python toolbox (.pyt) to validate polygons",
            host_os="windows",
            installed_hosts=set(),
        )
        self.assertEqual("PARTIAL_WITH_GAPS", res["coverage"])
        arc_gap = next(g for g in res["host_or_partial_gaps"] if g["capability"] == "host.arcgis_pro")
        self.assertIn("qgis-plugin-development (PyQGIS)", arc_gap["fallback_alternatives"])
        self.assertIn("ArcGIS", arc_gap["non_blocking_work"])

    def test_covered_capabilities_pass_and_unknown_capability_fails_to_unsupported_gap(self):
        ok = skill_gap_check.check_gaps(
            capabilities=["crs.transform", "io.kml.style_roundtrip"],
            host_os="windows",
        )
        self.assertEqual("COVERED", ok["coverage"])
        self.assertFalse(ok["requires_gap_report"])

        unk = skill_gap_check.check_gaps(
            capabilities=["quantum.hyperspectral.warp"],
            host_os="windows",
        )
        self.assertEqual("UNSUPPORTED_GAP", unk["coverage"])
        self.assertTrue(unk["requires_gap_report"])

        off = skill_gap_check.check_gaps(
            query="Fetch live basemap service via remote API offline",
            offline_only=True,
            host_os="linux",
        )
        self.assertEqual("PARTIAL_WITH_GAPS", off["coverage"])
        self.assertTrue(any(g["capability"] == "service.external_live_api" for g in off["host_or_partial_gaps"]))

    def test_cli_json_output_works(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "skill_gap_check.py"),
                "--query",
                "QGIS processing plugin on installed workstation",
                "--installed-host",
                "qgis",
                "--host-os",
                "windows",
                "--format",
                "json",
            ],
            capture_output=True,
            text=True,
            check=True,
            cwd=ROOT,
        )
        data = json.loads(proc.stdout)
        self.assertEqual("COVERED", data["coverage"])


if __name__ == "__main__":
    unittest.main()
