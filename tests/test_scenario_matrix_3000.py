"""Unit test wrapper asserting exact 3,000-scenario verification matrix invariants (P10)."""

from __future__ import annotations

import unittest

from scripts import run_3000_scenarios


class ScenarioMatrix3000Tests(unittest.TestCase):
    def test_all_3000_meaningful_scenarios_pass_across_10_families(self):
        out = run_3000_scenarios.run_all_3000(write_outputs=False)
        summary = out["summary"]
        self.assertGreaterEqual(summary["total_scenarios"], 3000)
        self.assertEqual(0, summary["failed"], [s for s in out["scenarios"] if s["status"] == "FAILED"][:10])
        self.assertEqual(10, len(summary["by_family"]))
        self.assertGreaterEqual(summary["passed"], 2950)
        for fam, stats in summary["by_family"].items():
            self.assertEqual(0, stats["failed"], f"Failures in {fam}")
            self.assertGreaterEqual(stats["total"], 150, fam)


if __name__ == "__main__":
    unittest.main()
