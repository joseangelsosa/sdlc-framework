import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]
SKILLS = ("sdlc", "sdlc-definir", "sdlc-planificar", "sdlc-implementar", "sdlc-revisar", "sdlc-cerrar", "sdlc-publicar")


class SkillStructureTests(unittest.TestCase):
    def test_expected_skill_headers(self):
        for name in SKILLS:
            with self.subTest(skill=name):
                content = (ROOT / ".agents/skills" / name / "SKILL.md").read_text(encoding="utf-8")
                lines = content.splitlines()
                self.assertEqual(lines[0], "---")
                end = lines.index("---", 1)
                header = lines[1:end]
                self.assertIn(f"name: {name}", header)
                self.assertTrue(any(line.startswith("description: ") and line[13:].strip() for line in header))
                self.assertTrue("\n".join(lines[end + 1:]).strip())

    def test_distributed_skills_apply_semver_at_each_step(self):
        manifest = json.loads((ROOT / "tools/sdlc/framework-manifest.json").read_text())
        guidance = {
            "sdlc": ("MAYOR.MENOR.PARCHE", "1.4.2 → 2.0.0", "1.4.2 → 1.5.0", "1.4.2 → 1.4.3"),
            "sdlc-definir": ("En la ficha propone", "decisiones de compatibilidad"),
            "sdlc-planificar": ("Registra en OpenSpec", "usos existentes siguen funcionando"),
            "sdlc-implementar": ("incompatibilidad fuera del alcance", "actualiza la propuesta SemVer"),
            "sdlc-revisar": ("Contrasta el nivel SemVer", "adaptación documentada"),
            "sdlc-cerrar": ("resumen del cambio aceptado", "último tag"),
            "sdlc-publicar": ("desde el último tag publicado", "nivel mayor requerido", "motivo en palabras sencillas"),
            "sync": ("mayor, menor o parche", "adaptación disponibles antes de pedir autorización"),
        }
        for skill, phrases in guidance.items():
            name = f".agents/skills/{skill}/SKILL.md"
            with self.subTest(skill=skill):
                self.assertIn(name, manifest["files"])
                content = (ROOT / name).read_text()
                for phrase in phrases:
                    self.assertIn(phrase, content)


class MobileCaptureGuidanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        skill = ".agents/skills/sdlc-implementar/SKILL.md"
        manifest = json.loads((ROOT / "tools/sdlc/framework-manifest.json").read_text())
        cls.distributed_files = manifest["files"]
        cls.skill = skill
        cls.guidance = (ROOT / skill).read_text().split("## Capturas para revisión desde el móvil", 1)[1]
        cls.readme = (ROOT / "README.md").read_text()

    def test_mobile_delivery_requires_real_capture_and_reference(self):
        self.assertIn(self.skill, self.distributed_files)
        self.assertIn("cada vez que una vista o un estado con cambios visibles esté listo", self.guidance)
        self.assertIn("abre la interfaz en ejecución", self.guidance)
        self.assertIn("Toma una captura real", self.guidance)
        self.assertIn("muéstrala en el progreso del hilo en esa entrega", self.guidance)
        self.assertIn("el hito, la vista o el estado mostrado y la referencia", self.guidance)

    def test_subsequent_mobile_delivery_updates_capture(self):
        self.assertIn(
            "Si la vista cambia de forma visible en una entrega posterior, muestra una captura actualizada.",
            self.guidance,
        )

    def test_desktop_and_unknown_client_have_captures_off(self):
        self.assertIn("Usa la última indicación inequívoca de la persona en el hilo.", self.guidance)
        self.assertIn("«Estoy desde el móvil» activa el modo móvil.", self.guidance)
        self.assertIn("«Estoy desde escritorio» lo desactiva en el mismo hilo.", self.guidance)
        self.assertIn("En un hilo sin indicación, las capturas quedan desactivadas.", self.guidance)
        self.assertIn("facilita la ruta o los pasos para probar", self.guidance)
        self.assertIn("«estoy desde el móvil»", self.readme)
        self.assertIn("«estoy desde escritorio»", self.readme)

    def test_delivery_without_visual_changes_omits_capture(self):
        self.assertIn("Omite las capturas en las entregas sin cambios visibles, incluso en modo móvil.", self.guidance)

    def test_capture_failure_reports_reason_and_review_steps(self):
        self.assertIn("Si no puedes capturar la interfaz o mostrar la imagen en el hilo", self.guidance)
        self.assertIn("comunica y registra el motivo en esa entrega", self.guidance)
        self.assertIn("facilita los pasos de revisión disponibles", self.guidance)

    def test_visual_evidence_preserves_checks_and_acceptance(self):
        self.assertIn(
            "Las capturas complementan las comprobaciones configuradas y la aceptación humana de la candidata.",
            self.guidance,
        )
