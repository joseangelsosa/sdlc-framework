"""Registro local de invocaciones y perfiles de Codex."""

import json
import os
import tomllib
from datetime import date, datetime, timedelta, timezone
from uuid import uuid4


def profiles(root):
    result = {}
    for path in sorted((root / ".codex/agents").glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        name = data.get("name")
        if not isinstance(name, str) or not name.strip() or name in result:
            raise ValueError("Nombre de perfil de agente inválido o repetido: " + path.name)
        for key in ("model", "model_reasoning_effort"):
            if key in data and (not isinstance(data[key], str) or not data[key].strip()):
                raise ValueError("Configuración de modelo inválida: " + path.name)
        result[name] = {"file": str(path.relative_to(root)), "model": data.get("model"),
                        "effort": data.get("model_reasoning_effort")}
    return result


def model_policy(root):
    path = root / "tools/sdlc/model-policy.json"
    if not path.is_file():
        return None
    return parse_policy(path.read_bytes())


def parse_policy(payload):
    policy = json.loads(payload)
    if not isinstance(policy, dict) or policy.get("schema_version") != 1:
        raise ValueError("Versión de política de modelos inválida.")
    allowed, blocked, roles = policy.get("allowed_models"), policy.get("blocked_families"), policy.get("roles")
    if (not isinstance(allowed, list) or not allowed or any(not isinstance(m, str) or not m.strip() for m in allowed)
            or len(set(allowed)) != len(allowed) or not isinstance(blocked, list)
            or any(not isinstance(f, str) or not f.strip() for f in blocked)
            or any(f.casefold() in m.casefold() for m in allowed for f in blocked)
            or policy.get("default_model") not in allowed or not isinstance(roles, dict)
            or not roles or any(not isinstance(k, str) or not k or v not in allowed for k, v in roles.items())
            or type(policy.get("review_interval_days")) is not int or policy["review_interval_days"] < 1):
        raise ValueError("Política de modelos inválida.")
    try:
        date.fromisoformat(policy["reviewed_on"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Fecha de revisión de modelos inválida.") from exc
    return policy


def configured_models(policy):
    return {"principal": policy["default_model"], **policy["roles"]}


def model_paths(policy):
    return {"principal": ".codex/config.toml", **{
        role: f".codex/agents/{role}.toml" for role in policy["roles"]
    }}


def project_preferences(root):
    path = root / ".sdlc/project.json"
    if not path.is_file():
        return {}
    data = json.loads(path.read_bytes())
    if not isinstance(data, dict):
        raise ValueError("Configuración del proyecto inválida.")
    return data


def model_assignments(root, policy):
    preferences = project_preferences(root)
    expected = configured_models(policy)
    if "models" not in preferences:
        return expected
    models = preferences["models"]
    if not isinstance(models, dict):
        raise ValueError("Configuración de modelos del proyecto inválida.")
    for role in expected:
        if models.get(role) not in policy["allowed_models"]:
            raise ValueError("Modelo ausente o no permitido para " + role + ". Revisa la configuración con sync.")
    return {role: models[role] for role in expected}


def principal_profile(root):
    path = root / ".codex/config.toml"
    settings = tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    return {"file": str(path.relative_to(root)) if path.is_file() else None,
            "model": settings.get("model"), "effort": settings.get("model_reasoning_effort")}


def phase_identity(root, agent, phase):
    profile = principal_profile(root) if agent == "principal" else profiles(root).get(agent)
    if profile is None:
        raise ValueError("Perfil de agente desconocido: " + agent)
    model = profile["model"]
    message = (f"{phase.capitalize()} en curso." if agent == "principal"
               else f"Agente {agent} · {phase}.")
    return {"agent": agent, "phase": phase, "profile_model": model, "effective_model": None,
            "model_status": "unverified", "design_patterns": project_preferences(root).get("design_patterns"),
            "message": message}


def policy_report(root):
    policy = model_policy(root)
    if policy is None:
        return {"result": "blocked", "reasons": ["Falta la política de modelos."]}
    reasons = []
    actual = profiles(root)
    try:
        assignments = model_assignments(root, policy)
    except ValueError as exc:
        assignments = {}
        reasons.append(str(exc))
    if assignments and principal_profile(root)["model"] != assignments["principal"]:
        reasons.append("El modelo principal de Codex no coincide con la asignación del proyecto.")
    for role in policy["roles"]:
        if assignments and actual.get(role, {}).get("model") != assignments[role]:
            reasons.append("El perfil no coincide con la asignación del proyecto: " + role)
    for role in actual:
        if role.startswith("sdlc-") and role not in policy["roles"]:
            reasons.append("Perfil sin asignación en la política: " + role)
    due = date.fromisoformat(policy["reviewed_on"]) + timedelta(days=policy["review_interval_days"])
    return {"result": "blocked" if reasons else "ready", "reasons": reasons,
            "policy": policy, "assignments": assignments, "review_due": due.isoformat(), "review_overdue": date.today() > due}


def events(root, change):
    path = root / ".sdlc/changes" / change / "worklog.jsonl"
    records = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            record = json.loads(line)
            if not isinstance(record, dict) or record.get("change") != change or record.get("event") not in {"start", "end"}:
                raise ValueError("Registro de actividad inválido.")
            records.append(record)
    return records


def record_event(root, change, event, agent=None, phase=None, run=None, runtime_id=None,
                 requested_model=None, effective_model=None, evidence=None, status=None):
    records = events(root, change)
    if event == "list":
        return {"change": change, "events": records}
    if event == "start" and effective_model and not (runtime_id and evidence):
        raise ValueError("El modelo efectivo requiere identificador y referencia de evidencia del entorno.")
    if event == "start":
        if not agent or not phase or run or status:
            raise ValueError("El inicio requiere agente y fase.")
        profile = principal_profile(root) if agent == "principal" else profiles(root).get(agent)
        if profile is None:
            raise ValueError("Perfil de agente desconocido: " + agent)
        policy = model_policy(root)
        policy_model = model_assignments(root, policy).get(agent) if policy else None
        if policy and (not policy_model or (agent != "principal" and profile["model"] != policy_model)
                       or (requested_model and requested_model != policy_model)):
            raise ValueError("El modelo solicitado o el perfil incumple la política de modelos.")
        entry = {"run": str(uuid4()), "agent": agent, "phase": phase, "profile": profile.get("file"),
                 "profile_model": profile.get("model"), "effort": profile.get("effort"),
                 "requested_model": requested_model or (profile.get("model") if agent != "principal" else None),
                 "runtime_id": runtime_id,
                 "policy_model": policy_model,
                 "request_matches_profile": (requested_model == profile["model"]
                                             if requested_model and profile.get("model") else None)}
    elif event == "end":
        starts = [r for r in records if r["run"] == run and r["event"] == "start"]
        if len(starts) != 1 or any(r["run"] == run and r["event"] == "end" for r in records):
            raise ValueError("La invocación no existe o ya terminó.")
        if agent or phase or requested_model or status not in {"completed", "failed", "cancelled"}:
            raise ValueError("El fin requiere run y un estado válido.")
        entry = {k: v for k, v in starts[0].items() if k not in {"event", "date", "effective_model", "evidence", "model_status"}}
        if runtime_id and entry.get("runtime_id") and runtime_id != entry["runtime_id"]:
            raise ValueError("El identificador del entorno no corresponde a la invocación.")
        entry["runtime_id"] = runtime_id or entry.get("runtime_id")
        if effective_model and not (entry["runtime_id"] and evidence):
            raise ValueError("El modelo efectivo requiere evidencia del entorno.")
        effective_model = effective_model or starts[0].get("effective_model")
        evidence = evidence or starts[0].get("evidence")
        entry["status"] = status
    else:
        raise ValueError("Evento de actividad inválido.")
    expected = {value for value in (entry.get("requested_model"), entry.get("profile_model")) if value}
    if not expected and entry.get("policy_model"):
        expected.add(entry["policy_model"])
    model_status = ("unverified" if not effective_model else "observed" if not expected
                    else "match" if expected == {effective_model} else "mismatch")
    policy = model_policy(root)
    policy_allowed = effective_model in policy["allowed_models"] if effective_model and policy else None
    entry.update({"change": change, "event": event, "date": datetime.now(timezone.utc).isoformat(),
                  "effective_model": effective_model, "evidence": evidence, "model_status": model_status,
                  "policy_allowed": policy_allowed})
    path = root / ".sdlc/changes" / change / "worklog.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(entry, ensure_ascii=False) + "\n").encode()
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        if os.write(fd, data) != len(data):
            raise OSError("Escritura incompleta del registro de actividad.")
    finally:
        os.close(fd)
    return entry
