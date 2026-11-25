import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from install import install, BEGIN, END
from conductor_state import read_state

class InstallTests(unittest.TestCase):
    def test_clean_install_and_no_activation(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "project"
            project.mkdir()
            message = install(project)
            self.assertIn("Installed AgentFlow", message)
            self.assertEqual({"AGENTS.md", ".agentflow"}, {p.name for p in project.iterdir()})
            self.assertFalse(read_state(project / ".agentflow" / "state.json")["enabled"])
            self.assertEqual(9, len(list((project / ".agentflow" / "roles").glob("af-*/SKILL.md"))))

    def test_existing_agents_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            original = "# Existing Project\n\nNever touch production.\n"
            (project / "AGENTS.md").write_text(original, encoding="utf-8")
            install(project)
            merged = (project / "AGENTS.md").read_text(encoding="utf-8")
            self.assertTrue(merged.startswith(original))
            self.assertIn(BEGIN, merged)
            self.assertIn(END, merged)
            self.assertIn("Never touch production.", merged)

    def test_existing_framework_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / ".agentflow").mkdir()
            (project / ".agentflow" / "important.txt").write_text("retain")
            with self.assertRaises(FileExistsError):
                install(project)
            self.assertEqual("retain", (project / ".agentflow" / "important.txt").read_text())
            self.assertFalse((project / "AGENTS.md").exists())

    def test_idempotency_is_safe_refusal(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            install(project)
            before = (project / "AGENTS.md").read_bytes()
            with self.assertRaises(FileExistsError):
                install(project)
            self.assertEqual(before, (project / "AGENTS.md").read_bytes())

    def test_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            message = install(project, dry_run=True)
            self.assertIn("DRY RUN", message)
            self.assertEqual([], list(project.iterdir()))

    def test_missing_project_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(NotADirectoryError):
                install(Path(tmp) / "missing")

    def test_existing_agents_with_marker_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "AGENTS.md").write_text(BEGIN)
            with self.assertRaises(ValueError):
                install(project)
            self.assertFalse((project / ".agentflow").exists())

    def test_uses_installed_core_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            install(project)
            path = project / ".agentflow" / "roles" / "af-experience-designer" / "SKILL.md"
            self.assertIn("`.agentflow/core/EXPERIENCE_STANDARD.md`", path.read_text())

if __name__ == "__main__":
    unittest.main()
