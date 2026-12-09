"""Strategy Gate G1 decision validator and anti-library-bias tests (P04)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts import check_engine_decision
from scripts import compare_engines
from scripts import recommend_stack

ROOT = Path(__file__).resolve().parents[1]


class EngineDecisionTests(unittest.TestCase):
    def _base_valid_decision(self, spike_path: Path) -> dict:
        return {
            "schema_version": "1.0",
            "decision_id": "DEC-2026-001",
            "goal": "Deliver offline Windows GIS desktop viewer for KML, GeoPackage, and GeoTIFF.",
            "strategy": "fork-extend",
            "selected_candidates": [
                {
                    "project_id": "qgis-qgis",
                    "role": "base-application",
                    "license_spdx": "GPL-2.0-or-later",
                    "weighted_score": 89.0,
                    "critical_features_supported": ["io.vector.kml.kmz", "io.raster.geotiff"],
                    "critical_features_missing": [],
                }
            ],
            "rejected_alternatives": [
                {"project_id": "osgeo-gdal", "reason": "Library without desktop Qt UI shell."}
            ],
            "single_candidate_rationale": None,
            "critical_features": ["io.vector.kml.kmz", "io.raster.geotiff"],
            "base_apps_considered": {
                "checked_candidates": ["qgis-qgis", "openjump-gis-openjump"],
                "why_base_app_selected_or_unsuitable": "Selected qgis-qgis because Qt UI customization profiles fit desktop workflow.",
            },
            "license_compatibility": {
                "policy": "gpl-ok",
                "compatible": True,
                "boundary": "source-fork-copyleft",
            },
            "spike_report": {
                "status": "PASSED",
                "report_ref": spike_path.name,
                "observed_tier": "T2",
            },
        }

    def test_example_decision_and_spike_pass_cli(self):
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "check_engine_decision.py"),
                "--decision",
                str(ROOT / "templates" / "ENGINE_DECISION.example.md"),
                "--project-root",
                str(ROOT),
                "--format",
                "json",
            ],
            capture_output=True,
            text=True,
            check=True,
            cwd=ROOT,
        )
        res = json.loads(proc.stdout)
        self.assertEqual("PASS", res["status"])
        self.assertEqual("fork-extend", res["strategy"])

    def test_high_score_cannot_override_missing_critical_feature_and_license_and_spike_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            spike = root / "SPIKE_REPORT.md"
            spike.write_text("# Spike\n- **Verdict:** PASSED\n", encoding="utf-8")
            valid = self._base_valid_decision(spike)
            self.assertEqual("PASS", check_engine_decision.validate_decision(valid, project_root=root)["status"])

            # Case 1: High score (98.0) missing critical feature must FAIL.
            miss_feat = copy.deepcopy(valid)
            miss_feat["selected_candidates"][0]["weighted_score"] = 98.0
            miss_feat["selected_candidates"][0]["critical_features_missing"] = ["crs.vertical"]
            miss_feat["critical_features"].append("crs.vertical")
            res1 = check_engine_decision.validate_decision(miss_feat, project_root=root)
            self.assertEqual("FAIL", res1["status"])
            self.assertTrue(any("critical feature" in e.lower() for e in res1["errors"]))

            # Case 2: GPL-3.0 in permissive-only without subprocess boundary must FAIL.
            bad_lic = copy.deepcopy(valid)
            bad_lic["license_compatibility"]["policy"] = "permissive-only"
            res2 = check_engine_decision.validate_decision(bad_lic, project_root=root)
            self.assertEqual("FAIL", res2["status"])
            self.assertTrue(any("License incompatibility" in e for e in res2["errors"]))

            # Case 3: Only 1 candidate without single_candidate_rationale must FAIL.
            one_only = copy.deepcopy(valid)
            one_only["rejected_alternatives"] = []
            res3 = check_engine_decision.validate_decision(one_only, project_root=root)
            self.assertEqual("FAIL", res3["status"])
            one_only_ok = copy.deepcopy(one_only)
            one_only_ok["single_candidate_rationale"] = "Only qgis-qgis passes Qt6 RTL desktop requirement offline."
            self.assertEqual("PASS", check_engine_decision.validate_decision(one_only_ok, project_root=root)["status"])

            # Case 4: Failed spike OR contradictory FAILED inside SPIKE_REPORT.md must FAIL.
            bad_spike = copy.deepcopy(valid)
            bad_spike["spike_report"]["status"] = "FAILED"
            self.assertEqual("FAIL", check_engine_decision.validate_decision(bad_spike, project_root=root)["status"])

            spike.write_text("# Spike\n- **Verdict:** FAILED\n", encoding="utf-8")
            self.assertEqual("FAIL", check_engine_decision.validate_decision(valid, project_root=root)["status"])

            # Case 5: embed-engine without evaluating base applications must FAIL.
            spike.write_text("# Spike\n- **Verdict:** PASSED\n", encoding="utf-8")
            no_base = copy.deepcopy(valid)
            no_base["strategy"] = "embed-engine"
            no_base["base_apps_considered"] = {"checked_candidates": [], "why_base_app_selected_or_unsuitable": "short"}
            self.assertEqual("FAIL", check_engine_decision.validate_decision(no_base, project_root=root)["status"])

    def test_compare_engines_removes_application_penalty_and_recommend_considers_base_apps(self):
        profiles = json.loads((ROOT / "references" / "engine-capability-profiles.json").read_text("utf-8"))
        by_pid = {p["project_id"]: p for p in profiles["profiles"]}

        # F-03: In a neutral request vs base-application request, qgis-qgis (Application) must NOT be penalized -0.5.
        qgis_eval_neutral = compare_engines.evaluate_candidate(
            by_pid["qgis-qgis"],
            {"target_os": ["windows"], "required_capabilities": ["crs.transform"], "free_only": True, "license_policy": "oss-compatible"},
        )
        qgis_eval_base = compare_engines.evaluate_candidate(
            by_pid["qgis-qgis"],
            {
                "target_os": ["windows"],
                "required_capabilities": ["crs.transform"],
                "free_only": True,
                "license_policy": "oss-compatible",
                "intent_modes": ["source-fork"],
            },
        )
        self.assertGreaterEqual(qgis_eval_neutral["dimension_scores_0_5"]["deployment_footprint"], 4.0)
        self.assertGreater(qgis_eval_base["dimension_scores_0_5"]["deployment_footprint"], qgis_eval_neutral["dimension_scores_0_5"]["deployment_footprint"])

        # Recommend on OSS desktop ArcGIS Pro alternative evaluates source-fork & Base Apps explicitly.
        req_alt = recommend_stack._infer_request_from_query("Build an open-source GIS desktop application alternative to ArcGIS Pro on Windows")
        self.assertIn("source-fork", req_alt["intent_modes"])
        rec = recommend_stack.recommend(req_alt)
        self.assertIn("strategy_comparison", rec)
        self.assertTrue(rec["strategy_comparison"]["base_app_considered_before_embed"])
        fork_entry = next(x for x in rec["strategy_comparison"]["evaluated_strategies"] if x["strategy"] == "fork-extend")
        self.assertEqual("recommended-to-evaluate-first", fork_entry["fit"])
        self.assertTrue(len(fork_entry["candidate_base_apps"]) >= 1)

    def test_rubric_has_9_plus_spdx_rows_and_template_rejects_unfilled(self):
        rubric = (ROOT / "references" / "build-strategy-rubric.md").read_text("utf-8")
        for lic in ("MIT", "Apache-2.0", "BSL-1.0", "MPL-2.0", "LGPL-2.1", "EPL-1.0", "GPL-2.0-only", "GPL-3.0", "AGPL-3.0", "Proprietary"):
            self.assertIn(lic, rubric)
        tpl_payload = check_engine_decision.extract_decision_payload(ROOT / "templates" / "ENGINE_DECISION.template.md")
        tpl_res = check_engine_decision.validate_decision(tpl_payload, project_root=ROOT, check_spike_ref=False)
        self.assertEqual("FAIL", tpl_res["status"])


if __name__ == "__main__":
    unittest.main()
