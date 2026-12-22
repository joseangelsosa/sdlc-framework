import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import publication as pub
from publication_github import GitHub


class FakeProvider(GitHub):
    def __init__(self, bare):
        self.bare = bare
        self.exists = False
        self.creations = 0

    def owner(self):
        return "tester"

    def inspect(self, owner, name):
        return {"private": True} if self.exists else None

    def create(self, owner, name):
        subprocess.run(["git", "init", "--bare", str(self.bare)], check=True, capture_output=True)
        self.exists = True
        self.creations += 1


class PublicationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "Video Studio"
        self.root.mkdir()
        self.git("init", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.write(".gitignore", ".sdlc/local/\n")
        self.write(".sdlc/project.json", json.dumps({"schema_version": 1}))
        self.write("openspec/changes/archive/2026-01-01-demo/tasks.md", "- [x] 1.1 Done\n")
        self.write(".sdlc/changes/demo/review.json", json.dumps({"candidate": "a" * 64, "findings": []}))
        self.write(".sdlc/changes/demo/acceptances/" + "a" * 64 + ".json",
                   json.dumps({"candidate": "a" * 64, "decision": "acepto"}))
        self.write("app.txt", "hello")
        self.provider = FakeProvider(self.base / "remote.git")
        self.providers = {"github": self.provider}
        original = pub.git

        def local_git(root, *args, **kwargs):
            if args and args[0] == "ls-remote":
                args = tuple(str(self.provider.bare) if str(a).startswith("https://github.com/") else a for a in args)
            if "push" in args:
                args = tuple(str(self.provider.bare) if a == "origin" else a
                             for a in args if a != "--set-upstream")
            return original(root, *args, **kwargs)

        self.patch = patch.object(pub, "git", side_effect=local_git)
        self.patch.start()
        self.addCleanup(self.patch.stop)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, capture_output=True, text=True, check=True).stdout.strip()

    def plan(self):
        return pub.make_plan(self.root, "demo", "Initial", self.providers)

    def test_suggestion_is_local(self):
        with patch.object(pub, "GitHub", side_effect=AssertionError("network")):
            result = pub.suggest(self.root, "demo")
        self.assertEqual(result["default"], "local")
        self.assertEqual(result["repository"], "framework-sdlc-video-studio")
        self.assertFalse((self.root / ".sdlc/local/publications").exists())

    def test_normalization_and_defaults(self):
        self.assertEqual(self.plan()["destination"], "tester/framework-sdlc-video-studio")
        self.write(".sdlc/project.json", json.dumps({"publication": {"project_name": "framework-sdlc-Video Studio"}}))
        self.assertEqual(pub.settings(self.root)["name"], "framework-sdlc-video-studio")
        self.write(".sdlc/project.json", json.dumps({"publication": {"project_name": "!!!"}}))
        with self.assertRaises(ValueError):
            pub.settings(self.root)

    def test_closed_and_provider_required(self):
        with self.assertRaises(ValueError):
            pub.make_plan(self.root, "missing", "Initial", self.providers)
        with self.assertRaises(ValueError):
            pub.make_plan(self.root, "demo", "Initial", {})

    def test_exclusions_and_stale_approval(self):
        self.write(".env", "password=secret")
        self.write("scratch.tmp", "temporary")
        self.write("settings.env", "API_" + "KEY=real-value\n")
        self.write("token.txt", "gh" + "p_" + "A" * 30)
        plan = self.plan()
        self.assertEqual({e["path"] for e in plan["excluded"]}, {".env", "scratch.tmp", "token.txt", "settings.env"})
        self.write("app.txt", "changed")
        with self.assertRaises(ValueError):
            pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers)
        self.assertEqual(self.provider.creations, 0)
        self.assertEqual(self.git("status", "--porcelain").count("A "), 0)

    def test_publish_and_no_changes(self):
        plan = self.plan()
        record = pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers)
        self.assertEqual(record["status"], "verified")
        self.assertEqual(self.provider.creations, 1)
        self.assertEqual(record["commit"], self.git("rev-parse", "HEAD"))
        next_plan = self.plan()
        self.assertNotIn("stage-selected-and-commit", next_plan["actions"])
        second = pub.publish(self.root, "demo", "Initial", next_plan["approval"], self.providers)
        self.assertEqual(second["commit"], record["commit"])
        self.assertEqual(self.provider.creations, 1)

    def test_incompatible_remote_and_staged_secret(self):
        self.git("remote", "add", "origin", "https://github.com/other/repo.git")
        with self.assertRaises(ValueError):
            self.plan()
        self.git("remote", "remove", "origin")
        self.write(".env", "secret")
        self.git("add", ".env")
        with self.assertRaises(ValueError):
            self.plan()

    def test_divergence_and_unknown_remote_commit(self):
        plan = self.plan()
        pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers)
        self.write("app.txt", "second")
        self.git("add", "app.txt")
        self.git("commit", "-m", "second")
        self.git("push", str(self.provider.bare), "HEAD:main")
        self.git("reset", "--hard", "HEAD~1")
        with self.assertRaises(ValueError):
            self.plan()

    def test_failure_leaves_journal_and_requires_reconciliation(self):
        plan = self.plan()
        with patch.object(self.provider, "create", side_effect=RuntimeError("simulated failure")):
            with self.assertRaises(RuntimeError):
                pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers)
        pending = self.root / ".sdlc/local/publications/pending.json"
        self.assertTrue(pending.exists())
        self.assertEqual(json.loads(pending.read_text())["current"], "create-private-repository")
        pub.reconcile(self.root, "Inspeccionado: remoto ausente")
        self.assertFalse(pending.exists())

    def test_authentication_and_configured_exclusions(self):
        with patch.object(self.provider, "owner", side_effect=RuntimeError("unauthenticated")):
            with self.assertRaises(RuntimeError):
                self.plan()
        self.assertEqual(self.provider.creations, 0)
        self.write(".sdlc/project.json", json.dumps({"publication": {"exclude": ["scratch/*"]}}))
        self.write("scratch/notes.txt", "temporary")
        plan = self.plan()
        self.assertIn({"path": "scratch/notes.txt", "reason": "exclusión configurada"}, plan["excluded"])
        self.assertNotIn("scratch/notes.txt", plan["selected"])

    def test_remote_verification_failure_and_no_force(self):
        plan = self.plan()
        original_state = pub.remote_state

        def state(*args):
            configured, sha = original_state(*args)
            return configured, ("f" * 40 if sha else sha)

        with patch.object(pub, "remote_state", side_effect=state), patch.object(pub, "git", wraps=pub.git) as commands:
            with self.assertRaises(ValueError):
                pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers)
            pushes = [call.args for call in commands.call_args_list if "push" in call.args]
        self.assertEqual(len(pushes), 1)
        self.assertIn("--no-force", pushes[0])
        self.assertNotIn("--force", pushes[0])
        self.assertTrue((self.root / ".sdlc/local/publications/pending.json").is_file())

    def test_stable_requires_concrete_commit_and_ordinary_has_no_tag(self):
        plan = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="minor")
        self.assertIsNone(plan["stable"]["commit"])
        with self.assertRaises(ValueError):
            pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers,
                        stable=True, kind="minor")
        self.assertEqual(self.provider.creations, 0)
        ordinary = self.plan()
        pub.publish(self.root, "demo", "Initial", ordinary["approval"], self.providers)
        self.assertEqual(self.git("tag", "--list"), "")

    def test_stable_tag_publish_and_remote_discovery(self):
        ordinary = self.plan()
        pub.publish(self.root, "demo", "Initial", ordinary["approval"], self.providers)
        head = self.git("rev-parse", "HEAD")
        plan = pub.make_plan(self.root, "demo", "Initial", self.providers,
                             stable=True, kind="minor", version="v1.0.0")
        self.assertEqual(plan["stable"]["proposal"], "v0.1.0")
        self.assertEqual(plan["stable"]["commit"], head)
        record = pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers,
                             stable=True, kind="minor", version="v1.0.0")
        self.assertEqual((record["version"], record["tag_commit"], record["tag_result"]),
                         ("v1.0.0", head, "verified"))
        self.assertEqual(self.git("rev-parse", "refs/tags/v1.0.0"), head)
        next_plan = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="patch")
        self.assertEqual(next_plan["stable"]["current"], "v1.0.0")
        self.assertEqual(next_plan["stable"]["version"], "v1.0.1")
        with self.assertRaises(ValueError):
            pub.make_plan(self.root, "demo", "Initial", self.providers,
                          stable=True, kind="patch", version="v1.0.0")

    def test_annotated_remote_tag_and_stale_plan(self):
        ordinary = self.plan()
        pub.publish(self.root, "demo", "Initial", ordinary["approval"], self.providers)
        plan = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="patch")
        self.git("tag", "-a", "v1.2.3", "-m", "stable")
        self.git("push", str(self.provider.bare), "refs/tags/v1.2.3")
        with self.assertRaises(ValueError):
            pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers,
                        stable=True, kind="patch")
        updated = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="patch")
        self.assertEqual(pub.tag_commit(updated["stable"]["remote_tags"], "v1.2.3"),
                         self.git("rev-parse", "HEAD"))
        self.assertEqual(updated["stable"]["version"], "v1.2.4")

    def test_tag_push_failure_requires_reconciliation(self):
        ordinary = self.plan()
        pub.publish(self.root, "demo", "Initial", ordinary["approval"], self.providers)
        plan = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="patch")
        original = pub.git

        def fail_tag_push(root, *args, **kwargs):
            if "push" in args and any(":refs/tags/" in str(a) for a in args):
                raise RuntimeError("simulated tag push failure")
            return original(root, *args, **kwargs)

        with patch.object(pub, "git", side_effect=fail_tag_push):
            with self.assertRaises(RuntimeError):
                pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers,
                            stable=True, kind="patch")
        record = json.loads((self.root / ".sdlc/local/publications/pending.json").read_text())
        self.assertEqual(record["current"], "push-tag")
        self.assertEqual(record["status"], "requires-reconciliation")
        self.assertIn("create-tag", record["steps"])
        self.assertEqual(self.git("rev-parse", "refs/tags/v0.0.1"), self.git("rev-parse", "HEAD"))
        with self.assertRaises(ValueError):
            pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="patch",
                          version="v0.0.1")

    def test_concurrent_tag_is_never_overwritten(self):
        ordinary = self.plan()
        pub.publish(self.root, "demo", "Initial", ordinary["approval"], self.providers)
        self.git("tag", "-a", "other", "-m", "other annotation")
        self.git("push", str(self.provider.bare), "refs/tags/other")
        other = self.git("rev-parse", "refs/tags/other")
        plan = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="patch")
        original = pub.git

        def race(root, *args, **kwargs):
            if "push" in args and any(":refs/tags/" in str(a) for a in args):
                subprocess.run(["git", "--git-dir", str(self.provider.bare), "update-ref",
                                "refs/tags/v0.0.1", other], check=True, capture_output=True)
            return original(root, *args, **kwargs)

        with patch.object(pub, "git", side_effect=race):
            with self.assertRaises(RuntimeError):
                pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers,
                            stable=True, kind="patch")
        result = subprocess.run(["git", "--git-dir", str(self.provider.bare), "rev-parse",
                                 "refs/tags/v0.0.1"], capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout.strip(), other)
        self.assertTrue((self.root / ".sdlc/local/publications/pending.json").is_file())

    def test_tag_push_uses_approved_sha_if_local_ref_moves(self):
        ordinary = self.plan()
        pub.publish(self.root, "demo", "Initial", ordinary["approval"], self.providers)
        head = self.git("rev-parse", "HEAD")
        other = self.git("commit-tree", "HEAD^{tree}", "-m", "different commit")
        plan = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="patch")
        original = pub.git

        def race(root, *args, **kwargs):
            if "push" in args and any(":refs/tags/" in str(a) for a in args):
                subprocess.run(["git", "update-ref", "refs/tags/v0.0.1", other], cwd=self.root,
                               check=True, capture_output=True)
            return original(root, *args, **kwargs)

        with patch.object(pub, "git", side_effect=race):
            with self.assertRaises(ValueError):
                pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers,
                            stable=True, kind="patch")
        remote = subprocess.run(["git", "--git-dir", str(self.provider.bare), "rev-parse",
                                 "refs/tags/v0.0.1"], capture_output=True, text=True, check=True)
        self.assertEqual(remote.stdout.strip(), head)
        self.assertEqual(self.git("rev-parse", "refs/tags/v0.0.1"), other)
        self.assertTrue((self.root / ".sdlc/local/publications/pending.json").is_file())

    def test_tag_verification_mismatch_requires_reconciliation(self):
        ordinary = self.plan()
        pub.publish(self.root, "demo", "Initial", ordinary["approval"], self.providers)
        plan = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True, kind="patch")
        with patch.object(pub, "tag_commit", return_value="f" * 40):
            with self.assertRaises(ValueError):
                pub.publish(self.root, "demo", "Initial", plan["approval"], self.providers,
                            stable=True, kind="patch")
        record = json.loads((self.root / ".sdlc/local/publications/pending.json").read_text())
        self.assertIn("push-tag", record["steps"])
        self.assertEqual(record["status"], "requires-reconciliation")

    def test_inferred_kind_from_commits_since_remote_tag(self):
        ordinary = self.plan()
        pub.publish(self.root, "demo", "Initial", ordinary["approval"], self.providers)
        self.git("tag", "v1.0.0")
        self.git("push", str(self.provider.bare), "refs/tags/v1.0.0")
        self.write("app.txt", "feature")
        self.git("add", "app.txt")
        self.git("commit", "-m", "feat: compatible feature")
        plan = pub.make_plan(self.root, "demo", "Initial", self.providers, stable=True)
        self.assertEqual(plan["stable"]["kind"], "minor")
        self.assertEqual(plan["stable"]["version"], "v1.1.0")

    def test_sensitive_history_blocks(self):
        self.write(".env", "secret")
        self.git("add", ".env")
        self.git("commit", "-m", "unsafe")
        self.git("rm", ".env")
        self.git("commit", "-m", "remove")
        with self.assertRaises(ValueError):
            self.plan()


class GitHubTests(unittest.TestCase):
    def test_api_errors_and_private_identity(self):
        def result(code, stdout="", stderr=""):
            return subprocess.CompletedProcess([], code, stdout, stderr)
        with patch("subprocess.run"):
            adapter = GitHub(run=lambda *a, **k: result(1, stderr="gh: Not Found (HTTP 404)"))
            self.assertIsNone(adapter.inspect("owner", "repo"))
            adapter = GitHub(run=lambda *a, **k: result(1, stderr="authentication required"))
            with self.assertRaises(RuntimeError):
                adapter.inspect("owner", "repo")
            adapter = GitHub(run=lambda *a, **k: result(0, '{"full_name":"owner/repo","private":false}'))
            with self.assertRaises(RuntimeError):
                adapter.inspect("owner", "repo")

    def test_authentication_login_and_cancel(self):
        def result(code):
            return subprocess.CompletedProcess([], code, "", "")
        calls = []
        codes = iter([1, 0, 0])

        def run(argv, **kwargs):
            calls.append(argv)
            return result(next(codes))

        self.assertEqual(GitHub(run=run).authenticate()["authentication"], "verified")
        self.assertEqual([call[2] for call in calls], ["status", "login", "status"])
        codes = iter([1, 1])
        with self.assertRaises(RuntimeError):
            GitHub(run=run).authenticate()
        codes = iter([0])
        self.assertEqual(GitHub(run=run).authenticate()["authentication"], "verified")

    def test_url_validation(self):
        adapter = GitHub()
        self.assertTrue(adapter.accepts_url("git@github.com:Owner/repo.git", "owner", "repo"))
        self.assertTrue(adapter.accepts_url("https://github.com/owner/repo.git", "owner", "repo"))
        self.assertFalse(adapter.accepts_url("https://evil.example/owner/repo.git", "owner", "repo"))
        self.assertFalse(adapter.accepts_url("https://user:pass@github.com/owner/repo", "owner", "repo"))


if __name__ == "__main__":
    unittest.main()
