"""P06 Fork-Extend Playbook, Charters, Rebrand Checklists, and Clean-Room OSS Precondition Tests."""

from __future__ import annotations

import unittest
from pathlib import Path

from scripts import validate_skill_pack

ROOT = Path(__file__).resolve().parents[1]


class ForkExtendAndCleanRoomTests(unittest.TestCase):
    def test_fork_playbook_and_four_templates_exist_and_link_cleanly(self):
        playbook = (ROOT / "references" / "fork-extend-playbook.md").read_text("utf-8")
        for token in ("Step 1", "HIDE", "REMOVE", "16 Protected", "FORK_CHARTER.template.md", "REBRAND_CHECKLIST.template.md"):
            self.assertIn(token, playbook)

        reuse = (ROOT / "references" / "source-fork-and-ui-reuse.md").read_text("utf-8")
        self.assertIn("fork-extend-playbook.md", reuse)
        self.assertIn("FORK_CHARTER.template.md", reuse)

        for rel in (
            "templates/FORK_CHARTER.template.md",
            "templates/FORK_CHARTER.example.md",
            "templates/REBRAND_CHECKLIST.template.md",
            "templates/REBRAND_CHECKLIST.example.md",
        ):
            self.assertTrue((ROOT / rel).is_file(), rel)

        self.assertEqual([], validate_skill_pack.check_links(ROOT / "references" / "fork-extend-playbook.md", ROOT))
        self.assertEqual([], validate_skill_pack.check_links(ROOT / "references" / "source-fork-and-ui-reuse.md", ROOT))

    def test_clean_room_skill_has_oss_base_precondition_and_decision_table(self):
        clean_room = (ROOT / "skills" / "clean-room-reference-implementation" / "SKILL.md").read_text("utf-8")
        self.assertIn("OSS Base Precondition", clean_room)
        self.assertIn("Proprietary Closed-Source", clean_room)
        self.assertIn("Strong-Copyleft OSS Base", clean_room)
        self.assertIn("FORK_CHARTER.md", clean_room)
        self.assertEqual(
            [],
            validate_skill_pack.check_links(
                ROOT / "skills" / "clean-room-reference-implementation" / "SKILL.md",
                ROOT,
                include_code=True,
                check_anchors=True,
                reject_self_repo_url=True,
            ),
        )


if __name__ == "__main__":
    unittest.main()
