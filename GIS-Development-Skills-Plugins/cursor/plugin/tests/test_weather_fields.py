"""Offline tests for ECMWF/CDS request planner and meteorological field reader (Plan 0012 · G3)."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def _load(relative: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class WeatherFieldsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.planner = _load("examples/api-ingestion/ecmwf/plan_request.py", "ecmwf_planner")
        cls.reader = _load("examples/api-ingestion/ecmwf/read_fields.py", "ecmwf_reader")

    def test_plan_era5_request_offline_no_keys_and_bbox_validation(self):
        preview = self.planner.plan_cds_request(
            product_id="reanalysis-era5-single-levels",
            variables=["2m_temperature"],
            start_date="2023-06-01",
            end_date="2023-06-02",
            area_nwse=[31.5, 30.0, 30.0, 32.0],
        )
        self.assertEqual(preview["mode"], "plan_only")
        self.assertFalse(preview["network_called"])
        self.assertEqual(preview["service_id"], "copernicus-cds")
        self.assertEqual(preview["grid_estimate"]["n_lat"], 7)
        self.assertEqual(preview["grid_estimate"]["n_lon"], 9)
        self.assertEqual(preview["grid_estimate"]["time_steps"], 48)
        self.assertEqual(preview["grid_estimate"]["estimated_uncompressed_bytes"], 7 * 9 * 48 * 4)
        # Invalid bbox ordering (south > north) must be rejected
        with self.assertRaises(ValueError):
            self.planner.plan_cds_request(
                product_id="reanalysis-era5-single-levels",
                variables=["2m_temperature"],
                start_date="2023-06-01",
                end_date="2023-06-01",
                area_nwse=[30.0, 30.0, 31.5, 32.0],
            )

    def test_kelvin_conversion_and_same_cycle_deaccumulation(self):
        # 300 K -> 26.85 degC
        self.assertAlmostEqual(self.reader.kelvin_to_celsius(300.0), 26.85, delta=1e-6)
        # 0.002 m -> 0.005 m within same cycle -> 3.0 mm; new cycle does NOT subtract prior cycle
        records = [
            {"reference_time": "2023-06-01T00:00:00Z", "member": "control", "step_hours": 1, "value": 0.002, "unit": "m"},
            {"reference_time": "2023-06-01T00:00:00Z", "member": "control", "step_hours": 2, "value": 0.005, "unit": "m"},
            # Missing step 3 -> step 4 increment MUST be None (unknown), never zero
            {"reference_time": "2023-06-01T00:00:00Z", "member": "control", "step_hours": 4, "value": 0.009, "unit": "m"},
            # New cycle starts cleanly at 0.001 m -> 1.0 mm (NOT 0.001 - 0.009)
            {"reference_time": "2023-06-02T00:00:00Z", "member": "control", "step_hours": 1, "value": 0.001, "unit": "m"},
        ]
        dec = self.reader.deaccumulate_series(records, expected_step_hours=1, to_mm=True)
        self.assertAlmostEqual(dec[0]["increment_value"], 2.0, delta=1e-6)
        self.assertAlmostEqual(dec[1]["increment_value"], 3.0, delta=1e-6)
        self.assertEqual(dec[1]["status"], "deaccumulated_same_cycle")
        self.assertIsNone(dec[2]["increment_value"])
        self.assertEqual(dec[2]["status"], "missing_prior_boundary_step")
        self.assertAlmostEqual(dec[3]["increment_value"], 1.0, delta=1e-6)
        self.assertEqual(dec[3]["status"], "cycle_initial_step")

    def test_missing_temperature_hour_preserved_as_none_not_zero(self):
        fixture = {
            "product_id": "reanalysis-era5-single-levels",
            "variable": "2m_temperature",
            "field_type": "instantaneous",
            "unit": "K",
            "axes": ["time", "latitude", "longitude"],
            "latitudes": [31.5, 31.25, 31.0],
            "longitudes": [359.75, 0.0, 0.25],
            "records": [
                {"valid_time": "2023-06-01T00:00:00Z", "value": 300.0, "unit": "K"},
                {"valid_time": "2023-06-01T01:00:00Z", "value": None, "unit": "K"},
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            fp = Path(tmp) / "era5_sample.json"
            fp.write_text(json.dumps(fixture), encoding="utf-8")
            rep = self.reader.read_local_field_fixture(fp)
            self.assertEqual(rep["grid_metadata"]["latitude_direction"], "north_to_south")
            self.assertEqual(rep["grid_metadata"]["longitude_convention_source"], "0_to_360")
            self.assertAlmostEqual(rep["grid_metadata"]["longitudes_normalized"][0], -0.25, delta=1e-6)
            self.assertEqual(rep["valid_records"], 1)
            self.assertEqual(rep["missing_records"], 1)
            self.assertAlmostEqual(rep["records"][0]["value"], 26.85, delta=1e-6)
            self.assertIsNone(rep["records"][1]["value"])


if __name__ == "__main__":
    unittest.main()
