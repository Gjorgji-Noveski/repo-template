"""Warn (never block) when dependencies change without a new ADR in the same commit."""

import subprocess
import tomllib


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], capture_output=True, text=True, check=False
    ).stdout


def deps(toml_text: str) -> set[str]:
    try:
        return set(tomllib.loads(toml_text).get("project", {}).get("dependencies", []))
    except tomllib.TOMLDecodeError:
        return set()


before = deps(git("show", "HEAD:pyproject.toml"))
after = deps(git("show", ":pyproject.toml"))
added = git("diff", "--cached", "--name-only", "--diff-filter=A").split()
new_adr = any(f.startswith("adr/") for f in added)

if before != after and not new_adr:
    print(f"Dependencies changed: +{sorted(after - before)} -{sorted(before - after)}")
    print(
        "If this is a technology decision, add an ADR in adr/ (or ask your coding assistant: 'write an ADR')."
    )
