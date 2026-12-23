import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from refinement_fixture import approve_refinement, create_refinement, sdlc


class RefinementTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        (self.root / ".sdlc").mkdir()
        self.config = self.root / ".sdlc/project.json"
        self.config.write_text(json.dumps({"schema_version": 1, "checks": [
            {"id": "unit", "argv": [sys.executable, "-c", "pass"], "timeout_seconds": 5}]}))
        create_refinement(self.root)
        self.path = self.root / ".sdlc/changes/example/refinement.json"
        self.spec = self.root / "openspec/changes/example/specs/example/spec.md"

    def update(self, **fields):
        data = json.loads(self.path.read_text())
        data.update(fields)
        self.path.write_text(json.dumps(data))

    def state(self):
        return sdlc.refinement(self.root, "example")

    def test_approval_expires_for_spec_and_ficha(self):
        self.assertEqual(self.state()["result"], "ready")
        self.spec.write_text("Requisito cambiado")
        result = self.state()
        self.assertEqual(result["result"], "blocked")
        approved = approve_refinement(self.root, "Continúa", "Responsable")
        self.assertEqual(approved["result"], "ready")
        ficha = json.loads(self.path.read_text())["ficha"]
        ficha["reglas"] = "Nueva regla"
        self.update(ficha=ficha)
        self.assertEqual(self.state()["result"], "blocked")

    def test_critical_and_free_answers(self):
        question = {"id": "q1", "ronda": 1, "pregunta": "¿Qué ocurre?", "motivo": "Afecta al flujo",
                    "critica": True, "opciones": ["A", "B"], "recomendacion": "A",
                    "justificacion": "Menor riesgo", "respuesta": None}
        self.update(preguntas=[question])
        result = self.state()
        self.assertIn("Decisión crítica pendiente: q1", result["reasons"])
        self.assertEqual(sdlc.refinement(self.root, "example", "Sí", result["fingerprint"], "R")["result"], "blocked")
        question["respuesta"] = "Una tercera opción"
        self.update(preguntas=[question])
        result = self.state()
        self.assertEqual(approve_refinement(self.root, "Sí", "R")["result"], "ready")

    def test_invalid_records_and_shared_owner(self):
        self.update(ficha={})
        self.assertIn("La ficha funcional está incompleta.", self.state()["reasons"])
        create_refinement(self.root)
        settings = json.loads(self.config.read_text())
        settings.update(responsibility_mode="shared", responsibilities={"scope": "Ana", "milestone": "Luis", "acceptance": "Ana"})
        self.config.write_text(json.dumps(settings))
        result = self.state()
        self.assertEqual(result["result"], "blocked")
        approve_refinement(self.root, "Sí", "Luis")
        result = self.state()
        self.assertEqual(sdlc.refinement(self.root, "example", "Sí", result["fingerprint"], "Luis")["result"], "blocked")
        self.assertEqual(sdlc.refinement(self.root, "example", "Sí", result["fingerprint"], "Ana")["result"], "ready")

    def test_validation_requires_presentation_and_current_content(self):
        self.update(preguntas=[])
        result = self.state()
        self.assertIn("Falta la presentación y validación humana de la ficha.", result["reasons"])
        self.assertEqual(sdlc.refinement(self.root, "example", "Sí", result["fingerprint"], "R")["result"], "blocked")
        self.assertEqual(approve_refinement(self.root, "Sí", "R")["result"], "ready")
        self.spec.write_text("Cambió el requisito")
        self.assertTrue(any("versión vigente" in r for r in self.state()["reasons"]))

    def test_rejects_unapproved_or_mismatched_response(self):
        data = json.loads(self.path.read_text())
        data["preguntas"][-1]["estado"] = "corregida"
        self.update(preguntas=data["preguntas"])
        result = self.state()
        self.assertEqual(sdlc.refinement(self.root, "example", "Sí", result["fingerprint"], "R")["result"], "blocked")
        self.assertEqual(approve_refinement(self.root, "Sí", "R")["result"], "ready")
        result = self.state()
        self.assertEqual(sdlc.refinement(self.root, "example", "Otra respuesta", result["fingerprint"], "R")["result"], "blocked")

    def test_corrected_ficha_requires_new_presentation(self):
        data = json.loads(self.path.read_text())
        data["preguntas"][-1].update(estado="corregida", respuesta="Corrige el alcance")
        data["ficha"]["alcance"] = "Alcance corregido"
        self.path.write_text(json.dumps(data))
        self.assertEqual(self.state()["result"], "blocked")
        self.assertEqual(approve_refinement(self.root, "Adelante", "R")["result"], "ready")

    def test_missing_record_and_cli(self):
        self.path.unlink()
        tool = Path(sdlc.__file__)
        result = subprocess.run([sys.executable, "-B", str(tool), "refinement", "--change", "example"],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Falta la ficha", result.stdout)


if __name__ == "__main__":
    unittest.main()
