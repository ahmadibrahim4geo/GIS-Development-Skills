"""P08 Domain quality, unified approval policy, stage activation matrix, desktop slimming & native QGIS T2 tests."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import validate_skill_pack

ROOT = Path(__file__).resolve().parents[1]
QGIS_PYTHON = Path(r"C:\Program Files\QGIS 4.2.3\bin\python-qgis.bat")
QGIS_PROCESS = Path(r"C:\Program Files\QGIS 4.2.3\bin\qgis_process-qgis.bat")


class DomainQualityP08Tests(unittest.TestCase):
    def test_desktop_skill_slimming_approval_policy_and_stage_matrix(self):
        desktop = (ROOT / "skills" / "gis-desktop-application-development" / "SKILL.md").read_text("utf-8")
        self.assertLessEqual(len(desktop.splitlines()), 120)
        self.assertIn("Step 0: Mandatory Strategy Gate", desktop)
        self.assertIn("check_engine_decision.py", desktop)
        self.assertIn("desktop-build-playbook.md", desktop)
        self.assertIn("What You May Build vs What You May Claim", desktop)

        approval = (ROOT / "docs" / "APPROVAL_POLICY.md").read_text("utf-8")
        for token in ("Ask Approval" if "Ask Approval" in approval else "Once Per Scope", "Must NOT Re-Ask", "Re-Approval IS Strictly Mandatory"):
            self.assertIn(token, approval)

        matrix = (ROOT / "references" / "stage-activation-matrix.md").read_text("utf-8")
        for token in ("Event-Triggered Gate", "gis-security-guardian", "completion-evidence", "geospatial-engine-selection"):
            self.assertIn(token, matrix)

        for skill_slug in (
            "arcgis-toolbox-engineering",
            "global-mapper-development",
            "gis-mobile-application-development",
            "gis-desktop-e2e-testing",
            "qgis-engine-integration",
            "qgis-plugin-development",
            "geospatial-api-integration",
        ):
            txt = (ROOT / "skills" / skill_slug / "SKILL.md").read_text("utf-8")
            self.assertIn("What You May Build vs What You May Claim", txt, skill_slug)

        self.assertEqual([], validate_skill_pack.inspect_repository(ROOT))

    @unittest.skipUnless(QGIS_PYTHON.is_file() and QGIS_PROCESS.is_file(), "QGIS 4.2.3 not installed on host")
    def test_native_qgis_423_t2_acceptance_and_scientific_readback(self):
        acc = subprocess.run([str(QGIS_PYTHON), str(ROOT / "native_tests" / "qgis_acceptance.py")], capture_output=True, text=True, check=True)
        self.assertIn("PASS; count=2", acc.stdout)

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            out_dir = tmp_root / "outputs"
            out_dir.mkdir()
            polys = tmp_root / "valid_invalid_polygons.geojson"
            polys.write_text((ROOT / "fixtures" / "geojson" / "valid_invalid_polygons.geojson").read_text("utf-8"), encoding="utf-8")
            sci = subprocess.run(
                [
                    str(QGIS_PYTHON),
                    str(ROOT / "native_tests" / "qgis_scientific_readback.py"),
                    "--polygons",
                    str(polys),
                    "--outputs",
                    str(out_dir),
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            science_json = json.loads((out_dir / "qgis-science.json").read_text("utf-8"))
            self.assertEqual("EPSG:4326", science_json["raster"]["crs"])
            self.assertEqual(-9999, science_json["raster"]["nodata"])
            self.assertEqual("CRS_MISMATCH", science_json["raster"]["different_crs"])
            self.assertEqual("GRID_MISMATCH", science_json["raster"]["shifted_grid"])

            ver = subprocess.run([str(QGIS_PROCESS), "--version"], capture_output=True, text=True, check=True)
            self.assertIn("4.2.3", ver.stdout)


if __name__ == "__main__":
    unittest.main()
