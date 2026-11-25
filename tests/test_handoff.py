"""Verify state-changing commands produce a conversational handoff."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from conductor_state import default_state, handoff, main

class HandoffTests(unittest.TestCase):
    def run_command(self, command, initial):
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.json"
            state.write_text(json.dumps(initial), encoding="utf-8")
            stream = io.StringIO()
            with contextlib.redirect_stdout(stream):
                result = main([command, "--state", str(state)])
            self.assertEqual(0, result)
            return stream.getvalue()

    def test_first_question(self):
        self.assertTrue(handoff(default_state()).endswith("?"))

    def test_activate_outputs_handoff(self):
        output = self.run_command("activate", default_state())
        self.assertIn("GUIDED HANDOFF", output)
        self.assertIn("What would you like", output)

    def test_activate_again_still_outputs_handoff(self):
        output = self.run_command("activate", dict(default_state(), enabled=True))
        self.assertIn("GUIDED HANDOFF", output)

    def test_resume_outputs_handoff(self):
        output = self.run_command("resume", dict(default_state(), enabled=True, paused=True))
        self.assertIn("GUIDED HANDOFF", output)

    def test_status_still_returns_only_json(self):
        output = self.run_command("status", default_state())
        self.assertNotIn("GUIDED HANDOFF", output)
        self.assertFalse(json.loads(output)["enabled"])

if __name__ == "__main__":
    unittest.main()
