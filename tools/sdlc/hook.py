#!/usr/bin/env python3
"""Manejadores opcionales de contexto y avisos. Requieren configuración explícita."""
import json
from pathlib import Path
import re
import sys


def pending_changes(root):
    changes = root / "openspec/changes"
    if not changes.is_dir():
        return {}
    result = {}
    for path in sorted(changes.iterdir()):
        if path.is_dir() and re.fullmatch(r"[a-z0-9][a-z0-9-]*", path.name) and path.name != "archive":
            pending = root / ".sdlc/changes" / path.name / "pending"
            runs = sorted(p.name for p in pending.glob("*.json"))
            if runs:
                result[path.name] = runs
    return result


def handle(event, name):
    if not isinstance(event, dict) or event.get("hook_event_name") != name:
        raise ValueError("Evento de hook inválido.")
    cwd = event.get("cwd")
    if not isinstance(cwd, str) or not Path(cwd).is_absolute():
        raise ValueError("Falta la raíz del proyecto.")
    pending = pending_changes(Path(cwd))
    if name == "SessionStart":
        context = "Consulta OpenSpec y los resúmenes SDLC antes de retomar un cambio."
        if pending:
            context += " Cambios con ejecuciones pendientes de conciliar: " + ", ".join(pending) + "."
        return {"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context}}
    if name == "Stop":
        if pending and event.get("stop_hook_active") is not True:
            return {"decision": "block", "reason": "Hay ejecuciones SDLC sin conciliar en "
                    + ", ".join(pending) + ". Presenta el estado pendiente sin repetirlas."}
        return {}
    raise ValueError("Evento no soportado.")


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("Indica SessionStart o Stop.")
        event = json.load(sys.stdin)
        print(json.dumps(handle(event, sys.argv[1]), ensure_ascii=False))
        return 0
    except (ValueError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
