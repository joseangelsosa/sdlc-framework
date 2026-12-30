"""Validación de la copia fijada del visor y diagnóstico explícito de su CLI."""
import argparse
import ast
import hashlib
import json
import re
import subprocess
import sys

SOURCE = "https://github.com/joseangelsosa/visor-pruebas-directo.git"
SOURCE_PATH = "skill/ver-prueba-en-directo/SKILL.md"
BUNDLE = "tools/sdlc/visor_bundle.py"
SKILL = ".agents/skills/ver-prueba-en-directo/SKILL.md"
README = "https://github.com/joseangelsosa/visor-pruebas-directo#readme"
CAPABILITIES = {"registered", "guided", "step", "wait", "close"}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def validate_metadata(meta):
    if (not isinstance(meta, dict) or set(meta) != {"source", "path", "version", "commit", "blob", "sha256", "contract"}
            or meta["source"] != SOURCE or meta["path"] != SOURCE_PATH
            or not isinstance(meta["version"], str) or not re.fullmatch(r"v\d+\.\d+\.\d+", meta["version"])
            or not all(isinstance(meta[k], str) and re.fullmatch(pattern, meta[k]) for k, pattern in
                       (("commit", r"[0-9a-f]{40}"), ("blob", r"[0-9a-f]{40}"), ("sha256", r"[0-9a-f]{64}")))
            or type(meta["contract"]) is not int or meta["contract"] != 1):
        raise ValueError("Procedencia de la skill del visor inválida o contrato no admitido.")
    return meta


def render_bundle(meta, content):
    """Formato determinista de la copia generada por mantenimiento."""
    validate_metadata(meta)
    data = content.encode("utf-8")
    if sha256(data) != meta["sha256"] or git_blob(data) != meta["blob"]:
        raise ValueError("La huella de la skill no coincide con su procedencia.")
    dump = lambda value: json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return ("# Generado por import_visor.py. No editar.\n"
            + "SOURCE = " + dump(meta) + "\nCONTENT = " + dump(content) + "\n").encode("utf-8")


def read_bundle(data):
    """Lee constantes sin ejecutar código del repositorio de origen."""
    values = {}
    try:
        for node in ast.parse(data.decode("utf-8")).body:
            if (not isinstance(node, ast.Assign) or len(node.targets) != 1
                    or not isinstance(node.targets[0], ast.Name)
                    or node.targets[0].id not in ("SOURCE", "CONTENT") or node.targets[0].id in values):
                raise ValueError("Formato del paquete del visor inválido.")
            values[node.targets[0].id] = ast.literal_eval(node.value)
        meta, content = values["SOURCE"], values["CONTENT"]
        if not isinstance(content, str) or render_bundle(meta, content) != data:
            raise ValueError("Paquete del visor inválido.")
        return meta, content.encode("utf-8")
    except (SyntaxError, UnicodeError, KeyError, TypeError) as exc:
        raise ValueError("Paquete del visor inválido.") from exc


def doctor(executable="visor-pruebas"):
    """Consulta únicamente el diagnóstico. Nunca abre una sesión."""
    try:
        result = subprocess.run([executable, "integrate", "doctor"], capture_output=True,
                                text=True, timeout=30, check=False)
        data = json.loads(result.stdout)
        if (result.returncode or not isinstance(data, dict) or type(data.get("version")) is not int
                or data["version"] != 1 or data.get("ok") is not True
                or type(data.get("contract")) is not int or data["contract"] != 1
                or not isinstance(data.get("capabilities"), list)
                or not all(isinstance(c, str) for c in data["capabilities"])
                or not CAPABILITIES.issubset(data["capabilities"]) or data.get("tailscale") is not True):
            raise ValueError("La CLI requiere contrato 1, capacidades compatibles y Tailscale Serve privado.")
    except (OSError, subprocess.TimeoutExpired, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError("No se pudo verificar visor-pruebas. Consulta la guía oficial: " + README) from exc
    return {"compatible": True, "contract": 1, "tailscale_private": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["doctor"])
    parser.parse_args()
    try:
        print(json.dumps(doctor(), ensure_ascii=False))
    except ValueError as error:
        print(str(error) + " Consulta " + README, file=sys.stderr)
        sys.exit(1)
