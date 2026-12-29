"""Offline T1 tests for Post-Run Validation, Clean-Room .pyt MCP Bridge & PyGeoFetch (Plan 0012 · P3-P5)."""
import importlib.machinery
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

from scripts import gis_post_run_validator

ROOT = Path(__file__).resolve().parents[1]


def _load_py(relative: str, name: str):
    path = ROOT / relative
    loader = importlib.machinery.SourceFileLoader(name, str(path))
    spec = importlib.util.spec_from_loader(name, loader)
    mod = importlib.util.module_from_spec(spec)
    loader.exec_module(mod)
    return mod


def _sample_fc(features, crs="EPSG:32636"):
    return {
        "type": "FeatureCollection",
        "crs": {"type": "name", "properties": {"name": crs}},
        "features": features,
    }


class PostRunValidationTests(unittest.TestCase):
    def test_clean_output_passes_with_score_100_and_matches_schema_structure(self):
        feats = [
            {
                "type": "Feature",
                "properties": {"uid": 1, "name": "Cairo", "area_m2": 100.0},
                "geometry": {"type": "Polygon", "coordinates": [[[0, 0], [10, 0], [10, 10], [0, 10], [0, 0]]]},
            },
            {
                "type": "Feature",
                "properties": {"uid": 2, "name": "Giza", "area_m2": 100.0},
                "geometry": {"type": "Polygon", "coordinates": [[[20, 0], [30, 0], [30, 10], [20, 10], [20, 0]]]},
            },
        ]
        before = gis_post_run_validator.summarize_geojson(_sample_fc(feats), id_field="uid")
        after = gis_post_run_validator.summarize_geojson(_sample_fc(feats), id_field="uid")
        report = gis_post_run_validator.validate_post_run(before, after, evidence_tier="T3_OUTPUT_READBACK")
        schema = json.loads((ROOT / "schemas/post-run-validation.schema.json").read_text(encoding="utf-8"))
        for key in schema["required"]:
            self.assertIn(key, report)
        self.assertEqual(report["verdict"], "PASS")
        self.assertEqual(report["confidence_score"], 100)
        self.assertEqual(report["anomalies"], [])

    def test_zero_output_crs_mismatch_bbox_disjoint_and_schema_drift_fail(self):
        before = {
            "feature_count": 10,
            "crs": "EPSG:32636",
            "units": "metre",
            "bbox": [300000, 3300000, 310000, 3310000],
            "null_rates": {"name": 0.0, "val": 0.0},
            "id_uniqueness": 1.0,
            "invalid_geometry_count": 0,
            "empty_geometry_count": 0,
            "sliver_ratio": 0.0,
            "schema": {"uid": "integer", "name": "string", "val": "number"},
            "domains": {"status": "StatusDom"},
        }
        # Zero output case
        zero = dict(before, feature_count=0)
        r_zero = gis_post_run_validator.validate_post_run(before, zero)
        self.assertEqual(r_zero["verdict"], "FAIL")
        self.assertTrue(any(a["code"] == "ZERO_OUTPUT" for a in r_zero["anomalies"]))

        # Disjoint bbox, NULL spike, duplicate IDs, invalid geom, sliver, schema type drift
        broken = {
            "feature_count": 25,
            "crs": "EPSG:32636",
            "units": "metre",
            "bbox": [900000, 9300000, 910000, 9310000],
            "null_rates": {"name": 0.6, "val": 0.0},
            "id_uniqueness": 0.5,
            "invalid_geometry_count": 2,
            "empty_geometry_count": 1,
            "sliver_ratio": 0.2,
            "schema": {"uid": "string", "name": "string"},
            "domains": {},
        }
        r_bad = gis_post_run_validator.validate_post_run(before, broken)
        self.assertEqual(r_bad["verdict"], "FAIL")
        self.assertLess(r_bad["confidence_score"], 40)
        codes = {a["code"] for a in r_bad["anomalies"]}
        self.assertTrue({
            "BBOX_DISJOINT",
            "NULL_RATE_SPIKE",
            "ID_UNIQUENESS_DROP",
            "INVALID_GEOMETRY_INCREASE",
            "EMPTY_GEOMETRIES",
            "SLIVER_RATIO_HIGH",
            "SCHEMA_FIELDS_REMOVED",
            "SCHEMA_TYPE_DRIFT",
            "DOMAIN_DRIFT",
        }.issubset(codes))

    def test_cli_geojson_file_roundtrip(self):
        feats = [
            {
                "type": "Feature",
                "properties": {"id": 1},
                "geometry": {"type": "Point", "coordinates": [31.2, 30.0]},
            }
        ]
        with tempfile.TemporaryDirectory() as tmp:
            p1 = Path(tmp) / "before.geojson"
            p2 = Path(tmp) / "after.geojson"
            p1.write_text(json.dumps(_sample_fc(feats, crs="EPSG:4326")), encoding="utf-8")
            p2.write_text(json.dumps(_sample_fc(feats, crs="EPSG:4326")), encoding="utf-8")
            rc = gis_post_run_validator.main(["--before", str(p1), "--after", str(p2), "--id-field", "id"])
            self.assertEqual(rc, 0)


class ArcgisPytBridgeAndPyGeoFetchTests(unittest.TestCase):
    def test_clean_room_pyt_mcp_bridge_headless_safety_gates(self):
        mod = _load_py("templates/arcgis-pro-mcp-bridge.pyt", "arcgis_mcp_bridge_pyt")
        # Non-loopback host rejected
        with self.assertRaises(ValueError):
            mod.BridgeSafetyPolicy(host="0.0.0.0").validate()
        # Arbitrary ArcPy eval rejected
        with self.assertRaises(ValueError):
            mod.BridgeSafetyPolicy(allow_arbitrary_arcpy_eval=True).validate()
        # Dual-Key Gate enforcement
        locked = mod.BridgeSafetyPolicy(allow_writes_checkbox=False)
        self.assertTrue(locked.check_write_gate(confirm=False, dry_run=True)["permitted"])
        self.assertFalse(locked.check_write_gate(confirm=True, dry_run=False)["permitted"])
        unlocked = mod.BridgeSafetyPolicy(allow_writes_checkbox=True)
        self.assertFalse(unlocked.check_write_gate(confirm=False, dry_run=False)["permitted"])
        self.assertTrue(unlocked.check_write_gate(confirm=True, dry_run=False)["permitted"])
        # Non-destructive output check
        with self.assertRaises(ValueError):
            mod.validate_non_destructive_paths("data/in.shp", "data/in.shp")
        # Deterministic tool parity + manifest excludes arcpy eval
        tb = mod.Toolbox()
        self.assertEqual(len(tb.tools), 3)
        manifest = mod.build_mcp_tool_manifest(unlocked)
        self.assertFalse(manifest["arbitrary_arcpy_eval_enabled"])
        self.assertTrue(manifest["bind_url"].startswith("http://127.0.0.1:"))

    def test_pygeofetch_provider_policy_and_preflight_gate(self):
        mod = _load_py("examples/pygeofetch-stac-pipeline/offline_fixture_test.py", "pygeofetch_offline")
        self.assertEqual(mod.classify_provider("planetary_computer"), "open_no_account")
        self.assertEqual(mod.classify_provider("copernicus"), "free_account_required")
        self.assertEqual(mod.classify_provider("planet"), "commercial_restricted")
        self.assertEqual(mod.classify_provider("esa_scihub"), "blocked_unavailable")
        self.assertEqual(mod.classify_provider("google_earth_engine"), "blocked_unavailable")

        res = mod.evaluate_preflight_gate(mod.SAMPLE_SCENES, max_cloud_cover=15.0, allow_commercial=False)
        self.assertEqual(res["gate_status"], "PASS")
        self.assertEqual(res["approved_count"], 1)
        self.assertEqual(res["rejected_count"], 2)
        self.assertFalse(res["live_streaming_executed"])
        # Allowing commercial explicitly approves planet while still blocking esa_scihub
        res_comm = mod.evaluate_preflight_gate(mod.SAMPLE_SCENES, max_cloud_cover=15.0, allow_commercial=True)
        self.assertEqual(res_comm["approved_count"], 2)
        self.assertEqual(res_comm["rejected_count"], 1)


if __name__ == "__main__":
    unittest.main()
