"""Demostración aislada sobre una copia de un proyecto existente."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

FRAMEWORK = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(FRAMEWORK / "tools/sdlc"))
import sync


def git(cwd, *args):
    return subprocess.check_output(
        ["git", "-c", "core.hooksPath=/dev/null", *args], cwd=cwd,
        stderr=subprocess.DEVNULL
    ).decode().strip()


def snapshot(root, excluded):
    result = {}
    for path in root.rglob("*"):
        name = path.relative_to(root).as_posix()
        if name in excluded:
            continue
        if path.is_symlink():
            result[name] = "link:" + os.readlink(path)
        elif path.is_file():
            result[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--baseline", required=True)
    args = parser.parse_args()
    baseline = git(FRAMEWORK, "rev-parse", args.baseline + "^{commit}")
    manifest = json.loads((FRAMEWORK / sync.MANIFEST).read_text())
    managed = set(manifest["files"])
    with tempfile.TemporaryDirectory(prefix="sdlc-demo-") as temp:
        temp = Path(temp)
        source, project = temp / "source", temp / "project"
        git(temp, "clone", "--quiet", "--no-hardlinks", str(FRAMEWORK), str(source))
        git(source, "config", "user.name", "SDLC test fixture")
        git(source, "config", "user.email", "fixture@example.invalid")
        for name in managed:
            dest = source / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(FRAMEWORK / name, dest)
        git(source, "add", "--", *sorted(managed))
        git(source, "commit", "-qm", "Synthetic FW-01 release for integration test")
        git(source, "tag", "v1.1.0")
        ignore = shutil.ignore_patterns(".git", ".venv", "__pycache__", ".pytest_cache",
                                        ".env", ".env.*")
        shutil.copytree(args.project, project, symlinks=True, ignore=ignore)
        before = snapshot(project, managed | {sync.LOCK})
        adopt = sync.make_plan(project, str(source), baseline)
        if adopt["conflicts"]:
            raise ValueError("Conflictos de adopción: " + ", ".join(adopt["conflicts"]))
        sync.apply(project, str(source), baseline, adopt["approval"])
        update = sync.make_plan(project, str(source))
        if update["conflicts"]:
            raise ValueError("Conflictos de actualización: " + ", ".join(update["conflicts"]))
        sync.apply(project, str(source), None, update["approval"])
        assert snapshot(project, managed | {sync.LOCK}) == before, "Contenido propio modificado"
        lock = sync.read_lock(project)
        assert lock["version"] == "v1.1.0"
        assert all(sync.local_hash(project, name) == lock["files"][name] for name in managed)
        assert sync.make_plan(project, str(source))["action"] == "current"
        print(json.dumps({"result": "passed", "baseline": baseline,
                          "adopted_files": len(adopt["lock"]["files"]),
                          "updated_files": len(update["operations"]),
                          "verified_files": len(managed),
                          "preserved_files": len(before),
                          "target": "v1.1.0 (tag sintético temporal)",
                          "original_modified": False}, indent=2))


if __name__ == "__main__":
    main()
