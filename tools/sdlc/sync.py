"""Planificación y sincronización de componentes SDLC mediante Git."""
import argparse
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

import publication_semver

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


def git(*args, cwd=None):
    result = subprocess.run(["git", "-c", "core.hooksPath=" + os.devnull, *args],
                            cwd=cwd, capture_output=True)
    if result.returncode:
        # Git puede incluir credenciales en stderr.
        raise ValueError(f"Git falló en {args[0]} (código {result.returncode}).")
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
    if (lock.get("schema_version") != 1 or not SHA.fullmatch(str(lock.get("commit", "")))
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


def make_plan(root, source=None, adopt=None):
    root = Path(root).resolve()
    lock = read_lock(root)
    if lock and source and source != lock["source"]:
        raise ValueError("El origen difiere del registro instalado.")
    source = valid_source(source or (lock["source"] if lock else SOURCE))
    if adopt and lock:
        raise ValueError("El proyecto ya tiene registro de instalación.")
    if adopt and not SHA.fullmatch(adopt):
        raise ValueError("La adopción requiere el SHA completo del commit de origen.")
    if adopt:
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
        if lock and lock["version"] == version and lock["commit"] == advertised:
            return {"action": "current", "version": version, "commit": advertised}
        tree = Tree(source, "refs/tags/" + version)
        try:
            if tree.commit != advertised:
                raise ValueError("El tag cambió durante la consulta.")
            files = tree.inventory()
            target = lock_for(source, version, tree.commit, files)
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
            notes = []
            if lock and lock["commit"] != tree.commit:
                # El historial puede no estar disponible en instalaciones de otro origen.
                try:
                    git("fetch", "--quiet", "--no-tags", "--", source, lock["commit"], cwd=tree.path)
                    notes = git("log", "--format=%h %s", "-20", lock["commit"] + ".." + tree.commit,
                                cwd=tree.path).decode(errors="replace").splitlines()
                except ValueError:
                    notes = ["Historial anterior no disponible."]
            plan = {"action": "update" if lock else "initialize", "source": source,
                    "version": version, "commit": tree.commit, "previous": lock,
                    "conflicts": conflicts, "observed": observed, "operations": operations,
                    "lock": target, "notes": notes}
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


def apply(root, source, adopt, approval):
    root = Path(root).resolve()
    plan = make_plan(root, source, adopt)
    if plan["action"] == "current":
        raise ValueError("La instalación ya está actualizada.")
    if not approval or plan["approval"] != approval:
        raise ValueError("Autorización ausente o plan obsoleto. Consulta un nuevo plan.")
    if plan["conflicts"]:
        raise ValueError("Hay conflictos sin resolver.")
    tree = None
    backups = {}
    recovery = None
    keep_recovery = False
    try:
        if plan["action"] != "adopt":
            tree = Tree(plan["source"], plan["commit"])
        # Revalidar antes de iniciar las escrituras.
        if read_lock(root) != plan.get("previous"):
            raise ValueError("El registro cambió después de la planificación.")
        for name, expected in plan["observed"].items():
            if local_hash(root, name) != expected:
                raise ValueError(f"El archivo cambió: {name}")
        payloads = {}
        for op in plan["operations"]:
            name = op["path"]
            if op["action"] == "write":
                data = tree.blob(name)
                if digest(data) != plan["lock"]["files"][name]:
                    raise ValueError("El contenido de origen cambió.")
                payloads[name] = data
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
        replace(safe_path(root, LOCK), encode(plan["lock"]))
    except BaseException as exc:
        failed = []
        for name, entry in reversed(list(backups.items())):
            try:
                path = safe_path(root, name)
                current = local_hash(root, name)
                old = plan["observed"][name]
                new = plan["lock"]["files"].get(name)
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
        if tree:
            tree.close()
        if recovery and not keep_recovery:
            shutil.rmtree(recovery, ignore_errors=True)
    return {"action": "installed", "version": plan["version"], "commit": plan["commit"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    parser.add_argument("--source", help="Repositorio Git de origen")
    parser.add_argument("--adopt", help="SHA completo de una instalación anterior")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("plan")
    apply_parser = commands.add_parser("apply")
    apply_parser.add_argument("--approve", required=True, help="Huella del plan autorizado")
    args = parser.parse_args()
    try:
        result = (make_plan(args.root, args.source, args.adopt) if args.command == "plan"
                  else apply(args.root, args.source, args.adopt, args.approve))
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    except (ValueError, OSError, TypeError, KeyError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
