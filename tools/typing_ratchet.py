"""The shrink-only legacy list for the strict typing profile (wave 7).

The strict profile is ty with every rule at "error" (three rules stay off;
see ``[tool.ty.rules]`` in pyproject.toml) plus ruff's ANN rules. A file
that does not pass it yet is on the legacy list. pyproject.toml holds that
list twice:

- as the ``include`` lists of the ``[[tool.ty.overrides]]`` blocks (one
  block since every ``src`` file left the list), which relax ty for those
  files;
- as ruff ``per-file-ignores`` entries that map each file to ``["ANN"]``.

The list may only shrink. A new file is strict from its first commit, and a
file leaves the list in the same commit that makes it clean.
``tests/tools/test_typing_ratchet.py`` holds the list to that.

Usage (from the repo root)::

    uv run python -m tools.typing_ratchet dirty <paths...>
    uv run python -m tools.typing_ratchet check

``dirty`` prints each of the given files that fails the strict profile.
``check`` prints every stale entry (a listed file that is clean, or gone),
every missing entry (a file that fails the profile but is not listed) and
every file on one list but not the other, and exits 1 if there are any.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

REPO: Path = Path(__file__).resolve().parent.parent
PERMANENT_EXEMPT: tuple[str, ...] = ("src/areas/*/tests/**",)

# One diagnostic line in ty's and ruff's "concise" output: "path:line:col: ..."
_DIAGNOSTIC = re.compile(r"^(?P<path>[^\s:][^:]*):\d+:\d+: ")


def _table(value: object, where: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ValueError("pyproject.toml: %s is not a table" % where)
    return {str(key): item for key, item in value.items()}


def _strings(value: object, where: str) -> list[str]:
    if not isinstance(value, list):
        raise ValueError("pyproject.toml: %s is not a list" % where)
    strings = [str(item) for item in value if isinstance(item, str)]
    if len(strings) != len(value):
        raise ValueError("pyproject.toml: %s holds a non-string" % where)
    return strings


def _tool(pyproject: Path, name: str) -> dict[str, object]:
    with pyproject.open("rb") as fp:
        config = tomllib.load(fp)
    return _table(_table(config.get("tool", {}), "[tool]").get(name, {}), "[tool.%s]" % name)


def legacy_files(pyproject: Path = REPO / "pyproject.toml") -> list[str]:
    """The sorted union of the ty override include lists (repo-relative)."""
    overrides = _tool(pyproject, "ty").get("overrides", [])
    if not isinstance(overrides, list):
        raise ValueError("pyproject.toml: [[tool.ty.overrides]] is not an array of tables")
    files: set[str] = set()
    for index, block in enumerate(overrides):
        where = "[[tool.ty.overrides]] #%d" % (index + 1)
        files.update(_strings(_table(block, where).get("include", []), where + " include"))
    return sorted(files)


def ruff_exempt_files(pyproject: Path = REPO / "pyproject.toml") -> list[str]:
    """The sorted ruff per-file-ignores keys that map to ["ANN"], less PERMANENT_EXEMPT."""
    lint = _table(_tool(pyproject, "ruff").get("lint", {}), "[tool.ruff.lint]")
    ignores = _table(lint.get("per-file-ignores", {}), "[tool.ruff.lint.per-file-ignores]")
    return sorted(key for key, codes in ignores.items() if codes == ["ANN"] and key not in PERMANENT_EXEMPT)


def _toml_value(value: object, where: str) -> str:
    # A JSON string, number, boolean or list of those is also valid TOML.
    if isinstance(value, (str, int, float, bool)):
        return json.dumps(value)
    if isinstance(value, list) and all(isinstance(item, (str, int, float, bool)) for item in value):
        return json.dumps(value)
    raise ValueError("pyproject.toml: cannot copy %s to the strict ty config" % where)


def _strict_ty_config(pyproject: Path) -> str:
    """``[tool.ty]`` as a ty.toml file, without ``overrides``."""
    lines: list[str] = []
    sections: list[tuple[str, dict[str, object]]] = []
    for key, value in _tool(pyproject, "ty").items():
        if key == "overrides":
            continue
        if isinstance(value, dict):
            sections.append((key, _table(value, "[tool.ty.%s]" % key)))
        else:
            lines.append("%s = %s" % (json.dumps(key), _toml_value(value, "tool.ty.%s" % key)))
    for name, table in sections:
        lines.append("[%s]" % json.dumps(name))
        for key, value in table.items():
            lines.append("%s = %s" % (json.dumps(key), _toml_value(value, "tool.ty.%s.%s" % (name, key))))
    return "\n".join(lines) + "\n"


def _executable(name: str) -> str:
    # The venv's own copy first: `uv run` and CI's `uv sync` put it there.
    local = Path(sys.executable).parent / name
    if local.is_file():
        return str(local)
    found = shutil.which(name)
    if found is None:
        raise FileNotFoundError("%s is not installed (uv sync --all-extras)" % name)
    return found


def _repo_relative(path: str) -> str:
    full = Path(path) if Path(path).is_absolute() else REPO / path
    return full.resolve().relative_to(REPO).as_posix()


def _flagged(command: list[str]) -> set[str]:
    """Run a checker from the repo root and return each file it reports."""
    result = subprocess.run(command, cwd=REPO, capture_output=True, text=True, check=False)
    # Both ty and ruff exit 0 when clean, 1 when they report, 2 on a failure.
    if result.returncode not in (0, 1):
        raise RuntimeError("%s failed (exit %d):\n%s" % (command[0], result.returncode, result.stderr))
    flagged: set[str] = set()
    for line in result.stdout.splitlines():
        match = _DIAGNOSTIC.match(line)
        if match is not None:
            flagged.add(_repo_relative(match.group("path")))
    return flagged


def strict_dirty_files(paths: list[str]) -> set[str]:
    """The files among ``paths`` with a diagnostic under the strict profile.

    ty runs with a temporary ``--config-file`` built from ``[tool.ty]``
    without its overrides (a config file replaces pyproject's ty settings),
    and ruff runs ``--isolated`` (no config, so no per-file-ignores) with
    only ANN selected. Inline suppressions still count in both.
    """
    if not paths:
        return set()
    with tempfile.TemporaryDirectory() as scratch:
        config = Path(scratch) / "ty.toml"
        config.write_text(_strict_ty_config(REPO / "pyproject.toml"))
        flagged = _flagged(
            [_executable("ty"), "check", "--config-file", str(config), "--output-format", "concise", *paths]
        )
    flagged |= _flagged(
        [
            _executable("ruff"),
            "check",
            "--isolated",
            "--no-cache",
            "--select",
            "ANN",
            "--output-format",
            "concise",
            *paths,
        ]
    )
    return {path for path in paths if _repo_relative(path) in flagged}


def _candidates() -> list[str]:
    """Every tracked .py file under src and tools that the profile covers."""
    listing = subprocess.run(
        ["git", "ls-files", "--", "src/*.py", "tools/*.py"],
        cwd=REPO,
        capture_output=True,
        text=True,
        check=True,
    )
    return [
        path
        for path in listing.stdout.split()
        if (REPO / path).is_file() and not any(fnmatch.fnmatchcase(path, pattern) for pattern in PERMANENT_EXEMPT)
    ]


def check(pyproject: Path = REPO / "pyproject.toml") -> list[str]:
    """Every problem with the legacy list, one line each (empty when it is right)."""
    listed = legacy_files(pyproject)
    ruff_listed = ruff_exempt_files(pyproject)
    problems = ["only in the ty overrides: %s" % path for path in sorted(set(listed) - set(ruff_listed))]
    problems += ["only in the ruff per-file-ignores: %s" % path for path in sorted(set(ruff_listed) - set(listed))]
    present = [path for path in listed if (REPO / path).is_file()]
    candidates = _candidates()
    dirty = strict_dirty_files(sorted(set(candidates) | set(present)))
    for path in listed:
        if path not in present:
            problems.append("stale (no such file): %s" % path)
        elif path not in dirty:
            problems.append("stale (clean, remove it): %s" % path)
    problems += ["missing (fails the strict profile): %s" % path for path in sorted(dirty - set(listed))]
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m tools.typing_ratchet", description="The shrink-only legacy list for strict typing."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    dirty = commands.add_parser("dirty", help="print each given file that fails the strict profile")
    dirty.add_argument("paths", nargs="*", help="repo-relative .py files")
    commands.add_parser("check", help="print stale or missing legacy-list entries; exit 1 if any")
    args = parser.parse_args(argv)
    if args.command == "dirty":
        for path in sorted(strict_dirty_files([str(path) for path in args.paths])):
            print(path)
        return 0
    problems = check()
    for problem in problems:
        print(problem)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
