"""Architecture fitness, module layer decoupling, and Humanizer doc checks (ENG-T01..ENG-T12)."""
from __future__ import annotations

import ast
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ArchitectureFitnessTests(unittest.TestCase):
    def test_scripts_import_graph_acyclic_and_pure_domain_separation(self):
        scripts_dir = ROOT / "scripts"
        py_files = {p.stem: p for p in scripts_dir.glob("*.py") if p.stem != "__init__"}
        adj: dict[str, set[str]] = {name: set() for name in py_files}
        for name, path in py_files.items():
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        mod = alias.name.split(".")[-1]
                        if mod in py_files and mod != name:
                            adj[name].add(mod)
                elif isinstance(node, ast.ImportFrom) and node.module:
                    mod = node.module.split(".")[-1]
                    if mod in py_files and mod != name:
                        adj[name].add(mod)
        # Verify DAG (no cycles inside scripts/ modules)
        state: dict[str, int] = {}
        def has_cycle(u: str) -> bool:
            if state.get(u) == 1:
                return True
            if state.get(u) == 2:
                return False
            state[u] = 1
            for v in adj.get(u, ()):
                if has_cycle(v):
                    return True
            state[u] = 2
            return False
        for node in sorted(adj):
            self.assertFalse(has_cycle(node), f"Import cycle detected starting at {node}")
        # Core auditors must not import bundle builder scripts
        self.assertNotIn("build_skill_bundle", adj.get("security_audit", set()))
        self.assertNotIn("build_skill_bundle", adj.get("intent_router", set()))

    def test_swe_architecture_references_and_humanizer_compliance_preserved(self):
        skill = (ROOT / "skills" / "software-engineering-and-architecture" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("supporting specialist", skill.casefold())
        self.assertIn("architecture-and-fitness.md", skill)
        hum = (ROOT / "references" / "software-engineering" / "humanizer-technical-writing.md").read_text(encoding="utf-8")
        self.assertIn("Preserve Technical Truth", hum)
        self.assertIn("NOT_RUN", hum)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("NOT RUN", (ROOT / "docs" / "HOW_TO_USE.md").read_text(encoding="utf-8"))
        self.assertTrue(len(readme) > 1000)


if __name__ == "__main__":
    unittest.main()
