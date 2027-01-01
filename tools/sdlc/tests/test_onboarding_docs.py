from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


class OnboardingGuideTests(unittest.TestCase):
    def setUp(self):
        self.readme = read("README.md")
        self.guide = self.readme.split("<summary>Instalar Git, Python y OpenSpec desde cero", 1)[1].split("</details>", 1)[0]

    def test_terminal_for_each_platform(self):
        section = self.guide.split("#### Abrir la terminal", 1)[1].split("#### Windows", 1)[0]
        for instruction in ("Inicio", "PowerShell", "⌘ + espacio", "Ctrl + Alt + T",
                            "Ctrl + V", "⌘ + V", "Ctrl + Mayús + V", "Intro", "número de versión"):
            self.assertIn(instruction, section)

    def test_installation_by_platform(self):
        windows = self.guide.split("#### Windows", 1)[1].split("#### macOS", 1)[0]
        mac = self.guide.split("#### macOS", 1)[1].split("#### Linux", 1)[0]
        linux = self.guide.split("#### Linux", 1)[1].split("#### Node.js", 1)[0]
        for command in ("winget install --id Git.Git", "Python.Python.3.13",
                        "OpenJS.NodeJS.LTS", "npm.cmd install -g @fission-ai/openspec@1.14.1",
                        "py -3 --version", "openspec.cmd --version"):
            self.assertIn(command, windows)
        for command in ("xcode-select --install", "python3 --version", "python.org/downloads/macos"):
            self.assertIn(command, mac)
        for command in ("sudo apt install git python3 curl", "sudo dnf install git python3 curl"):
            self.assertIn(command, linux)
        self.assertIn("nvm install 22", self.guide)
        self.assertIn("npm install -g @fission-ai/openspec@1.14.1", self.guide)

    def test_errors_and_existing_versions(self):
        errors = self.guide.split("#### Comprobar y resolver problemas", 1)[1]
        for instruction in ("vuelve a abrirla", "3.11", "sudo npm", "Evita compartir contraseñas", "repite la comprobación", "pregunta a Codex"):
            self.assertIn(instruction, errors)
        self.assertIn("Si muestra otra versión, consulta", self.guide)
        self.assertIn("Si el comando no existe, instala OpenSpec", self.guide)

    def test_windows_manual_continuation(self):
        manual = read("docs/sync.md")
        self.assertIn("py -3 -B $installer --root", self.readme)
        self.assertIn("<details>", self.readme.split("### Antes de empezar", 1)[1].split("### 1. Prepara la carpeta", 1)[0])
        self.assertNotIn("docs/instalar-herramientas.md", self.readme)
        self.assertIn("### Instalar desde Windows PowerShell", manual)
        self.assertIn('py -3 -B $installer --root "$PWD" --answers $respuestas plan', manual)
        self.assertIn('py -3 -B $installer --root "$PWD" --answers $respuestas apply --approve HUELLA', manual)
        self.assertIn("py -3 -m json.tool", self.readme)

    def test_installation_question_is_natural_and_read_only(self):
        section = self.readme.split("### 4. Prueba tu primera petición", 1)[1].split("\n## ", 1)[0]
        self.assertIn("¿Está instalado el Framework SDLC", section)
        self.assertIn("sin modificar nada", section)
        self.assertNotIn("$sync", section)
        self.assertNotIn("$sdlc", section)
        sync = read(".agents/skills/sync/SKILL.md")
        self.assertIn("Comprueba si el Framework SDLC está instalado", sync.splitlines()[2])
        for instruction in ("framework.lock.json", "huellas SHA-256", "sin conexión",
                            "No apliques un plan ni instales componentes"):
            self.assertIn(instruction, sync)

    def test_missing_installation_and_natural_change(self):
        sync = read(".agents/skills/sync/SKILL.md")
        sdlc = read(".agents/skills/sdlc/SKILL.md")
        self.assertIn("Si falta el registro, explica que no hay una instalación verificable", sync)
        self.assertIn("Si es inválido o ilegible, informa del problema", sync)
        self.assertIn("visor.installed_sha256", sync)
        self.assertIn("cómo iniciar la incorporación o adopción", sync)
        self.assertIn("necesidad de cambio del proyecto", sdlc.splitlines()[2])
        self.assertIn("aunque no nombre SDLC", sdlc.splitlines()[2])
        section = self.readme.split("### 4. Prueba tu primera petición", 1)[1].split("\n## ", 1)[0]
        self.assertIn("Añade un saludo", section)
        self.assertIn("Codex debería seleccionar el flujo SDLC", section)
