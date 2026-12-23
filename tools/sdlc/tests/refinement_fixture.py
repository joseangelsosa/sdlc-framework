"""Ficha funcional sintética para pruebas del flujo de revisión."""
import json
import hashlib
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import sdlc


def create_refinement(root):
    change = root / "openspec/changes/example"
    spec = change / "specs/example/spec.md"
    spec.parent.mkdir(parents=True, exist_ok=True)
    spec.write_text("## ADDED Requirements\n\n### Requirement: Ejemplo\n"
                    "\n#### Scenario: Caso\n- **WHEN** ocurre\n- **THEN** responde\n", encoding="utf-8")
    path = root / ".sdlc/changes/example/refinement.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ("objetivo", "alcance", "actores", "reglas", "datos", "excepciones", "escenarios", "fuentes")
    path.write_text(json.dumps({"version": 3, "ficha": {k: "Ejemplo" for k in fields},
                                "preguntas": []}), encoding="utf-8")
    approve_refinement(root, "Aprobación simulada", "Responsable")


def approve_refinement(root, decision, owner):
    path = root / ".sdlc/changes/example/refinement.json"
    data = json.loads(path.read_text())
    presentation = sdlc.refinement(root, "example")["presentation_fingerprint"]
    data["preguntas"].append({"id": "validacion-" + str(len(data["preguntas"]) + 1), "tipo": "validacion",
        "ronda": 1, "pregunta": "¿Validas la ficha?", "motivo": "Confirmar alcance", "critica": True,
        "opciones": ["Aprobar (recomendado)", "Corregir"], "recomendacion": "Aprobar (recomendado)", "justificacion": "Ficha revisada",
        "respuesta": decision, "presentacion": "Conversación simulada", "contenido": presentation,
        "estado": "aprobada"})
    path.write_text(json.dumps(data))
    fingerprint = sdlc.refinement(root, "example")["fingerprint"]
    return sdlc.refinement(root, "example", decision, fingerprint, owner)


def coverage_review(root, candidate):
    base = root / ".sdlc/changes/example"
    references = []
    records = [json.loads(p.read_text()) for p in (base / "checks").glob("*.json")]
    for record in sorted(records, key=lambda r: r["date"], reverse=True):
        if record.get("candidate") != candidate or record.get("result") != "passed":
            continue
        report = (record.get("test_results") or {}).get("report", {})
        references.extend({"check": record["check"], "id": t["id"]}
                          for t in report.get("tests", []) if t["state"] == "passed")
    matrix = {"refinement": sdlc.refinement(root, "example")["fingerprint"],
              "scenarios": {"example::Ejemplo::Caso": {"decisions": [], "tests": references[:1]}}}
    raw = json.dumps(matrix).encode()
    (base / "qa-coverage.json").write_bytes(raw)
    return {"qa_coverage": hashlib.sha256(raw).hexdigest(), "qa_notes": "Ficha y excepciones revisadas."}
