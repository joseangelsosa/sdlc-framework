"""Decisiones del proyecto que se confirman al instalar o sincronizar."""

from copy import deepcopy
import json
import re
import tomllib

from activity import configured_models, model_paths
from sdlc import validate_checks, validate_config


PATH = ".sdlc/project.json"
COMPONENT = "tools/sdlc/project_settings.py"
POLICY = "tools/sdlc/model-policy.json"
MISSING = object()


def resolve(root, original, answers, policy):
    """Combina respuestas explícitas y devuelve las decisiones aún pendientes."""
    data = json.loads(original) if original is not None else {"schema_version": 1}
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Versión de configuración desconocida.")
    answers = deepcopy(answers or {})
    questions = []
    editable = []

    def choose(container, key, prompt, valid, *, prefix="", options=None, recommended=MISSING):
        path = prefix + key
        editable.append(path)
        value = answers.pop(path, container.get(key, MISSING))
        if value is not MISSING and valid(value):
            container[key] = value
            return value
        question = {"key": path, "prompt": prompt, "invalid": value is not MISSING}
        if options is not None:
            question["options"] = options
        if recommended is not MISSING:
            question["recommended"] = recommended
        questions.append(question)
        return MISSING

    def section(parent, key):
        current = parent.get(key, {})
        if not isinstance(current, dict):
            raise ValueError("Configuración inválida en " + key + ". Corrige el objeto antes de sincronizar.")
        parent[key] = current
        return current

    choose(data, "design_patterns", "¿Exigir patrones de diseño en los cambios de la aplicación?",
           lambda value: type(value) is bool, options=[True, False])
    choose(data, "max_correction_cycles", "¿Cuántos ciclos de corrección se permiten por cambio?",
           lambda value: type(value) is int and value >= 0, recommended=2)
    mode = choose(data, "responsibility_mode", "¿Una persona asume todas las responsabilidades o se reparten?",
                  lambda value: value in ("single", "shared"), options=["single", "shared"], recommended="single")
    if mode == "shared":
        owners = section(data, "responsibilities")
        for role, label in (("scope", "alcance"), ("milestone", "hito"), ("acceptance", "aceptación")):
            choose(owners, role, f"¿Quién es responsable de {label}?",
                   lambda value: isinstance(value, str) and bool(value.strip()), prefix="responsibilities.")
    checks = choose(data, "checks", "¿Qué comprobaciones ejecuta el proyecto? Indica identificadores, argumentos y plazos.",
                    lambda value: isinstance(value, list) and bool(value)
                    and all(isinstance(item, dict) for item in value))
    if checks is not MISSING:
        prior_questions = len(questions)
        used_ids = set()
        for index, check in enumerate(checks):
            prefix = f"checks.{index}."
            name = choose(check, "id", f"¿Qué identificador tiene la comprobación {index + 1}?",
                          lambda value: isinstance(value, str) and bool(re.fullmatch(r"[a-z0-9][a-z0-9-]*", value))
                          and value not in used_ids, prefix=prefix)
            if name is not MISSING:
                used_ids.add(name)
            choose(check, "argv", f"¿Qué comando y argumentos ejecuta la comprobación {index + 1}?",
                   lambda value: isinstance(value, list) and bool(value)
                   and all(isinstance(arg, str) and arg for arg in value), prefix=prefix)
            choose(check, "timeout_seconds", f"¿Cuántos segundos puede tardar la comprobación {index + 1}?",
                   lambda value: type(value) is int and value > 0, prefix=prefix, recommended=120)
        if len(questions) == prior_questions:
            validate_checks(checks)

    publication = choose(data, "publication", "¿Quieres configurar la publicación Git privada?",
                         lambda value: value is None or isinstance(value, dict), options=[None, {}], recommended=None)
    first_publication_question = len(questions)
    if isinstance(publication, dict):
        for key, prompt, suggestion, pattern in (
            ("project_name", "¿Qué nombre tendrá el repositorio?", root.name, r".+"),
            ("prefix", "¿Qué prefijo de repositorio quieres usar?", "framework-sdlc-", r"(?:[a-z0-9]+-)*"),
            ("remote", "¿Qué remoto Git se usará?", "origin", r"[A-Za-z0-9][A-Za-z0-9._-]*"),
            ("branch", "¿Qué rama se publicará?", "main", r"[A-Za-z0-9][A-Za-z0-9._/-]*"),
        ):
            choose(publication, key, prompt,
                   lambda value: isinstance(value, str) and bool(re.fullmatch(pattern, value)) and ".." not in value,
                   prefix="publication.", recommended=suggestion)
        choose(publication, "owner", "¿Qué cuenta u organización será propietaria? Usa null para la cuenta autenticada.",
               lambda value: value is None or (isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", value))),
               prefix="publication.", recommended=None)
        choose(publication, "exclude", "¿Qué patrones de rutas se excluirán de la publicación?",
               lambda value: isinstance(value, list) and all(isinstance(item, str) and item for item in value),
               prefix="publication.", recommended=[])
        if len(questions) == first_publication_question:
            from publication import settings
            settings(root, data)

    models = section(data, "models")
    recommendations = configured_models(policy)
    allowed = policy["allowed_models"]
    for role, recommendation in recommendations.items():
        choose(models, role, f"¿Qué modelo de Codex usará {role}?", lambda value: value in allowed,
               prefix="models.", options=[recommendation] + [model for model in allowed if model != recommendation],
               recommended=recommendation)
    if answers:
        raise ValueError("Respuestas desconocidas o inaplicables: " + ", ".join(sorted(answers)))
    if not questions:
        validate_config(data)
    return data, {"questions": questions, "editable": editable, "models": {
        role: models.get(role) if models.get(role) in allowed else None for role in recommendations
    }}


def configure_model_files(files, models, policy):
    """Personaliza exclusivamente las claves model de las plantillas gestionadas."""
    result = {}
    for role, name in model_paths(policy).items():
        if name not in files:
            raise ValueError("Falta la plantilla Codex: " + name)
        template = files[name].decode("utf-8")
        parsed = tomllib.loads(template)
        if role != "principal" and parsed.get("name") != role:
            raise ValueError("El nombre del perfil no coincide: " + name)
        if parsed.get("model") == models[role]:
            continue
        line = "model = " + json.dumps(models[role], ensure_ascii=False)
        rendered, count = re.subn(r"^model[ \t]*=[^\r\n]*", lambda _: line, template, count=1, flags=re.M)
        if count != 1 or tomllib.loads(rendered) != dict(parsed, model=models[role]):
            raise ValueError("No se pudo aplicar el modelo a la plantilla: " + name)
        result[name] = rendered.encode("utf-8")
    return result
