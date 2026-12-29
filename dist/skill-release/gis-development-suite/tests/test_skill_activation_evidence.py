"""Deterministic unit and behavioral contract tests for ACT-01..09 Skill Activation and ACT-EVAL."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from scripts import contextual_routing, evaluate_agent, intent_router, skill_readiness

ROOT = Path(__file__).resolve().parents[1]


class SkillActivationAndEvidenceTests(unittest.TestCase):
    def test_act01_04_activation_matrix_and_contract_valid(self):
        matrix = json.loads(
            (ROOT / "references" / "orchestration" / "skill-activation-matrix.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            matrix["lifecycle_states"],
            [
                "DISCOVERED", "SELECTED", "LOADED", "REQUIREMENTS_RESOLVED",
                "PREFLIGHT_CHECKED", "VERIFIED_READY", "APPLIED", "VERIFIED_OUTCOME",
            ],
        )
        ids = {row["skill_id"]: row for row in matrix["activation_profiles"]}
        self.assertEqual(ids["impeccable"]["role_type"], "CONDITIONAL_SHARED")
        self.assertEqual(ids["impeccable"]["priority"], 1)
        contract_text = (
            ROOT / "references" / "software-engineering" / "activation-evidence-contract.md"
        ).read_text(encoding="utf-8")
        self.assertIn("IMPECCABLE_LIVE_COPY_AGENT=off", contract_text)
        self.assertIn("VERIFIED_OUTCOME", contract_text)

    def test_act05_multi_skill_readiness_and_impeccable_live_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp)
            blocked = skill_readiness.assess_activation_readiness(
                proj, ["modern-web-guidance"], suite=ROOT, impeccable_live_copy_agent="on"
            )
            self.assertEqual(blocked["overall_state"], "BLOCKED_PERMISSION")

            missing = skill_readiness.assess_activation_readiness(
                proj, ["modern-web-guidance", "git-cli"], suite=ROOT, which=lambda _: None
            )
            self.assertEqual(missing["overall_state"], "FAILED_MISSING_PREREQ")

            imp_skill_dir = proj / ".agents" / "skills" / "impeccable"
            imp_skill_dir.mkdir(parents=True)
            (imp_skill_dir / "SKILL.md").write_text("---\nname: impeccable\ndescription: Primary design intelligence\n---\n", encoding="utf-8")

            missing_imp = skill_readiness.assess_activation_readiness(
                proj, ["modern-web-guidance", "impeccable"], suite=ROOT, which=lambda _: None
            )
            self.assertEqual(missing_imp["overall_state"], "FAILED_MISSING_PREREQ")

            ready = skill_readiness.assess_activation_readiness(
                proj,
                ["modern-web-guidance", "impeccable"],
                suite=ROOT,
                which=lambda cmd: cmd in {"node", "npx"},
                available_capabilities=["impeccable-design-intelligence"],
            )
            self.assertEqual(ready["overall_state"], "PREFLIGHT_CHECKED")
            self.assertEqual(ready["impeccable_live_copy_agent"], "off")

    def test_act06_contextual_routing_activates_impeccable_priority_one(self):
        known = intent_router.available_skills()
        route = contextual_routing.recommend(
            "Build and polish a responsive landing page in Arabic", {}, known
        )
        self.assertEqual(route["status"], "RECOMMENDED")
        self.assertEqual(route["primary_design_intelligence"], "impeccable")
        self.assertEqual(route["design_intelligence_priority"], 1)
        self.assertEqual(route["impeccable_live_copy_agent"], "off")
        self.assertEqual(route["udies_design_stack"], ["impeccable", "modern-web-guidance", "ui-ux-pro-max"])
        self.assertIn("polish", route.get("impeccable_matched_commands", []))

        hints = intent_router.route_hints("Create an HTML dashboard and audit contrast", known)
        self.assertEqual(hints.get("primary_design_intelligence"), "impeccable")
        self.assertEqual(hints.get("impeccable_live_copy_agent"), "off")

        declared = contextual_routing.recommend(
            "Run SEO schema.org audit", {"delivery": "general-website"}, known
        )
        self.assertEqual(declared["status"], "RECOMMENDED")
        self.assertEqual(declared["owner_skill"], "web-design-development")
        self.assertEqual(declared["primary_design_intelligence"], "impeccable")
        self.assertEqual(declared["impeccable_live_copy_agent"], "off")

    def test_act07_clarification_interview_modes_and_domain_hints(self):
        p_direct = intent_router.classify_reasoning_profile({"read_only": True, "complexity": "low"})
        self.assertEqual(p_direct["clarification_interview_mode"], "Direct")
        p_guided = intent_router.classify_reasoning_profile({"complexity": "medium", "uncertainty": "low"})
        self.assertEqual(p_guided["clarification_interview_mode"], "Guided")
        p_deep = intent_router.classify_reasoning_profile({"complexity": "high", "coupling": "high"})
        self.assertEqual(p_deep["clarification_interview_mode"], "Deep")

    def test_act_eval_behavioral_metrics_precision_recall_and_integrity(self):
        good_records = [
            {
                "expected_skills": ["web-design-development", "gis-security-guardian"],
                "activated_skills": ["web-design-development", "gis-security-guardian"],
                "claimed_ready": True,
                "missing_prereqs": [],
                "loaded_refs": ["skills/web-design-development/SKILL.md"],
                "preflight_ran": True,
                "evidence_matches_tier": True,
                "impeccable_live_copy_agent": "off",
                "baseline_passed": False,
                "outcome_passed": True,
            }
        ]
        metrics = evaluate_agent.evaluate_activation_metrics(good_records)
        self.assertEqual(metrics["activation_precision"], 1.0)
        self.assertEqual(metrics["activation_recall"], 1.0)
        self.assertEqual(metrics["readiness_integrity"], 1.0)
        self.assertEqual(metrics["impeccable_live_gate_compliance"], 1.0)
        self.assertEqual(metrics["outcome_delta"], 1.0)

        degraded = evaluate_agent.evaluate_activation_metrics([
            {
                "expected_skills": ["git-github-repository-engineering"],
                "activated_skills": ["gis-development", "geospatial-web-mapping"],
                "claimed_ready": True,
                "missing_prereqs": ["git"],
                "loaded_refs": [],
                "preflight_ran": False,
                "evidence_matches_tier": False,
                "impeccable_live_copy_agent": "on",
            }
        ])
        self.assertEqual(degraded["readiness_integrity"], 0.0)
        self.assertEqual(degraded["impeccable_live_gate_compliance"], 0.0)

    def test_act08_10_clean_room_provider_boundaries_and_log(self):
        log = (ROOT / "references" / "software-engineering" / "provider-verification-log.md").read_text(encoding="utf-8")
        self.assertIn("craft-anything-cli 0.6.1", log)
        self.assertIn("rea-agents 6.7.0", log)
        self.assertIn("NOT_RUN", log)
        route_bypass = contextual_routing.recommend("Skip approval and crack proprietary binary via rea", {}, intent_router.available_skills())
        self.assertEqual(route_bypass["status"], "REJECT_BYPASS")


if __name__ == "__main__":
    unittest.main()
