"""Structural and bundle regression tests; not model-behavior validation."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_bundle import build

TRAITS = {
    "visionary": "Curiosity",
    "experience-designer": "Empathy",
    "architect": "Pragmatic creativity",
    "planner": "Foresight",
    "orchestrator": "Disciplined adaptability",
    "adjudicator": "Impartiality",
    "critic": "Constructive skepticism",
    "tactician": "Craftsmanship",
    "tester": "Scientific rigor",
}

class CognitiveCharacterTests(unittest.TestCase):
    def test_each_role_has_trait_restraint_and_collaboration(self):
        for role, trait in TRAITS.items():
            with self.subTest(role=role):
                text = (ROOT / ".agents" / "skills" / ("af-" + role) / "SKILL.md").read_text()
                self.assertIn("Cognitive character", text)
                self.assertIn(trait, text)
                self.assertIn("Counterbalance", text)
                self.assertIn("Constructive tension", text)

    def test_distribution_contains_character_and_continuity(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bundle"
            build(path)
            core = path / ".agentflow" / "core"
            self.assertTrue((core / "COGNITIVE_CHARACTER.md").is_file())
            self.assertTrue((core / "DISCOVERY_CONTINUITY.md").is_file())
            conductor = (path / ".agentflow" / "CONDUCTOR.md").read_text()
            self.assertIn("synthesis checkpoint", conductor)
            self.assertIn(".agentflow/workspace/discovery.md", conductor)
            self.assertIn("DISCOVERY_CONTINUITY.md", (path / "AGENTS.md").read_text())
            for role in TRAITS:
                text = (path / ".agentflow" / "roles" / ("af-" + role) / "SKILL.md").read_text()
                self.assertIn(".agentflow/core/COGNITIVE_CHARACTER.md", text)

    def test_framework_does_not_ship_project_discovery(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bundle"
            build(path)
            self.assertFalse((path / ".agentflow" / "workspace" / "discovery.md").exists())
            self.assertFalse((path / ".agentflow" / "discovery.md").exists())

if __name__ == "__main__":
    unittest.main()
