"""Static packaging regression guard; live conversational behavior still needs Codex testing."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_bundle import build

class OnboardingContractTests(unittest.TestCase):
    def test_bundled_entry_point_requires_guided_first_response(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "bundle"
            build(output)
            entry = (output / "AGENTS.md").read_text(encoding="utf-8")
            conductor = (output / ".agentflow" / "CONDUCTOR.md").read_text(encoding="utf-8")
            experience = (output / ".agentflow" / "CONDUCTOR_EXPERIENCE.md").read_text(encoding="utf-8")
            self.assertIn("same response", entry)
            self.assertIn("Mandatory first response after activation", conductor)
            self.assertIn("Mandatory first response after resume", conductor)
            self.assertIn("EXP-AF-011", experience)
            self.assertIn("EXP-AF-012", experience)
            self.assertIn("a specific intake question", experience)

if __name__ == "__main__":
    unittest.main()
