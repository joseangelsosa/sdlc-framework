import json
from pathlib import Path
import runpy
import tempfile
import unittest


CONFIG = runpy.run_path(str(Path(__file__).resolve().parents[1] / "sdlc.py"))["config"]


class ResponsibilityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / ".sdlc").mkdir()
        self.path = self.root / ".sdlc/project.json"
        self.settings = {"schema_version": 1, "responsibility_mode": "shared",
                         "checks": [{"id": "unit", "argv": ["python3", "-c", "pass"],
                                     "timeout_seconds": 5}]}

    def save(self):
        self.path.write_text(json.dumps(self.settings))

    def test_explicit_assignments(self):
        self.settings["responsibilities"] = {"scope": "Ana", "milestone": "Luis", "acceptance": "Eva"}
        self.save()
        self.assertEqual(CONFIG(self.root)["responsibilities"]["acceptance"], "Eva")

    def test_shared_requires_assignments(self):
        self.save()
        with self.assertRaises(ValueError):
            CONFIG(self.root)


if __name__ == "__main__":
    unittest.main()
