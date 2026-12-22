"""Adaptador GitHub. Las credenciales permanecen en gh y Git."""

import json
import re
import subprocess
from urllib.parse import urlparse


class GitHub:
    def __init__(self, run=None):
        self.run = run or subprocess.run

    def api(self, path, missing_ok=False):
        result = self.run(["gh", "api", "--hostname", "github.com", path],
                          capture_output=True, text=True)
        if result.returncode:
            if missing_ok and re.search(r"\bHTTP 404\b", result.stderr):
                return None
            raise RuntimeError("GitHub rechazó la consulta. Comprueba autenticación y permisos de gh.")
        try:
            return json.loads(result.stdout)
        except ValueError as exc:
            raise RuntimeError("Respuesta GitHub inválida.") from exc

    def authenticate(self):
        """Inicia sesión solo tras la decisión explícita de publicar."""
        status = self.run(["gh", "auth", "status", "--hostname", "github.com"],
                          capture_output=True, text=True)
        if status.returncode == 0:
            return {"authentication": "verified"}
        login = self.run(["gh", "auth", "login", "--hostname", "github.com", "--web",
                          "--git-protocol", "https"])
        if login.returncode:
            raise RuntimeError("Inicio de sesión cancelado o fallido. El proyecto permanece local.")
        status = self.run(["gh", "auth", "status", "--hostname", "github.com"],
                          capture_output=True, text=True)
        if status.returncode:
            raise RuntimeError("No se pudo verificar la sesión. El proyecto permanece local.")
        return {"authentication": "verified"}

    def owner(self):
        login = self.api("user").get("login")
        if not isinstance(login, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", login):
            raise RuntimeError("No se pudo identificar la cuenta GitHub.")
        return login

    def inspect(self, owner, name):
        data = self.api(f"repos/{owner}/{name}", missing_ok=True)
        if data is None:
            return None
        if not isinstance(data, dict) or data.get("full_name", "").lower() != f"{owner}/{name}".lower():
            raise RuntimeError("La identidad del repositorio GitHub no coincide.")
        if data.get("private") is not True:
            raise RuntimeError("El repositorio existente no es privado.")
        return {"full_name": data["full_name"], "private": True}

    def url(self, owner, name):
        return f"https://github.com/{owner}/{name}.git"

    def create(self, owner, name):
        result = self.run(["gh", "repo", "create", f"{owner}/{name}", "--private"],
                          capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError("Falló la creación en GitHub. Inspecciona el resultado antes de repetir.")

    def accepts_url(self, url, owner, name):
        if url.startswith("git@github.com:"):
            path = url[len("git@github.com:"):]
        else:
            parsed = urlparse(url)
            if (parsed.scheme not in {"https", "ssh"} or parsed.hostname != "github.com"
                    or parsed.password or parsed.query or parsed.fragment or parsed.port
                    or (parsed.scheme == "https" and parsed.username)
                    or (parsed.scheme == "ssh" and parsed.username != "git")):
                return False
            path = parsed.path.lstrip("/")
        if path.endswith(".git"):
            path = path[:-4]
        return path.lower() == f"{owner}/{name}".lower()
