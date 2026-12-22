"""Versiones estables derivadas de referencias Git."""

import re

VERSION = re.compile(r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\Z")


def parse(tag):
    match = VERSION.fullmatch(tag)
    return tuple(map(int, match.groups())) if match else None


def latest(tags):
    versions = [(parse(tag), tag) for tag in tags if parse(tag) is not None]
    return max(versions)[1] if versions else None


def propose(current, kind):
    major, minor, patch = parse(current) if current else (0, 0, 0)
    if kind == "major":
        major, minor, patch = major + 1, 0, 0
    elif kind == "minor":
        minor, patch = minor + 1, 0
    elif kind == "patch":
        patch += 1
    else:
        raise ValueError("Indica la clasificación major, minor o patch.")
    return f"v{major}.{minor}.{patch}"


def validate(version, current, local_tags, remote_tags):
    value = parse(version)
    if value is None or (current and value <= parse(current)):
        raise ValueError("La versión debe ser estable, válida y superior a la publicada.")
    if version in local_tags or version in remote_tags:
        raise ValueError("El tag ya existe localmente o en el remoto.")
    return version


def classify(messages):
    """Clasifica mensajes convencionales inequívocos. Solicita decisión en otros casos."""
    kinds = []
    for message in messages:
        title = message.splitlines()[0] if message.splitlines() else ""
        if re.search(r"(?m)^BREAKING[ -]CHANGE:", message) or re.match(r"^[a-z]+(?:\([^)]*\))?!:", title):
            kinds.append("major")
        elif re.match(r"^feat(?:\([^)]*\))?:", title):
            kinds.append("minor")
        elif re.match(r"^fix(?:\([^)]*\))?:", title):
            kinds.append("patch")
        else:
            return None
    return next((kind for kind in ("major", "minor", "patch") if kind in kinds), None)
