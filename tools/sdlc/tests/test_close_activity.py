import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import activity
import sdlc


class CloseActivityTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / ".sdlc").mkdir()
        self.check = {"id": "unit", "argv": [sys.executable, "-c", "from pathlib import Path; p=Path('.sdlc/count'); p.write_text(str(int(p.read_text())+1) if p.exists() else '1')"], "timeout_seconds": 10}
        self.configure()

    def configure(self):
        (self.root / ".sdlc/project.json").write_text(json.dumps({"schema_version": 1, "checks": [self.check]}))

    def ensure(self):
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            return sdlc.ensure_checks(self.root, "example")

    def test_runs_missing_and_stale_checks_once(self):
        self.assertEqual(self.ensure(), 0)
        self.assertEqual(self.ensure(), 0)
        self.assertEqual((self.root / ".sdlc/count").read_text(), "1")
        (self.root / "app.py").write_text("value = 1")
        self.assertEqual(self.ensure(), 0)
        self.assertEqual((self.root / ".sdlc/count").read_text(), "2")

    def test_failure_and_pending_block(self):
        self.check["argv"] = [sys.executable, "-c", "raise SystemExit(1)"]
        self.configure()
        self.assertEqual(self.ensure(), 1)
        self.assertEqual(self.ensure(), 1)
        pending = self.root / ".sdlc/changes/example/pending/run.json"
        pending.parent.mkdir(parents=True, exist_ok=True)
        pending.write_text("{}")
        with self.assertRaises(ValueError):
            self.ensure()

    def test_profile_and_observed_model(self):
        profiles = self.root / ".codex/agents"
        profiles.mkdir(parents=True)
        (profiles / "qa.toml").write_text('name = "qa"\nmodel = "model-a"\nmodel_reasoning_effort = "high"\n')
        self.assertEqual(activity.profiles(self.root)["qa"]["model"], "model-a")
        start = activity.record_event(self.root, "example", "start", agent="qa", phase="review", runtime_id="thread-1")
        self.assertEqual(start["model_status"], "unverified")
        with self.assertRaises(ValueError):
            activity.record_event(self.root, "example", "end", run=start["run"], status="completed", effective_model="model-b")
        end = activity.record_event(self.root, "example", "end", run=start["run"], status="completed",
                                    effective_model="model-b", evidence="runtime event 42")
        self.assertEqual(end["model_status"], "mismatch")
        self.assertEqual(len(activity.events(self.root, "example")), 2)
        with self.assertRaises(ValueError):
            activity.record_event(self.root, "example", "end", run=start["run"], status="completed")

    def test_model_policy_checks_profiles_and_blocks_unapproved_requests(self):
        policy = self.root / "tools/sdlc/model-policy.json"
        policy.parent.mkdir(parents=True)
        policy.write_text(json.dumps({"schema_version": 1, "reviewed_on": "2020-01-01",
                                      "review_interval_days": 90, "allowed_models": ["sol", "luna"],
                                      "blocked_families": ["astra"], "default_model": "sol", "roles": {"qa": "luna"}}))
        config = self.root / ".codex/config.toml"
        config.parent.mkdir(parents=True)
        config.write_text('model = "sol"\n')
        profiles = config.parent / "agents"
        profiles.mkdir()
        profile = profiles / "qa.toml"
        profile.write_text('name = "qa"\nmodel = "luna"\n')
        report = activity.policy_report(self.root)
        self.assertEqual(report["result"], "ready")
        self.assertTrue(report["review_overdue"])
        with self.assertRaises(ValueError):
            activity.record_event(self.root, "example", "start", agent="qa", phase="review", requested_model="astra")
        profile.write_text('name = "qa"\nmodel = "astra"\n')
        self.assertEqual(activity.policy_report(self.root)["result"], "blocked")

    def test_first_phase_identity_before_openspec_and_principal_worklog(self):
        path = self.root / ".codex/config.toml"
        path.parent.mkdir()
        path.write_text('model = "configured"\n')
        settings = self.root / ".sdlc/project.json"
        data = json.loads(settings.read_text())
        data["design_patterns"] = False
        settings.write_text(json.dumps(data))
        command = Path(sdlc.__file__)
        result = subprocess.run([sys.executable, "-B", str(command), "phase-identity", "--phase", "definición"],
                                cwd=self.root, capture_output=True, text=True, check=True)
        identity = json.loads(result.stdout)
        self.assertEqual(identity["message"], "Definición en curso.")
        self.assertEqual(identity["agent"], "principal")
        self.assertEqual(identity["phase"], "definición")
        self.assertNotIn("verificar", identity["message"])
        self.assertEqual(identity["profile_model"], "configured")
        self.assertEqual(identity["model_status"], "unverified")
        self.assertIsNone(identity["effective_model"])
        self.assertIs(identity["design_patterns"], False)
        self.assertFalse((self.root / ".sdlc/changes").exists())

        start = activity.record_event(self.root, "example", "start", agent="principal", phase="definición")
        self.assertEqual(start["profile_model"], "configured")
        self.assertIsNone(start["requested_model"])
        self.assertIsNone(start["effective_model"])
        end = activity.record_event(self.root, "example", "end", run=start["run"], status="completed",
                                    runtime_id="turn-1", effective_model="different", evidence="runtime event 1")
        self.assertEqual(end["status"], "completed")
        self.assertEqual(end["model_status"], "mismatch")
        self.assertEqual([item["event"] for item in activity.events(self.root, "example")], ["start", "end"])

    def test_effective_model_compares_requested_and_configured(self):
        profiles = self.root / ".codex/agents"
        profiles.mkdir(parents=True)
        (profiles / "qa.toml").write_text('name = "qa"\nmodel = "configured"\n')
        identity = activity.phase_identity(self.root, "qa", "revisión")
        self.assertEqual(identity["message"], "Agente qa · revisión.")
        self.assertEqual(identity["profile_model"], "configured")
        for effective in ("configured", "requested", "other"):
            start = activity.record_event(self.root, "example", "start", agent="qa", phase="review",
                                          requested_model="requested", runtime_id="thread")
            end = activity.record_event(self.root, "example", "end", run=start["run"], status="completed",
                                        effective_model=effective, evidence="runtime event")
            self.assertEqual(end["model_status"], "mismatch")
        start = activity.record_event(self.root, "example", "start", agent="qa", phase="review", runtime_id="thread")
        end = activity.record_event(self.root, "example", "end", run=start["run"], status="completed",
                                    effective_model="configured", evidence="runtime event")
        self.assertEqual(end["model_status"], "match")

    def test_effective_model_uses_policy_when_profile_has_no_model(self):
        policy = self.root / "tools/sdlc/model-policy.json"
        policy.parent.mkdir(parents=True)
        policy.write_text(json.dumps({"schema_version": 1, "reviewed_on": "2020-01-01",
                                      "review_interval_days": 90, "allowed_models": ["sol", "luna"],
                                      "blocked_families": ["astra"], "default_model": "sol", "roles": {"qa": "luna"}}))
        start = activity.record_event(self.root, "example", "start", agent="principal", phase="review", runtime_id="thread")
        end = activity.record_event(self.root, "example", "end", run=start["run"], status="completed",
                                    effective_model="luna", evidence="runtime event")
        self.assertIsNone(end["profile_model"])
        self.assertEqual(end["policy_model"], "sol")
        self.assertEqual(end["effective_model"], "luna")
        self.assertEqual(end["model_status"], "mismatch")
        self.assertEqual(end["run"], start["run"])

    def test_project_model_policy_matches_codex_configuration(self):
        root = Path(__file__).resolve().parents[3]
        policy = activity.policy_report(root)
        self.assertEqual(policy["result"], "ready")
        self.assertEqual(policy["assignments"], {
            "principal": "gpt-6-luna",
            "sdlc-analista-funcional": "gpt-6.2-sol",
            "sdlc-qa": "gpt-6.2-sol",
            "sdlc-revisor": "gpt-6.1-terra",
        })
        self.assertEqual(set(policy["policy"]["allowed_models"]), set(policy["assignments"].values()))
