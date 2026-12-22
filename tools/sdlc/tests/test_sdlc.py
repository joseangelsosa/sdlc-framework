import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOL = Path(__file__).resolve().parents[1] / "sdlc.py"


class CheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / "openspec/changes/example").mkdir(parents=True)
        (self.root / ".sdlc").mkdir()
        (self.root / ".gitignore").write_text(".sdlc/local/\n__pycache__/\n")
        (self.root / "app.py").write_text("value = 1\n")

    def check(self, code, timeout=5):
        config = {
            "schema_version": 1,
            "responsibility_mode": "single",
            "max_correction_cycles": 2,
            "checks": [{"id": "test", "argv": [sys.executable, "-B", "-c", code],
                        "timeout_seconds": timeout}],
        }
        (self.root / ".sdlc/project.json").write_text(json.dumps(config))
        return subprocess.run(
            [sys.executable, "-B", str(TOOL), "check", "--change", "example", "--check", "test"],
            cwd=self.root, capture_output=True, text=True,
        )

    def test_pass_and_resume(self):
        result = self.check("assert 1 == 1")
        self.assertEqual(result.returncode, 0, result.stderr)
        record = json.loads(result.stdout)
        self.assertEqual(record["result"], "passed")
        summary = self.root / ".sdlc/changes/example/resumen.md"
        summary.write_text(f"# Cambio example\nCandidata {record['candidate']}\n")
        saved = list((self.root / ".sdlc/changes/example/checks").glob("*.json"))
        self.assertEqual(len(saved), 1)
        self.assertEqual(json.loads(saved[0].read_text()), record)
        code = ("import runpy; from pathlib import Path; "
                f"print(runpy.run_path({str(TOOL)!r})['candidate'](Path.cwd()))")
        resumed = subprocess.run([sys.executable, "-B", "-c", code], cwd=self.root,
                                 capture_output=True, text=True, check=True)
        self.assertEqual(resumed.stdout.strip(), record["candidate"])
        self.assertIn(resumed.stdout.strip(), summary.read_text())
        (self.root / "app.py").write_text("value = 2\n")
        changed = subprocess.run([sys.executable, "-B", "-c", code], cwd=self.root,
                                 capture_output=True, text=True, check=True)
        self.assertNotEqual(changed.stdout.strip(), record["candidate"])

    def test_failure(self):
        result = self.check("raise SystemExit(3)")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)["result"], "failed")

    def test_timeout(self):
        result = self.check("import time; time.sleep(3)", timeout=1)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)["result"], "timeout")

    def test_candidate_changed(self):
        result = self.check("from pathlib import Path; Path('app.py').write_text('value = 2')")
        self.assertEqual(result.returncode, 1)
        record = json.loads(result.stdout)
        self.assertEqual(record["result"], "candidate_changed")
        self.assertNotEqual(record["candidate"], record["candidate_after"])


if __name__ == "__main__":
    unittest.main()
