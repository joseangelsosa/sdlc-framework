import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from refinement_fixture import create_refinement, coverage_review


TOOL = Path(__file__).resolve().parents[1] / "sdlc.py"


class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        self.change = self.root / "openspec/changes/example"
        self.change.mkdir(parents=True)
        (self.change / "tasks.md").write_text("- [x] 1.1 Tarea\n")
        (self.root / ".sdlc").mkdir()
        (self.root / ".gitignore").write_text(".sdlc/local/\n")
        (self.root / "app.py").write_text("value = 1\n")
        (self.root / "test_example.py").write_text("import unittest\nclass Case(unittest.TestCase):\n def test_ok(self): pass\n")
        (self.root / ".sdlc/project.json").write_text(json.dumps({
            "schema_version": 1,
            "checks": [{"id": "unit", "argv": [sys.executable, "-B", "-m", "unittest", "discover", "-s", "."],
                        "timeout_seconds": 5}],
        }))
        self.base = self.root / ".sdlc/changes/example"
        create_refinement(self.root)
        self.check()
        self.current = self.candidate()
        self.review([])

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", str(TOOL), *args, "--change", "example"],
                              cwd=self.root, capture_output=True, text=True)

    def check(self):
        result = self.cli("check", "--check", "unit")
        self.assertEqual(result.returncode, 0, result.stderr)

    def candidate(self):
        return runpy.run_path(str(TOOL))["candidate"](self.root)

    def review(self, findings):
        self.base.mkdir(parents=True, exist_ok=True)
        (self.base / "review.json").write_text(json.dumps({
            "candidate": self.candidate(), "findings": findings, **coverage_review(self.root, self.candidate()),
        }))

    def test_green_with_blocker_is_not_acceptable(self):
        self.review([{"blocking": True, "resolved": False, "description": "Regresión"}])
        result = self.cli("gate", "--accept", "continúa", "--candidate", self.current)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Hallazgo bloqueante", result.stdout)
        self.assertFalse((self.base / "acceptances").exists())

    def test_acceptance_bound_to_candidate(self):
        self.assertEqual(self.cli("gate", "--require-accepted").returncode, 1)
        self.assertEqual(self.cli("gate", "--accept", "adelante", "--candidate", "incorrecta").returncode, 1)
        result = self.cli("gate", "--accept", "adelante", "--candidate", self.current)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.cli("gate", "--require-accepted").returncode, 0)
        (self.root / "app.py").write_text("value = 2\n")
        self.assertEqual(self.cli("gate", "--require-accepted").returncode, 1)

    def test_stale_review_and_checks(self):
        (self.root / "app.py").write_text("value = 2\n")
        blocked = self.cli("gate")
        self.assertEqual(blocked.returncode, 1)
        self.assertIn("desactualizada", blocked.stdout)
        self.check()
        self.assertEqual(self.cli("gate").returncode, 1)
        self.review([])
        self.assertEqual(self.cli("gate").returncode, 0)

    def test_pending_tasks_block(self):
        (self.change / "tasks.md").write_text("- [ ] 1.1 Tarea\n")
        self.check()
        self.review([])
        result = self.cli("gate")
        self.assertEqual(result.returncode, 1)
        self.assertIn("tareas pendientes", result.stdout)


if __name__ == "__main__":
    unittest.main()
