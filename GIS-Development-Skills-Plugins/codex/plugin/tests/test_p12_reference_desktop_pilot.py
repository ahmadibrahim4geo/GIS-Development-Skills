"""Phase P12 verification tests for the NileDesk reference desktop pilot and UI/G1 gates."""

from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PILOT_DIR = ROOT / "examples" / "reference-desktop-build"
QGIS_PYTHON = Path(r"C:\Program Files\QGIS 4.2.3\bin\python-qgis.bat")

import sys  # noqa: E402

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts import check_engine_decision, gis_ui_command_audit, inventory_ui_actions, safe_xml  # noqa: E402


class P12ReferenceDesktopPilotTests(unittest.TestCase):
    def test_pilot_engine_decision_passes_gate_g1(self) -> None:
        payload = check_engine_decision.extract_decision_payload(PILOT_DIR / "ENGINE_DECISION.md")
        res = check_engine_decision.validate_decision(payload, project_root=PILOT_DIR)
        self.assertEqual(res["status"], "PASS", res)
        self.assertEqual(res["errors"], [])

    def test_pilot_xaml_safe_and_all_commands_wired(self) -> None:
        xaml = PILOT_DIR / "MainWindow.xaml"
        root = safe_xml.parse_xml_safe(xaml.read_text(encoding="utf-8"))
        self.assertIn("Window", root.tag)
        inv = gis_ui_command_audit.audit_tree(PILOT_DIR)
        self.assertEqual(inv["errors"], [], inv)
        self.assertGreaterEqual(inv["controls_found"], 8)
        self.assertEqual(inv["status_counts"]["NO_BINDING"], 0, inv)
        self.assertEqual(inv["duplicate_declared_ids"], [], inv)

    def test_pilot_qt6_ui_audited_by_inventory_ui_actions(self) -> None:
        qt_ui = PILOT_DIR / "MainWindow.ui"
        self.assertTrue(qt_ui.is_file(), "MainWindow.ui must exist to match Qt6/qgis-qgis ENGINE_DECISION")
        inv = inventory_ui_actions.inventory_tree(PILOT_DIR)
        self.assertEqual(inv["errors"], [], inv)
        self.assertEqual(inv["files_scanned"], 1)
        self.assertGreaterEqual(inv["action_count"], 8)
        self.assertFalse(inv["handlers_verified"])
        self.assertFalse(inv["native_ui_tested"])
        self.assertEqual(len(inv["files"][0]["declared_connections"]), inv["action_count"])

    def test_native_qgis_423_pilot_roundtrip_if_installed(self) -> None:
        if not QGIS_PYTHON.is_file():
            self.skipTest("Native QGIS 4.2.3 runtime not installed on host")
        fixture = ROOT / "examples" / "golden-qgis-coordinate-audit" / "fixtures" / "points.geojson"
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "pilot_out"
            proc = subprocess.run(
                [str(QGIS_PYTHON), str(PILOT_DIR / "pilot_desktop_roundtrip.py"), "--input", str(fixture), "--output-dir", str(out_dir)],
                capture_output=True,
                text=True,
                timeout=90,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            summary = json.loads((out_dir / "pilot_summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["input_valid_count"], 2)
            self.assertEqual(summary["gpkg_readback_count"], 2)
            self.assertEqual(summary["tif_nodata"], -9999.0)
            self.assertEqual(summary["tif_epsg"], "32636")
            self.assertEqual(summary["kml_placemarks"], 2)
            self.assertEqual(summary["kml_stylemaps"], 1)
            self.assertTrue(summary["trace_valid"])


if __name__ == "__main__":
    unittest.main()
