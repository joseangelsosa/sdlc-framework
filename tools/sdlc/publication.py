#!/usr/bin/env python3
"""Planificación y publicación Git opcional después del cierre SDLC."""

import argparse
import hashlib
from fnmatch import fnmatchcase
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from datetime import datetime, timezone
from uuid import uuid4

from publication_github import GitHub
import publication_semver as semver


def git(root, *args, allowed=(0,)):
    result = subprocess.run(["git", "--literal-pathspecs", *args], cwd=root, capture_output=True)
    if result.returncode not in allowed:
        # Los mensajes de Git pueden contener credenciales o URLs sensibles.
        raise RuntimeError(f"Git falló en {args[0]} (código {result.returncode}).")
    return result.stdout


def decode(data):
    return os.fsdecode(data)


def normalize(name):
    if not isinstance(name, str):
        raise ValueError("Nombre de proyecto inválido.")
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-")


def settings(root, data=None):
    if data is None:
        data = json.loads((root / ".sdlc/project.json").read_text(encoding="utf-8"))
    cfg = data.get("publication", {})
    if cfg is None:
        raise ValueError("La publicación no está configurada. Revisa las preferencias del proyecto con sync.")
    if not isinstance(cfg, dict):
        raise ValueError("Configuración de publicación inválida.")
    provider = cfg.get("provider", "github")
    prefix = cfg.get("prefix", "framework-sdlc-")
    if not isinstance(prefix, str) or not re.fullmatch(r"(?:[a-z0-9]+-)*", prefix):
        raise ValueError("El prefijo debe usar segmentos kebab-case y terminar en guion.")
    name = normalize(cfg.get("project_name", root.name))
    if not name:
        raise ValueError("El nombre normalizado está vacío.")
    if prefix and name != prefix.rstrip("-") and not name.startswith(prefix):
        name = prefix + name
    visibility = cfg.get("visibility", "private")
    if visibility != "private":
        raise ValueError("Esta integración solo admite visibilidad privada.")
    remote, branch = cfg.get("remote", "origin"), cfg.get("branch", "main")
    for value in (remote, branch):
        if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", value) or ".." in value:
            raise ValueError("Remoto o rama inválidos.")
    git(root, "check-ref-format", "refs/heads/" + branch)
    if "/" in remote:
        raise ValueError("El nombre del remoto no admite barras.")
    owner = cfg.get("owner")
    if owner is not None and (not isinstance(owner, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", owner)):
        raise ValueError("Propietario inválido.")
    exclusions = cfg.get("exclude", [])
    if not isinstance(exclusions, list) or any(not isinstance(p, str) or not p for p in exclusions):
        raise ValueError("Las exclusiones deben ser patrones de ruta no vacíos.")
    return dict(provider=provider, prefix=prefix, name=name, visibility=visibility,
                remote=remote, branch=branch, owner=owner, exclude=exclusions)


def closed_change(root, change):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", change):
        raise ValueError("Identificador de cambio inválido.")
    archive = root / "openspec/changes/archive"
    matches = [p for p in archive.glob("*") if re.fullmatch(r"\d{4}-\d{2}-\d{2}-" + re.escape(change), p.name)]
    base = root / ".sdlc/changes" / change
    try:
        review = json.loads((base / "review.json").read_text())
        fingerprint = review["candidate"]
        if not re.fullmatch(r"[0-9a-f]{64}", fingerprint):
            raise ValueError()
        acceptance = json.loads((base / "acceptances" / (fingerprint + ".json")).read_text())
        tasks = (matches[0] / "tasks.md").read_text()
        marks = re.findall(r"^\s*[-*]\s+\[([^\]]*)\]", tasks, re.MULTILINE)
        if (len(matches) != 1 or acceptance.get("candidate") != fingerprint
                or not isinstance(acceptance.get("decision"), str) or not acceptance["decision"].strip()
                or not marks or any(mark.strip().lower() != "x" for mark in marks)
                or not isinstance(review.get("findings"), list)
                or any(not isinstance(f, dict) or type(f.get("blocking")) is not bool
                       or type(f.get("resolved")) is not bool or (f["blocking"] and not f["resolved"])
                       for f in review["findings"])):
            raise ValueError()
    except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
        raise ValueError("Falta evidencia válida de cierre y aceptación del cambio.") from exc
    return fingerprint


def sensitive(path, content):
    parts = Path(path).parts
    name = parts[-1].lower()
    if any(p.lower() in {".git", ".venv", "__pycache__", "node_modules", ".terraform"} for p in parts):
        return "directorio temporal"
    if path.startswith(".sdlc/local/"):
        return "registro local"
    if (name == ".env" or (name.startswith(".env.") and name != ".env.example")
            or name in {"credentials", "credentials.json", "id_rsa", "id_ed25519", ".netrc"}
            or name.endswith((".pem", ".key", ".p12", ".pfx"))):
        return "nombre sensible"
    if name.endswith((".pyc", ".log", ".tmp", ".swp", "~")) or name == ".ds_store":
        return "archivo temporal"
    patterns = (
        rb"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----",
        rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
        rb"\b(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{20,}\b",
    )
    if any(re.search(pattern, content) for pattern in patterns):
        return "contenido sensible"
    assignment = rb"(?im)^\s*(?:export\s+)?(?:[A-Z0-9_]*(?:PASSWORD|SECRET|API_KEY|ACCESS_TOKEN|PRIVATE_KEY))\s*[:=]\s*([^\r\n]+)"
    for match in re.finditer(assignment, content):
        value = match.group(1).strip().strip(b"\"'")
        if value and not value.startswith((b"${", b"$", b"<", b"example", b"EXAMPLE")):
            return "credencial configurada"
    return None


def inspect_files(root, head, exclusions=()):
    names = set(git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard").split(b"\0")) - {b""}
    if head:
        names.update(p for p in git(root, "ls-tree", "-r", "--name-only", "-z", head).split(b"\0") if p)
    selected, excluded = [], []
    digest = hashlib.sha256()
    for raw in sorted(names):
        name = decode(raw)
        if name.startswith(".sdlc/local/"):
            continue
        path = root / name
        if any(parent.is_symlink() for parent in path.parents if parent != root and root in parent.parents):
            raise ValueError("Un directorio candidato es un enlace simbólico.")
        reason = None
        if path.is_symlink():
            content = os.fsencode(os.readlink(path))
            reason = "enlace simbólico"
        elif path.is_file():
            content = path.read_bytes()
        elif not path.exists():
            content = b""
        else:
            content = b""
            reason = "directorio o submódulo"
        reason = reason or sensitive(name, content)
        if any(fnmatchcase(name, pattern) for pattern in exclusions):
            reason = reason or "exclusión configurada"
        digest.update(raw + b"\0" + hashlib.sha256(content).digest() + str(path.exists()).encode())
        if reason:
            excluded.append({"path": name, "reason": reason})
        else:
            selected.append(name)
    staged = set(decode(p) for p in git(root, "diff", "--cached", "--name-only", "-z").split(b"\0") if p)
    if staged - set(selected):
        raise ValueError("Hay archivos excluidos preparados en el índice. Revísalos antes de publicar.")
    # El push incluye el historial completo alcanzable desde HEAD.
    if head:
        checked = set()
        for commit in git(root, "rev-list", head).splitlines():
            for entry in git(root, "ls-tree", "-r", "-z", decode(commit)).split(b"\0"):
                if not entry:
                    continue
                metadata, raw = entry.split(b"\t", 1)
                mode, kind, oid = metadata.split()
                name = decode(raw)
                key = (oid, raw)
                if key in checked:
                    continue
                checked.add(key)
                if kind != b"blob":
                    raise ValueError("El historial contiene submódulos no inspeccionados.")
                content = git(root, "cat-file", "blob", decode(oid))
                if sensitive(name, content) or any(fnmatchcase(name, pattern) for pattern in exclusions):
                    raise ValueError("El historial contiene archivos sensibles o excluidos. Revisa el historial antes de publicar.")
    index = git(root, "ls-files", "--stage", "-z")
    worktree = digest.hexdigest()
    digest.update(index)
    return selected, excluded, digest.hexdigest(), worktree



def remote_state(root, cfg, owner, provider, exists):
    remotes = decode(git(root, "remote")).splitlines()
    remote = cfg["remote"]
    configured = remote in remotes
    if configured:
        urls = decode(git(root, "remote", "get-url", "--all", remote)).splitlines()
        pushes = decode(git(root, "remote", "get-url", "--push", "--all", remote)).splitlines()
        if len(urls) != 1 or len(pushes) != 1 or not all(
                provider.accepts_url(url, owner, cfg["name"]) for url in urls + pushes):
            raise ValueError("El remoto configurado es incompatible. No se modificará.")
        url = urls[0]
    else:
        url = provider.url(owner, cfg["name"])
    sha = None
    if exists:
        result = git(root, "ls-remote", "--heads", url, "refs/heads/" + cfg["branch"])
        if result:
            sha = decode(result).split()[0]
            if not re.fullmatch(r"[0-9a-f]{40,64}", sha):
                raise ValueError("Referencia remota inválida.")
    return configured, sha


def suggest(root, change):
    """Sugerencia local después del cierre, sin consultar servicios externos."""
    closed_change(root, change)
    cfg = settings(root)
    return {"change": change, "suggestion": "¿Deseas publicar el repositorio?",
            "provider": cfg["provider"], "repository": cfg["name"],
            "visibility": cfg["visibility"], "branch": cfg["branch"],
            "default": "local"}

def destination_url(root, cfg, owner, provider):
    remotes = decode(git(root, "remote")).splitlines()
    if cfg["remote"] in remotes:
        return decode(git(root, "remote", "get-url", cfg["remote"])).strip()
    return provider.url(owner, cfg["name"])


def remote_tags(root, url):
    """Devuelve referencias y objetos resueltos de los tags remotos."""
    refs = {}
    for line in decode(git(root, "ls-remote", "--tags", url)).splitlines():
        oid, ref = line.split()
        if not re.fullmatch(r"[0-9a-f]{40,64}", oid) or not ref.startswith("refs/tags/"):
            raise ValueError("Referencia de tag remota inválida.")
        refs[ref[len("refs/tags/"):]] = oid
    return refs


def tag_commit(refs, version):
    return refs.get(version + "^{}", refs.get(version))


def local_tags(root):
    return set(decode(git(root, "tag", "--list")).splitlines())


def infer_kind(root, head, current, refs):
    if not head:
        return None
    base = tag_commit(refs, current) if current else None
    if base:
        exists = git(root, "rev-parse", "--verify", "--quiet", base + "^{commit}", allowed=(0, 1, 128))
        if not exists:
            return None
        result = subprocess.run(["git", "merge-base", "--is-ancestor", base, head], cwd=root,
                                capture_output=True)
        if result.returncode:
            return None
    span = f"{base}..{head}" if base else head
    messages = decode(git(root, "log", "--format=%B%x00", span)).split("\0")
    return semver.classify([message.strip() for message in messages if message.strip()])


def stable_plan(root, head, dirty, url, exists, kind, version):
    refs = remote_tags(root, url) if exists else {}
    names = {name for name in refs if not name.endswith("^{}")}
    current = semver.latest(names)
    chosen_kind = kind or infer_kind(root, head, current, refs)
    if chosen_kind not in {"major", "minor", "patch"}:
        raise ValueError("Clasificación incierta. Indica --kind major, minor o patch.")
    proposal = semver.propose(current, chosen_kind)
    chosen = semver.validate(proposal if version is None else version, current, local_tags(root), names)
    return {"current": current, "kind": chosen_kind, "proposal": proposal, "version": chosen,
            "commit": None if dirty else head, "remote_tags": refs}



def make_plan(root, change, message, providers=None, *, stable=False, kind=None, version=None):
    if not message or not message.strip() or "\n" in message or sensitive("message", message.encode()):
        raise ValueError("Indica un mensaje de commit de una línea.")
    if Path(decode(git(root, "rev-parse", "--show-toplevel")).strip()).resolve() != root.resolve():
        raise ValueError("Ejecuta desde la raíz Git.")
    fingerprint = closed_change(root, change)
    cfg = settings(root)
    registry = providers if providers is not None else {"github": GitHub()}
    provider = registry.get(cfg["provider"])
    if provider is None:
        raise ValueError("Proveedor sin adaptador.")
    branch = decode(git(root, "symbolic-ref", "--quiet", "--short", "HEAD", allowed=(0, 1))).strip()
    if branch != cfg["branch"]:
        raise ValueError("La rama actual debe coincidir con la rama de publicación.")
    head = decode(git(root, "rev-parse", "--verify", "HEAD", allowed=(0, 128))).strip() or None
    selected, excluded, tree, worktree = inspect_files(root, head, cfg["exclude"])
    authenticated = provider.owner()
    owner = cfg["owner"] or authenticated
    repository = provider.inspect(owner, cfg["name"])
    configured, remote_head = remote_state(root, cfg, owner, provider, repository is not None)
    if remote_head and remote_head != head:
        if not head or not git(root, "rev-parse", "--verify", "--quiet", remote_head + "^{commit}", allowed=(0, 1, 128)):
            raise ValueError("No se puede verificar la ascendencia remota. Inspecciona y sincroniza las referencias.")
        result = subprocess.run(["git", "merge-base", "--is-ancestor", remote_head, head], cwd=root)
        if result.returncode:
            raise ValueError("La rama remota diverge o está adelantada. No se publicará.")
    dirty = bool(git(root, "status", "--porcelain=v1", "--untracked-files=all", "--", *selected)) if selected else False
    # El índice puede contener cambios aunque el árbol de trabajo coincida con HEAD.
    actions = []
    if dirty:
        actions.append("stage-selected-and-commit")
    if repository is None:
        actions.append("create-private-repository")
    if not configured:
        actions.append("add-remote")
    actions.extend(["push", "verify"])
    if not stable and (kind or version):
        raise ValueError("La clasificación y versión requieren el modo estable.")
    release = None
    if stable:
        url = destination_url(root, cfg, owner, provider)
        release = stable_plan(root, head, dirty, url, repository is not None, kind, version)
        actions.extend(["create-tag", "push-tag", "verify-tag"] if release["commit"]
                       else ["tag-awaiting-approved-commit"])
    plan = dict(change=change, closure=fingerprint, provider=cfg["provider"],
                destination=f"{owner}/{cfg['name']}", authenticated=authenticated, visibility=cfg["visibility"],
                remote=cfg["remote"], branch=branch, head=head, remote_head=remote_head,
                message=message, selected=selected, excluded=excluded, tree=tree, worktree=worktree, actions=actions)
    if release is not None:
        plan["stable"] = release
    plan["approval"] = hashlib.sha256(json.dumps(plan, sort_keys=True, ensure_ascii=True).encode()).hexdigest()
    return plan


def write_record(path, record, exclusive=False):
    with path.open("x" if exclusive else "w", encoding="utf-8") as stream:
        json.dump(record, stream, ensure_ascii=True, indent=2)
        stream.write("\n")


def journal_directory(root):
    directory = root / ".sdlc/local/publications"
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def publish(root, change, message, approval, providers=None, *, stable=False, kind=None, version=None):
    plan = make_plan(root, change, message, providers, stable=stable, kind=kind, version=version)
    if approval != plan["approval"]:
        raise ValueError("El plan cambió o la autorización no coincide. Revisa un plan nuevo.")
    if stable and not plan["stable"]["commit"]:
        raise ValueError("Publica primero el código y revisa el SHA resultante para autorizar el tag.")
    cfg = settings(root)
    registry = providers if providers is not None else {"github": GitHub()}
    provider = registry[cfg["provider"]]
    owner, name = plan["destination"].split("/", 1)
    directory = journal_directory(root)
    pending = directory / "pending.json"
    record = {"id": str(uuid4()), "plan": plan["approval"], "destination": plan["destination"],
              "date": datetime.now(timezone.utc).isoformat(), "steps": [], "status": "pending"}
    if stable:
        record.update(version=plan["stable"]["version"], tag_commit=plan["stable"]["commit"],
                      tag_result="not-started")
    try:
        write_record(pending, record, exclusive=True)
    except FileExistsError as exc:
        raise ValueError("Hay una publicación pendiente de conciliación.") from exc

    def effect(label, operation):
        record["current"] = label
        write_record(pending, record)
        operation()
        record["steps"].append(label)
        record.pop("current")
        write_record(pending, record)

    def safe_git(*args):
        return git(root, "-c", "core.hooksPath=/dev/null", *args)

    try:
        # Revalidar después de adquirir el diario exclusivo.
        if make_plan(root, change, message, providers, stable=stable, kind=kind, version=version)["approval"] != approval:
            raise ValueError("El plan cambió antes de ejecutar.")
        expected_head = plan["head"]
        if "stage-selected-and-commit" in plan["actions"]:
            def stage():
                indexed = set(decode(p) for p in git(root, "ls-files", "-z").split(b"\0") if p)
                paths = [p for p in plan["selected"] if p in indexed or (root / p).exists()]
                if paths:
                    safe_git("add", "-A", "--", *paths)
                if inspect_files(root, plan["head"], cfg["exclude"])[3] != plan["worktree"]:
                    raise ValueError("El árbol de trabajo cambió durante la preparación.")
                staged = [decode(p) for p in git(root, "diff", "--cached", "--name-only", "-z").split(b"\0") if p]
                if not set(staged).issubset(plan["selected"]):
                    raise ValueError("El índice contiene archivos fuera del plan.")
                for entry in git(root, "ls-files", "--stage", "-z").split(b"\0"):
                    if not entry:
                        continue
                    metadata, raw = entry.split(b"\t", 1)
                    mode, oid, stage_number = metadata.split()
                    if stage_number != b"0" or mode not in (b"100644", b"100755", b"120000"):
                        raise ValueError("Índice no compatible con publicación.")
                    if sensitive(decode(raw), git(root, "cat-file", "blob", decode(oid))):
                        raise ValueError("El índice contiene contenido sensible.")
            effect("stage-selected", stage)
            staged_tree = decode(git(root, "write-tree")).strip()
            current_head = decode(git(root, "rev-parse", "--verify", "HEAD", allowed=(0, 128))).strip() or None
            if current_head != plan["head"]:
                raise ValueError("HEAD cambió antes del commit.")
            if git(root, "diff", "--cached", "--name-only", "-z"):
                effect("commit", lambda: safe_git("commit", "-m", message))
                expected_head = decode(git(root, "rev-parse", "--verify", "HEAD")).strip()
                actual_tree = decode(git(root, "rev-parse", "HEAD^{tree}")).strip()
                parents = decode(git(root, "rev-list", "--parents", "-n", "1", "HEAD")).split()[1:]
                if actual_tree != staged_tree or parents != ([plan["head"]] if plan["head"] else []):
                    raise ValueError("El commit resultante difiere del plan.")
        if "create-private-repository" in plan["actions"]:
            effect("create-private-repository", lambda: provider.create(owner, name))
        if provider.inspect(owner, name) is None:
            raise ValueError("El repositorio remoto no está disponible.")
        if "add-remote" in plan["actions"]:
            effect("add-remote", lambda: safe_git("remote", "add", cfg["remote"], provider.url(owner, name)))
        configured, remote_head = remote_state(root, cfg, owner, provider, True)
        if not configured or remote_head != plan["remote_head"]:
            raise ValueError("El destino remoto cambió durante la publicación.")
        # Inspeccionar de nuevo el historial que se enviará.
        head = decode(git(root, "rev-parse", "--verify", "HEAD")).strip()
        branch = decode(git(root, "symbolic-ref", "--quiet", "--short", "HEAD")).strip()
        if head != expected_head or branch != plan["branch"]:
            raise ValueError("La rama local cambió durante la publicación.")
        inspect_files(root, head, cfg["exclude"])
        if remote_head:
            git(root, "merge-base", "--is-ancestor", remote_head, head)
        effect("push", lambda: safe_git("-c", f"remote.{cfg['remote']}.mirror=false", "push", "--no-force", "--no-follow-tags",
                                        "--recurse-submodules=no", "--set-upstream", cfg["remote"],
                                        f"{head}:refs/heads/{cfg['branch']}"))
        _, actual = remote_state(root, cfg, owner, provider, True)
        if actual != head:
            raise ValueError("No se pudo verificar la sincronización remota.")
        if stable:
            release = plan["stable"]
            tag = release["version"]
            if head != release["commit"]:
                raise ValueError("El commit del tag cambió.")
            record.update(version=tag, tag_commit=head, tag_result="pending")
            write_record(pending, record)
            url = destination_url(root, cfg, owner, provider)
            refs = remote_tags(root, url)
            if refs != release["remote_tags"]:
                raise ValueError("Los tags remotos cambiaron después de aprobar el plan.")
            semver.validate(tag, semver.latest(refs), local_tags(root), refs)
            effect("create-tag", lambda: safe_git("-c", "tag.gpgSign=false", "tag", "--", tag, head))
            local_commit = decode(git(root, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")).strip()
            if local_commit != head or tag in remote_tags(root, url):
                raise ValueError("El tag cambió o apareció en el remoto. Concilia antes de repetir.")
            effect("push-tag", lambda: safe_git("-c", f"remote.{cfg['remote']}.mirror=false",
                   "push", "--no-force", "--no-follow-tags", "--recurse-submodules=no", cfg["remote"],
                   f"{head}:refs/tags/{tag}"))
            if tag_commit(remote_tags(root, url), tag) != head:
                raise ValueError("No se pudo verificar el tag remoto. Concilia antes de repetir.")
            if decode(git(root, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")).strip() != head:
                raise ValueError("El tag local cambió durante el envío. Concilia antes de repetir.")
            record["tag_result"] = "verified"
        record.update(status="verified", commit=head)
        write_record(pending, record)
        pending.rename(directory / (record["id"] + ".json"))
        return record
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError):
        record["status"] = "requires-reconciliation"
        write_record(pending, record)
        raise


def reconcile(root, note):
    if not note.strip():
        raise ValueError("Indica la decisión de conciliación.")
    directory = journal_directory(root)
    pending = directory / "pending.json"
    record = json.loads(pending.read_text(encoding="utf-8"))
    record.update(status="reconciled", decision=note, reconciled=datetime.now(timezone.utc).isoformat())
    write_record(pending, record)
    pending.rename(directory / (str(uuid4()) + ".json"))
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "publish"):
        command = commands.add_parser(name)
        command.add_argument("--change", required=True)
        command.add_argument("--message", required=True)
        command.add_argument("--stable", action="store_true")
        command.add_argument("--kind", choices=("major", "minor", "patch"))
        command.add_argument("--version")
        if name == "publish":
            command.add_argument("--approve", required=True)
    commands.add_parser("reconcile").add_argument("--note", required=True)
    commands.add_parser("suggest").add_argument("--change", required=True)
    commands.add_parser("authenticate").add_argument("--confirm-publication", action="store_true", required=True)
    args = parser.parse_args()
    root = Path.cwd()
    try:
        if args.command == "suggest":
            result = suggest(root, args.change)
        elif args.command == "authenticate":
            cfg = settings(root)
            if cfg["provider"] != "github":
                raise ValueError("Proveedor sin adaptador de autenticación.")
            result = GitHub().authenticate()
        elif args.command == "plan":
            result = make_plan(root, args.change, args.message, stable=args.stable, kind=args.kind, version=args.version)
        elif args.command == "publish":
            result = publish(root, args.change, args.message, args.approve,
                             stable=args.stable, kind=args.kind, version=args.version)
        else:
            result = reconcile(root, args.note)
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
