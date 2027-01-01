import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]
SKILLS = ("sdlc", "sdlc-definir", "sdlc-planificar", "sdlc-implementar", "sdlc-revisar", "sdlc-cerrar", "sdlc-publicar")


class SkillStructureTests(unittest.TestCase):
    def test_sdlc_entry_checks_version_for_direct_phases(self):
        entry = (ROOT / ".agents/skills/sdlc/SKILL.md").read_text()
        self.assertIn("tools/sdlc/sync.py ensure", entry)
        self.assertIn("una vez por tarea", entry)
        self.assertIn("vuelve a leer las instrucciones", entry)
        for phase in ("definir", "planificar", "implementar", "revisar",
                      "revisar-funcional", "cerrar", "publicar"):
            with self.subTest(phase=phase):
                guidance = (ROOT / f".agents/skills/sdlc-{phase}/SKILL.md").read_text()
                self.assertIn("primera skill SDLC de la tarea", guidance)
                self.assertIn("comprobación de versión indicada en `sdlc`", guidance)

    def test_all_changes_require_sdlc_and_explicit_exceptions(self):
        manifest = json.loads((ROOT / "tools/sdlc/framework-manifest.json").read_text())
        entry = ".agents/skills/sdlc/SKILL.md"
        self.assertIn(entry, manifest["files"])
        guidance = (ROOT / entry).read_text()
        self.assertIn("Usa esta skill para cualquier cambio del proyecto", guidance.split("---", 2)[1])
        for phrase in ("todo cambio del proyecto", "No decidas omitir el framework",
                       "Espera autorización expresa", "registra su respuesta, alcance y motivo",
                       "Una respuesta ambigua o el silencio no autorizan la omisión"):
            self.assertIn(phrase, guidance)
        for path in ("AGENTS.md", ".agents/skills/sdlc-definir/SKILL.md",
                     ".agents/skills/sdlc-implementar/SKILL.md", "README.md", "docs/sync.md"):
            with self.subTest(path=path):
                content = (ROOT / path).read_text()
                self.assertIn("autorización expresa", content)
                self.assertIn(".sdlc/", content)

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


class SpecOpeningGuidanceTests(unittest.TestCase):
    def setUp(self):
        self.entry = (ROOT / ".agents/skills/sdlc/SKILL.md").read_text()

    def test_dns_retry_is_read_only_and_respects_permissions(self):
        self.assertIn("una sola consulta de lectura", self.entry)
        self.assertIn("sync.py plan", self.entry)
        self.assertIn("Si se deniega el permiso o falla la consulta, conserva la instalación", self.entry)
        self.assertIn("usage_notice.py", self.entry)
        self.assertIn("comunica la salida completa", self.entry)

    def test_reports_both_remaining_codex_windows_at_opening(self):
        self.assertIn("`get_usage_limits`", self.entry)
        self.assertIn("En el primer mensaje funcional, indica el porcentaje restante", self.entry)
        self.assertIn("ventanas de 300 y 10080 minutos", self.entry)
        self.assertIn("calcula 100 menos ese valor", self.entry)
        direct = (ROOT / ".agents/skills/sdlc-definir/SKILL.md").read_text()
        self.assertIn("consulta y muestra el aviso de cuota en el primer mensaje funcional", direct)

    def test_reports_local_reset_only_for_five_hour_window(self):
        self.assertIn("resetsAt de la ventana de 300 minutos", self.entry)
        self.assertIn("marca Unix futura en segundos y convertible", self.entry)
        self.assertIn("Muestra la hora en esa zona e identifícala junto al porcentaje de 5 h", self.entry)
        self.assertIn("codex_apps_client_time_context", self.entry)
        self.assertIn("Incluye la fecha si es otro día local", self.entry)
        self.assertIn("La cuota semanal se muestra sin hora de reinicio", self.entry)

    def test_invalid_reset_is_omitted_and_missing_percentage_is_reported(self):
        self.assertIn("Si falta el porcentaje, indica «no disponible» y muestra el reinicio válido", self.entry)
        self.assertIn("Si la marca falta, no es numérica y finita, queda fuera de rango, ya pasó o se desconoce la zona", self.entry)
        self.assertIn("omite la hora y conserva los datos disponibles", self.entry)

    def test_missing_quota_is_nonblocking_and_private(self):
        self.assertIn("Si una ventana carece de dato válido o la herramienta no está disponible", self.entry)
        self.assertIn("indica «no disponible» para la ventana correspondiente y continúa", self.entry)
        self.assertIn("evita guardar datos de cuenta en el proyecto", self.entry)

    def test_resuming_does_not_repeat_opening_quota_notice(self):
        self.assertIn("Omite este aviso al retomar una especificación existente.", self.entry)

    def test_analysis_and_qa_guidance_select_the_specialist_roles(self):
        definition = (ROOT / ".agents/skills/sdlc-definir/SKILL.md").read_text()
        functional = (ROOT / ".agents/skills/sdlc-revisar-funcional/SKILL.md").read_text()
        review = (ROOT / ".agents/skills/sdlc-revisar/SKILL.md").read_text()
        self.assertIn("La sesión principal coordina las fases, dirige a los subagentes e implementa", self.entry)
        self.assertIn("usa `sdlc-revisor` para el análisis habitual y `sdlc-analista-funcional` para reglas de negocio", definition)
        self.assertIn("crea primero el borrador OpenSpec para disponer de un identificador", definition)
        self.assertIn("criterios de aceptación críticos en `sdlc-analista-funcional`", functional)
        self.assertIn("Usa `sdlc-revisor` para el análisis habitual.", functional)
        self.assertIn("revisión de la matriz de cobertura en `sdlc-qa`", review)


class LocalTestOperationsGuidanceTests(unittest.TestCase):
    def test_entry_distinguishes_local_operations_and_project_changes(self):
        entry = (ROOT / ".agents/skills/sdlc/SKILL.md").read_text()
        section = entry.split("## Operaciones locales de prueba", 1)[1].split("\n## ", 1)[0]
        for rule in (
            "Arrancar, parar o reiniciar un entorno local con los comandos existentes",
            "ejecutar pruebas existentes",
            "Si no modifican archivos del proyecto",
            "sin abrir OpenSpec ni iniciar un ciclo SDLC",
            "fuera del proyecto o en ubicaciones locales ignoradas destinadas a esa prueba",
            "sin alterar datos preexistentes",
            "modificar código, pruebas, scripts, configuración o documentación",
            "aplica SDLC al cambio antes de hacerlo",
            "Implementar o modificar instaladores, infraestructura y flujos de despliegue, así como desplegar a producción, también sigue SDLC",
            "producción requiere su autorización específica",
            "efectos inciertos o potencialmente destructivos",
            "aclara el alcance antes de ejecutar",
            "informa y aplica SDLC antes de corregirlo",
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, section)

    def test_readme_documents_local_scope(self):
        readme = (ROOT / "README.md").read_text()
        section = readme.split("### Entornos locales de prueba", 1)[1].split("\n##", 1)[0]
        for rule in (
            "no requiere OpenSpec",
            "detener o reiniciar",
            "ejecutar pruebas existentes",
            "no modifica archivos del proyecto",
            "fuera del proyecto o en ubicaciones locales ignoradas destinadas a esa prueba",
            "sin alterar datos preexistentes",
            "aplica SDLC a esa modificación",
            "desplegar a producción, también sigue SDLC",
            "producción requiere autorización específica",
            "efectos inciertos o potencialmente destructivos",
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, section)
