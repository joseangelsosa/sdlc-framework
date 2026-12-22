import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOLS = Path(__file__).resolve().parents[1]
TOOL = TOOLS / "sdlc.py"
HOOK = TOOLS / "hook.py"
ROOT = TOOLS.parents[1]


class ContinuityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / "openspec/changes/example").mkdir(parents=True)
        (self.root / "openspec/changes/example/tasks.md").write_text("- [x] 1.1 Tarea\n")
        (self.root / ".sdlc").mkdir()
        (self.root / ".gitignore").write_text(".sdlc/local/\n")
        (self.root / ".sdlc/project.json").write_text(json.dumps({
            "schema_version": 1,
            "checks": [{"id": "slow", "argv": [sys.executable, "-B", "-c",
                                               "import time; time.sleep(3)"],
                        "timeout_seconds": 1}],
        }))
        self.base = self.root / ".sdlc/changes/example"
        self.base.mkdir(parents=True)
        (self.base / "resumen.md").write_text("Hito autorizado. Próximo paso revisar.\n")

    def cli(self, command, *args):
        return subprocess.run([sys.executable, "-B", str(TOOL), command, "--change", "example", *args],
                              cwd=self.root, capture_output=True, text=True)

    def test_interruption_requires_reconciliation(self):
        result = self.cli("check", "--check", "slow")
        self.assertEqual(result.returncode, 1)
        resumed = self.cli("resume")
        self.assertEqual(resumed.returncode, 1)
        state = json.loads(resumed.stdout)
        self.assertIn("Hito autorizado", state["summary"])
        self.assertEqual(len(state["pending"]), 1)
        run = Path(state["pending"][0]).stem
        self.assertEqual(self.cli("check", "--check", "slow").returncode, 2)
        gate = self.cli("gate")
        self.assertIn("sin conciliar", gate.stdout)
        reconciled = self.cli("reconcile", "--run", run, "--note", "Decisión humana simulada tras inspección")
        self.assertEqual(reconciled.returncode, 0, reconciled.stderr)
        self.assertEqual(self.cli("resume").returncode, 0)
        self.assertTrue((self.base / "reconciled" / (run + ".json")).is_file())

    def hook(self, name, active=False):
        event = {"hook_event_name": name, "cwd": str(self.root), "stop_hook_active": active}
        result = subprocess.run([sys.executable, "-B", str(HOOK), name], input=json.dumps(event),
                                cwd=self.root, capture_output=True, text=True, check=True)
        return json.loads(result.stdout)

    def test_inactive_template_and_synthetic_hooks(self):
        template = json.loads((ROOT / "templates/codex/hooks.json").read_text())
        self.assertEqual(set(template["hooks"]), {"SessionStart", "Stop"})
        pending = self.base / "pending"
        pending.mkdir()
        (pending / "run.json").write_text("{}")
        self.assertIn("example", self.hook("SessionStart")["hookSpecificOutput"]["additionalContext"])
        self.assertEqual(self.hook("Stop")["decision"], "block")
        self.assertEqual(self.hook("Stop", active=True), {})


if __name__ == "__main__":
    unittest.main()
