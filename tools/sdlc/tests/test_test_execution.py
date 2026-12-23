import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import sdlc
from refinement_fixture import create_refinement, coverage_review


class TestExecutionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / ".sdlc").mkdir()
        change = self.root / "openspec/changes/example"
        change.mkdir(parents=True)
        (change / "tasks.md").write_text("- [x] 1.1 Complete\n")
        self.base = self.root / ".sdlc/changes/example"
        self.argv = [sys.executable, "-B", "-m", "unittest", "discover", "-s", "."]

    def configure(self, **fields):
        check = {"id": "unit", "argv": self.argv, "timeout_seconds": 10, **fields}
        (self.root / ".sdlc/project.json").write_text(json.dumps({
            "schema_version": 1, "checks": [check]}))
        if not (self.base / "refinement.json").exists():
            create_refinement(self.root)

    def suite(self, content):
        (self.root / "test_sample.py").write_text(content)

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", str(TOOLS / "sdlc.py"), *args,
                               "--change", "example"], cwd=self.root,
                              capture_output=True, text=True)

    def check(self):
        result = self.cli("check", "--check", "unit")
        self.assertTrue(result.stdout, result.stderr)
        return result.returncode, json.loads(result.stdout)

    def review(self, candidate):
        (self.base / "review.json").write_text(json.dumps({"candidate": candidate, "findings": [],
                                                           **coverage_review(self.root, candidate)}))

    def test_pass_and_gate(self):
        self.configure()
        self.suite("import unittest\nclass Case(unittest.TestCase):\n def test_ok(self): pass\n")
        code, record = self.check()
        self.assertEqual(code, 0)
        self.assertEqual(record["test_results"]["counts"]["passed"], 1)
        self.review(record["candidate"])
        self.assertEqual(self.cli("gate").returncode, 0)
        path = next((self.base / "checks").glob("*.json"))
        record.pop("test_results")
        path.write_text(json.dumps(record))
        self.assertEqual(self.cli("gate").returncode, 1)

    def test_empty_and_all_skipped_block(self):
        self.configure()
        for content, count in [("", 0), ("import unittest\n@unittest.skip('later')\n"
                                   "class Case(unittest.TestCase):\n def test_skip(self): pass\n", 1)]:
            with self.subTest(count=count):
                self.suite(content)
                code, record = self.check()
                self.assertEqual(code, 1)
                if count:
                    self.assertEqual(record["exit_code"], 0)
                self.assertEqual(record["test_results"]["counts"]["discovered"], count)
                self.review(record["candidate"])
                self.assertEqual(self.cli("gate").returncode, 1)

    def test_required_and_optional_skips(self):
        self.suite("import unittest\nclass Case(unittest.TestCase):\n"
                   " def test_ok(self): pass\n @unittest.skip('no service')\n def test_skip(self): pass\n")
        self.configure()
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertEqual(record["test_results"]["counts"]["skipped"], 1)
        self.configure(optional_tests={"test_sample.Case.test_skip": "Servicio opcional sin acceso"})
        code, record = self.check()
        self.assertEqual(code, 0)
        self.assertEqual(record["test_results"]["optional_tests"]["test_sample.Case.test_skip"],
                         "Servicio opcional sin acceso")
        self.review(record["candidate"])
        self.assertEqual(self.cli("gate").returncode, 0)
        self.configure(optional_tests={"test_sample.Case.test_skip": "Otra política"})
        self.assertEqual(self.cli("gate").returncode, 1)

    def test_failure_error_and_subtest(self):
        self.configure()
        self.suite("import unittest\nclass Case(unittest.TestCase):\n"
                   " def test_fail(self): self.fail('bad')\n"
                   " def test_error(self): raise ValueError('bad')\n"
                   " def test_sub(self):\n  with self.subTest(i=1): self.fail('bad')\n")
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertEqual(record["test_results"]["counts"]["failed"], 3)

    def test_fixture_skip_and_incomplete_output(self):
        self.configure()
        self.suite("import unittest\nclass Case(unittest.TestCase):\n"
                   " @classmethod\n def setUpClass(cls): raise unittest.SkipTest('later')\n"
                   " def test_skip(self): pass\n")
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertEqual(record["result"], "insufficient_evidence")
        self.argv = [sys.executable, "-B", "-m", "unittest", "--help"]
        self.configure()
        code, record = self.check()
        self.assertEqual(code, 1)
        self.assertEqual(record["result"], "insufficient_evidence")

    def test_interrupted_suite_without_report(self):
        self.configure()
        for exit_code in (0, 3):
            with self.subTest(exit_code=exit_code):
                self.suite("import os, unittest\nclass Case(unittest.TestCase):\n"
                           f" def test_exit(self): os._exit({exit_code})\n")
                code, record = self.check()
                self.assertEqual(code, 1)
                self.assertEqual(record["exit_code"], exit_code)
                self.assertEqual(record["result"], "insufficient_evidence")
                self.assertIsNone(record["test_results"])
    def test_generic_and_invalid_configuration(self):
        self.argv = [sys.executable, "-B", "-c", "print('Ran 0 tests')"]
        self.configure()
        code, record = self.check()
        self.assertEqual(code, 0)
        self.assertEqual(record["type"], "generic")
        self.assertNotIn("test_results", record)
        self.review(record["candidate"])
        self.assertEqual(self.cli("gate").returncode, 1)  # Sin pruebas estructuradas para QA.
        self.configure(type="unittest")
        self.assertEqual(self.cli("check", "--check", "unit").returncode, 2)
        self.argv = [sys.executable, "-m", "unittest"]
        self.configure(type="generic")
        self.assertEqual(self.cli("check", "--check", "unit").returncode, 2)
        self.configure(optional_tests={"case": " "})
        self.assertEqual(self.cli("check", "--check", "unit").returncode, 2)

    def test_report_invariants(self):
        report = {"version": 1, "runner": "unittest", "complete": True, "tests_run": 1,
                  "issues": [], "tests": [{"id": "a", "started": True, "state": "passed"}]}
        self.assertEqual(sdlc.evaluate_tests(report, {})[0], "passed")
        report["tests"].append({"id": "b", "started": False, "state": "not_run"})
        self.assertEqual(sdlc.evaluate_tests(report, {})[0], "failed")
        self.assertEqual(sdlc.evaluate_tests(report, {"b": "Opcional"})[0], "passed")
        report["tests"].append(report["tests"][0])
        self.assertEqual(sdlc.evaluate_tests(report, {})[0], "insufficient_evidence")
        report["tests"].pop()
        report["tests_run"] = 2
        self.assertEqual(sdlc.evaluate_tests(report, {})[0], "insufficient_evidence")

    def test_adapter_is_distributed(self):
        manifest = json.loads((TOOLS / "framework-manifest.json").read_text())
        self.assertIn("tools/sdlc/unittest_adapter.py", manifest["files"])
        self.assertTrue((TOOLS / "unittest_adapter.py").is_file())


if __name__ == "__main__":
    unittest.main()
