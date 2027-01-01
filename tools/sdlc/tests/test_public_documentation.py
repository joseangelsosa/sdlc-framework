from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[3]


class PublicDocumentationTests(unittest.TestCase):
    def test_mobile_visor_guidance(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        mobile = readme.split("## Revisar interfaces desde el móvil", 1)[1].split("## Referencia técnica", 1)[0]
        for detail in (
            "La skill `ver-prueba-en-directo`",
            "Reproduce la prueba del carrito y déjame verla en directo.",
            "Sync instala la skill por defecto",
            "CLI `visor-pruebas` y configura Tailscale Serve privado",
            "[guía del visor](docs/visor-skill.md#preparar-cada-mac)",
            "El visor muestra una pestaña web dedicada.",
            "No comparte una ventana nativa, la terminal ni una pantalla existente.",
            "El enlace de invitación es privado y de un solo uso.",
            "El directo caduca a los 15 minutos.",
            "Cerrar el vídeo no acredita que la prueba haya superado sus comprobaciones.",
        ):
            with self.subTest(detail=detail):
                self.assertIn(detail, mobile)
        guide = (ROOT / "docs/visor-skill.md").read_text(encoding="utf-8")
        self.assertIn("## Preparar cada Mac", guide)

    def test_creator_and_mit_license(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        footer = readme.split("## Autor y licencia", 1)[1]
        for detail in (
            "Creado por **José Ángel Sosa**",
            "[GitHub](https://github.com/joseangelsosa)",
            "proyecto abierto con licencia [MIT](LICENSE)",
            "El contenido importado del visor conserva su procedencia y se rige por los términos de su",
            "[repositorio de origen](https://github.com/joseangelsosa/visor-pruebas-directo)",
        ):
            with self.subTest(detail=detail):
                self.assertIn(detail, footer)
        license_text = " ".join((ROOT / "LICENSE").read_text(encoding="utf-8").split())
        for detail in (
            "MIT License", "Copyright (c) 2027 José Ángel Sosa",
            "Permission is hereby granted, free of charge",
            "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell",
            "The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.",
            'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED',
            "MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT",
            "IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY",
            "WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE",
        ):
            with self.subTest(detail=detail):
                self.assertIn(detail, license_text)
