"""Genera el paquete del visor desde un tag y commit oficiales fijados."""
import argparse
from pathlib import Path
import os
import subprocess
import tempfile

from visor_support import BUNDLE, SOURCE, SOURCE_PATH, git_blob, render_bundle, sha256


def git(root, *args):
    result = subprocess.run(["git", "-c", "core.hooksPath=" + os.devnull, *args], cwd=root,
                            capture_output=True, check=False)
    if result.returncode:
        raise ValueError("No se pudo consultar la fuente Git del visor.")
    return result.stdout


def import_bundle(version, commit, expected_sha, root):
    # Validar los argumentos antes de entregarlos a Git.
    import re
    if not (re.fullmatch(r"v\d+\.\d+\.\d+", version) and re.fullmatch(r"[0-9a-f]{40}", commit)
            and re.fullmatch(r"[0-9a-f]{64}", expected_sha)):
        raise ValueError("Versión, commit o huella inválidos.")
    with tempfile.TemporaryDirectory(prefix="sdlc-visor-import-") as temp:
        git(temp, "init", "--bare", "--quiet")
        git(temp, "fetch", "--quiet", "--no-tags", "--no-recurse-submodules", "--", SOURCE, "refs/tags/" + version)
        actual = git(temp, "rev-parse", "--verify", "FETCH_HEAD^{commit}").decode().strip()
        if actual != commit:
            raise ValueError("El tag oficial no coincide con el commit fijado.")
        entry = git(temp, "ls-tree", commit, "--", SOURCE_PATH).decode().strip().split()
        if len(entry) != 4 or entry[0:2] != ["100644", "blob"] or entry[3] != SOURCE_PATH:
            raise ValueError("El archivo de origen debe ser un archivo regular.")
        data = git(temp, "cat-file", "blob", entry[2])
        if sha256(data) != expected_sha or git_blob(data) != entry[2]:
            raise ValueError("La huella del archivo oficial no coincide.")
        meta = {"source": SOURCE, "path": SOURCE_PATH, "version": version, "commit": commit,
                "blob": entry[2], "sha256": expected_sha, "contract": 1}
        output = render_bundle(meta, data.decode("utf-8"))
        (Path(root) / BUNDLE).write_bytes(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    try:
        import_bundle(args.version, args.commit, args.sha256, Path(__file__).resolve().parents[2])
    except ValueError as error:
        parser.exit(1, str(error) + "\n")
