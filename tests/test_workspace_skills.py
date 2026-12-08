import json
import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / ".github" / "skills" / "handwriting-grading"


class WorkspaceSkillTests(unittest.TestCase):
    def test_core_stages_are_non_skippable_and_only_add_ons_offer_skip(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertLess(text.index("## Mandatory task decisions"), text.index("## Prerequisites"))
        contract = " ".join(text.split("## Mandatory task decisions", 1)[1].split("## ", 1)[0].split())
        for rule in (
            "Core stages are mandatory and cannot be skipped.",
            "Do not offer skip for core stages or applicable safety gates.",
            "declines a required action or its cost, pause or stop",
            "Use grouped add-on menus, not a skip question at every step.",
            "Wait for an explicit menu response; do not preselect proceed",
            "Only an explicit submission has that meaning.",
            "do not ask settled questions again",
            "Unresolved extras do not block unrelated core work",
            "not a skip question",
            "a default, an existing artifact or missing configuration",
            "applies only to listed selectable add-ons, never core stages or applicable gates.",
            "Never skip required identity checks, human approvals or safety gates",
            "Selecting proceed is not paid consent",
            "workflow is paused, not complete",
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, contract)
        core = text.split("## Non-skippable core stages", 1)[1].split("\n## ", 1)[0]
        core_tasks = set(re.findall(r"^\| ([^|]+?) \|", core, re.M))
        required_core = {
            "Input validation", "Rubric preparation and approval", "Region setup and approval",
            "Metadata identity gate", "Grading", "Human score review and approval",
            "Attendance review and approval", "AI analysis review and approval",
            "Paid-stage preview and cost consent", "Email review and dispatch consent",
            "Cleanup backup and deletion consent",
        }
        self.assertFalse(required_core - core_tasks)
        self.assertNotIn("or skip", core.lower())
        self.assertNotIn("Offering every task and obtaining a proceed-or-skip", text)
        self.assertNotIn("For each unresolved add-on", text)
        self.assertNotIn("Stop for unresolved", text)
        self.assertNotIn("obtain a decision to skip those too", text)
        checklist = text.split("## Required task checklist", 1)[1].split("\n## ", 1)[0]
        tasks = set(re.findall(r"^\| ([^|]+?) \|", checklist, re.M))
        required = {
            "Printable answer sheets", "Reviewed attendance",
            "Cited rubric fact-checking", "Answer grouping",
            "Standard reports", "Statistics and plots", "AI feedback", "Word/PPT reports",
            "Visual infographics", "Moodle/LMS export", "Email distribution", "Retention/archive/cleanup",
        }
        self.assertFalse(required - tasks, f"Missing mandatory task decisions: {required - tasks}")
        self.assertFalse({"Rubric preparation", "Region setup"} & tasks)
        for name in ("workflow.md", "grading.md", "flow-and-parity.md"):
            with self.subTest(reference=name):
                reference = (SKILL / "references" / name).read_text(encoding="utf-8")
                self.assertIn("grouped add-on menus", reference.lower())
                self.assertNotIn("required proceed-or-skip", reference.lower())
                self.assertNotIn("stop for each unresolved", reference.lower())
                if name != "grading.md":
                    self.assertIn("non-skippable", reference)

    def test_workspace_discovers_skill_without_symlinks(self):
        for directory in (SKILL.parent.parent, SKILL.parent, SKILL):
            with self.subTest(directory=directory):
                self.assertTrue(directory.is_dir())
                self.assertFalse(directory.is_symlink())
        entry_point = SKILL / "SKILL.md"
        self.assertIn(entry_point, list(SKILL.parent.glob("*/SKILL.md")))
        frontmatter = entry_point.read_text(encoding="utf-8").split("---", 2)
        self.assertEqual(frontmatter[0], "")
        metadata = yaml.safe_load(frontmatter[1])
        self.assertEqual(metadata["name"], SKILL.name)
        self.assertIsInstance(metadata["description"], str)
        self.assertTrue(metadata["description"].strip())
        registry = json.loads((ROOT / ".agents" / "skills.json").read_text(encoding="utf-8"))
        registered_skills = [
            path
            for entry in registry["entries"]
            for path in (ROOT / entry["path"]).glob("*/SKILL.md")
        ]
        self.assertIn(entry_point, registered_skills)

    def test_skill_resources_and_relative_links_survive_workspace_layout(self):
        references = SKILL / "references"
        self.assertTrue(references.is_dir())
        self.assertFalse(references.is_symlink())
        for document in SKILL.rglob("*.md"):
            self.assertFalse(document.is_symlink())
            text = document.read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]]+\]\(([^)\s]+)\)", text):
                parsed = urlsplit(target)
                if parsed.scheme or not parsed.path:
                    continue
                with self.subTest(document=document, target=target):
                    self.assertTrue((document.parent / parsed.path).is_file())
