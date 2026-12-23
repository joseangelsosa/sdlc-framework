import contextlib
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from refinement_fixture import create_refinement, coverage_review, sdlc


class CoverageTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / ".sdlc").mkdir()
        (self.root / ".gitignore").write_text(".sdlc/local/\n")
        (self.root / "test_example.py").write_text(
            "import unittest\nclass Case(unittest.TestCase):\n def test_ok(self): pass\n"
            " @unittest.skip('Opcional')\n def test_skip(self): pass\n")
        (self.root / ".sdlc/project.json").write_text(json.dumps({"schema_version": 1, "checks": [{
            "id": "unit", "argv": [sys.executable, "-B", "-m", "unittest", "discover", "-s", "."],
            "timeout_seconds": 10, "optional_tests": {"test_example.Case.test_skip": "Opcional"}}]}))
        create_refinement(self.root)
        self.base = self.root / ".sdlc/changes/example"
        (self.root / "openspec/changes/example/tasks.md").write_text("- [x] 1.1 Tarea\n")
        data = json.loads((self.base / "refinement.json").read_text())
        data["preguntas"] = [{"id": "regla", "ronda": 1, "pregunta": "¿Permitir?", "motivo": "Acceso",
                              "critica": True, "opciones": ["Sí", "No"], "recomendacion": "No",
                              "justificacion": "Protege acceso", "respuesta": "No"}]
        (self.base / "refinement.json").write_text(json.dumps(data))
        fingerprint = sdlc.refinement(self.root, "example")["fingerprint"]
        sdlc.refinement(self.root, "example", "Sí", fingerprint, "Responsable")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sdlc.run_check(self.root, "example", "unit"), 0)
        coverage_review(self.root, sdlc.candidate(self.root))
        self.matrix = self.base / "qa-coverage.json"
        self.review = self.base / "review.json"
        matrix = json.loads(self.matrix.read_text())
        matrix["scenarios"]["example::Ejemplo::Caso"]["decisions"] = ["regla"]
        self.write_matrix(matrix)

    def write_matrix(self, matrix):
        raw = json.dumps(matrix).encode()
        self.matrix.write_bytes(raw)
        self.review.write_text(json.dumps({"candidate": sdlc.candidate(self.root), "findings": [],
                                           "qa_coverage": hashlib.sha256(raw).hexdigest(),
                                           "qa_notes": "Ficha y excepciones contrastadas."}))

    def gate(self):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            status = sdlc.review_gate(self.root, "example")
        return status, json.loads(output.getvalue())["reasons"]

    def test_complete(self):
        self.assertEqual(self.gate()[0], 0)

    def test_missing_scenario_or_decision(self):
        matrix = json.loads(self.matrix.read_text())
        matrix["scenarios"]["example::Ejemplo::Caso"]["decisions"] = []
        self.write_matrix(matrix)
        self.assertIn("Decisión crítica sin cobertura: regla", self.gate()[1])
        matrix["scenarios"] = {}
        self.write_matrix(matrix)
        self.assertTrue(any("Escenario sin cobertura" in r for r in self.gate()[1]))

    def test_unexecuted_test(self):
        matrix = json.loads(self.matrix.read_text())
        matrix["scenarios"]["example::Ejemplo::Caso"]["tests"][0]["id"] = "test_example.Case.test_skip"
        self.write_matrix(matrix)
        self.assertTrue(any("Prueba ausente o sin superar" in r for r in self.gate()[1]))

    def test_stale_matrix_and_refinement(self):
        matrix = json.loads(self.matrix.read_text())
        matrix["refinement"] = "anterior"
        self.matrix.write_text(json.dumps(matrix))
        reasons = self.gate()[1]
        self.assertTrue(any("otro refinamiento" in r for r in reasons))
        self.assertTrue(any("Falta la revisión QA" in r for r in reasons))

    def test_review_required(self):
        review = json.loads(self.review.read_text())
        review.pop("qa_notes")
        self.review.write_text(json.dumps(review))
        self.assertTrue(any("Falta la revisión QA" in r for r in self.gate()[1]))

    def test_external_report(self):
        report = {"version": 1, "runner": "external", "complete": True, "tests_run": 1,
                  "issues": [], "tests": [{"id": "access.allowed", "started": True, "state": "passed"}]}
        script = self.root / "runner.py"
        script.write_text("import json, os\nwith open(os.environ['SDLC_TEST_REPORT'], 'w') as f:\n"
                          f" json.dump({report!r}, f)\n")
        config = self.root / ".sdlc/project.json"
        settings = json.loads(config.read_text())
        settings["checks"] = [{"id": "external", "type": "structured", "argv": [sys.executable, "runner.py"],
                               "timeout_seconds": 10}]
        config.write_text(json.dumps(settings))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sdlc.run_check(self.root, "example", "external"), 0)
        coverage_review(self.root, sdlc.candidate(self.root))
        matrix = json.loads(self.matrix.read_text())
        matrix["scenarios"]["example::Ejemplo::Caso"]["decisions"] = ["regla"]
        self.write_matrix(matrix)
        self.assertEqual(self.gate()[0], 0)
        script.write_text("pass\n")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sdlc.run_check(self.root, "example", "external"), 1)
        self.assertNotEqual(self.gate()[0], 0)


class QAInstructionsTests(unittest.TestCase):
    def test_profile_reads_refinement_and_exceptions(self):
        root = Path(__file__).resolve().parents[3]
        profile = (root / ".codex/agents/sdlc-qa.toml").read_text(encoding="utf-8")
        for instruction in ("refinement.json", "decisiones críticas", "excepciones", "aserciones", "qa-coverage.json"):
            self.assertIn(instruction, profile)


if __name__ == "__main__":
    unittest.main()
