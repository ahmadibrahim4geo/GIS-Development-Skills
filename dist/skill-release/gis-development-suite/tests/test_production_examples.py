"""Offline tests for additive synthetic GIS examples."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from scripts import inspect_geo_input

ROOT = Path(__file__).resolve().parents[1]


def load(relative, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ProductionExamplesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.network = load("examples/network-topology/audit_network.py", "network_example")
        cls.weather = load("examples/api-ingestion/weather_to_geojson.py", "weather_example")

    def test_network_fixture(self):
        raw = json.loads((ROOT / "examples/network-topology/fixtures/network.geojson").read_text(encoding="utf-8"))
        result = self.network.audit(raw)
        self.assertEqual(result["unique_lines"], 3)
        self.assertEqual(result["duplicates"], [{"id": "reversed-duplicate", "same_as": "main-1"}])
        self.assertEqual(len(result["dangles"]), 4)

    def test_network_rejects_unsupported_geometries(self):
        with self.assertRaises(ValueError):
            self.network.audit({"type": "FeatureCollection", "features": [
                {"geometry": {"type": "Point", "coordinates": [31, 30]}}]})

    def test_weather_fixture(self):
        raw = json.loads((ROOT / "examples/api-ingestion/fixtures/open_meteo_hourly.json").read_text(encoding="utf-8"))
        result = self.weather.convert(raw, 30, 31)
        self.assertEqual(len(result["features"]), 2)
        one = result["features"][0]
        self.assertEqual(one["geometry"]["coordinates"], [31.0, 30.0])
        self.assertEqual(one["properties"]["temperature_c"], 15.2)
        self.assertEqual(one["properties"]["timestamp_utc"], "2026-01-01T00:00Z")

    def test_weather_bad_coordinates_or_units(self):
        raw = json.loads((ROOT / "examples/api-ingestion/fixtures/open_meteo_hourly.json").read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            self.weather.convert(raw, 91, 31)
        raw["hourly_units"]["temperature_2m"] = "°F"
        with self.assertRaises(ValueError):
            self.weather.convert(raw, 30, 31)

    def test_weather_rejects_impossible_and_duplicate_dates_and_accepts_leap_year(self):
        base = {
            "timezone": "UTC",
            "hourly_units": {"temperature_2m": "°C"},
            "hourly": {"time": ["2025-13-40T77:00"], "temperature_2m": [20.0]},
        }
        with self.assertRaises(ValueError):
            self.weather.convert(base, 30, 31)
        # Non-leap Feb 29 must be rejected
        non_leap = {
            "timezone": "UTC",
            "hourly_units": {"temperature_2m": "°C"},
            "hourly": {"time": ["2025-02-29T12:00"], "temperature_2m": [18.5]},
        }
        with self.assertRaises(ValueError):
            self.weather.convert(non_leap, 30, 31)
        # Leap year Feb 29 accepted, missing value tracked without dropping valid rows
        leap = {
            "timezone": "UTC",
            "hourly_units": {"temperature_2m": "°C"},
            "hourly": {
                "time": ["2024-02-29T00:00", "2024-02-29T01:00", "2024-02-29T02:00"],
                "temperature_2m": [14.0, None, 16.0],
            },
        }
        res = self.weather.convert(leap, 30, 31)
        self.assertEqual(len(res["features"]), 2)
        self.assertEqual(res["metadata"]["missing_records_excluded"], 1)
        self.assertEqual(res["metadata"]["total_records"], 3)
        # Duplicate timestamp rejected
        dup = {
            "timezone": "UTC",
            "hourly_units": {"temperature_2m": "°C"},
            "hourly": {"time": ["2024-02-29T00:00", "2024-02-29T00:00"], "temperature_2m": [14.0, 15.0]},
        }
        with self.assertRaises(ValueError):
            self.weather.convert(dup, 30, 31)

    def test_inspect_geo_input_vector_unknown_crs_and_repair_preview(self):
        bowtie = {
            "type": "FeatureCollection",
            "crs": None,
            "features": [
                {
                    "type": "Feature",
                    "properties": {"id": 1, "timestamp_utc": "2024-02-29T00:00Z"},
                    "geometry": {
                        "type": "Polygon",
                        "coordinates": [[[0, 0], [10, 10], [10, 0], [0, 10], [0, 0]]],
                    },
                },
                {
                    "type": "Feature",
                    "properties": {"id": 2, "timestamp_utc": "2025-13-40T77:00"},
                    "geometry": None,
                },
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            fp = Path(tmp) / "test.geojson"
            fp.write_text(json.dumps(bowtie), encoding="utf-8")
            unknown_rep = inspect_geo_input.inspect_input(fp, repair_preview=True)
            self.assertFalse(unknown_rep["crs_known"])
            self.assertFalse(unknown_rep["metric_measurement_allowed"])
            self.assertIsNone(unknown_rep["repair_preview"]["area_before"])
            self.assertEqual(unknown_rep["vector"]["empty_geometry_count"], 1)
            self.assertEqual(unknown_rep["vector"]["invalid_geometry_count"], 1)
            self.assertEqual(unknown_rep["temporal"]["invalid_timestamps"], ["2025-13-40T77:00"])
            self.assertFalse(unknown_rep["source_mutated"])
            # Projected CRS allows metric repair area comparison on copy
            proj_rep = inspect_geo_input.inspect_input(fp, repair_preview=True, declared_crs="EPSG:32636")
            self.assertTrue(proj_rep["metric_measurement_allowed"])
            self.assertGreater(proj_rep["repair_preview"]["area_after"], 0)
            # Sample mode vs full mode distinguished
            sample_rep = inspect_geo_input.inspect_input(fp, sample_limit=1)
            self.assertEqual(sample_rep["inspection_mode"], "sample")
            self.assertEqual(sample_rep["inspected_count"], 1)
            # ASCII raster inspection
            asc_rep = inspect_geo_input.inspect_input(ROOT / "examples/terrain-slope/fixtures/planar_slope.asc")
            self.assertEqual(asc_rep["data_category"], "raster")
            self.assertFalse(asc_rep["crs_known"])
            # Weather JSON inspection
            wx_rep = inspect_geo_input.inspect_input(ROOT / "examples/api-ingestion/fixtures/open_meteo_hourly.json")
            self.assertEqual(wx_rep["data_category"], "temporal_weather")
            self.assertEqual(wx_rep["temporal"]["valid_timestamps"], 3)
            self.assertEqual(wx_rep["variables"]["temperature_2m"]["valid"], 2)
            self.assertEqual(wx_rep["variables"]["temperature_2m"]["missing"], 1)

    def test_navigation_paths_are_bilingual(self):
        html = (ROOT / "explorer.html").read_text(encoding="utf-8")
        for md in ("README.md", "README.ar.md"):
            text = (ROOT / md).read_text(encoding="utf-8")
            for target in ("examples/README.md", "docs/QUALITY_BENCHMARK.md",
                           "spatial-databases", "geospatial-data-processing",
                           "remote-sensing-pipelines"):
                self.assertIn(target, text)
                self.assertIn(target, html)
        self.assertIn('data-i18n="examplesTitle"', html)
        self.assertIn("examplesTitle:", html)


if __name__ == "__main__":
    unittest.main()
