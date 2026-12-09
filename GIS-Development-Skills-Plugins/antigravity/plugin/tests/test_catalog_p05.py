"""P05 canonical catalog schema, verified backfill, and F-21 multi-OS taxonomy tests."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

from scripts import audit_license_catalog
from scripts import discover_engines
from scripts import validate_catalog
from scripts import validate_engine_profiles

ROOT = Path(__file__).resolve().parents[1]


class CatalogP05Tests(unittest.TestCase):
    def test_all_464_catalog_entries_have_canonical_p05_schema_and_pass_validators(self):
        self.assertEqual([], validate_catalog.validate_catalog())
        self.assertEqual([], validate_engine_profiles.validate_profiles())

        cat = json.loads((ROOT / "references" / "project-catalog.json").read_text("utf-8"))
        self.assertEqual(464, len(cat["projects"]))
        self.assertEqual([], audit_license_catalog.scan(cat["projects"]))

        for proj in cat["projects"]:
            self.assertIn("canonical_role", proj)
            self.assertTrue(isinstance(proj["roles"], list) and len(proj["roles"]) >= 1)
            self.assertTrue(isinstance(proj["stack"], list) and len(proj["stack"]) >= 1)
            self.assertFalse(proj["windows_build_verified"], "Cannot mark windows_build_verified without local binary build")

    def test_backfilled_11_projects_and_f21_pointcloud_fix(self):
        cat = json.loads((ROOT / "references" / "project-catalog.json").read_text("utf-8"))
        by_pid = {p["project_id"]: p for p in cat["projects"]}
        profs = json.loads((ROOT / "references" / "engine-capability-profiles.json").read_text("utf-8"))["profiles"]
        prof_by_pid = {p["project_id"]: p for p in profs}

        verified_pids = (
            "qgis-qgis",
            "pdal-pdal",
            "cloudcompare-cloudcompare",
            "potree-potree",
            "potree-potreeconverter",
            "connormanning-entwine",
            "laspy-laspy",
            "openjump-gis-openjump",
            "saga-gis-saga-gis",
            "osgeo-grass",
            "kde-marble",
        )
        for pid in verified_pids:
            item = by_pid[pid]
            self.assertTrue(item["source_checked"], pid)
            self.assertTrue(item["license_verified"], pid)
            self.assertNotEqual("UNKNOWN", item["license_spdx"], pid)
            self.assertNotEqual("unknown", item["fork_license_effect"], pid)
            self.assertGreater(len(prof_by_pid[pid]["capabilities"]), 0, pid)
            self.assertEqual("verified-upstream", prof_by_pid[pid]["verification_metadata"]["license_status"], pid)

        self.assertEqual("BSD-3-Clause", by_pid["pdal-pdal"]["license_spdx"])
        self.assertEqual("BSD-2-Clause", by_pid["potree-potree"]["license_spdx"])
        self.assertEqual("GPL-2.0-or-later", by_pid["cloudcompare-cloudcompare"]["license_spdx"])

        # F-21 multi-OS deployment capabilities and LiDAR bilingual discovery.
        tax = json.loads((ROOT / "references" / "engine-capability-taxonomy.json").read_text("utf-8"))
        deploy_caps = set(tax["domains"]["engineering_ui_runtime"]["capabilities"])
        self.assertTrue({"deploy.windows.clean-machine", "deploy.macos.bundle", "deploy.linux.package"}.issubset(deploy_caps))

        disc_lidar = discover_engines.discover(query="viewer لملفات LiDAR LAZ point cloud")
        hit_pids = [c["project_id"] for c in disc_lidar["candidates"]]
        self.assertIn("pdal-pdal", hit_pids)
        self.assertIn("cloudcompare-cloudcompare", hit_pids)

        disc_base = discover_engines.discover(role="base_application")
        base_pids = [c["project_id"] for c in disc_base["candidates"]]
        self.assertIn("qgis-qgis", base_pids)
        self.assertIn("openjump-gis-openjump", base_pids)


if __name__ == "__main__":
    unittest.main()
