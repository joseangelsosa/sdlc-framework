import json
import os
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sync


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "source"
        self.repo.mkdir()
        self.project = self.root / "project"
        self.project.mkdir()
        self.run_git("init", "-q")
        self.run_git("config", "user.email", "test@example.com")
        self.run_git("config", "user.name", "Test")
        self.component = ".agents/skills/sdlc/SKILL.md"
        self.extra = "tools/sdlc/example.py"
        self.write(self.repo, self.component, "one")
        self.write(self.repo, self.extra, "tool")
        self.required = sync.REQUIRED - {sync.MANIFEST}
        for name in self.required:
            self.write(self.repo, name, "required")
        self.write(self.repo, sync.MANIFEST, json.dumps({
            "schema_version": 1, "files": sorted({self.component, self.extra, sync.MANIFEST} | self.required)
        }))
        self.commit("first")
        self.run_git("tag", "-a", "v1.0.0", "-m", "stable")
        self.run_git("tag", "v2.0.0-rc.1")
        self.source = str(self.repo)

    def run_git(self, *args):
        return subprocess.check_output(["git", "-c", "core.hooksPath=" + os.devnull, *args],
                                       cwd=self.repo, stderr=subprocess.DEVNULL).decode().strip()

    def commit(self, message):
        self.run_git("add", ".")
        self.run_git("commit", "-qm", message)
        return self.run_git("rev-parse", "HEAD")

    @staticmethod
    def write(root, name, data):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data)

    def plan(self, **kwargs):
        return sync.make_plan(self.project, self.source, **kwargs)

    def apply(self, plan, adopt=None):
        return sync.apply(self.project, self.source, adopt, plan["approval"])

    def update_source(self):
        self.write(self.repo, self.component, "two")
        self.commit("feat: update")
        self.run_git("tag", "v1.1.0")

    def test_initialize_current_and_preserve_project(self):
        protected = ["AGENTS.md", "app/main.py", "openspec/specs/app/spec.md",
                     ".sdlc/changes/old/resumen.md", ".codex/config.toml", "pyproject.toml"]
        for name in protected:
            self.write(self.project, name, "owned")
        plan = self.plan()
        self.assertEqual(plan["version"], "v1.0.0")
        with self.assertRaises(ValueError):
            sync.apply(self.project, self.source, None, "wrong")
        self.assertFalse((self.project / sync.LOCK).exists())
        self.apply(plan)
        self.assertEqual((self.project / self.component).read_text(), "one")
        for name in protected:
            self.assertEqual((self.project / name).read_text(), "owned")
        before = (self.project / sync.LOCK).stat().st_mtime_ns
        with patch.object(sync, "Tree", side_effect=AssertionError("unexpected fetch")):
            self.assertEqual(self.plan()["action"], "current")
        self.assertEqual(before, (self.project / sync.LOCK).stat().st_mtime_ns)

    def test_update_conflict_and_stale_approval(self):
        self.apply(self.plan())
        self.update_source()
        plan = self.plan()
        self.assertEqual(plan["action"], "update")
        self.assertTrue(plan["notes"])
        self.write(self.project, self.component, "local")
        with self.assertRaises(ValueError):
            self.apply(plan)
        conflict = self.plan()
        self.assertEqual(conflict["conflicts"], [self.component])
        with self.assertRaises(ValueError):
            self.apply(conflict)
        self.assertEqual((self.project / self.component).read_text(), "local")

    def test_update_and_remove_managed_file(self):
        self.apply(self.plan())
        (self.repo / self.extra).unlink()
        self.write(self.repo, sync.MANIFEST, json.dumps({
            "schema_version": 1, "files": sorted({self.component, sync.MANIFEST} | self.required)
        }))
        self.write(self.repo, self.component, "two")
        self.commit("feat: change")
        self.run_git("tag", "v1.1.0")
        self.apply(self.plan())
        self.assertFalse((self.project / self.extra).exists())
        self.assertEqual((self.project / self.component).read_text(), "two")
        self.assertEqual(self.plan()["action"], "current")

    def test_update_distributes_test_adapter(self):
        self.apply(self.plan())
        adapter = "tools/sdlc/unittest_adapter.py"
        self.write(self.repo, adapter, "adapter")
        self.write(self.repo, sync.MANIFEST, json.dumps({
            "schema_version": 1,
            "files": sorted({self.component, self.extra, sync.MANIFEST, adapter} | self.required)
        }))
        self.commit("fix: distribute adapter")
        self.run_git("tag", "v1.0.1")
        self.apply(self.plan())
        self.assertEqual((self.project / adapter).read_text(), "adapter")
        self.assertIn(adapter, sync.read_lock(self.project)["files"])

    def test_update_distributes_customization_guidance_and_preserves_local_rules(self):
        self.apply(self.plan())
        local_rules = ["AGENTS.md", ".agents/skills/reglas-proyecto/SKILL.md"]
        for name in local_rules:
            self.write(self.project, name, "Reglas propias del proyecto.")

        framework = Path(__file__).resolve().parents[3]
        manifest = json.loads((framework / sync.MANIFEST).read_text())
        distributed = {}
        for skill in ("sdlc", "sdlc-implementar", "sync"):
            name = f".agents/skills/{skill}/SKILL.md"
            self.assertIn(name, manifest["files"])
            content = (framework / name).read_text()
            self.assertIn("fuera de los componentes gestionados por sync", content)
            self.assertIn("perderse", content)
            self.assertIn("`AGENTS.md`", content)
            self.assertIn("skill propia con nombre distinto", content)
            self.assertIn("repositorio de origen", content)
            distributed[name] = content
            self.write(self.repo, name, content)

        files = sorted({self.extra, sync.MANIFEST, *self.required, *distributed})
        self.write(self.repo, sync.MANIFEST, json.dumps({"schema_version": 1, "files": files}))
        self.commit("feat: distribute customization guidance")
        self.run_git("tag", "v1.1.0")
        self.apply(self.plan())

        for name, content in distributed.items():
            self.assertEqual((self.project / name).read_text(), content)
        for name in local_rules:
            self.assertEqual((self.project / name).read_text(), "Reglas propias del proyecto.")
            self.assertNotIn(name, sync.read_lock(self.project)["files"])

    def test_adopt_legacy_without_tag(self):
        self.run_git("rm", sync.MANIFEST)
        old = self.commit("legacy")
        self.run_git("tag", "v1.2.0")
        self.write(self.project, self.component, "one")
        self.write(self.project, self.extra, "tool")
        plan = self.plan(adopt=old)
        self.assertEqual(plan["conflicts"], [])
        self.apply(plan, adopt=old)
        lock = sync.read_lock(self.project)
        self.assertIsNone(lock["version"])
        self.assertEqual(lock["commit"], old)
        self.assertEqual(lock["files"][self.component], sync.digest(b"one"))

    def test_adoption_conflict_and_unknown_origin(self):
        old = self.run_git("rev-parse", "HEAD")
        self.write(self.project, self.component, "edited")
        self.write(self.project, self.extra, "tool")
        plan = self.plan(adopt=old)
        self.assertEqual(plan["conflicts"], [self.component])
        with self.assertRaises(ValueError):
            self.apply(plan, adopt=old)
        self.assertFalse((self.project / sync.LOCK).exists())
        with self.assertRaises(ValueError):
            self.plan(adopt="bad")

    def test_collision_and_symlink(self):
        self.write(self.project, self.component, "owned")
        self.assertIn(self.component, self.plan()["conflicts"])
        (self.project / self.component).unlink()
        (self.project / self.component).symlink_to(self.repo / self.component)
        with self.assertRaises(ValueError):
            self.plan()
        with self.assertRaises(ValueError):
            sync.safe_name("../AGENTS.md")

    def test_local_changes_unchanged_upstream_preserved(self):
        self.apply(self.plan())
        self.write(self.project, self.extra, "custom")
        self.update_source()
        self.apply(self.plan())
        self.assertEqual((self.project / self.extra).read_text(), "custom")

    def test_failed_write_restores_previous_content(self):
        self.apply(self.plan())
        self.update_source()
        plan = self.plan()
        original = sync.replace
        def fail_lock(path, data):
            if path.name == "framework.lock.json":
                raise OSError("disk full")
            return original(path, data)
        with patch.object(sync, "replace", side_effect=fail_lock):
            with self.assertRaises(OSError):
                self.apply(plan)
        self.assertEqual((self.project / self.component).read_text(), "one")
        self.assertEqual(sync.read_lock(self.project)["version"], "v1.0.0")

    def test_failed_rollback_retains_recovery_journal(self):
        self.apply(self.plan())
        self.update_source()
        plan = self.plan()
        original = sync.replace
        original_mkdtemp = tempfile.mkdtemp
        recovery = []

        def track_recovery(*args, **kwargs):
            result = original_mkdtemp(*args, **kwargs)
            if kwargs.get("prefix") == "sdlc-sync-recovery-":
                recovery.append(Path(result))
                self.addCleanup(shutil.rmtree, result, ignore_errors=True)
            return result

        def fail_write_and_restore(path, data):
            if path.name == "framework.lock.json" or (path == (self.project / self.component).resolve() and data == b"one"):
                raise OSError("disk failure")
            return original(path, data)

        with patch.object(sync.tempfile, "mkdtemp", side_effect=track_recovery), \
                patch.object(sync, "replace", side_effect=fail_write_and_restore):
            with self.assertRaisesRegex(ValueError, "Recuperación incompleta"):
                self.apply(plan)
        journal = json.loads((recovery[0] / "journal.json").read_text())
        backup = journal["files"][self.component]["backup"]
        self.assertEqual((recovery[0] / backup).read_bytes(), b"one")
        self.assertEqual(sync.read_lock(self.project)["version"], "v1.0.0")

    def test_invalid_manifest_and_remote_fail_closed(self):
        self.write(self.repo, sync.MANIFEST, json.dumps({
            "schema_version": 1, "files": [sync.MANIFEST, "AGENTS.md"]
        }))
        self.commit("invalid")
        self.run_git("tag", "v1.1.0")
        with self.assertRaises(ValueError):
            self.plan()
        with self.assertRaises(ValueError):
            sync.make_plan(self.project, str(self.root / "missing"))


if __name__ == "__main__":
    unittest.main()
