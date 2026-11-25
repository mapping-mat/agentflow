import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from install import install, BEGIN, END
from upgrade import upgrade


class UpgradeTests(unittest.TestCase):
    def project(self, root):
        project = Path(root)
        install(project)
        return project, project / ".agentflow"

    def test_new_install_has_manifest_excluding_mutable_state(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            manifest = json.loads((af / "manifest.json").read_text())
            self.assertEqual(1, manifest["format"])
            self.assertIn("CONDUCTOR.md", manifest["managed"])
            self.assertNotIn("state.json", manifest["managed"])
            self.assertNotIn("workspace/discovery.md", manifest["managed"])

    def test_dry_run_does_not_modify_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            (af / "workspace").mkdir()
            (af / "workspace" / "discovery.md").write_text("User history")
            before = {p.relative_to(project).as_posix(): p.read_bytes()
                      for p in project.rglob("*") if p.is_file()}
            msg = upgrade(project, dry_run=True)
            after = {p.relative_to(project).as_posix(): p.read_bytes()
                     for p in project.rglob("*") if p.is_file()}
            self.assertIn("DRY RUN", msg)
            self.assertEqual(before, after)

    def test_upgrade_keeps_discovery_and_state_and_custom_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            state = json.loads((af / "state.json").read_text())
            state.update(enabled=True, paused=True, phase="co_design",
                         checkpoint="Important developer decision")
            (af / "state.json").write_text(json.dumps(state))
            (af / "discovery.md").write_text("legacy priceless content", encoding="utf-8")
            (af / "workspace").mkdir()
            (af / "workspace" / "discovery.md").write_text("new priceless content", encoding="utf-8")
            (af / "core" / "user-notes.md").write_text("custom", encoding="utf-8")
            msg = upgrade(project)
            self.assertIn("Backup retained", msg)
            self.assertEqual(state, json.loads((af / "state.json").read_text()))
            self.assertEqual("legacy priceless content", (af / "discovery.md").read_text())
            self.assertEqual("new priceless content", (af / "workspace" / "discovery.md").read_text())
            self.assertEqual("custom", (af / "core" / "user-notes.md").read_text())
            backup = sorted((project / ".agentflow-backups").iterdir())[-1]
            self.assertEqual("legacy priceless content", (backup / ".agentflow" / "discovery.md").read_text())
            self.assertTrue((backup / "AGENTS.md").exists())

    def test_active_unpaused_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            state = json.loads((af / "state.json").read_text())
            state["enabled"] = True
            (af / "state.json").write_text(json.dumps(state))
            with self.assertRaisesRegex(ValueError, "pause or deactivate"):
                upgrade(project, dry_run=True)

    def test_manifest_detects_modified_managed_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            path = af / "CONDUCTOR.md"
            path.write_text(path.read_text() + "\ncustom edit\n")
            with self.assertRaisesRegex(ValueError, "manifest"):
                upgrade(project, dry_run=True)
            self.assertIn("Backup retained", upgrade(project, accept_modified=True))
            backup = sorted((project / ".agentflow-backups").iterdir())[-1]
            self.assertIn("custom edit", (backup / ".agentflow" / "CONDUCTOR.md").read_text())

    def test_legacy_requires_explicit_opt_in_and_preserves_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            (af / "manifest.json").unlink()
            (af / "discovery.md").write_text("preserve me")
            root_bytes = (project / "AGENTS.md").read_bytes()
            with self.assertRaisesRegex(ValueError, "Legacy"):
                upgrade(project, dry_run=True)
            self.assertIn("DRY RUN", upgrade(project, dry_run=True, accept_legacy=True))
            upgrade(project, accept_legacy=True)
            self.assertEqual("preserve me", (af / "discovery.md").read_text())
            self.assertEqual(root_bytes, (project / "AGENTS.md").read_bytes())
            self.assertTrue((af / "manifest.json").exists())

    def test_custom_root_instruction_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "AGENTS.md").write_text("# My project\nNever touch production.\n")
            install(project)
            af = project / ".agentflow"
            (af / "workspace").mkdir()
            (af / "workspace" / "discovery.md").write_text("meaningful content")
            upgrade(project)
            root = (project / "AGENTS.md").read_text()
            self.assertIn("Never touch production.", root)
            self.assertEqual(1, root.count(BEGIN))
            self.assertEqual(1, root.count(END))
            self.assertIn("meaningful content", (af / "workspace" / "discovery.md").read_text())

    def test_rollback_when_root_replacement_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            (af / "discovery.md").write_text("do not lose")
            original_root = (project / "AGENTS.md").read_bytes()
            original_manifest = (af / "manifest.json").read_bytes()
            from upgrade import os as upgrade_os
            real_replace = upgrade_os.replace
            def fail_once(src, dst):
                if str(src).endswith("AGENTS.md.next"):
                    raise OSError("injected failure")
                return real_replace(src, dst)
            with mock.patch("upgrade.os.replace", side_effect=fail_once):
                with self.assertRaisesRegex(OSError, "injected failure"):
                    upgrade(project)
            self.assertEqual("do not lose", (af / "discovery.md").read_text())
            self.assertEqual(original_manifest, (af / "manifest.json").read_bytes())
            self.assertEqual(original_root, (project / "AGENTS.md").read_bytes())
            self.assertFalse((project / ".agentflow-upgrade.lock").exists())

    def test_untracked_file_collision_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            manifest = json.loads((af / "manifest.json").read_text())
            rel = "CONDUCTOR.md"
            del manifest["managed"][rel]
            (af / "manifest.json").write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "collides"):
                upgrade(project, dry_run=True)

    def test_concurrent_discovery_edit_refuses_upgrade(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            discovery = af / "discovery.md"
            discovery.write_text("original")
            import upgrade as upgrade_module
            prepare = upgrade_module.prepare_tree
            def concurrent_edit(*args, **kwargs):
                staged = prepare(*args, **kwargs)
                discovery.write_text("newer user discovery")
                return staged
            with mock.patch("upgrade.prepare_tree", side_effect=concurrent_edit):
                with self.assertRaisesRegex(RuntimeError, "Project changed during staging"):
                    upgrade(project)
            self.assertEqual("newer user discovery", discovery.read_text())
            self.assertFalse((project / ".agentflow-upgrade.lock").exists())

    def test_legacy_symlink_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            project, af = self.project(tmp)
            target = project / "external.txt"
            target.write_text("safe")
            link = af / "external-link"
            try:
                link.symlink_to(target)
            except (OSError, NotImplementedError):
                self.skipTest("Symlink creation unavailable on this platform")
            with self.assertRaisesRegex(ValueError, "Symlink"):
                upgrade(project, dry_run=True)
            self.assertEqual("safe", target.read_text())


if __name__ == "__main__":
    unittest.main()
