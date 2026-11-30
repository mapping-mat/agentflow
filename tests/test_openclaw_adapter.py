"""OpenClaw adapter boundary tests: no OpenClaw runtime needed."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from install import install
from openclaw_adapter import prepare, BEGIN


class OpenClawAdapterTests(unittest.TestCase):
    def setup_project(self, root):
        project = root / "application"
        project.mkdir()
        install(project)
        workspace = root / "openclaw-agent-workspace"
        workspace.mkdir()
        return project, workspace

    @staticmethod
    def snapshot(path):
        return {
            p.relative_to(path).as_posix(): p.read_bytes()
            for p in path.rglob("*") if p.is_file()
        }

    def test_dry_run_does_not_change_either_workspace(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, workspace = self.setup_project(Path(tmp))
            (workspace / "AGENTS.md").write_text("Keep my existing notes!\n")
            project_before = self.snapshot(project)
            workspace_before = self.snapshot(workspace)
            result = prepare(project, workspace, dry_run=True)
            self.assertIn("DRY RUN", result)
            self.assertEqual(project_before, self.snapshot(project))
            self.assertEqual(workspace_before, self.snapshot(workspace))

    def test_install_keeps_codex_files_byte_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, workspace = self.setup_project(Path(tmp))
            (workspace / "AGENTS.md").write_text("# Existing OpenClaw instructions\n")
            project_before = self.snapshot(project)
            prepare(project, workspace)
            self.assertEqual(project_before, self.snapshot(project))
            instructions = (workspace / "AGENTS.md").read_text()
            self.assertTrue(instructions.startswith("# Existing OpenClaw instructions"))
            self.assertIn(BEGIN, instructions)
            self.assertEqual(9, len(list((workspace / "skills").glob("af-*/SKILL.md"))))
            role = (workspace / "skills" / "af-experience-designer" / "SKILL.md").read_text()
            self.assertIn(".agentflow/core/EXPERIENCE_STANDARD.md", role)

    def test_duplicate_install_refused_without_modification(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, workspace = self.setup_project(Path(tmp))
            prepare(project, workspace)
            old = self.snapshot(workspace)
            with self.assertRaises(ValueError):
                prepare(project, workspace)
            self.assertEqual(old, self.snapshot(workspace))

    def test_skill_name_collision_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, workspace = self.setup_project(Path(tmp))
            existing = workspace / "skills" / "af-visionary"
            existing.mkdir(parents=True)
            (existing / "SKILL.md").write_text("custom")
            with self.assertRaises(FileExistsError):
                prepare(project, workspace)
            self.assertEqual("custom", (existing / "SKILL.md").read_text())
            self.assertFalse((workspace / "AGENTS.md").exists())

    def test_nested_workspace_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            install(project)
            nested = project / "openclaw-agent"
            nested.mkdir()
            with self.assertRaises(ValueError):
                prepare(project, nested)


if __name__ == "__main__":
    unittest.main()
