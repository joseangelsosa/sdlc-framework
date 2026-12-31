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
import activity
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

    def test_ensure_creates_record_and_updates_without_rewriting_current(self):
        first = sync.ensure(self.project, self.source)
        self.assertEqual(first["version"], "v1.0.0")
        lock_path = self.project / sync.LOCK
        before = lock_path.stat().st_mtime_ns
        self.assertEqual(sync.ensure(self.project, self.source)["action"], "current")
        self.assertEqual(lock_path.stat().st_mtime_ns, before)
        self.update_source()
        self.assertEqual(sync.ensure(self.project, self.source)["version"], "v1.1.0")
        self.assertEqual(sync.read_lock(self.project)["version"], "v1.1.0")
        self.assertEqual((self.project / self.component).read_text(), "two")

    def test_ensure_preserves_conflicts_and_unregistered_files(self):
        self.write(self.project, self.component, "local")
        with self.assertRaisesRegex(ValueError, "conflictos"):
            sync.ensure(self.project, self.source)
        self.assertFalse((self.project / sync.LOCK).exists())
        self.write(self.project, self.component, "one")
        sync.ensure(self.project, self.source)
        self.write(self.project, self.component, "local")
        self.update_source()
        with self.assertRaisesRegex(ValueError, "conflictos"):
            sync.ensure(self.project, self.source)
        self.assertEqual((self.project / self.component).read_text(), "local")
        self.assertEqual(sync.read_lock(self.project)["version"], "v1.0.0")

    def test_ensure_requires_configuration_and_handles_offline(self):
        self.publish_settings_release()
        with self.assertRaisesRegex(ValueError, "configuración"):
            sync.ensure(self.project, self.source)
        self.assertFalse((self.project / sync.LOCK).exists())
        self.apply_settings(self.plan(answers=self.initial_answers()), self.initial_answers())
        with patch.object(sync, "make_plan", side_effect=ValueError("Git falló en ls-remote (código 1).")):
            result = sync.ensure(self.project, self.source)
        self.assertEqual(result["action"], "unavailable")
        self.assertEqual(result["version"], "v2.0.0")

    def test_git_failures_are_classified_without_disclosing_stderr(self):
        cases = [
            (b"Could not resolve host: example; secret-token", "dns"),
            (b"Authentication failed; secret-token", "access"),
            (b"Failed to connect; secret-token", "connection"),
            (b"unexpected error; secret-token", "unknown"),
        ]
        for stderr, reason in cases:
            with self.subTest(reason=reason):
                result = subprocess.CompletedProcess([], 128, b"", stderr)
                with patch.object(sync.subprocess, "run", return_value=result):
                    with self.assertRaises(sync.GitFailure) as failure:
                        sync.git("ls-remote", "example")
                self.assertEqual(failure.exception.reason, reason)
                self.assertNotIn("secret-token", str(failure.exception))

    def test_ensure_reports_dns_without_changing_installation(self):
        self.publish_settings_release()
        self.apply_settings(self.plan(answers=self.initial_answers()), self.initial_answers())
        before = (self.project / sync.LOCK).read_bytes()
        failure = sync.GitFailure("ls-remote", 128, "dns")
        with patch.object(sync, "make_plan", side_effect=failure):
            result = sync.ensure(self.project, self.source)
        self.assertEqual(result["reason"], "dns")
        self.assertIn("restricción", result["message"])
        self.assertEqual((self.project / sync.LOCK).read_bytes(), before)

    def test_ensure_rejects_moved_tags_and_downgrades(self):
        sync.ensure(self.project, self.source)
        lock = sync.read_lock(self.project)
        for version, commit in (("v1.0.0", "a" * 40), ("v0.9.0", "b" * 40)):
            with self.subTest(version=version), patch.object(sync, "make_plan", return_value={
                "version": version, "commit": commit, "action": "update"
            }):
                with self.assertRaises(ValueError):
                    sync.ensure(self.project, self.source)
        self.assertEqual(sync.read_lock(self.project), lock)

    def test_ensure_leaves_framework_development_tree_untouched(self):
        self.write(self.project, sync.PROJECT, json.dumps({"schema_version": 1, "framework_development": True}))
        subprocess.run(["git", "init", "-q", str(self.project)], check=True)
        subprocess.run(["git", "-C", str(self.project), "-c", "user.name=Test",
                        "-c", "user.email=test@example.com", "-c", "core.hooksPath=" + os.devnull,
                        "commit", "--allow-empty", "-qm", "source"], check=True)
        with patch.object(sync, "make_plan", side_effect=AssertionError("unexpected sync")):
            self.assertEqual(sync.ensure(self.project)["action"], "development")
        self.assertFalse((self.project / sync.LOCK).exists())

    def publish_settings_release(self, version="v2.0.0", *, without_functional_analyst=False):
        framework = Path(__file__).resolve().parents[3]
        manifest = json.loads((framework / sync.MANIFEST).read_text())
        for name in manifest["files"]:
            self.write(self.repo, name, (framework / name).read_text())
        if without_functional_analyst:
            profile = ".codex/agents/sdlc-analista-funcional.toml"
            manifest["files"].remove(profile)
            (self.repo / profile).unlink()
            self.write(self.repo, sync.MANIFEST, json.dumps(manifest))
            policy_path = "tools/sdlc/model-policy.json"
            policy = json.loads((self.repo / policy_path).read_text())
            del policy["roles"]["sdlc-analista-funcional"]
            policy["allowed_models"].remove("gpt-6.1-terra")
            policy["default_model"] = "gpt-6.2-sol"
            policy["roles"]["sdlc-qa"] = "gpt-6-luna"
            policy["roles"]["sdlc-revisor"] = "gpt-6.2-sol"
            self.write(self.repo, policy_path, json.dumps(policy))
            for role, name in activity.model_paths(policy).items():
                template = (self.repo / name).read_text()
                old_model = activity.configured_models(policy)[role]
                self.write(self.repo, name, template.replace(template.splitlines()[0], f'model = "{old_model}"', 1))
        self.commit("feat: release with project settings")
        self.run_git("tag", version)

    def initial_answers(self):
        return {
            "design_patterns": False,
            "max_correction_cycles": 4,
            "responsibility_mode": "single",
            "checks": [{"id": "unit", "argv": ["python3", "-m", "unittest"], "timeout_seconds": 30}],
            "publication": None,
            "models.principal": "gpt-6-luna",
            "models.sdlc-analista-funcional": "gpt-6.2-sol",
            "models.sdlc-qa": "gpt-6.2-sol",
            "models.sdlc-revisor": "gpt-6.2-sol",
        }

    def apply_settings(self, plan, answers):
        return sync.apply(self.project, self.source, None, plan["approval"], answers)

    def test_initial_configuration_requires_explicit_answers(self):
        self.publish_settings_release()
        pending = self.plan()
        self.assertNotIn("approval", pending)
        questions = {q["key"]: q for q in pending["configuration"]["questions"]}
        answers = self.initial_answers()
        self.assertEqual(set(questions), set(answers))
        self.assertEqual(questions["max_correction_cycles"]["recommended"], 2)
        self.assertEqual(questions["models.sdlc-qa"]["options"][0], "gpt-6.2-sol")
        self.assertEqual(questions["models.sdlc-revisor"]["options"][0], "gpt-6.1-terra")
        with self.assertRaisesRegex(ValueError, "decisiones de configuración pendientes"):
            sync.apply(self.project, self.source, None, "arbitrary")
        self.assertFalse((self.project / sync.PROJECT).exists())
        self.assertFalse((self.project / sync.LOCK).exists())

        answers["models.principal"] = "astra"
        invalid = self.plan(answers=answers)["configuration"]["questions"]
        self.assertEqual([(q["key"], q["invalid"]) for q in invalid], [("models.principal", True)])
        with self.assertRaisesRegex(ValueError, "Respuestas desconocidas"):
            self.plan(answers={"unmanaged": True})

    def test_bootstrap_cli_plans_optional_publication_without_external_effects(self):
        self.publish_settings_release()
        tool = Path(sync.__file__)
        answers = self.initial_answers()
        answers["publication"] = {}
        response_file = self.root / "answers.json"

        def cli(*args):
            response_file.write_text(json.dumps(answers))
            result = subprocess.run(
                [sys.executable, "-B", str(tool), "--root", str(self.project),
                 "--source", self.source, "--answers", str(response_file), *args],
                capture_output=True, text=True, check=True,
            )
            return json.loads(result.stdout)

        pending = cli("plan")
        self.assertNotIn("approval", pending)
        keys = {item["key"] for item in pending["configuration"]["questions"]}
        self.assertEqual(keys, {
            "publication.project_name", "publication.prefix", "publication.remote",
            "publication.branch", "publication.owner", "publication.exclude",
        })
        answers.update({"publication.project_name": "demo", "publication.prefix": "",
                        "publication.remote": "origin", "publication.branch": "main",
                        "publication.owner": None, "publication.exclude": ["private/"]})
        plan = cli("plan")
        self.assertEqual(cli("apply", "--approve", plan["approval"])["version"], "v2.0.0")
        saved = json.loads((self.project / sync.PROJECT).read_bytes())
        self.assertEqual(saved["publication"]["exclude"], ["private/"])
        self.assertFalse((self.project / ".git").exists())
        self.assertFalse((self.project / ".codex/hooks.json").exists())

    def test_authorized_configuration_renders_selectable_models_and_remains_current(self):
        self.publish_settings_release()
        answers = self.initial_answers()
        plan = self.plan(answers=answers)
        with self.assertRaisesRegex(ValueError, "plan obsoleto"):
            self.apply_settings(plan, dict(answers, design_patterns=True))
        self.apply_settings(plan, answers)
        lock = sync.read_lock(self.project)
        profile = ".codex/agents/sdlc-revisor.toml"
        self.assertEqual(lock["source_model_files"][profile], sync.local_hash(self.repo, profile))
        self.assertEqual(lock["files"][profile], sync.local_hash(self.project, profile))
        self.assertNotIn(sync.PROJECT, lock["files"])
        report = activity.policy_report(self.project)
        self.assertEqual(report["result"], "ready")
        self.assertEqual(report["assignments"]["principal"], "gpt-6-luna")
        self.assertEqual(report["assignments"]["sdlc-qa"], "gpt-6.2-sol")
        with self.assertRaisesRegex(ValueError, "incumple"):
            activity.record_event(self.project, "example", "start", agent="sdlc-qa",
                                  phase="revisión", requested_model="gpt-6-luna")

        mtime = (self.project / sync.PROJECT).stat().st_mtime_ns
        with patch.object(sync, "Tree", side_effect=AssertionError("unexpected fetch")):
            current = self.plan()
        self.assertEqual(current["action"], "current")
        self.assertEqual(current["configuration"]["questions"], [])
        self.assertEqual(current["configuration"]["models"]["principal"], "gpt-6-luna")
        self.assertEqual(mtime, (self.project / sync.PROJECT).stat().st_mtime_ns)

        revised = {"models.sdlc-qa": "gpt-6-luna"}
        plan = self.plan(answers=revised)
        self.assertEqual(plan["action"], "configure")
        self.apply_settings(plan, revised)
        self.assertEqual(activity.profiles(self.project)["sdlc-qa"]["model"], "gpt-6-luna")

    def test_upgrade_requests_only_new_analyst_and_preserves_existing_models(self):
        self.publish_settings_release(without_functional_analyst=True)
        original = self.initial_answers()
        analyst = "models.sdlc-analista-funcional"
        original.pop(analyst)
        original["models.principal"] = "gpt-6.2-sol"
        original["models.sdlc-qa"] = "gpt-6-luna"
        self.apply_settings(self.plan(answers=original), original)

        self.publish_settings_release("v2.1.0")
        pending = self.plan()
        self.assertNotIn("approval", pending)
        questions = pending["configuration"]["questions"]
        self.assertEqual([question["key"] for question in questions], [analyst])
        self.assertEqual(questions[0]["recommended"], "gpt-6.2-sol")

        answer = {analyst: "gpt-6.2-sol"}
        self.apply_settings(self.plan(answers=answer), answer)
        report = activity.policy_report(self.project)
        self.assertEqual(report["result"], "ready")
        expected = {key.removeprefix("models."): value for key, value in (original | answer).items()
                    if key.startswith("models.")}
        self.assertEqual(report["assignments"], expected)

    def test_migration_of_existing_project_and_incomplete_current_configuration(self):
        framework = Path(__file__).resolve().parents[3]
        shutil.copytree(framework / "examples/greeting", self.project, dirs_exist_ok=True)
        self.apply(self.plan())
        original = json.loads((self.project / sync.PROJECT).read_bytes())
        original["responsibility_mode"] = "shared"
        original["responsibilities"] = {"scope": "Ana", "acceptance": "Luz"}
        original["checks"][0].pop("timeout_seconds")
        original["publication"] = None
        original["local_extension"] = {"keep": True}
        self.write(self.project, sync.PROJECT, json.dumps(original))
        self.publish_settings_release()

        pending = self.plan()
        keys = {item["key"] for item in pending["configuration"]["questions"]}
        self.assertIn("checks.0.timeout_seconds", keys)
        self.assertNotIn("checks", keys)
        self.assertIn("responsibilities.milestone", keys)
        self.assertNotIn("responsibilities.scope", keys)
        answers = {key: value for key, value in self.initial_answers().items() if key in keys}
        answers.update({"responsibilities.milestone": "Ana", "checks.0.timeout_seconds": 40})
        self.apply_settings(self.plan(answers=answers), answers)
        project = self.project / sync.PROJECT
        saved = json.loads(project.read_bytes())
        self.assertEqual(saved["local_extension"], original["local_extension"])
        self.assertEqual(saved["checks"][0]["argv"], original["checks"][0]["argv"])
        self.assertEqual(saved["design_patterns"], False)
        for path in ("AGENTS.md", "greeting.py", "openspec/specs/greeting/spec.md"):
            self.assertEqual((self.project / path).read_bytes(),
                             (framework / "examples/greeting" / path).read_bytes())
        saved.pop("design_patterns")
        self.write(self.project, sync.PROJECT, json.dumps(saved))
        current = self.plan()
        self.assertEqual(current["action"], "configure")
        self.assertEqual([q["key"] for q in current["configuration"]["questions"]], ["design_patterns"])
        answer = {"design_patterns": True}
        self.apply_settings(self.plan(answers=answer), answer)
        self.assertIs(json.loads(project.read_bytes())["design_patterns"], True)

    def test_configuration_apply_preserves_model_conflicts_and_rolls_back_settings(self):
        self.publish_settings_release()
        answers = self.initial_answers()
        plan = self.plan(answers=answers)
        lock_path = self.project / sync.LOCK
        write = sync.replace

        def fail_lock(path, data):
            if path == lock_path.resolve():
                raise OSError("fallo del registro")
            write(path, data)

        with patch.object(sync, "replace", side_effect=fail_lock):
            with self.assertRaisesRegex(OSError, "fallo del registro"):
                self.apply_settings(plan, answers)
        self.assertFalse((self.project / sync.PROJECT).exists())
        self.assertFalse((self.project / ".codex/config.toml").exists())
        self.assertFalse(lock_path.exists())

        self.apply_settings(plan, answers)
        profile = ".codex/agents/sdlc-qa.toml"
        custom = (self.project / profile).read_text() + "\n# instrucciones propias\n"
        self.write(self.project, profile, custom)
        choices = {"models.sdlc-qa": "gpt-6-luna"}
        revised = self.plan(answers=choices)
        self.assertIn(profile, revised["conflicts"])
        with self.assertRaisesRegex(ValueError, "conflictos"):
            self.apply_settings(revised, choices)
        self.assertEqual((self.project / profile).read_text(), custom)
        self.write(self.project, profile, custom.replace('model = "gpt-6.2-sol"', 'model = "gpt-6-luna"'))
        self.assertEqual(self.plan()["conflicts"], [profile])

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
