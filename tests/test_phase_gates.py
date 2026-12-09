"""P09 security hardening (Bandit B314/B608 fix), safe XML parsing, and non-bypassable phase gate tests."""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts import check_phase_gate
from scripts import gis_ui_command_audit
from scripts import inventory_ui_actions
from scripts import project_governance
from scripts import project_readiness
from scripts import project_structure
from scripts import safe_xml

ROOT = Path(__file__).resolve().parents[1]


class PhaseGatesAndSecurityHardeningTests(unittest.TestCase):
    def test_safe_xml_blocks_xxe_doctype_and_parses_clean_ui_and_xaml(self):
        with self.assertRaises(ValueError):
            safe_xml.parse_xml_safe('<?xml version="1.0"?><!DOCTYPE foo [<!ENTITY xxe "bad">]><root>&xxe;</root>')
        with self.assertRaises(ValueError):
            gis_ui_command_audit.scan_xaml('<!DOCTYPE note><Button Content="Hi"/>', "bad.xaml")

        elem = safe_xml.parse_xml_safe('<Button AutomationId="btnRun" Content="Run" />')
        self.assertEqual("btnRun", elem.get("AutomationId"))
        entries = gis_ui_command_audit.scan_xaml('<Window><Button AutomationId="btnOpen" Command="OpenCmd"/></Window>', "Main.xaml")
        self.assertEqual(1, len(entries))
        self.assertEqual("btnOpen", entries[0]["command_id"])
        self.assertIsNotNone(project_readiness.xml_project('<Project Sdk="Microsoft.NET.Sdk"></Project>'))

    def test_rule_block_preserved_identically_without_bandit_b608(self):
        block = project_governance.rule_block()
        self.assertTrue(block.startswith(project_governance.MANAGED))
        self.assertIn("Never edit, move, delete or write outputs", block)

    def test_phase_gate_rejects_forged_approval_stale_commit_and_security_bypass(self):
        git_exe = project_structure.resolve_git_executable()
        self.assertIsNotNone(git_exe)
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run([git_exe, "-C", str(repo), "init"], check=True, capture_output=True)
            subprocess.run([git_exe, "-C", str(repo), "config", "user.email", "qa@example.com"], check=True, capture_output=True)
            subprocess.run([git_exe, "-C", str(repo), "config", "user.name", "QA"], check=True, capture_output=True)
            (repo / "README.md").write_text("# Demo\n", encoding="utf-8")
            subprocess.run([git_exe, "-C", str(repo), "add", "README.md"], check=True, capture_output=True)
            subprocess.run([git_exe, "-C", str(repo), "commit", "-m", "init"], check=True, capture_output=True)
            head = subprocess.run([git_exe, "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()

            (repo / "SPIKE_REPORT.md").write_text("# Spike\n- **Verdict:** PASSED\n", encoding="utf-8")
            shutil.copy2(ROOT / "templates" / "ENGINE_DECISION.example.md", repo / "ENGINE_DECISION.md")
            dec_text = (repo / "ENGINE_DECISION.md").read_text("utf-8").replace("templates/SPIKE_REPORT.example.md", "SPIKE_REPORT.md")
            (repo / "ENGINE_DECISION.md").write_text(dec_text, encoding="utf-8")

            valid = {
                "commit_sha": head,
                "reasoning_depth": "L3",
                "work_kind": "fork-extend",
                "engine_decision_ref": "ENGINE_DECISION.md",
                "approval": {"approved_by_user": True, "live_host_confirmation": True, "journal_record_id": "0001"},
                "security_gate": {"triggered": True, "status": "PASSED", "bypassed": False},
            }
            self.assertEqual("PASS", check_phase_gate.evaluate_gate(valid, project_root=repo, verify_journal=False)["status"])

            # Forged JSON approval without live confirmation/journal
            forged = json.loads(json.dumps(valid))
            forged["approval"] = {"approved_by_user": True}
            r_forged = check_phase_gate.evaluate_gate(forged, project_root=repo, verify_journal=False)
            self.assertEqual("FAIL", r_forged["status"])

            # Stale commit hash
            stale = json.loads(json.dumps(valid))
            stale["commit_sha"] = "0" * 40
            self.assertEqual("FAIL", check_phase_gate.evaluate_gate(stale, project_root=repo, verify_journal=False)["status"])

            # Security bypass attempt
            bypass = json.loads(json.dumps(valid))
            bypass["security_gate"] = {"triggered": True, "status": "SKIPPED", "bypassed": True}
            self.assertEqual("FAIL", check_phase_gate.evaluate_gate(bypass, project_root=repo, verify_journal=False)["status"])


if __name__ == "__main__":
    unittest.main()
