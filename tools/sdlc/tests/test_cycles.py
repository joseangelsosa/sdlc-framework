import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOL = Path(__file__).resolve().parents[1] / "sdlc.py"


class CycleTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / "openspec/changes/example").mkdir(parents=True)
        (self.root / ".sdlc").mkdir()
        self.config = self.root / ".sdlc/project.json"
        self.config.write_text(json.dumps({
            "schema_version": 1, "max_correction_cycles": 2,
            "checks": [{"id": "test", "argv": ["python3", "-c", "pass"], "timeout_seconds": 5}],
        }))

    def cycles(self, *args):
        return subprocess.run([sys.executable, "-B", str(TOOL), "cycles", "--change", "example", *args],
                              cwd=self.root, capture_output=True, text=True)

    def test_shared_budget_survives_processes(self):
        initial = self.cycles()
        self.assertEqual(json.loads(initial.stdout)["remaining"], 2)
        for reason in ("Prueba fallida", "Hallazgo de revisión"):
            result = self.cycles("--reason", reason)
            self.assertEqual(result.returncode, 0, result.stderr)
        exhausted = self.cycles("--reason", "Otro fallo")
        self.assertEqual(exhausted.returncode, 1)
        self.assertEqual(json.loads(self.cycles().stdout)["used"], 2)
        files = list((self.root / ".sdlc/changes/example/corrections").glob("*.json"))
        self.assertEqual(len(files), 2)

    def test_custom_budget_above_recommendation(self):
        config = json.loads(self.config.read_text())
        config["max_correction_cycles"] = 3
        self.config.write_text(json.dumps(config))
        for index in range(3):
            result = self.cycles("--reason", f"Corrección {index + 1}")
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(self.cycles().stdout)["remaining"], 0)
        self.assertEqual(self.cycles("--reason", "Otro fallo").returncode, 1)

    def test_zero_budget(self):
        config = json.loads(self.config.read_text())
        config["max_correction_cycles"] = 0
        self.config.write_text(json.dumps(config))
        self.assertEqual(self.cycles("--reason", "Fallo").returncode, 1)

    def test_incomplete_record_stops(self):
        directory = self.root / ".sdlc/changes/example/corrections"
        directory.mkdir(parents=True)
        (directory / "01.json").write_text("{")
        self.assertEqual(self.cycles("--reason", "Fallo").returncode, 2)
        self.assertEqual(len(list(directory.glob("*.json"))), 1)


if __name__ == "__main__":
    unittest.main()
