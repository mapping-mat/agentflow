import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from conductor_state import default_state, apply, read_state, save_state
from build_bundle import build

class ConductorStateTests(unittest.TestCase):
    def test_cycle(self):
        initial = default_state()
        active = apply(initial, "activate")
        self.assertTrue(active["enabled"])
        paused = apply(active, "pause")
        self.assertTrue(paused["paused"])
        resumed = apply(paused, "resume")
        self.assertTrue(resumed["enabled"])
        self.assertFalse(resumed["paused"])
        self.assertFalse(apply(resumed, "deactivate")["enabled"])
        self.assertFalse(initial["enabled"])

    def test_no_implicit_resume(self):
        with self.assertRaises(ValueError):
            apply(default_state(), "resume")
        with self.assertRaises(ValueError):
            apply(default_state(), "phase", "execute")

    def test_phase_requires_active_unpaused(self):
        active = apply(default_state(), "activate")
        self.assertEqual("co_design", apply(active, "phase", "co_design")["phase"])
        with self.assertRaises(ValueError):
            apply(apply(active, "pause"), "phase", "execute")

    def test_invalid_state_preserved(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "state.json"
            path.write_text('{"enabled": "oops"}', encoding="utf-8")
            original = path.read_bytes()
            with self.assertRaises(ValueError):
                read_state(path)
            self.assertEqual(original, path.read_bytes())

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "state.json"
            path.write_text(json.dumps(default_state()), encoding="utf-8")
            save_state(path, apply(read_state(path), "activate"))
            self.assertTrue(read_state(path)["enabled"])

class BundleTests(unittest.TestCase):
    def test_distribution_has_two_root_entries_and_all_roles(self):
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / "dist"
            build(target)
            self.assertEqual({"AGENTS.md", ".agentflow"}, {p.name for p in target.iterdir()})
            bundle = target / ".agentflow"
            roles = list((bundle / "roles").glob("af-*/SKILL.md"))
            self.assertEqual(9, len(roles))
            self.assertTrue((bundle / "CONDUCTOR.md").exists())
            self.assertTrue((bundle / "core" / "EXPERIENCE_STANDARD.md").exists())
            self.assertFalse(read_state(bundle / "state.json")["enabled"])

    def test_build_never_overwrites_target(self):
        with tempfile.TemporaryDirectory() as d:
            target = Path(d) / "dist"
            target.mkdir()
            (target / "AGENTS.md").write_text("keep me")
            with self.assertRaises(FileExistsError):
                build(target)
            self.assertEqual("keep me", (target / "AGENTS.md").read_text())

if __name__ == "__main__":
    unittest.main()
