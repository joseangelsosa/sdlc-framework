import json
from pathlib import Path
import tempfile
import unittest

from refinement_fixture import sdlc


class FunctionalReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.change = self.root / "openspec/changes/example"
        self.base = self.root / ".sdlc/changes/example"
        (self.change / "specs/example").mkdir(parents=True)
        self.base.mkdir(parents=True)
        (self.root / ".sdlc/project.json").write_text(json.dumps({"schema_version": 1, "checks": [{
            "id": "unit", "argv": ["python3"], "timeout_seconds": 10
        }]}))
        for name in ("proposal.md", "design.md", "tasks.md", "specs/example/spec.md"):
            (self.change / name).write_text("- [ ] tarea\n" if name == "tasks.md" else name)
        self.record = {"version": 4, "ficha": {k: "Confirmado" for k in (
            "objetivo", "alcance", "actores", "reglas", "datos", "excepciones", "escenarios", "fuentes"
        )}, "preguntas": []}
        self.write_record()

    def write_record(self):
        (self.base / "refinement.json").write_text(json.dumps(self.record))

    def state(self):
        return sdlc.refinement(self.root, "example", require_review=True)

    def review(self):
        review = {"huella": self.state()["review_fingerprint"], "revisor": "Codex",
                  "resultado": "sin_dudas", "dudas": [], "evidencias": {k: "Revisado" for k in (
                      "alcance", "reglas", "escenarios", "excepciones", "coherencia")}}
        (self.base / "functional-review.json").write_text(json.dumps(review))

    def test_review_required_and_invalidated_by_artifact_changes(self):
        self.assertEqual(self.state()["result"], "blocked")
        self.review()
        self.assertEqual(self.state()["result"], "ready")
        (self.change / "tasks.md").write_text("- [x] tarea\n")
        self.assertEqual(self.state()["result"], "ready")
        (self.change / "design.md").write_text("Cambio funcional")
        self.assertEqual(self.state()["result"], "blocked")

    def test_design_pattern_policy_applies_to_refinement(self):
        path = self.root / ".sdlc/project.json"
        config = json.loads(path.read_text())
        config["design_patterns"] = False
        path.write_text(json.dumps(config))
        self.review()
        self.assertEqual(self.state()["result"], "ready")

        config["design_patterns"] = True
        path.write_text(json.dumps(config))
        self.assertEqual(self.state()["result"], "blocked")
        self.review()
        self.assertTrue(any("Patrones de diseño" in reason for reason in self.state()["reasons"]))
        design = self.change / "design.md"
        design.write_text("## Patrones de diseño\n\nMVC separa datos, presentación y coordinación.\n")
        self.review()
        self.assertEqual(self.state()["result"], "ready")
        self.assertFalse(any("Patrones de diseño" in reason for reason in self.state()["reasons"]))

    def test_unanswered_question_blocks_even_with_review(self):
        self.record["preguntas"] = [{"id": "orden", "ronda": 1, "pregunta": "¿Orden?",
                                     "motivo": "Afecta la lista", "critica": False,
                                     "opciones": [], "recomendacion": None,
                                     "justificacion": "Falta decidir", "respuesta": None}]
        self.write_record()
        self.review()
        self.assertEqual(self.state()["result"], "blocked")
        self.record["preguntas"][0]["respuesta"] = "Por fecha"
        self.write_record()
        self.assertEqual(self.state()["result"], "blocked")
        self.review()
        self.assertEqual(self.state()["result"], "ready")

    def test_legacy_record_cannot_authorize_construction(self):
        self.record["version"] = 3
        self.write_record()
        self.assertEqual(self.state()["result"], "blocked")

    def test_changed_ficha_and_specs_require_new_review(self):
        self.review()
        self.record["ficha"]["reglas"] = "Nueva regla"
        self.write_record()
        self.assertEqual(self.state()["result"], "blocked")
        self.review()
        (self.change / "specs/example/spec.md").write_text("Nueva regla")
        self.assertEqual(self.state()["result"], "blocked")

    def test_review_with_doubts_or_missing_evidence_blocks(self):
        self.review()
        path = self.base / "functional-review.json"
        review = json.loads(path.read_text())
        review["resultado"] = "con_dudas"
        review["dudas"] = ["orden"]
        path.write_text(json.dumps(review))
        self.assertEqual(self.state()["result"], "blocked")
        review["resultado"] = "sin_dudas"
        review["dudas"] = []
        del review["evidencias"]["excepciones"]
        path.write_text(json.dumps(review))
        self.assertEqual(self.state()["result"], "blocked")

    def test_reviewer_instructions_cover_questions_and_continuation(self):
        root = Path(__file__).resolve().parents[3] / ".agents/skills"
        reviewer = (root / "sdlc-revisar-funcional/SKILL.md").read_text()
        planner = (root / "sdlc-planificar/SKILL.md").read_text()
        entry = (root / "sdlc/SKILL.md").read_text()
        for instruction in ("Solicita respuesta", "texto libre", "repite la revisión", "sin_dudas"):
            self.assertIn(instruction, reviewer)
        self.assertIn("sin pedir aprobación adicional", planner)
        self.assertIn("pregunta antes de implementar", entry)
        self.assertIn("continuar autoriza el paso presentado", entry)

    def test_codex_questions_use_selector_with_custom_input(self):
        root = Path(__file__).resolve().parents[3] / ".agents/skills"
        entry = (root / "sdlc/SKILL.md").read_text()
        self.assertIn("request_user_input", entry)
        self.assertIn("No presentes opciones como una lista de texto", entry)
        self.assertIn("texto libre", entry)
        self.assertIn("opción «Otro» duplicada", entry)
        for skill in ("sdlc-definir", "sdlc-planificar", "sdlc-revisar-funcional"):
            self.assertIn("selector interactivo de Codex", (root / skill / "SKILL.md").read_text())
