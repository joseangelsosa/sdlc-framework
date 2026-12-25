#!/usr/bin/env python3
"""Comprobaciones locales para un cambio OpenSpec."""

import argparse
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from uuid import UUID, uuid4


def unittest_command(argv):
    """Devuelve las opciones de Python y los argumentos de unittest si son directos."""
    if not re.fullmatch(r"python(?:\d+(?:\.\d+)*)?(?:\.exe)?", Path(argv[0]).name, re.I):
        return None
    index = 1
    while index < len(argv):
        arg = argv[index]
        if arg == "-m":
            if index + 1 < len(argv) and argv[index + 1] == "unittest":
                return argv[1:index], argv[index + 2:]
            return None
        if arg in {"-W", "-X"}:
            index += 2
        elif (arg in {"-B", "-E", "-I", "-O", "-OO", "-P", "-S", "-s", "-u", "-v", "-q"}
              or arg.startswith(("-W", "-X"))):
            index += 1
        else:
            return None
    return None


def check_type(check):
    direct = unittest_command(check["argv"])
    kind = check.get("type", "unittest" if direct is not None else "generic")
    if kind not in {"generic", "unittest", "structured"}:
        raise ValueError("Tipo de comprobación sin adaptador disponible.")
    if (kind == "unittest") != (direct is not None):
        raise ValueError("El tipo no coincide con una invocación directa de unittest.")
    return kind


def optional_tests(check):
    policy = check.get("optional_tests", {})
    if (not isinstance(policy, dict) or any(
            not isinstance(name, str) or not name.strip() or not isinstance(reason, str)
            or not reason.strip() for name, reason in policy.items())):
        raise ValueError("Cada prueba opcional requiere un identificador y una justificación.")
    if policy and check_type(check) == "generic":
        raise ValueError("Las excepciones requieren una suite de pruebas.")
    return policy


def evaluate_tests(report, policy, runner="unittest"):
    """Valida el informe y calcula resultados sin confiar en un indicador de éxito."""
    if (not isinstance(report, dict) or report.get("version") != 1
            or not isinstance(report.get("runner"), str) or not report["runner"].strip()
            or (runner is not None and report["runner"] != runner) or report.get("complete") is not True
            or type(report.get("tests_run")) is not int or report["tests_run"] < 0
            or not isinstance(report.get("tests"), list)
            or not isinstance(report.get("issues"), list)):
        return "insufficient_evidence", None
    counts = dict.fromkeys(("discovered", "executed", "passed", "failed", "skipped",
                            "not_run", "expected_failure", "unexpected_success"), 0)
    names = set()
    started = 0
    omissions = []
    for test in report["tests"]:
        if not isinstance(test, dict):
            return "insufficient_evidence", None
        name, state, began = test.get("id"), test.get("state"), test.get("started")
        if (not isinstance(name, str) or not name or name in names or type(began) is not bool
                or not isinstance(state, str)
                or state not in counts or state in {"discovered", "executed"}
                or (state == "not_run") == began):
            return "insufficient_evidence", None
        names.add(name)
        started += int(began)
        counts["discovered"] += 1
        counts[state] += 1
        if state not in {"skipped", "not_run"}:
            counts["executed"] += 1
        elif name not in policy:
            omissions.append(name)
    if started != report["tests_run"]:
        return "insufficient_evidence", None
    evidence = {"report": report, "counts": counts, "optional_tests": policy}
    if report["issues"]:
        return "insufficient_evidence", evidence
    if counts["failed"] or counts["unexpected_success"] or counts["expected_failure"]:
        return "failed", evidence
    if not counts["passed"] or omissions:
        return "failed", evidence
    return "passed", evidence


def valid_test_evidence(record, check):
    kind = check_type(check)
    if kind == "generic":
        return record.get("type", "generic") == "generic"
    evidence = record.get("test_results")
    if record.get("type") != kind or not isinstance(evidence, dict):
        return False
    verdict, expected = evaluate_tests(evidence.get("report"), optional_tests(check),
                                       "unittest" if kind == "unittest" else None)
    return verdict == "passed" and evidence == expected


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
    validate_config(data)
    return data


def validate_config(data):
    if not isinstance(data, dict) or data.get("schema_version") != 1:
        raise ValueError("Versión de configuración desconocida.")
    if "design_patterns" in data and type(data["design_patterns"]) is not bool:
        raise ValueError("Indica si el proyecto exige patrones de diseño.")
    validate_checks(data.get("checks"))
    limit = data.get("max_correction_cycles", 2)
    if type(limit) is not int or limit < 0:
        raise ValueError("El presupuesto debe ser un entero no negativo.")
    mode = data.get("responsibility_mode", "single")
    if mode not in ("single", "shared"):
        raise ValueError("Modo de responsabilidad desconocido.")
    if mode == "shared":
        owners = data.get("responsibilities")
        if (not isinstance(owners, dict) or set(owners) != {"scope", "milestone", "acceptance"}
                or any(not isinstance(value, str) or not value.strip() for value in owners.values())):
            raise ValueError("Configura responsables de alcance, hito y aceptación para el modo compartido.")


def validate_checks(checks):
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
        check_type(check)
        optional_tests(check)
        seen.add(name)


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


def format_options(options, recommendation=None):
    """Prepara los textos visibles que se envían al selector y al registro."""
    suffix = " (recomendado)"
    if not isinstance(options, list) or not options or any(
            not isinstance(o, str) or not o.strip() for o in options):
        raise ValueError("Opciones inválidas.")
    if recommendation is not None and recommendation not in options:
        raise ValueError("La recomendación debe ser una opción.")
    if len(set(options)) != len(options):
        raise ValueError("Opciones repetidas.")
    if any(o.endswith(suffix) and o != recommendation for o in options):
        raise ValueError("Hay una etiqueta sin recomendación correspondiente.")
    if recommendation is None:
        return options[:], None
    label = recommendation if recommendation.endswith(suffix) else recommendation + suffix
    result = [label] + [o for o in options if o != recommendation]
    if len(set(result)) != len(result):
        raise ValueError("Opciones visibles repetidas.")
    return result, label


def refinement(root, change, approval=None, fingerprint=None, owner=None, require_review=False):
    """Comprueba la ficha y vincula la decisión humana a su contenido y a los requisitos."""
    path = root / ".sdlc/changes" / change / "refinement.json"
    specs = root / "openspec/changes" / change / "specs"
    files = sorted(specs.rglob("*.md"))
    reasons = []
    if not path.is_file():
        return {"result": "blocked", "fingerprint": None, "reasons": ["Falta la ficha funcional."]}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("version") not in (1, 2, 3, 4):
        raise ValueError("Formato de refinamiento inválido.")
    if require_review and data["version"] != 4:
        reasons.append("Migra el cambio al formato 4 y realiza la revisión funcional previa.")
    if data["version"] == 1:
        reasons.append("Actualiza la ficha y presenta la validación funcional.")
    ficha, questions = data.get("ficha"), data.get("preguntas")
    fields = ("objetivo", "alcance", "actores", "reglas", "datos", "excepciones", "escenarios", "fuentes")
    if not isinstance(ficha, dict) or any(not isinstance(ficha.get(k), str) or not ficha[k].strip() for k in fields):
        reasons.append("La ficha funcional está incompleta.")
    if not isinstance(questions, list):
        reasons.append("Falta la lista de preguntas.")
        questions = []
    ids = set()
    validations = []
    for q in questions:
        if not isinstance(q, dict):
            reasons.append("Pregunta inválida.")
            continue
        key = q.get("id")
        options, recommendation, answer = q.get("opciones"), q.get("recomendacion"), q.get("respuesta")
        if (not isinstance(key, str) or not key.strip() or key in ids
                or not {"recomendacion", "respuesta"}.issubset(q)
                or any(not isinstance(q.get(k), str) or not q[k].strip() for k in ("pregunta", "motivo", "justificacion"))
                or type(q.get("ronda")) is not int or q["ronda"] < 1
                or type(q.get("critica")) is not bool or not isinstance(options, list)
                or any(not isinstance(o, str) or not o.strip() for o in options)
                or (recommendation is not None and (not isinstance(recommendation, str) or recommendation not in options))
                or (answer is not None and (not isinstance(answer, str) or not answer.strip()))):
            reasons.append("Pregunta incompleta o inválida.")
            continue
        ids.add(key)
        if data["version"] >= 3 and not (data["version"] == 4 and options == [] and recommendation is None):
            try:
                visible, label = format_options(options, recommendation)
                if visible != options or label != recommendation:
                    reasons.append("La recomendación visible debe aparecer primero y llevar (recomendado): " + key)
            except ValueError as exc:
                reasons.append(str(exc) + " " + key)
        if q.get("tipo") == "validacion":
            validations.append(q)
        if (q["critica"] or data["version"] == 4) and answer is None and q.get("tipo") != "validacion":
            reasons.append("Decisión crítica pendiente: " + key)
    if not files:
        reasons.append("Faltan requisitos OpenSpec del cambio.")
    requirements = {p.relative_to(specs).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    presented = {"ficha": ficha, "preguntas": [q for q in questions if isinstance(q, dict) and q.get("tipo") != "validacion"],
                 "requisitos": requirements}
    presentation_hash = hashlib.sha256(json.dumps(presented, ensure_ascii=False, sort_keys=True,
                                                  separators=(",", ":")).encode()).hexdigest()
    if data["version"] == 4:
        # La revisión cubre todos los artefactos preparados antes de construir.
        # Marcar tareas terminadas no cambia su contenido funcional.
        change_dir = specs.parent
        artifacts = {}
        for name in ("proposal.md", "design.md", "tasks.md"):
            artifact = change_dir / name
            if not artifact.is_file():
                reasons.append("Falta el artefacto OpenSpec: " + name)
                continue
            content = artifact.read_text(encoding="utf-8")
            if name == "tasks.md":
                content = re.sub(r"^(\s*[-*]\s+\[)[ xX](\])", r"\1 \2", content, flags=re.MULTILINE)
            artifacts[name] = hashlib.sha256(content.encode()).hexdigest()
        review_content = {"presented": presented, "artifacts": artifacts}
        from activity import project_preferences
        preferences = project_preferences(root)
        if "design_patterns" in preferences:
            policy = preferences["design_patterns"]
            review_content["design_patterns"] = policy
            if type(policy) is not bool:
                reasons.append("Indica si el proyecto exige patrones de diseño.")
            elif policy:
                design = change_dir / "design.md"
                content = design.read_text(encoding="utf-8") if design.is_file() else ""
                section = re.search(r"^## Patrones de diseño[ \t]*\n(.*?)(?=^#{1,2} |\Z)", content, re.M | re.S)
                if not section or not section[1].strip():
                    reasons.append("Describe los patrones aplicables en la sección Patrones de diseño de OpenSpec.")
        review_hash = hashlib.sha256(json.dumps(review_content, ensure_ascii=False, sort_keys=True,
                                                 separators=(",", ":")).encode()).hexdigest()
        review_path = root / ".sdlc/changes" / change / "functional-review.json"
        review = json.loads(review_path.read_text(encoding="utf-8")) if review_path.is_file() else {}
        dimensions = ("alcance", "reglas", "escenarios", "excepciones", "coherencia")
        if (not isinstance(review, dict) or review.get("huella") != review_hash
                or not isinstance(review.get("revisor"), str) or not review["revisor"].strip()
                or review.get("resultado") != "sin_dudas" or review.get("dudas") != []
                or not isinstance(review.get("evidencias"), dict)
                or any(not isinstance(review["evidencias"].get(k), str)
                       or not review["evidencias"][k].strip() for k in dimensions)):
            reasons.append("Falta una revisión funcional vigente sin dudas de los artefactos OpenSpec.")
        if validations or approval is not None:
            reasons.append("El formato 4 usa revisión funcional y respuestas solo para dudas de negocio.")
        current = review_hash
        return {"result": "blocked" if reasons else "ready", "fingerprint": current,
                "presentation_fingerprint": presentation_hash, "review_fingerprint": review_hash,
                "reasons": reasons}
    if not validations:
        reasons.append("Falta la presentación y validación humana de la ficha.")
    else:
        validation = validations[-1]
        options = validation.get("opciones", [])
        if (len(set(options)) < 2 or validation.get("recomendacion") not in options
                or not isinstance(validation.get("presentacion"), str) or not validation["presentacion"].strip()
                or validation.get("contenido") != presentation_hash or not validation.get("respuesta")
                or validation.get("estado") != "aprobada"):
            reasons.append("La validación requiere opciones, presentación y respuesta de la versión vigente.")
    content = {"version": data["version"], "ficha": ficha, "preguntas": data.get("preguntas"), "requisitos": requirements}
    current = hashlib.sha256(json.dumps(content, ensure_ascii=False, sort_keys=True,
                                         separators=(",", ":")).encode()).hexdigest()
    settings = config(root)
    responsible = settings.get("responsibilities", {}).get("scope") if settings.get("responsibility_mode") == "shared" else None
    if approval is not None:
        if data["version"] != 3:
            reasons.append("Actualiza al formato 3 antes de registrar una nueva aprobación.")
        if not approval.strip() or not owner or not owner.strip() or fingerprint != current:
            reasons.append("La aprobación requiere responsable, decisión y huella vigente.")
        elif responsible and owner != responsible:
            reasons.append("La aprobación corresponde al responsable de alcance.")
        elif validations and approval.strip() != str(validations[-1].get("respuesta", "")).strip():
            reasons.append("Registra la respuesta humana de la última validación.")
        if not reasons:
            data["aprobacion"] = {"huella": current, "responsable": owner.strip(), "decision": approval.strip()}
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    entry = data.get("aprobacion")
    if (not isinstance(entry, dict) or entry.get("huella") != current
            or any(not isinstance(entry.get(k), str) or not entry[k].strip() for k in ("responsable", "decision"))
            or (validations and entry.get("decision", "").strip() != str(validations[-1].get("respuesta", "")).strip())
            or (responsible and entry.get("responsable") != responsible)):
        reasons.append("Falta la aprobación humana de la versión vigente.")
    return {"result": "blocked" if reasons else "ready", "fingerprint": current,
            "presentation_fingerprint": presentation_hash, "reasons": reasons}


def functional_scenarios(root, change):
    """Identifica escenarios añadidos o modificados en los deltas OpenSpec."""
    base = root / "openspec/changes" / change / "specs"
    scenarios = set()
    for path in sorted(base.rglob("*.md")):
        capability = path.parent.relative_to(base).as_posix()
        active, requirement = False, None
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                active = line.strip() in {"## ADDED Requirements", "## MODIFIED Requirements"}
                requirement = None
            elif active and line.startswith("### Requirement: "):
                requirement = line.removeprefix("### Requirement: ").strip()
            elif active and requirement and line.startswith("#### Scenario: "):
                key = "::".join((capability, requirement, line.removeprefix("#### Scenario: ").strip()))
                if key in scenarios:
                    raise ValueError("Escenario OpenSpec duplicado: " + key)
                scenarios.add(key)
    return scenarios


def qa_coverage(root, change, functional, latest, settings, current, review):
    """Comprueba la matriz QA contra los escenarios y las pruebas efectivas."""
    base = root / ".sdlc/changes" / change
    path = base / "qa-coverage.json"
    if not path.is_file():
        return ["Falta la matriz de cobertura QA."]
    raw = path.read_bytes()
    matrix = json.loads(raw)
    if not isinstance(matrix, dict) or not isinstance(matrix.get("scenarios"), dict):
        return ["La matriz de cobertura QA es inválida."]
    reasons = []
    if matrix.get("refinement") != functional["fingerprint"]:
        reasons.append("La matriz QA corresponde a otro refinamiento.")
    expected = functional_scenarios(root, change)
    if not expected:
        reasons.append("No hay escenarios OpenSpec para acreditar cobertura.")
    actual = matrix["scenarios"]
    for key in sorted(expected - set(actual)):
        reasons.append("Escenario sin cobertura: " + key)
    for key in sorted(set(actual) - expected):
        reasons.append("Escenario QA desconocido: " + key)
    record = json.loads((base / "refinement.json").read_text(encoding="utf-8")) if functional["result"] == "ready" else {}
    questions = {q["id"]: q for q in record.get("preguntas", [])}
    critical = {key for key, q in questions.items() if q["critica"] and q.get("tipo") != "validacion"}
    covered = set()
    checks = {check["id"]: check for check in settings["checks"]}
    for key in sorted(expected & set(actual)):
        entry = actual[key]
        if (not isinstance(entry, dict) or not isinstance(entry.get("decisions"), list)
                or any(not isinstance(d, str) or d not in questions for d in entry["decisions"])
                or not isinstance(entry.get("tests"), list) or not entry["tests"]):
            reasons.append("Cobertura inválida: " + key)
            continue
        covered.update(entry["decisions"])
        for test in entry["tests"]:
            if not isinstance(test, dict) or not isinstance(test.get("check"), str) or not isinstance(test.get("id"), str):
                reasons.append("Referencia de prueba inválida: " + key)
                continue
            check = checks.get(test["check"])
            result = latest.get(test["check"])
            if (not check or not result or check_type(check) == "generic" or result.get("result") != "passed"
                    or result.get("exit_code") != 0 or result.get("candidate") != current
                    or result.get("candidate_after") != current or result.get("argv") != check["argv"]
                    or not valid_test_evidence(result, check)):
                reasons.append("Suite sin evidencia vigente: " + key)
                continue
            tests = result["test_results"]["report"]["tests"]
            if not any(t["id"] == test["id"] and t["state"] == "passed" for t in tests):
                reasons.append("Prueba ausente o sin superar: " + test["id"])
    for key in sorted(critical - covered):
        reasons.append("Decisión crítica sin cobertura: " + key)
    if (not isinstance(review, dict) or review.get("qa_coverage") != hashlib.sha256(raw).hexdigest()
            or not isinstance(review.get("qa_notes"), str) or not review["qa_notes"].strip()):
        reasons.append("Falta la revisión QA de la matriz y la ficha vigentes.")
    return reasons


def pending_runs(root, change):
    directory = root / ".sdlc/changes" / change / "pending"
    return sorted(directory.glob("*.json"))


def execute_check(root, check):
    kind = check_type(check)
    report = None
    with tempfile.TemporaryDirectory(prefix="sdlc-check-") as temporary:
        argv = check["argv"]
        report_path = Path(temporary) / "report.json"
        env = None
        if kind == "unittest":
            flags, arguments = unittest_command(argv)
            adapter = Path(__file__).resolve().with_name("unittest_adapter.py")
            argv = [argv[0], *flags, str(adapter), str(report_path), *arguments]
        elif kind == "structured":
            env = dict(os.environ, SDLC_TEST_REPORT=str(report_path))
        result = subprocess.run(argv, cwd=root, capture_output=True, timeout=check["timeout_seconds"], env=env)
        if kind != "generic" and report_path.is_file():
            try:
                report = json.loads(report_path.read_text(encoding="utf-8"))
            except (ValueError, OSError):
                pass
    evidence = None
    outcome = "passed" if result.returncode == 0 else "failed"
    if kind != "generic":
        verdict, evidence = evaluate_tests(report, optional_tests(check), "unittest" if kind == "unittest" else None)
        if outcome == "passed" or verdict == "insufficient_evidence":
            outcome = verdict
    return result.returncode, result.stdout, result.stderr, outcome, evidence


def run_check(root, change, name):
    if pending_runs(root, change):
        raise ValueError("Hay ejecuciones sin conciliar. Revisa sus efectos antes de repetir.")
    settings = config(root)
    check = next((item for item in settings["checks"] if item["id"] == name), None)
    if check is None:
        raise ValueError("Comprobación desconocida.")
    before = candidate(root)
    run_id = str(uuid4())
    pending = root / ".sdlc/changes" / change / "pending" / (run_id + ".json")
    pending.parent.mkdir(parents=True, exist_ok=True)
    with pending.open("x", encoding="utf-8") as stream:
        json.dump({"run": run_id, "change": change, "check": name, "argv": check["argv"],
                   "candidate": before, "started": datetime.now(timezone.utc).isoformat()},
                  stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    started = time.monotonic()
    timed_out = False
    evidence = None
    try:
        code, output, error, outcome, evidence = execute_check(root, check)
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        code, output, error = None, exc.stdout or b"", exc.stderr or b""
        outcome = "timeout"
    except OSError as exc:
        code, output, error = None, b"", str(exc).encode()
        outcome = "error"
    duration = round(time.monotonic() - started, 3)
    after = candidate(root)
    if before != after:
        outcome = "candidate_changed"
    local = root / ".sdlc/local"
    local.mkdir(parents=True, exist_ok=True)
    log = local / (run_id + ".log")
    log.write_bytes(output + b"\n" + error)
    record = {
        "change": change, "check": name, "argv": check["argv"],
        "date": datetime.now(timezone.utc).isoformat(), "duration_seconds": duration,
        "exit_code": code, "result": outcome, "candidate": before,
        "candidate_after": after, "local_log": str(log.relative_to(root)),
        "type": check_type(check)
    }
    if check_type(check) != "generic":
        record["test_results"] = evidence
    directory = root / ".sdlc/changes" / change / "checks"
    directory.mkdir(parents=True, exist_ok=True)
    (directory / (run_id + ".json")).write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    if not timed_out:
        pending.unlink()
    print(json.dumps(record, ensure_ascii=False, indent=2))
    return 0 if outcome == "passed" else 1


def latest_checks(root, change):
    latest = {}
    for path in sorted((root / ".sdlc/changes" / change / "checks").glob("*.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(record, dict) or record.get("change") != change:
            raise ValueError("Registro de comprobación inválido.")
        name, date = record.get("check"), record.get("date")
        if not isinstance(name, str) or not isinstance(date, str):
            raise ValueError("Registro de comprobación incompleto.")
        if name not in latest or date >= latest[name]["date"]:
            latest[name] = record
    return latest


def check_is_current(record, check, current):
    return bool(record and record.get("result") == "passed" and record.get("exit_code") == 0
                and record.get("candidate") == current and record.get("candidate_after") == current
                and record.get("argv") == check["argv"] and valid_test_evidence(record, check))


def ensure_checks(root, change):
    """Ejecuta las comprobaciones sin evidencia válida para la candidata actual."""
    if pending_runs(root, change):
        raise ValueError("Hay ejecuciones sin conciliar. Revisa sus efectos antes de repetir.")
    settings, current = config(root), candidate(root)
    latest = latest_checks(root, change)
    results = []
    for check in settings["checks"]:
        record = latest.get(check["id"])
        if check_is_current(record, check, current):
            results.append({"check": check["id"], "result": "vigente"})
            continue
        if record and record.get("candidate") == current and record.get("argv") == check["argv"] and record.get("result") != "passed":
            results.append({"check": check["id"], "result": "fallo_previo"})
            break
        with contextlib.redirect_stdout(io.StringIO()):
            code = run_check(root, change, check["id"])
        results.append({"check": check["id"], "result": "ejecutada" if code == 0 else "fallida"})
        if code != 0:
            break
    ready = len(results) == len(settings["checks"]) and all(
        item["result"] in {"vigente", "ejecutada"} for item in results) and candidate(root) == current
    print(json.dumps({"change": change, "candidate": current, "result": "ready" if ready else "blocked",
                      "checks": results}, ensure_ascii=False, indent=2))
    return 0 if ready else 1


def resume_change(root, change):
    base = root / ".sdlc/changes" / change
    summary = base / "resumen.md"
    _, corrections = correction_records(root, change)
    settings = config(root)
    pending = [str(p.relative_to(root)) for p in pending_runs(root, change)]
    result = {
        "change": change, "candidate": candidate(root),
        "summary": summary.read_text(encoding="utf-8") if summary.is_file() else None,
        "corrections_used": len(corrections), "pending": pending,
        "correction_limit": settings.get("max_correction_cycles", 2),
        "responsibility_mode": settings.get("responsibility_mode", "single"),
        "responsibilities": settings.get("responsibilities", {}),
        "checks": [str(p.relative_to(root)) for p in sorted((base / "checks").glob("*.json"))],
        "next": "Conciliar ejecuciones pendientes antes de avanzar." if pending
                else "Consultar el resumen, OpenSpec y las evidencias antes de avanzar.",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if pending else 0


def reconcile_run(root, change, run, note):
    try:
        if str(UUID(run)) != run:
            raise ValueError()
    except ValueError as exc:
        raise ValueError("Identificador de ejecución inválido.") from exc
    if not note.strip():
        raise ValueError("Registra la decisión humana de conciliación.")
    base = root / ".sdlc/changes" / change
    pending = base / "pending" / (run + ".json")
    entry = json.loads(pending.read_text(encoding="utf-8"))
    if not isinstance(entry, dict) or entry.get("run") != run or entry.get("change") != change:
        raise ValueError("Registro pendiente inválido. Inspecciona sus efectos.")
    target = base / "reconciled" / (run + ".json")
    target.parent.mkdir(parents=True, exist_ok=True)
    entry["reconciliation"] = {"note": note.strip(), "date": datetime.now(timezone.utc).isoformat()}
    with target.open("x", encoding="utf-8") as stream:
        json.dump(entry, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    pending.unlink()
    print(str(target.relative_to(root)))
    return 0


def correction_records(root, change):
    directory = root / ".sdlc/changes" / change / "corrections"
    records = []
    for path in sorted(directory.glob("*.json"), key=lambda item: (len(item.stem), item.stem)):
        number = len(records) + 1
        if path.name != f"{number:02d}.json":
            raise ValueError("Registro de correcciones incompleto. Concilia el estado antes de continuar.")
        record = json.loads(path.read_text(encoding="utf-8"))
        if (not isinstance(record, dict) or record.get("number") != number
                or record.get("change") != change
                or not isinstance(record.get("reason"), str) or not record["reason"].strip()
                or not isinstance(record.get("candidate"), str)
                or not re.fullmatch(r"[0-9a-f]{64}", record["candidate"])):
            raise ValueError("Registro de correcciones inválido. Concilia el estado antes de continuar.")
        records.append(record)
    return directory, records


def correction_budget(root, change, reason):
    limit = config(root).get("max_correction_cycles", 2)
    if reason is not None and not reason.strip():
        raise ValueError("Indica el motivo de la corrección.")
    directory, records = correction_records(root, change)
    if reason is not None:
        if len(records) >= limit:
            print("Presupuesto de correcciones agotado.", file=sys.stderr)
            return 1
        directory.mkdir(parents=True, exist_ok=True)
        number = len(records) + 1
        record = {"change": change, "number": number, "reason": reason.strip(),
                  "candidate": candidate(root), "date": datetime.now(timezone.utc).isoformat()}
        # La creación exclusiva evita sobrescribir un ciclo reservado por otra sesión.
        try:
            with (directory / f"{number:02d}.json").open("x", encoding="utf-8") as stream:
                json.dump(record, stream, ensure_ascii=False, indent=2)
                stream.write("\n")
        except FileExistsError as exc:
            raise ValueError("Otra sesión registró una corrección. Consulta el presupuesto de nuevo.") from exc
        records.append(record)
    print(json.dumps({"change": change, "used": len(records), "limit": limit,
                      "remaining": max(0, limit - len(records))}, ensure_ascii=False, indent=2))
    return 0


def review_gate(root, change, accepted_only=False, decision=None, expected=None):
    """Comprueba evidencia local de revisión antes de aceptar o cerrar."""
    settings = config(root)
    current = candidate(root)
    base = root / ".sdlc/changes" / change
    reasons = []
    functional = refinement(root, change)
    if functional["result"] != "ready":
        reasons.extend(functional["reasons"])
    if pending_runs(root, change):
        reasons.append("Hay ejecuciones sin conciliar.")
    tasks = (root / "openspec/changes" / change / "tasks.md").read_text(encoding="utf-8")
    marks = re.findall(r"^\s*[-*]\s+\[([^\]]*)\]", tasks, re.MULTILINE)
    if not marks or any(mark.strip().lower() != "x" for mark in marks):
        reasons.append("Hay tareas pendientes o no hay tareas verificables.")

    latest = latest_checks(root, change)
    for check in settings["checks"]:
        record = latest.get(check["id"])
        if not check_is_current(record, check, current):
            reasons.append("Comprobación pendiente o desactualizada: " + check["id"])

    review_path = base / "review.json"
    review = None
    if not review_path.is_file():
        reasons.append("Falta la revisión de la candidata.")
    else:
        review = json.loads(review_path.read_text(encoding="utf-8"))
        if not isinstance(review, dict) or review.get("candidate") != current:
            reasons.append("La revisión corresponde a otra candidata.")
        elif not isinstance(review.get("findings"), list):
            reasons.append("La revisión no contiene hallazgos verificables.")
        else:
            for finding in review["findings"]:
                if (not isinstance(finding, dict) or type(finding.get("blocking")) is not bool
                        or type(finding.get("resolved")) is not bool
                        or not isinstance(finding.get("description"), str)
                        or not finding["description"].strip()):
                    reasons.append("Hay un hallazgo sin clasificación válida.")
                elif finding["blocking"] and not finding["resolved"]:
                    reasons.append("Hallazgo bloqueante: " + finding["description"])

    reasons.extend(qa_coverage(root, change, functional, latest, settings, current, review))

    if decision is not None and (not decision.strip() or expected != current):
        reasons.append("La aceptación requiere una decisión y la candidata presentada exacta.")
    acceptance = base / "acceptances" / (current + ".json")
    if accepted_only or (decision is not None and acceptance.exists()):
        if not acceptance.is_file():
            reasons.append("Falta la aceptación de esta candidata.")
        else:
            entry = json.loads(acceptance.read_text(encoding="utf-8"))
            if (not isinstance(entry, dict) or entry.get("candidate") != current
                    or not isinstance(entry.get("decision"), str) or not entry["decision"].strip()):
                reasons.append("La aceptación registrada es inválida.")
    if not reasons and decision is not None:
        acceptance.parent.mkdir(parents=True, exist_ok=True)
        if not acceptance.exists():
            with acceptance.open("x", encoding="utf-8") as stream:
                json.dump({"candidate": current, "decision": decision.strip(),
                           "date": datetime.now(timezone.utc).isoformat()}, stream,
                          ensure_ascii=False, indent=2)
                stream.write("\n")
    print(json.dumps({"change": change, "candidate": current,
                      "result": "blocked" if reasons else "ready",
                      "reasons": reasons}, ensure_ascii=False, indent=2))
    return 1 if reasons else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    options = commands.add_parser("format-options")
    options.add_argument("--option", action="append", required=True)
    options.add_argument("--recommended")
    identity = commands.add_parser("phase-identity")
    identity.add_argument("--agent", default="principal")
    identity.add_argument("--phase", required=True)
    for name in ("status", "validate", "check", "ensure-checks", "agents", "worklog", "cycles", "gate", "resume", "reconcile", "refinement"):
        command = commands.add_parser(name)
        command.add_argument("--change", required=True)
        if name == "check":
            command.add_argument("--check", required=True)
        if name == "agents":
            command.add_argument("--check-policy", action="store_true", help="Comprueba la política y los perfiles del proyecto")
        if name == "worklog":
            command.add_argument("--event", choices=("list", "start", "end"), default="list")
            command.add_argument("--agent")
            command.add_argument("--phase")
            command.add_argument("--run")
            command.add_argument("--runtime-id")
            command.add_argument("--requested-model")
            command.add_argument("--effective-model")
            command.add_argument("--evidence")
            command.add_argument("--status", choices=("completed", "failed", "cancelled"))
        if name == "cycles":
            command.add_argument("--reason", help="Reserva un ciclo antes de corregir e indica el motivo")
        if name == "reconcile":
            command.add_argument("--run", required=True)
            command.add_argument("--note", required=True, help="Decisión humana tras inspeccionar los efectos")
        if name == "refinement":
            command.add_argument("--require-review", action="store_true", help="Exige revisión funcional previa en formato 4")
            command.add_argument("--approve", help="Expresión humana de aprobación funcional")
            command.add_argument("--fingerprint", help="Huella de la ficha y requisitos presentados")
            command.add_argument("--owner", help="Responsable de alcance")
        if name == "gate":
            mode = command.add_mutually_exclusive_group()
            mode.add_argument("--accept", help="Registra la expresión humana de aceptación")
            mode.add_argument("--require-accepted", action="store_true")
            command.add_argument("--candidate", help="Huella exacta presentada a la persona")
    args = parser.parse_args()
    if args.command == "format-options":
        try:
            visible, label = format_options(args.option, args.recommended)
            print(json.dumps({"opciones": visible, "recomendacion": label}, ensure_ascii=False))
            return 0
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
    if args.command == "gate" and ((args.accept is None) != (args.candidate is None)):
        parser.error("--accept y --candidate deben usarse juntos.")
    if args.command == "refinement" and any((args.approve, args.fingerprint, args.owner)) and not all((args.approve, args.fingerprint, args.owner)):
        parser.error("--approve, --fingerprint y --owner deben usarse juntos.")
    if args.command != "phase-identity" and not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.change):
        parser.error("El identificador del cambio debe usar letras minúsculas, números o guiones.")
    try:
        root = project_root()
        if args.command == "phase-identity":
            import activity
            print(json.dumps(activity.phase_identity(root, args.agent, args.phase), ensure_ascii=False, indent=2))
            return 0
        if not (root / "openspec/changes" / args.change).is_dir():
            raise ValueError("El cambio OpenSpec activo no existe.")
        if args.command == "check":
            return run_check(root, args.change, args.check)
        if args.command == "ensure-checks":
            return ensure_checks(root, args.change)
        if args.command in {"agents", "worklog"}:
            import activity
            if args.command == "agents":
                result = {"profiles": activity.profiles(root), "note": "El modelo efectivo requiere evidencia del entorno."}
                result["policy"] = activity.policy_report(root)
            else:
                result = activity.record_event(root, args.change, args.event, args.agent, args.phase, args.run,
                                               args.runtime_id, args.requested_model, args.effective_model,
                                               args.evidence, args.status)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 1 if args.command == "agents" and args.check_policy and result["policy"]["result"] != "ready" else 0
        if args.command == "cycles":
            return correction_budget(root, args.change, args.reason)
        if args.command == "resume":
            return resume_change(root, args.change)
        if args.command == "reconcile":
            return reconcile_run(root, args.change, args.run, args.note)
        if args.command == "refinement":
            result = refinement(root, args.change, args.approve, args.fingerprint, args.owner, args.require_review)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0 if result["result"] == "ready" else 1
        if args.command == "gate":
            return review_gate(root, args.change, args.require_accepted, args.accept, args.candidate)
        operation = ["openspec", "status", "--change", args.change, "--json"]
        if args.command == "validate":
            operation = ["openspec", "validate", args.change, "--strict"]
        return subprocess.run(operation, cwd=root).returncode
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
