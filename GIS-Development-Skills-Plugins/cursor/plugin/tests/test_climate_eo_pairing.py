"""Offline tests for Climate + EO single-scale pairing & study_request contract (Plan 0012 · G4)."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def _load(relative: str, name: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class ClimateEOPairingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = _load("examples/remote-sensing/climate_eo_pairing.py", "climate_eo_pairing")

    def test_plan_only_returns_not_run_and_empty_artifacts(self):
        req = {
            "schema_version": "1.0",
            "kind": "study_request",
            "study_id": "DELTA-01",
            "revision": 1,
            "aoi_ref": "delta_boundary_v1",
            "period_utc": ["2023-06-01T00:00:00Z", "2023-09-01T00:00:00Z"],
            "end_exclusive": True,
            "inputs": [
                {"product": "Sentinel-2 L2A", "metric": "NDVI", "unit": "1"},
                {"product": "reanalysis-era5-single-levels", "variable": "2m_temperature", "output_unit": "degC"},
            ],
            "aggregation": "ERA5_grid_cell_by_UTC_month",
            "required_outputs": ["paired_table", "coverage", "provenance"],
            "mode": "plan_only",
        }
        raw_bytes = json.dumps(req).encode("utf-8")
        receipt = self.mod.process_study_request(
            raw_bytes,
            aoi_registry={"delta_boundary_v1": {"sha256": "a" * 64}},
        )
        self.assertEqual(receipt["status"], "NOT_RUN")
        self.assertEqual(receipt["artifacts"], [])
        self.assertEqual(receipt["request_sha256"], self.mod.sha256_bytes(raw_bytes))

    def test_area_weighted_ndvi_reference_cases(self):
        # Reference: areas 1 & 3 with NDVI 0.2 & 0.6 -> 0.5
        both = self.mod.area_weighted_ndvi([{"area": 1.0, "ndvi": 0.2}, {"area": 3.0, "ndvi": 0.6}], min_coverage_fraction=0.5)
        self.assertAlmostEqual(both["weighted_ndvi"], 0.5, delta=1e-6)
        self.assertAlmostEqual(both["coverage_fraction"], 1.0, delta=1e-6)
        self.assertTrue(both["meets_coverage_policy"])
        # Masking region 2 -> 0.2 with 25% coverage (fails 50% threshold)
        one = self.mod.area_weighted_ndvi([{"area": 1.0, "ndvi": 0.2}, {"area": 3.0, "ndvi": None}], min_coverage_fraction=0.5)
        self.assertAlmostEqual(one["weighted_ndvi"], 0.2, delta=1e-6)
        self.assertAlmostEqual(one["coverage_fraction"], 0.25, delta=1e-6)
        self.assertFalse(one["meets_coverage_policy"])
        # Both masked -> None
        none_valid = self.mod.area_weighted_ndvi([{"area": 1.0, "ndvi": None}, {"area": 3.0, "ndvi": None}])
        self.assertIsNone(none_valid["weighted_ndvi"])
        self.assertEqual(none_valid["coverage_fraction"], 0.0)

    def test_execute_pairing_end_exclusive_no_row_duplication_and_sqlite_parity(self):
        ndvi_obs = [
            {"cell_id": "C1", "pixel_id": "P1", "area_m2": 1.0, "timestamp_utc": "2023-06-10T10:00:00Z", "ndvi": 0.2},
            {"cell_id": "C1", "pixel_id": "P2", "area_m2": 3.0, "timestamp_utc": "2023-06-15T10:00:00Z", "ndvi": 0.6},
            # Boundary timestamp at end_exclusive must be excluded
            {"cell_id": "C1", "pixel_id": "P1", "area_m2": 1.0, "timestamp_utc": "2023-09-01T00:00:00Z", "ndvi": 0.9},
            # Unmatched cell with NDVI only
            {"cell_id": "C2", "pixel_id": "P3", "area_m2": 2.0, "timestamp_utc": "2023-06-10T10:00:00Z", "ndvi": 0.4},
        ]
        # 298.15 K (25 C) and 302.15 K (29 C) -> mean 27.0 C
        temp_recs = [
            {"cell_id": "C1", "timestamp_utc": "2023-06-01T00:00:00Z", "temperature_k": 298.15},
            {"cell_id": "C1", "timestamp_utc": "2023-06-01T01:00:00Z", "temperature_k": 302.15},
            # Boundary timestamp at end_exclusive must be excluded
            {"cell_id": "C1", "timestamp_utc": "2023-09-01T00:00:00Z", "temperature_k": 310.15},
        ]
        req = {
            "schema_version": "1.0",
            "kind": "study_request",
            "study_id": "DELTA-01",
            "revision": 2,
            "aoi_ref": "delta_boundary_v1",
            "period_utc": ["2023-06-01T00:00:00Z", "2023-09-01T00:00:00Z"],
            "end_exclusive": True,
            "mode": "execute",
        }
        receipt = self.mod.process_study_request(
            json.dumps(req).encode("utf-8"),
            aoi_registry={"delta_boundary_v1": {"sha256": "b" * 64}},
            ndvi_observations=ndvi_obs,
            temperature_records=temp_recs,
            expected_hours_by_month={"2023-06": 720},
        )
        self.assertEqual(receipt["status"], "PARTIAL")  # C2 unmatched gap recorded
        paired = receipt["data"]["paired_table"]
        self.assertEqual(len(paired), 1)
        row = paired[0]
        self.assertEqual((row["cell_id"], row["month_utc"]), ("C1", "2023-06"))
        self.assertAlmostEqual(row["ndvi_area_weighted"], 0.5, delta=1e-6)
        self.assertAlmostEqual(row["temp_2m_mean_degC"], 27.0, delta=1e-6)
        self.assertEqual(row["temp_actual_hours"], 2)
        self.assertEqual(len(receipt["data"]["unmatched_gaps"]), 1)

        # Verify SQLite parity on same pixel-monthly values
        sql_res = self.mod.verify_sqlite_parity(
            [
                {"cell_id": "C1", "month_utc": "2023-06", "area_m2": 1.0, "ndvi": 0.2},
                {"cell_id": "C1", "month_utc": "2023-06", "area_m2": 3.0, "ndvi": 0.6},
            ],
            temp_recs,
            period_utc=("2023-06-01T00:00:00Z", "2023-09-01T00:00:00Z"),
        )
        self.assertEqual(sql_res["row_count"], 1)
        self.assertAlmostEqual(sql_res["sql_rows"][0]["weighted_ndvi"], row["ndvi_area_weighted"], delta=1e-6)
        self.assertAlmostEqual(sql_res["sql_rows"][0]["mean_temp_c"], row["temp_2m_mean_degC"], delta=1e-6)


if __name__ == "__main__":
    unittest.main()
