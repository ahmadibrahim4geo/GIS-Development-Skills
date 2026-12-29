"""Offline verification for Impeccable Priority #1, UDIES, Web Design, SEO, and ANIM §5.9."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from scripts import contextual_routing, intent_router

ROOT = Path(__file__).resolve().parents[1]


class ImpeccableUDIESAndWebTests(unittest.TestCase):
    def test_imp01_06_impeccable_commands_modes_and_native_scope(self):
        doc = (ROOT / "references" / "impeccable-integration.md").read_text(encoding="utf-8")
        for token in (
            "Primary Design Intelligence (Priority #1)",
            "IMPECCABLE_LIVE_COPY_AGENT=off",
            "Persuade", "Operate", "Read", "Experience",
            "audit.native.md", "adapt.native.md", "iOS and Android", "WPF",
            "Polish", "polish", "critique", "bolder", "quieter", "distill",
            "harden", "onboard", "animate", "colorize", "typeset", "layout",
            "delight", "overdrive", "clarify", "adapt", "optimize", "live",
            "generate", "pin", "hooks", "doctor", "foundations",
        ):
            with self.subTest(token=token):
                self.assertIn(token.casefold(), doc.casefold())

    def test_udies_m3_elaya_vida_arabic_and_scoring_rubric(self):
        udies = (ROOT / "references" / "unified-design-intelligence.md").read_text(encoding="utf-8")
        self.assertIn("Material Design 3", udies)
        self.assertIn("Elaya", udies)
        self.assertIn("Vida Arabic", udies)
        self.assertIn("<bdi dir=\"ltr\">", udies)
        self.assertIn("Verifiable 8-Axis Design Rubric", udies)
        self.assertIn("DES-MOTION-01", udies)

    def test_web_seo_38_and_anim_59_invariants(self):
        seo = (ROOT / "references" / "web-development" / "seo-and-discoverability-38.md").read_text(encoding="utf-8")
        for n in ("SEO-01", "SEO-15", "SEO-21", "SEO-38"):
            self.assertIn(n, seo)
        anim = (ROOT / "references" / "web-development" / "advanced-web-animation-and-interactive-3d.md").read_text(encoding="utf-8")
        self.assertIn("prefers-reduced-motion", anim)
        self.assertIn("WEBGL_CONTEXT_LOST", anim)
        self.assertIn("intersectionobserver", anim.casefold())
        self.assertIn(".dispose()", anim)

    def test_web_design_development_routes_and_skips_backend(self):
        known = intent_router.available_skills()
        self.assertIn("web-design-development", known)
        route = contextual_routing.recommend(
            "Build a SaaS landing page with SEO schema.org and Scrollama animation", {}, known
        )
        self.assertEqual(route["status"], "RECOMMENDED")
        self.assertEqual(route["owner_skill"], "web-design-development")
        self.assertEqual(route["primary_design_intelligence"], "impeccable")
        self.assertEqual(route["impeccable_live_copy_agent"], "off")
        backend_only = contextual_routing.recommend("Implement backend-only API endpoint", {}, known)
        self.assertNotIn("primary_design_intelligence", backend_only)


if __name__ == "__main__":
    unittest.main()
