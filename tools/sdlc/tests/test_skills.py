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
