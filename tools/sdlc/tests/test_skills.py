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
