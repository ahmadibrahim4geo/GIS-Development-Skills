"""Offline verification for automated-geospatial-research (AreaGIS 6 domains, GPL/NC gates, SCI-01..18)."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from scripts import contextual_routing, intent_router

ROOT = Path(__file__).resolve().parents[1]


def evaluate_commercial_datasets(datasets: list[str], *, commercial_project: bool) -> list[str]:
    nc_only = {"meta_rwi_hdx", "gem_seismic_pga_475", "open_meteo_free_api", "wdpa_protected_areas"}
    if not commercial_project:
        return []
    return [d for d in datasets if d in nc_only]


class AutomatedGeospatialResearchTests(unittest.TestCase):
    def test_sci01_06_registry_six_domains_and_gpl_nc_isolation(self):
        reg = json.loads(
            (ROOT / "references" / "scientific-workflows" / "scientific-analysis-registry.json").read_text(encoding="utf-8")
        )
        self.assertEqual("8483508028e3e66c65f77c0a6abdf920cde15695", reg["upstream_reference"]["pinned_sha"])
        self.assertIn("GPL-3.0-or-later", reg["upstream_reference"]["code_license"])
        self.assertEqual(["High", "Medium", "Low", "Not assessed"], reg["confidence_grades"])
        domains = {d["domain_id"]: d for d in reg["domains"]}
        self.assertEqual(set(domains), {"floodstudy", "lulc", "landslide", "cropstudy", "urbanstudy", "healthstudy"})
        self.assertTrue(any("BOA offset" in g or "-1000" in g for g in domains["lulc"]["mandatory_scientific_gates"]))
        self.assertTrue(any("PII" in g for g in domains["healthstudy"]["mandatory_scientific_gates"]))

    def test_sci06_commercial_nc_dataset_exclusion_gate(self):
        blocked = evaluate_commercial_datasets(
            ["sentinel2_l2a", "meta_rwi_hdx", "gem_seismic_pga_475", "copernicus_dem_glo30"],
            commercial_project=True,
        )
        self.assertEqual(blocked, ["meta_rwi_hdx", "gem_seismic_pga_475"])
        self.assertEqual(evaluate_commercial_datasets(["meta_rwi_hdx"], commercial_project=False), [])

    def test_sci_routing_and_reporting_standard(self):
        known = intent_router.available_skills()
        self.assertIn("automated-geospatial-research", known)
        route = contextual_routing.recommend("Run floodstudy inundation assessment with Copernicus GFM", {}, known)
        self.assertEqual(route["status"], "RECOMMENDED")
        self.assertEqual(route["owner_skill"], "automated-geospatial-research")
        rep = (ROOT / "references" / "scientific-workflows" / "scientific-reporting-standard.md").read_text(encoding="utf-8")
        self.assertIn("Not assessed", rep)
        self.assertIn("NOT_RUN", rep)


if __name__ == "__main__":
    unittest.main()
