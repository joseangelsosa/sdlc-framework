import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sync
import visor_support as visor
import import_visor


class VisorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.repo, self.project = root / "source", root / "consumer"
        self.repo.mkdir()
        self.project.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.com")
        self.bundle_meta, self.content = visor.read_bundle((Path(__file__).resolve().parents[3] / visor.BUNDLE).read_bytes())
        self.publish("v1.0.0", self.bundle_meta, self.content)

    def git(self, *args):
        return subprocess.check_output(["git", "-c", "core.hooksPath=" + os.devnull, *args],
                                       cwd=self.repo, stderr=subprocess.DEVNULL).decode().strip()

    @staticmethod
    def write(root, name, data):
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode())

    def publish(self, tag, meta, content):
        for name in sync.REQUIRED - {sync.MANIFEST}:
            self.write(self.repo, name, "required")
        self.write(self.repo, visor.BUNDLE, visor.render_bundle(meta, content.decode()))
        self.write(self.repo, sync.MANIFEST, json.dumps({"schema_version": 1,
                   "files": sorted(sync.REQUIRED | {visor.BUNDLE})}))
        self.git("add", ".")
        self.git("commit", "-qm", tag)
        self.git("tag", tag)

    def next_bundle(self, version="v0.2.0", content=None):
        content = self.content if content is None else content
        return dict(self.bundle_meta, version=version, commit="a" * 40,
                    blob=visor.git_blob(content), sha256=visor.sha256(content)), content

    def plan(self, **kwargs):
        return sync.make_plan(self.project, str(self.repo), **kwargs)

    def apply(self, plan, **kwargs):
        return sync.apply(self.project, str(self.repo), None, plan["approval"], **kwargs)

    def initialize_without_visor(self):
        self.apply(self.plan(visor="disable"), visor="disable")

    def test_optional_enable_disable_and_preserve_neighbors(self):
        self.apply(self.plan())
        self.assertEqual((self.project / visor.SKILL).read_bytes(), self.content)
        self.assertTrue(sync.read_lock(self.project)["visor"]["enabled"])
        self.apply(self.plan(visor="disable"), visor="disable")
        self.assertFalse((self.project / visor.SKILL).exists())
        self.assertFalse(sync.read_lock(self.project)["visor"]["enabled"])
        neighbor = ".agents/skills/ver-prueba-en-directo/local.txt"
        self.write(self.project, neighbor, "local")
        plan = self.plan(visor="enable")
        self.assertEqual(plan["action"], "configure")
        self.apply(plan, visor="enable")
        self.assertEqual((self.project / visor.SKILL).read_bytes(), self.content)
        self.apply(self.plan(visor="disable"), visor="disable")
        self.assertFalse((self.project / visor.SKILL).exists())
        self.assertEqual((self.project / neighbor).read_text(), "local")

    def test_update_notice_for_enabled_disabled_and_identical_bytes(self):
        self.apply(self.plan())
        self.apply(self.plan(visor="enable"), visor="enable")
        meta, content = self.next_bundle()
        self.publish("v1.1.0", meta, content)
        plan = self.plan()
        self.assertEqual(plan["visor_update"]["previous_version"], "v0.1.0")
        self.assertEqual(plan["visor_update"]["new_version"], "v0.2.0")
        self.assertEqual(plan["visor_update"]["affected_files"], [visor.SKILL])
        self.assertFalse(plan["visor_update"]["writes_active_skill"])
        self.assertEqual(sync.ensure(self.project, str(self.repo))["visor_update"], plan["visor_update"])
        self.apply(self.plan(visor="disable"), visor="disable")
        meta, content = self.next_bundle("v0.3.0", self.content + b"\n")
        self.publish("v1.2.0", meta, content)
        plan = self.plan()
        self.assertFalse(plan["visor_update"]["enabled"])
        self.apply(plan)
        self.assertFalse((self.project / visor.SKILL).exists())

    def test_update_active_content_and_preserve_manual_copy(self):
        self.initialize_without_visor()
        self.write(self.project, visor.SKILL, "manual")
        meta, content = self.next_bundle(content=self.content + b"\n")
        self.publish("v1.1.0", meta, content)
        self.apply(self.plan())
        self.assertEqual((self.project / visor.SKILL).read_text(), "manual")
        plan = self.plan(visor="enable")
        self.assertIn(visor.SKILL, plan["conflicts"])
        with self.assertRaisesRegex(ValueError, "conflictos"):
            self.apply(plan, visor="enable")
        (self.project / visor.SKILL).unlink()
        self.apply(self.plan(visor="enable"), visor="enable")
        self.assertEqual((self.project / visor.SKILL).read_bytes(), content)

    def test_active_update_replaces_only_verified_copy(self):
        self.apply(self.plan())
        self.apply(self.plan(visor="enable"), visor="enable")
        meta, content = self.next_bundle(content=self.content + b"\n")
        self.publish("v1.1.0", meta, content)
        plan = self.plan()
        self.assertTrue(plan["visor_update"]["writes_active_skill"])
        self.apply(plan)
        self.assertEqual((self.project / visor.SKILL).read_bytes(), content)

    def test_legacy_lock_recovers_bundled_version_after_old_sync(self):
        self.apply(self.plan())
        lock = sync.read_lock(self.project)
        del lock["visor"]  # Registro que produce sync v1.11 al recibir el paquete.
        self.write(self.project, sync.LOCK, json.dumps(lock))
        (self.project / visor.SKILL).unlink()
        result = sync.ensure(self.project, str(self.repo))
        self.assertTrue(result["visor_update"]["enabled"])
        self.assertEqual((self.project / visor.SKILL).read_bytes(), self.content)
        lock = sync.read_lock(self.project)
        del lock["visor"]
        self.write(self.project, sync.LOCK, json.dumps(lock))
        (self.project / visor.SKILL).unlink()
        meta, content = self.next_bundle()
        self.publish("v1.1.0", meta, content)
        plan = self.plan()
        self.assertEqual(plan["visor_update"]["previous_version"], "v0.1.0")
        self.assertEqual(plan["visor_update"]["new_version"], "v0.2.0")
        self.assertTrue(plan["visor_update"]["enabled"])
        self.apply(plan)

    def test_valid_plan_becomes_stale_after_selection_changes(self):
        self.initialize_without_visor()
        original = self.plan(visor="enable")
        self.apply(original, visor="enable")
        self.assertFalse(self.plan(visor="enable")["conflicts"])
        with self.assertRaisesRegex(ValueError, "obsoleto"):
            self.apply(original, visor="enable")

    def test_import_pinned_git_source(self):
        self.write(self.repo, visor.SOURCE_PATH, self.content)
        self.git("add", ".")
        self.git("commit", "-qm", "official fixture")
        commit = self.git("rev-parse", "HEAD")
        self.git("tag", "v0.1.0")
        (self.project / "tools/sdlc").mkdir(parents=True)
        original_git = import_visor.git

        def local_git(root, *args):
            return original_git(root, *(str(self.repo) if arg == visor.SOURCE else arg for arg in args))

        with patch.object(import_visor, "git", side_effect=local_git):
            import_visor.import_bundle("v0.1.0", commit, visor.sha256(self.content), self.project)
            with self.assertRaisesRegex(ValueError, "huella"):
                import_visor.import_bundle("v0.1.0", commit, "0" * 64, self.project)
            with self.assertRaisesRegex(ValueError, "commit"):
                import_visor.import_bundle("v0.1.0", "0" * 40, visor.sha256(self.content), self.project)
        meta, content = visor.read_bundle((self.project / visor.BUNDLE).read_bytes())
        self.assertEqual((meta["commit"], content), (commit, self.content))

    def test_official_skill_checks_doctor_on_every_use(self):
        instructions = self.content.decode()
        self.assertIn("visor-pruebas integrate doctor", instructions)
        self.assertIn("Tailscale Serve privado", instructions)
        self.assertIn("Si falla, comunica el requisito pendiente", instructions)

    def test_modified_managed_skill_blocks_update_and_removal(self):
        self.apply(self.plan())
        self.apply(self.plan(visor="enable"), visor="enable")
        self.write(self.project, visor.SKILL, "custom")
        plan = self.plan(visor="disable")
        self.assertIn(visor.SKILL, plan["conflicts"])
        self.assertIn("visor_conflict_help", plan)
        with self.assertRaises(ValueError):
            self.apply(plan, visor="disable")
        meta, content = self.next_bundle(content=self.content + b"\n")
        self.publish("v1.1.0", meta, content)
        with self.assertRaisesRegex(ValueError, "conflictos"):
            sync.ensure(self.project, str(self.repo))
        self.assertEqual((self.project / visor.SKILL).read_text(), "custom")
        self.assertEqual(sync.read_lock(self.project)["version"], "v1.0.0")

    def test_stale_plan_and_manual_identical_or_symlink(self):
        self.initialize_without_visor()
        plan = self.plan(visor="enable")
        self.write(self.project, visor.SKILL, self.content)
        self.assertIn(visor.SKILL, self.plan(visor="enable")["conflicts"])
        with self.assertRaises(ValueError):
            self.apply(plan, visor="enable")
        (self.project / visor.SKILL).unlink()
        (self.project / visor.SKILL).symlink_to(self.repo / visor.BUNDLE)
        with self.assertRaisesRegex(ValueError, "simbólico"):
            self.plan(visor="enable")

    def test_bundle_integrity_and_immutable_version(self):
        with self.assertRaises(ValueError):
            visor.read_bundle(b"import os\n")
        with self.assertRaises(ValueError):
            visor.render_bundle(self.bundle_meta, "altered")
        self.apply(self.plan())
        meta, content = self.next_bundle("v0.1.0", self.content + b"\n")
        self.publish("v1.1.0", meta, content)
        with self.assertRaisesRegex(ValueError, "procedencia"):
            self.plan()

    def test_sync_never_executes_cli(self):
        with patch.object(visor, "doctor", side_effect=AssertionError("CLI invocada")):
            self.apply(self.plan())
            self.apply(self.plan(visor="enable"), visor="enable")
            meta, content = self.next_bundle()
            self.publish("v1.1.0", meta, content)
            self.assertIn("visor_update", sync.ensure(self.project, str(self.repo)))
            self.assertEqual(sync.ensure(self.project, str(self.repo))["action"], "current")

    def test_manifest_paths_accepted_by_v111(self):
        legacy = re.compile(r"(?:\.agents/skills/(?:sdlc(?:-[a-z0-9-]+)?|sync)/SKILL\.md"
                            r"|\.codex/agents/sdlc-[a-z0-9-]+\.toml|\.codex/config\.toml"
                            r"|tools/sdlc/model-policy\.json|tools/sdlc/[a-z][a-z0-9_]*\.py"
                            r"|tools/sdlc/framework-manifest\.json|templates/codex/hooks\.json)\Z")
        manifest = json.loads((Path(__file__).resolve().parents[3] / sync.MANIFEST).read_bytes())
        self.assertTrue(all(legacy.fullmatch(name) for name in manifest["files"]))
        self.assertNotIn(visor.SKILL, manifest["files"])


class DoctorTests(unittest.TestCase):
    def test_contract_and_private_serve(self):
        good = {"version": 1, "ok": True, "contract": 1, "capabilities": sorted(visor.CAPABILITIES), "tailscale": True}
        for data, valid in ((good, True), (dict(good, contract=2), False),
                            (dict(good, tailscale=False), False), (dict(good, capabilities=[]), False)):
            with self.subTest(data=data), patch.object(visor.subprocess, "run", return_value=
                    subprocess.CompletedProcess([], 0, json.dumps(data), "")) as run:
                if valid:
                    self.assertTrue(visor.doctor()["compatible"])
                else:
                    with self.assertRaises(ValueError):
                        visor.doctor()
                self.assertEqual(run.call_args.args[0], ["visor-pruebas", "integrate", "doctor"])
        with patch.object(visor.subprocess, "run", side_effect=FileNotFoundError):
            with self.assertRaisesRegex(ValueError, "guía oficial"):
                visor.doctor()


if __name__ == "__main__":
    unittest.main()
