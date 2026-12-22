#!/usr/bin/env python3
"""Comprobaciones locales para un cambio OpenSpec."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from uuid import uuid4


def project_root():
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True
    )
    root = Path(result.stdout.strip()).resolve()
    if Path.cwd().resolve() != root:
        raise ValueError("Ejecuta la utilidad desde la raíz del proyecto.")
    return root


def config(root):
    data = json.loads((root / ".sdlc/project.json").read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Versión de configuración desconocida.")
    checks = data.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError("Configura al menos una comprobación.")
    seen = set()
    for check in checks:
        if not isinstance(check, dict):
            raise ValueError("Comprobación inválida.")
        name, argv, timeout = check.get("id"), check.get("argv"), check.get("timeout_seconds")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name) or name in seen:
            raise ValueError("Identificador de comprobación inválido o repetido.")
        if not isinstance(argv, list) or not argv or any(not isinstance(a, str) or not a for a in argv):
            raise ValueError("Los argumentos deben ser una lista de textos no vacíos.")
        if type(timeout) is not int or timeout < 1:
            raise ValueError("El plazo debe ser un entero positivo.")
        seen.add(name)
    if type(data.get("max_correction_cycles", 2)) is not int or not 0 <= data.get("max_correction_cycles", 2) <= 2:
        raise ValueError("El presupuesto debe estar entre cero y dos ciclos.")
    if data.get("responsibility_mode", "single") not in {"single", "shared"}:
        raise ValueError("Modo de responsabilidad desconocido.")
    return data


def candidate(root):
    """Identifica el contenido actual de archivos versionados y nuevos."""
    files = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=root, capture_output=True, check=True
    ).stdout.split(b"\0")
    digest = hashlib.sha256()
    for name in sorted(set(files) - {b""}):
        relative = Path(os.fsdecode(name))
        if relative.parts[0] == ".sdlc" and relative != Path(".sdlc/project.json"):
            continue
        path = root / relative
        digest.update(name + b"\0")
        if path.is_symlink():
            digest.update(b"link\0" + os.fsencode(os.readlink(path)))
        elif path.is_file():
            digest.update(b"file\0")
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(block)
        else:
            digest.update(b"missing-or-directory")
        digest.update(b"\0")
    return digest.hexdigest()


def run_check(root, change, name):
    settings = config(root)
    check = next((item for item in settings["checks"] if item["id"] == name), None)
    if check is None:
        raise ValueError("Comprobación desconocida.")
    before = candidate(root)
    started = time.monotonic()
    try:
        result = subprocess.run(
            check["argv"], cwd=root, capture_output=True, timeout=check["timeout_seconds"]
        )
        code, output, error = result.returncode, result.stdout, result.stderr
        outcome = "passed" if code == 0 else "failed"
    except subprocess.TimeoutExpired as exc:
        code, output, error = None, exc.stdout or b"", exc.stderr or b""
        outcome = "timeout"
    except OSError as exc:
        code, output, error = None, b"", str(exc).encode()
        outcome = "error"
    duration = round(time.monotonic() - started, 3)
    after = candidate(root)
    if before != after:
        outcome = "candidate_changed"
    run_id = str(uuid4())
    local = root / ".sdlc/local"
    local.mkdir(parents=True, exist_ok=True)
    log = local / (run_id + ".log")
    log.write_bytes(output + b"\n" + error)
    record = {
        "change": change, "check": name, "argv": check["argv"],
        "date": datetime.now(timezone.utc).isoformat(), "duration_seconds": duration,
        "exit_code": code, "result": outcome, "candidate": before,
        "candidate_after": after, "local_log": str(log.relative_to(root))
    }
    directory = root / ".sdlc/changes" / change / "checks"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / (run_id + ".json")).write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0 if outcome == "passed" else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("status", "validate", "check"):
        command = commands.add_parser(name)
        command.add_argument("--change", required=True)
        if name == "check":
            command.add_argument("--check", required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.change):
        parser.error("El identificador del cambio debe usar letras minúsculas, números o guiones.")
    try:
        root = project_root()
        if not (root / "openspec/changes" / args.change).is_dir():
            raise ValueError("El cambio OpenSpec activo no existe.")
        if args.command == "check":
            return run_check(root, args.change, args.check)
        operation = ["openspec", "status", "--change", args.change, "--json"]
        if args.command == "validate":
            operation = ["openspec", "validate", args.change, "--strict"]
        return subprocess.run(operation, cwd=root).returncode
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
