"""Verifica migración y CLI real en directorios temporales. Requiere el tag local v1.11.0."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools/sdlc"))
import visor_support
SKILL = ".agents/skills/ver-prueba-en-directo/SKILL.md"
MANIFEST = "tools/sdlc/framework-manifest.json"


def run(argv, cwd, env=None):
    result = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, check=True)
    return result.stdout


def write(root, name, data):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True) + "\n").encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--visor-bin", type=Path, required=True)
    args = parser.parse_args()
    cli = args.visor_bin.absolute()
    with tempfile.TemporaryDirectory(prefix="sdlc-visor-consumer-") as temp:
        root = Path(temp)
        repo, consumer = root / "source", root / "consumer"
        repo.mkdir()
        consumer.mkdir()
        git = lambda *a: run(["git", "-c", "core.hooksPath=" + os.devnull, *a], repo)
        git("init", "-q")
        git("config", "user.name", "Temporary fixture")
        git("config", "user.email", "fixture@example.invalid")
        original = lambda name: run(["git", "show", "v1.11.0:" + name], ROOT)
        old_manifest = json.loads(original(MANIFEST))
        old_files = {name: original(name) for name in old_manifest["files"]}
        for name, data in old_files.items():
            write(repo, name, data)
            write(consumer, name, data)
        git("add", ".")
        git("commit", "-qm", "fixture baseline")
        baseline = git("rev-parse", "HEAD").decode().strip()
        git("tag", "v1.11.0")
        policy = json.loads(old_files["tools/sdlc/model-policy.json"])
        models = {"principal": policy["default_model"], **policy["roles"]}
        settings = json.loads((ROOT / ".sdlc/project.json").read_bytes())
        settings.pop("framework_development", None)
        settings.update(design_patterns=False, models=models, publication=None)
        write(consumer, ".sdlc/project.json", encode(settings))
        lock = {"schema_version": 1, "source": str(repo), "version": "v1.11.0", "commit": baseline,
                "files": {name: hashlib.sha256(data).hexdigest() for name, data in old_files.items()}, "models": models}
        write(consumer, ".sdlc/framework.lock.json", encode(lock))
        manifest = json.loads((ROOT / MANIFEST).read_bytes())
        for name in manifest["files"]:
            write(repo, name, (ROOT / name).read_bytes())
        git("add", ".")
        git("commit", "-qm", "fixture candidate")
        git("tag", "v1.12.0")

        def sync(*arguments):
            return json.loads(run(["python3", "-B", "tools/sdlc/sync.py", *arguments], consumer))

        plan = sync("plan")
        if "approval" not in plan:
            raise RuntimeError("Plan pendiente. Preguntas: " + str([q["key"] for q in
                               plan.get("configuration", {}).get("questions", [])])
                               + ". Conflictos: " + str(plan.get("conflicts", [])))
        assert not plan["conflicts"] and plan["version"] == "v1.12.0"
        sync("apply", "--approve", plan["approval"])
        assert not (consumer / SKILL).exists()
        assert "visor" not in json.loads((consumer / ".sdlc/framework.lock.json").read_bytes())
        sync("ensure")
        assert (consumer / SKILL).is_file()
        # Una segunda entrega ficticia comprueba el aviso tras la migración antigua.
        meta, content = visor_support.read_bundle((repo / visor_support.BUNDLE).read_bytes())
        meta.update(version="v0.2.0", commit="a" * 40)
        write(repo, visor_support.BUNDLE, visor_support.render_bundle(meta, content.decode()))
        git("add", ".")
        git("commit", "-qm", "fixture next bundle")
        git("tag", "v1.13.0")
        plan = sync("plan")
        assert plan["visor_update"]["previous_version"] == "v0.1.0"
        assert plan["visor_update"]["new_version"] == "v0.2.0"
        sync("apply", "--approve", plan["approval"])
        assert (consumer / SKILL).is_file()

        # Tailscale devuelve datos ficticios. La CLI proviene del código oficial fijado.
        fake = root / "tailscale"
        fake.write_text("#!/usr/bin/env python3\nimport json,sys\n"
                        "host='fixture.example.ts.net'\n"
                        "state={'BackendState':'Running','Self':{'DNSName':host+'.'}}\n"
                        "serve={'TCP':{'443':{'HTTPS':True}},'Web':{host+':443':{'Handlers':"
                        "{'/':{'Proxy':'http://127.0.0.1:18781'}}}}}\n"
                        "print(json.dumps(state if sys.argv[1:]==['status','--json'] else serve))\n")
        fake.chmod(0o755)
        env = dict(os.environ, VISOR_TAILSCALE_BIN=str(fake))
        env["PATH"] = str(cli.parent) + os.pathsep + env["PATH"]
        doctor = json.loads(run([str(cli), "integrate", "doctor"], consumer, env))
        assert doctor["contract"] == 1 and doctor["tailscale"] is True
        checked = json.loads(run(["python3", "-B", "tools/sdlc/visor_support.py", "doctor"], consumer, env))
        assert checked == {"compatible": True, "contract": 1, "tailscale_private": True}
        unconfigured = root / "tailscale-unconfigured"
        unconfigured.write_text("#!/usr/bin/env python3\nimport json,sys\n"
                                "print(json.dumps({'BackendState':'Running','Self':"
                                "{'DNSName':'fixture.example.ts.net.'}} if sys.argv[1:]=="
                                "['status','--json'] else {}))\n")
        unconfigured.chmod(0o755)
        for binary in (root / "missing-tailscale", unconfigured):
            failure = subprocess.run([str(cli), "integrate", "doctor"], cwd=consumer,
                                     env=dict(env, VISOR_TAILSCALE_BIN=str(binary)), capture_output=True)
            assert failure.returncode != 0 and "Tailscale" in failure.stdout.decode()
        write(consumer, "visor.scenarios.json", encode({"version": 1, "scenarios": [
            {"id": "example", "description": "Prueba temporal", "adapter": "./adapter.mjs"}]}))
        write(consumer, "adapter.mjs", b"export async function prepare() {}\nexport async function run() {}\n")
        listing = json.loads(run([str(cli), "integrate", "list", "--project", str(consumer)], consumer, env))
        assert [scenario["id"] for scenario in listing["scenarios"]] == ["example"]
        plan = sync("--visor", "disable", "plan")
        sync("--visor", "disable", "apply", "--approve", plan["approval"])
        assert not (consumer / SKILL).exists()
        print(json.dumps({"migration_from": "v1.11.0", "optional_enable_disable": "passed",
                          "official_cli_source": "v0.1.0", "contract": 1, "doctor": "passed",
                          "list": "passed", "tailscale": "simulated", "missing_tailscale": "detected",
                          "missing_serve": "detected", "video_sessions": 0}, indent=2))


if __name__ == "__main__":
    main()
