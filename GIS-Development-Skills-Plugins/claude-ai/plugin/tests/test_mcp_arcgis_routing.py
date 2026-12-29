"""Offline T1 tests for ArcGIS Pro MCP, Esri Free-First gating, and EO capabilities (Plan 0012 · Phase 2)."""
import json
from pathlib import Path
import unittest

from scripts import mcp_tool_router

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples" / "mcp-tool-routing"


class McpArcgisRoutingTests(unittest.TestCase):
    def test_registry_v11_contains_all_8_arcgis_esri_eo_capabilities(self):
        reg = json.loads((ROOT / "references" / "mcp-capability-registry.json").read_text(encoding="utf-8"))
        self.assertEqual(reg["schema_version"], "1.1")
        ids = {c["id"]: set(c["side_effects"]) for c in reg["capabilities"]}
        expected = {
            "arcgis.pro.session.inspect": {"read"},
            "arcgis.pro.map.style_layout": {"write"},
            "arcgis.pro.gp.execute": {"execute", "write"},
            "arcgis.pro.arcpy.eval": {"execute", "write", "high_risk"},
            "esri.location.services.query": {"network", "read", "billable"},
            "esri.enterprise.portal.invoke": {"network", "execute"},
            "eo.federated.search": {"network", "read"},
            "eo.federated.stream_cog": {"network", "write"},
        }
        for cap, effects in expected.items():
            self.assertIn(cap, ids)
            self.assertEqual(ids[cap], effects)

    def test_arcgis_pro_live_mcp_plan_blocks_disabled_arcpy_eval_and_never_executes(self):
        plan = json.loads((EXAMPLES / "arcgis-pro-live-mcp.plan.json").read_text(encoding="utf-8"))
        inv = json.loads((EXAMPLES / "arcgis-pro-live-mcp.inventory.json").read_text(encoding="utf-8"))
        out = mcp_tool_router.route_plan(plan, inv)
        self.assertFalse(out["can_execute"])
        self.assertFalse(out["inventory_authenticated"])
        self.assertFalse(out["server_connections_tested"])
        by_task = {row["task_id"]: row for row in out["task_routes"]}

        self.assertEqual(by_task["inspect-aprx"]["status"], "NEEDS_HOST_PREFLIGHT")
        self.assertEqual(by_task["inspect-aprx"]["requirements"][0]["candidate_protocol"], "mcp")
        # GP execute prefers MCP and preserves native headless fallback
        gp_req = by_task["buffer-copy"]["requirements"][0]
        self.assertEqual(gp_req["candidate_tool_id"], "mcp.arcgis_pro.local_127_0_0_1.gp_dual_key")
        self.assertIn("native.arcgispro_py3.gp_headless", gp_req["fallback_tool_ids"])
        # High-risk ArcPy eval is disabled in inventory -> BLOCKED_NO_TOOL + disabled_by_default flag
        eval_task = by_task["blocked-arcpy-eval"]
        self.assertEqual(eval_task["status"], "BLOCKED_NO_TOOL")
        self.assertTrue(eval_task["requirements"][0]["disabled_by_default"])
        self.assertIn("high_risk", eval_task["requirements"][0]["security_flags"])

    def test_esri_mcp_free_first_plan_enforces_billable_disclosure_and_no_execution(self):
        plan = json.loads((EXAMPLES / "esri-mcp-free-first.plan.json").read_text(encoding="utf-8"))
        inv = json.loads((EXAMPLES / "arcgis-pro-live-mcp.inventory.json").read_text(encoding="utf-8"))
        out = mcp_tool_router.route_plan(plan, inv)
        self.assertFalse(out["can_execute"])
        self.assertEqual(out["blocked_requirements"], 0)
        by_task = {row["task_id"]: row for row in out["task_routes"]}

        eo_reqs = by_task["free-first-eo-search"]["requirements"]
        self.assertEqual(eo_reqs[0]["candidate_tool_id"], "native.pygeofetch.open_stac")
        self.assertFalse(eo_reqs[0]["requires_free_first_disclosure"])

        esri_req = by_task["opt-in-esri-location"]["requirements"][0]
        self.assertTrue(esri_req["requires_free_first_disclosure"])
        self.assertIn("billable", esri_req["security_flags"])
        self.assertFalse(esri_req["can_execute"])


if __name__ == "__main__":
    unittest.main()
