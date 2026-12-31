"""Planificación y sincronización de componentes SDLC mediante Git."""
import argparse
from datetime import date, timedelta
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import tomllib

import publication_semver
from activity import model_paths, parse_policy
from project_settings import COMPONENT, PATH as PROJECT, POLICY, configure_model_files, resolve
import visor_support

SOURCE = "https://github.com/joseangelsosa/sdlc-framework.git"
MANIFEST = "tools/sdlc/framework-manifest.json"
LOCK = ".sdlc/framework.lock.json"
REQUIRED = {MANIFEST, "tools/sdlc/sync.py", "tools/sdlc/publication_semver.py",
            ".agents/skills/sync/SKILL.md"}
SHA = re.compile(r"[0-9a-f]{40}\Z")
HASH = re.compile(r"[0-9a-f]{64}\Z")
ALLOWED = re.compile(
    r"(?:\.agents/skills/(?:sdlc(?:-[a-z0-9-]+)?|sync)/SKILL\.md"
    r"|\.codex/agents/sdlc-[a-z0-9-]+\.toml"
    r"|\.codex/config\.toml|tools/sdlc/model-policy\.json"
    r"|tools/sdlc/[a-z][a-z0-9_]*\.py"
    r"|tools/sdlc/framework-manifest\.json|templates/codex/hooks\.json)\Z"
)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


class GitFailure(ValueError):
    def __init__(self, command, returncode, reason):
        super().__init__(f"Git falló en {command} (código {returncode}).")
        self.reason = reason


def git_failure_reason(stderr):
    # Nunca se devuelve stderr, que puede contener credenciales.
    error = stderr.decode("utf-8", errors="replace").lower()
    if any(text in error for text in ("could not resolve host", "could not resolve proxy")):
        return "dns"
    if any(text in error for text in ("authentication failed", "could not read username",
                                      "permission denied", "access denied")):
        return "access"
    if any(text in error for text in ("failed to connect", "network is unreachable",
                                      "connection timed out", "connection refused")):
        return "connection"
    return "unknown"


def git(*args, cwd=None):
    result = subprocess.run(["git", "-c", "core.hooksPath=" + os.devnull, *args],
                            cwd=cwd, capture_output=True)
    if result.returncode:
        # Git puede incluir credenciales en stderr.
        raise GitFailure(args[0], result.returncode, git_failure_reason(result.stderr))
    return result.stdout


def valid_source(source):
    if not isinstance(source, str) or not source or source.startswith("-") or "\n" in source:
        raise ValueError("Origen Git inválido.")
    if "://" in source and "@" in source.split("://", 1)[1].split("/", 1)[0]:
        raise ValueError("No incluyas credenciales en el origen.")
    return source


def safe_name(name):
    if not isinstance(name, str) or not ALLOWED.fullmatch(name):
        raise ValueError("Ruta fuera del inventario permitido.")
    return name


def safe_path(root, name):
    parts = PurePosixPath(name).parts
    if not parts or any(part in (".", "..", "/") for part in parts):
        raise ValueError("Ruta insegura.")
    path = root
    for part in parts:
        path = path / part
        if path.is_symlink():
            raise ValueError(f"Enlace simbólico no permitido: {name}")
    if path.exists() and not path.is_file():
        raise ValueError(f"La ruta no es un archivo: {name}")
    return path


def local_hash(root, name):
    path = safe_path(root, name)
    return digest(path.read_bytes()) if path.exists() else None


def read_lock(root):
    path = safe_path(root, LOCK)
    if not path.exists():
        return None
    lock = json.loads(path.read_bytes())
    if (not isinstance(lock, dict) or lock.get("schema_version") != 1 or not SHA.fullmatch(str(lock.get("commit", "")))
            or (lock.get("version") is not None and not publication_semver.parse(lock["version"]))
            or not isinstance(lock.get("files"), dict)):
        raise ValueError("Registro de instalación inválido.")
    valid_source(lock.get("source"))
    for name, value in lock["files"].items():
        safe_name(name)
        if not isinstance(value, str) or not HASH.fullmatch(value):
            raise ValueError("Huella inválida en el registro.")
    return lock


def remote_tags(source):
    refs = {}
    for line in git("ls-remote", "--tags", "--", valid_source(source)).decode().splitlines():
        sha, ref = line.split("\t", 1)
        if ref.startswith("refs/tags/"):
            refs[ref[10:]] = sha
    return refs


def latest(source):
    refs = remote_tags(source)
    tag = publication_semver.latest(refs)
    if not tag:
        raise ValueError("El origen no tiene versiones estables.")
    return tag, refs.get(tag + "^{}", refs[tag])


class Tree:
    """Lee objetos fijados en un repositorio temporal sin checkout."""
    def __init__(self, source, ref):
        self.temp = tempfile.TemporaryDirectory(prefix="sdlc-sync-")
        self.path = Path(self.temp.name)
        try:
            git("init", "--bare", "--quiet", cwd=self.path)
            git("fetch", "--quiet", "--no-tags", "--no-recurse-submodules", "--",
                valid_source(source), ref, cwd=self.path)
            self.commit = git("rev-parse", "--verify", "FETCH_HEAD^{commit}", cwd=self.path).decode().strip()
        except BaseException:
            self.close()
            raise

    def close(self):
        self.temp.cleanup()

    def blob(self, name):
        safe_name(name)
        entries = git("ls-tree", "-z", self.commit, "--", name, cwd=self.path).split(b"\0")
        entries = [entry for entry in entries if entry]
        if len(entries) != 1:
            raise ValueError(f"Archivo ausente en origen: {name}")
        meta, actual = entries[0].split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        if actual.decode() != name or mode != "100644" or kind != "blob":
            raise ValueError(f"Tipo de archivo no permitido: {name}")
        return git("cat-file", "blob", oid, cwd=self.path)

    def inventory(self, legacy=False):
        if legacy:
            names = git("ls-tree", "-r", "--name-only", "-z", self.commit, cwd=self.path).decode().split("\0")
            names = [name for name in names if ALLOWED.fullmatch(name) and name != MANIFEST]
        else:
            manifest = json.loads(self.blob(MANIFEST))
            if manifest.get("schema_version") != 1 or not isinstance(manifest.get("files"), list):
                raise ValueError("Manifiesto inválido.")
            names = manifest["files"]
            if len(names) != len(set(names)) or not REQUIRED.issubset(names):
                raise ValueError("Manifiesto incompleto o duplicado.")
        return {safe_name(name): self.blob(name) for name in sorted(names)}


def lock_for(source, version, commit, files):
    return {"schema_version": 1, "source": source, "version": version,
            "commit": commit, "files": {name: digest(data) for name, data in files.items()}}


def review_settings(root, policy_bytes, answers):
    path = safe_path(root, PROJECT)
    original = path.read_bytes() if path.exists() else None
    policy = parse_policy(policy_bytes)
    data, report = resolve(root, original, answers, policy)
    due = date.fromisoformat(policy["reviewed_on"]) + timedelta(days=policy["review_interval_days"])
    report.update({"review_due": due.isoformat(), "review_overdue": date.today() > due})
    proposed = encode(data)
    if original is not None and encode(json.loads(original)) == proposed:
        proposed = original
    return policy, report, original, proposed


def model_conflicts(root, policy, choices, replacing=()):
    conflicts = []
    for role, name in model_paths(policy).items():
        if name in replacing:
            continue
        path = safe_path(root, name)
        try:
            profile = tomllib.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        except ValueError:
            profile = {}
        if profile.get("model") != choices[role] or (role != "principal" and profile.get("name") != role):
            conflicts.append(name)
    return conflicts


def visor_plan(root, previous, files, selection, target, observed, operations):
    """Gestiona la copia activa por separado del inventario obligatorio."""
    old = (previous or {}).get("visor", {})
    if not isinstance(old, dict):
        raise ValueError("Registro del visor inválido.")
    # El sync anterior puede haber instalado el paquete sin registrar la selección.
    if not old and previous and visor_support.BUNDLE in previous["files"]:
        path = safe_path(root, visor_support.BUNDLE)
        if not path.is_file() or digest(path.read_bytes()) != previous["files"][visor_support.BUNDLE]:
            raise ValueError("El paquete anterior del visor difiere del registro. Restaura su copia verificada.")
        prior_bundle, _ = visor_support.read_bundle(path.read_bytes())
        observed[visor_support.BUNDLE] = previous["files"][visor_support.BUNDLE]
        old = {"enabled": False, "bundle": prior_bundle, "installed_sha256": None}
    enabled = old.get("enabled", False)
    if type(enabled) is not bool:
        raise ValueError("Selección del visor inválida.")
    old_bundle = old.get("bundle")
    if old_bundle is not None:
        visor_support.validate_metadata(old_bundle)
    installed = old.get("installed_sha256")
    if enabled and (not old_bundle or installed != old_bundle["sha256"]):
        raise ValueError("Registro de la skill del visor inválido.")
    new_bundle, content = (visor_support.read_bundle(files[visor_support.BUNDLE])
                           if visor_support.BUNDLE in files else (None, None))
    if old_bundle:
        if not new_bundle:
            raise ValueError("La entrega retiraría la procedencia del visor. Revisa la migración.")
        version = lambda meta: tuple(map(int, meta["version"][1:].split(".")))
        if version(new_bundle) < version(old_bundle) or (version(new_bundle) == version(old_bundle)
                                                         and new_bundle != old_bundle):
            raise ValueError("La versión fijada del visor retrocede o cambió de procedencia.")
    has_selection = previous is not None and "visor" in previous
    wanted = (enabled if has_selection else new_bundle is not None) if selection is None else selection == "enable"
    if wanted and new_bundle is None:
        raise ValueError("La entrega no incluye la skill del visor.")
    if not old_bundle and enabled:
        raise ValueError("Falta la procedencia de la skill instalada.")
    if new_bundle is None and old_bundle is None and selection is None:
        return None, []
    conflicts = []
    path = visor_support.SKILL
    if enabled or wanted:
        current = local_hash(root, path)
        observed[path] = current
        if (enabled and current != installed) or (not enabled and current is not None):
            conflicts.append(path)
        elif wanted and current != new_bundle["sha256"]:
            operations.append({"path": path, "action": "write"})
            files[path] = content
        elif enabled and not wanted:
            operations.append({"path": path, "action": "delete"})
    target["visor"] = {"enabled": wanted, "bundle": new_bundle,
                       "installed_sha256": new_bundle["sha256"] if wanted else None}
    old_version = old_bundle["version"] if old_bundle else None
    new_version = new_bundle["version"] if new_bundle else None
    notice = None
    if old_bundle != new_bundle or wanted != enabled:
        notice = {"previous_version": old_version, "new_version": new_version,
                  "enabled": wanted, "affected_files": [path],
                  "writes_active_skill": any(op["path"] == path for op in operations)}
    return notice, conflicts


def make_plan(root, source=None, adopt=None, answers=None, *, visor=None, write_payloads=None):
    root = Path(root).resolve()
    lock = read_lock(root)
    if visor not in (None, "enable", "disable"):
        raise ValueError("Selección del visor inválida.")
    if adopt and visor is not None:
        raise ValueError("La selección del visor requiere un plan posterior a la adopción.")
    if lock and source and source != lock["source"]:
        raise ValueError("El origen difiere del registro instalado.")
    source = valid_source(source or (lock["source"] if lock else SOURCE))
    if adopt and lock:
        raise ValueError("El proyecto ya tiene registro de instalación.")
    if adopt and not SHA.fullmatch(adopt):
        raise ValueError("La adopción requiere el SHA completo del commit de origen.")
    if adopt:
        if answers:
            raise ValueError("Configura el proyecto tras adoptar el origen.")
        tree = Tree(source, adopt)
        try:
            if tree.commit != adopt:
                raise ValueError("El commit de adopción no coincide.")
            has_manifest = bool(git("ls-tree", tree.commit, "--", MANIFEST, cwd=tree.path))
            files = tree.inventory(legacy=not has_manifest)
            present, conflicts, observed = {}, [], {}
            for name, data in files.items():
                current = local_hash(root, name)
                observed[name] = current
                if current is None:
                    continue
                if current != digest(data):
                    conflicts.append(name)
                else:
                    present[name] = data
            if not present:
                raise ValueError("No hay componentes que acrediten el origen indicado.")
            plan = {"action": "adopt", "source": source, "commit": adopt, "version": None,
                    "conflicts": conflicts, "observed": observed,
                    "lock": lock_for(source, None, adopt, present), "operations": []}
        finally:
            tree.close()
    else:
        version, advertised = latest(source)
        same_release = lock and lock["version"] == version and lock["commit"] == advertised
        visor_migration = bool(lock and visor_support.BUNDLE in lock["files"] and "visor" not in lock)
        if same_release and visor is None and not visor_migration:
            result = {"action": "current", "version": version, "commit": advertised}
            if COMPONENT not in lock["files"]:
                if answers:
                    raise ValueError("La versión instalada no admite el asistente de configuración.")
                return result
            policy_path = safe_path(root, POLICY)
            policy_bytes = policy_path.read_bytes()
            if digest(policy_bytes) != lock["files"].get(POLICY):
                raise ValueError("La política de modelos local difiere del origen registrado.")
            policy, report, original, proposed = review_settings(root, policy_bytes, answers)
            if report["questions"]:
                return dict(result, action="configure", configuration=report)
            if original == proposed and lock.get("models") == report["models"]:
                conflicts = model_conflicts(root, policy, report["models"])
                if conflicts:
                    return dict(result, action="configure", configuration=report, conflicts=conflicts)
                return dict(result, configuration=report)
        tree = Tree(source, "refs/tags/" + version)
        try:
            if tree.commit != advertised:
                raise ValueError("El tag cambió durante la consulta.")
            files = tree.inventory()
            configuration = None
            if COMPONENT in files:
                policy, configuration, original, proposed = review_settings(root, files[POLICY], answers)
            elif answers:
                raise ValueError("La versión de destino no admite el asistente de configuración.")
            target = lock_for(source, version, tree.commit, files)
            if configuration and not configuration["questions"]:
                rendered = configure_model_files(files, configuration["models"], policy)
                if rendered:
                    target["source_model_files"] = {name: target["files"][name] for name in rendered}
                    target["files"].update({name: digest(data) for name, data in rendered.items()})
                    files.update(rendered)
                target["models"] = configuration["models"]
            base = lock["files"] if lock else {}
            observed, conflicts, operations = {}, [], []
            for name in sorted(set(base) | set(files)):
                current = local_hash(root, name)
                new = target["files"].get(name)
                old = base.get(name)
                observed[name] = current
                if current == new:
                    continue
                if current != old:
                    if new != old:
                        conflicts.append(name)
                    continue
                if new != old:
                    operations.append({"path": name, "action": "delete" if new is None else "write"})
            visor_notice, visor_conflicts = visor_plan(root, lock, files, visor, target, observed, operations)
            conflicts = sorted(set(conflicts) | set(visor_conflicts))
            if configuration and not configuration["questions"]:
                replacing = {op["path"] for op in operations if op["action"] == "write"}
                conflicts = sorted(set(conflicts) | set(model_conflicts(root, policy, configuration["models"], replacing)))
            if configuration:
                observed[PROJECT] = digest(original) if original is not None else None
                if not configuration["questions"] and original != proposed:
                    configuration["project_hash"] = digest(proposed)
                    operations.append({"path": PROJECT, "action": "write"})
                    files[PROJECT] = proposed
            notes = []
            if lock and lock["commit"] != tree.commit:
                # El historial puede no estar disponible en instalaciones de otro origen.
                try:
                    git("fetch", "--quiet", "--no-tags", "--", source, lock["commit"], cwd=tree.path)
                    notes = git("log", "--format=%h %s", "-20", lock["commit"] + ".." + tree.commit,
                                cwd=tree.path).decode(errors="replace").splitlines()
                except ValueError:
                    notes = ["Historial anterior no disponible."]
            action = "configure" if same_release else "update" if lock else "initialize"
            plan = {"action": action, "source": source,
                    "version": version, "commit": tree.commit, "previous": lock,
                    "conflicts": conflicts, "observed": observed, "operations": operations,
                    "lock": target, "notes": notes}
            if visor_notice:
                plan["visor_update"] = visor_notice
            if visor_conflicts:
                plan["visor_conflict_help"] = ("Conserva una copia de la skill local fuera de esta ruta. "
                                               "Mueve la personalización a una skill propia con otro nombre, "
                                               "restaura la copia oficial si estaba gestionada y vuelve a planificar.")
            if configuration is not None:
                plan["configuration"] = configuration
                if configuration["questions"]:
                    return plan
            if write_payloads is not None:
                write_payloads.update({op["path"]: files[op["path"]] for op in operations if op["action"] == "write"})
        finally:
            tree.close()
    plan["approval"] = digest(encode(plan))
    return plan


def replace(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o644
    fd, temporary = tempfile.mkstemp(prefix=".sync-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def apply(root, source, adopt, approval, answers=None, *, visor=None):
    root = Path(root).resolve()
    payloads = {}
    plan = make_plan(root, source, adopt, answers, visor=visor, write_payloads=payloads)
    if plan["action"] == "current":
        raise ValueError("La instalación ya está actualizada.")
    if plan.get("configuration", {}).get("questions"):
        raise ValueError("Hay decisiones de configuración pendientes. Consulta un nuevo plan.")
    if plan.get("conflicts"):
        raise ValueError("Hay conflictos sin resolver.")
    if not approval or plan.get("approval") != approval:
        raise ValueError("Autorización ausente o plan obsoleto. Consulta un nuevo plan.")
    desired = dict(plan["lock"]["files"])
    if plan["lock"].get("visor", {}).get("enabled"):
        desired[visor_support.SKILL] = plan["lock"]["visor"]["installed_sha256"]
    if "project_hash" in plan.get("configuration", {}):
        desired[PROJECT] = plan["configuration"]["project_hash"]
    backups = {}
    recovery = None
    keep_recovery = False
    try:
        # Revalidar antes de iniciar las escrituras.
        if read_lock(root) != plan.get("previous"):
            raise ValueError("El registro cambió después de la planificación.")
        for name, expected in plan["observed"].items():
            if local_hash(root, name) != expected:
                raise ValueError(f"El archivo cambió: {name}")
        for name, data in payloads.items():
            if digest(data) != desired[name]:
                raise ValueError("El contenido de origen cambió.")
        if plan["operations"]:
            recovery = Path(tempfile.mkdtemp(prefix="sdlc-sync-recovery-"))
            journal = {}
            for index, op in enumerate(plan["operations"]):
                name = op["path"]
                path = safe_path(root, name)
                entry = {"backup": None, "mode": None}
                if path.exists():
                    filename = str(index) + ".backup"
                    (recovery / filename).write_bytes(path.read_bytes())
                    entry = {"backup": filename, "mode": stat.S_IMODE(path.stat().st_mode)}
                journal[name] = entry
            (recovery / "journal.json").write_bytes(encode({"root": str(root), "files": journal}))
        for op in plan["operations"]:
            name = op["path"]
            path = safe_path(root, name)
            if local_hash(root, name) != plan["observed"][name]:
                raise ValueError(f"El archivo cambió: {name}")
            backups[name] = journal[name]
            if op["action"] == "delete":
                path.unlink()
            else:
                replace(path, payloads[name])
        for name, data in payloads.items():
            if local_hash(root, name) != digest(data):
                raise ValueError(f"Falló la verificación: {name}")
        for op in plan["operations"]:
            if op["action"] == "delete" and local_hash(root, op["path"]) is not None:
                raise ValueError("Falló la verificación de una retirada.")
        if PROJECT in plan["observed"]:
            expected = desired.get(PROJECT, plan["observed"][PROJECT])
            if local_hash(root, PROJECT) != expected:
                raise ValueError(f"El archivo cambió: {PROJECT}")
        if read_lock(root) != plan.get("previous"):
            raise ValueError("El registro cambió durante la aplicación.")
        replace(safe_path(root, LOCK), encode(plan["lock"]))
    except BaseException as exc:
        failed = []
        for name, entry in reversed(list(backups.items())):
            try:
                path = safe_path(root, name)
                current = local_hash(root, name)
                old = plan["observed"][name]
                new = desired.get(name)
                if current == old:
                    continue
                if current != new:
                    failed.append(name)
                    continue
                if entry["backup"] is None:
                    path.unlink(missing_ok=True)
                else:
                    replace(path, (recovery / entry["backup"]).read_bytes())
                    os.chmod(path, entry["mode"])
            except (OSError, ValueError):
                failed.append(name)
        if failed:
            keep_recovery = True
            raise ValueError(f"Recuperación incompleta. Copias en {recovery}. Revisa: " + ", ".join(failed)) from exc
        raise
    finally:
        if recovery and not keep_recovery:
            shutil.rmtree(recovery, ignore_errors=True)
    result = {"action": "installed", "version": plan["version"], "commit": plan["commit"]}
    if "visor_update" in plan:
        result["visor_update"] = plan["visor_update"]
    return result


def ensure(root, source=None):
    """Comprueba y aplica una actualización autorizada por la entrada SDLC."""
    root = Path(root).resolve()
    lock = read_lock(root)
    project = safe_path(root, PROJECT)
    settings = json.loads(project.read_bytes()) if project.exists() else {}
    if not lock and isinstance(settings, dict) and settings.get("framework_development") is True:
        commit = git("rev-parse", "HEAD", cwd=root).decode().strip()
        tags = git("tag", "--points-at", "HEAD", cwd=root).decode().splitlines()
        return {"action": "development", "version": publication_semver.latest(tags), "commit": commit}
    try:
        plan = make_plan(root, source)
    except ValueError as exc:
        if lock and str(exc).startswith(("Git falló en ls-remote ", "Git falló en fetch ")):
            reason = getattr(exc, "reason", "unknown")
            detail = {
                "dns": "No se pudo resolver el origen o su proxy. Puede existir una restricción de red de la sesión.",
                "access": "Git rechazó el acceso al origen.",
                "connection": "No se pudo establecer la conexión con el origen.",
            }.get(reason, "No se pudo consultar el origen.")
            return {"action": "unavailable", "version": lock["version"], "commit": lock["commit"],
                    "reason": reason, "message": detail + " Se conserva la versión instalada."}
        raise
    if lock and lock["version"]:
        installed = publication_semver.parse(lock["version"])
        target = publication_semver.parse(plan["version"])
        if target and target < installed:
            raise ValueError("El origen ofrece una versión anterior a la instalada.")
        if plan["version"] == lock["version"] and plan["commit"] != lock["commit"]:
            raise ValueError("El tag de la versión instalada cambió de commit.")
    if plan.get("conflicts"):
        raise ValueError("La sincronización requiere resolver conflictos: " + ", ".join(plan["conflicts"]))
    visor_migration = (plan["action"] == "configure" and "visor_update" in plan
                       and all(op["path"] == visor_support.SKILL for op in plan["operations"])
                       and plan["lock"].get("models") == (plan.get("previous") or {}).get("models"))
    if plan.get("configuration", {}).get("questions") or (plan["action"] == "configure" and not visor_migration):
        raise ValueError("La sincronización requiere completar la configuración mediante sync.")
    if plan["action"] == "current":
        return {key: plan[key] for key in ("action", "version", "commit")}
    if not plan.get("approval"):
        raise ValueError("El plan de sincronización está incompleto.")
    return apply(root, source, None, plan["approval"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    parser.add_argument("--source", help="Repositorio Git de origen")
    parser.add_argument("--adopt", help="SHA completo de una instalación anterior")
    parser.add_argument("--answers", type=Path, help="Archivo JSON de respuestas por clave de configuración")
    parser.add_argument("--visor", choices=("enable", "disable"), help="Cambiar la gestión opcional de la skill del visor")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("plan")
    commands.add_parser("ensure", help="Comprueba y aplica actualizaciones al iniciar SDLC")
    apply_parser = commands.add_parser("apply")
    apply_parser.add_argument("--approve", required=True, help="Huella del plan autorizado")
    args = parser.parse_args()
    try:
        answers = json.loads(args.answers.read_bytes()) if args.answers else None
        if args.answers and not isinstance(answers, dict):
            raise ValueError("Las respuestas deben ser un objeto JSON.")
        if args.command == "ensure":
            if args.adopt or args.answers or args.visor:
                raise ValueError("La adopción y las respuestas requieren un plan explícito.")
            result = ensure(args.root, args.source)
        else:
            result = (make_plan(args.root, args.source, args.adopt, answers, visor=args.visor) if args.command == "plan"
                      else apply(args.root, args.source, args.adopt, args.approve, answers, visor=args.visor))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
