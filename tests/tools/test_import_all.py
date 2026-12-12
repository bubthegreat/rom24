"""Wave 7, Task 1: every module imports in a fresh interpreter.

Typing work adds imports for annotations. An import added outside
``if TYPE_CHECKING:`` can close an import cycle, and then the server, or
one pack, fails to import. A cycle shows only when a module in it is the
first one imported, so each engine module (``src/rom24``) gets its own
fresh interpreter here. The pack modules load through the real pack
loader (``rom24.packs.load_pack_code``) in one fresh interpreter, and every
``tools`` module imports in one more.

The child processes never write into the repo. ``rom24/__init__.py`` and
``settings.py`` make directories at import time, so HOME and every
PYROM_* data directory point into the test's ``tmp_path``. The Discord
webhook is unset, so nothing is reported, and stdin is empty, so
``rom24.shell`` (a script that boots the world and opens a console at
import) returns at once.

Known failures (found by this test in wave 7, Task 1): engine import
cycles that break only when a module in them is the first one imported.
The server never hits them, because it imports ``rom24.comm`` first
(pyom). Each one is listed with its reason. The lists are exact: a fixed
cycle fails the test until its entries are removed. Task 1 found four.
Task 11 fixed the prog_context one (prog_context imports handler_game
inside Ctx.act). It also took interp out of the living one (interp
imports living inside cmd_type.__init__), so api, interp,
uait.legacy_loads and the four pack files that came in through interp
now import first.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
SRC = REPO / "src"
ENGINE = SRC / "rom24"
PACKS = SRC / "packs"
TOOLS = REPO / "tools"
STOCK_SRC = Path(os.environ.get("ROM_STOCK_SRC", REPO / ".superpowers" / "ref" / "rom24b6" / "src"))

_LIVING = (
    "cycle living -> handler_game -> handler_ch -> handler_item -> object_creator -> handler_npc,"
    " which subclasses living.Living before it exists (handler_npc.py)"
)
_ENVIRONMENT = (
    "cycle environment -> handler_game -> handler_ch -> handler_item -> object_creator -> handler_room,"
    " which subclasses environment.Environment before it exists (handler_room.py)"
)
_AFFECTS = (
    "cycle affects -> handler_game -> handler_ch -> handler_item -> object_creator -> handler_npc -> living,"
    " which subclasses affects.Affects before it exists (living.py)"
)

# What each cycle's traceback shows: the file whose class statement raises
# (its last frame), and the module and class its AttributeError names. A
# listed module that fails for any other reason fails the test, so a new
# fault there is not hidden behind its entry.
CYCLE_ERRORS = {
    _LIVING: ("handler_npc.py", "rom24.living", "Living"),
    _ENVIRONMENT: ("handler_room.py", "rom24.environment", "Environment"),
    _AFFECTS: ("living.py", "rom24.affects", "Affects"),
}

EXPECTED_ENGINE_FAILURES = {
    "rom24.affects": _AFFECTS,
    "rom24.environment": _ENVIRONMENT,
    "rom24.handler_item": _ENVIRONMENT,
    "rom24.living": _LIVING,
    "rom24.world_classes": _ENVIRONMENT,
}

# The loader imports pack files in sorted order. The first engine import
# in a fresh interpreter comes from the first pack files, so they could hit
# the engine cycles above. None does today: do_advance (the first) imports
# update, then db, then area_loader_json, which imports the engine in a
# working order.
EXPECTED_PACK_FAILURES: dict[str, str] = {}

# These read the stock C source at import. The tree is git-ignored, so a
# clean checkout (CI) does not have it: skip them there, as
# tests/test_function_inventory.py does.
NEEDS_STOCK_SOURCE = {
    "tools.stock_audit.audit_tables",
    "tools.stock_audit.function_inventory",
    "tools.stock_audit.gen_test_data",
}

# The pack loader swallows a file that raises on import (boundary.guard
# logs it at ERROR and moves on), so the child tracks each file itself and
# counts every ERROR record under the "rom24" logger. It prints one JSON
# line last.
_LOAD_PACKS = """
import json
import logging
import os
import sys

from rom24 import packs, registry, settings

errors = []


class _Errors(logging.Handler):
    def emit(self, record):
        errors.append(record.getMessage())


logging.getLogger("rom24").addHandler(_Errors(logging.ERROR))
loaded = []
failed = []
_real_load = registry.load


def _tracking_load(path, source):
    where = os.path.relpath(path, settings.PACKS_DIR)
    try:
        _real_load(path, source)
    except Exception:
        failed.append(where)
        raise
    loaded.append(where)


registry.load = _tracking_load
packs.load_pack_code()
print(json.dumps({"loaded": loaded, "failed": failed, "errors": errors}))
"""

_IMPORT_EACH = """
import importlib
import json
import sys
import traceback

sys.path.insert(0, sys.argv[1])
failed = []
for name in sys.argv[2:]:
    try:
        importlib.import_module(name)
    except (Exception, SystemExit):
        failed.append(name)
        print("FAILED %s\\n%s" % (name, traceback.format_exc()), file=sys.stderr)
print(json.dumps(failed))
"""


def _child_env(tmp_path: Path) -> dict[str, str]:
    env = dict(os.environ)
    env.pop("PYROM_DISCORD_WEBHOOK", None)
    env["HOME"] = str(tmp_path / "home")
    env["PYROM_WORLD_DIR"] = str(tmp_path / "world")
    env["PYROM_PLAYER_DIR"] = str(tmp_path / "players")
    env["PYROM_SYSTEM_DIR"] = str(tmp_path / "system")
    env["PYROM_DOC_DIR"] = str(tmp_path / "docs")
    env["PYROM_AREA_DIR"] = str(tmp_path / "area")
    env["PYROM_AREAS_DIR"] = str(SRC / "areas")
    env["PYROM_PACKS_DIR"] = str(PACKS)
    env["ROM_STOCK_SRC"] = str(STOCK_SRC)
    return env


def _module_name(path: Path, root: Path) -> str:
    parts = list(path.relative_to(root).with_suffix("").parts)
    if parts[-1] == "__init__":
        parts.pop()
    return ".".join(parts)


def _modules(directory: Path, root: Path) -> list[str]:
    return sorted(
        _module_name(path, root) for path in directory.rglob("*.py") if "tests" not in path.relative_to(directory).parts
    )


def _run(args: list[str], tmp_path: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args],
        cwd=tmp_path,
        env=_child_env(tmp_path),
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        timeout=300,
    )


def _names_its_cycle(reason: str, stderr: str) -> bool:
    """Whether a failed import's traceback is the cycle ``reason`` names."""
    where, module, name = CYCLE_ERRORS[reason]
    lines = stderr.strip().splitlines()
    frames = [line.strip() for line in lines if line.strip().startswith('File "')]
    if not lines or not frames:
        return False
    # Python 3.13 and later add " from '<path>'" after the module's name.
    error = "AttributeError: partially initialized module '%s' " % module
    return (
        frames[-1].split('"')[1].endswith("/" + where)
        and lines[-1].startswith(error)
        and lines[-1].endswith(" has no attribute '%s' (most likely due to a circular import)" % name)
    )


def test_the_cycle_check_refuses_another_error():
    cycle = (
        "Traceback (most recent call last):\n"
        '  File "/x/src/rom24/handler_npc.py", line 34, in <module>\n'
        "    class Npc(living.Living):\n"
        "AttributeError: partially initialized module 'rom24.living' from '/x/src/rom24/living.py' has no"
        " attribute 'Living' (most likely due to a circular import)\n"
    )
    assert _names_its_cycle(_LIVING, cycle)
    assert not _names_its_cycle(_ENVIRONMENT, cycle)
    other = cycle.replace("handler_npc.py", "handler_ch.py")
    assert not _names_its_cycle(_LIVING, other)
    new_fault = (
        "Traceback (most recent call last):\n"
        '  File "/x/src/rom24/handler_npc.py", line 12, in <module>\n'
        "NameError: name 'x' is not defined\n"
    )
    assert not _names_its_cycle(_LIVING, new_fault)


def test_every_engine_module_imports_first(tmp_path):
    modules = _modules(ENGINE, SRC)
    assert "rom24.comm" in modules and "rom24.miniboa" in modules

    def import_alone(name: str) -> tuple[str, int, str]:
        result = _run(["-c", "import %s" % name], tmp_path)
        return name, result.returncode, result.stderr[-2000:]

    with ThreadPoolExecutor(max_workers=os.cpu_count() or 1) as pool:
        results = list(pool.map(import_alone, modules))

    unexpected = [
        "%s (exit %d):\n%s" % row for row in results if row[1] != 0 and row[0] not in EXPECTED_ENGINE_FAILURES
    ]
    assert unexpected == []
    wrong_reason = [
        "%s: expected %s\n%s" % (name, EXPECTED_ENGINE_FAILURES[name], stderr)
        for name, code, stderr in results
        if code != 0 and name in EXPECTED_ENGINE_FAILURES and not _names_its_cycle(EXPECTED_ENGINE_FAILURES[name], stderr)
    ]
    assert wrong_reason == []
    now_pass = sorted(name for name, code, _ in results if code == 0 and name in EXPECTED_ENGINE_FAILURES)
    assert now_pass == [], "these import now: remove them from EXPECTED_ENGINE_FAILURES"


def _with_what_it_needs(name: str) -> set[str]:
    needs = json.loads((PACKS / name / "pack.json").read_text()).get("depends", [])
    return {name}.union(*(_with_what_it_needs(other) for other in needs))


@pytest.mark.parametrize("pack", sorted(manifest.parent.name for manifest in PACKS.glob("*/pack.json")))
def test_every_pack_module_loads(tmp_path, monkeypatch, pack):
    """Each pack in a game that runs it, with the packs that it needs."""
    monkeypatch.setenv("PYROM_PACKS", pack)
    expected = []
    for name in _with_what_it_needs(pack):
        for code_dir in json.loads((PACKS / name / "pack.json").read_text()).get("code_dirs", []):
            expected += [
                path.relative_to(PACKS).as_posix()
                for path in (PACKS / name / code_dir).glob("*.py")
                if not path.name.startswith("_")
            ]
    assert len(expected) > 0

    result = _run(["-c", _LOAD_PACKS], tmp_path)

    assert result.returncode == 0, result.stderr[-4000:]
    report = json.loads(result.stdout.splitlines()[-1])
    assert sorted(report["failed"]) == sorted(EXPECTED_PACK_FAILURES), result.stderr[-4000:]
    assert sorted(report["loaded"] + report["failed"]) == sorted(expected)
    # One logged error per failed file (boundary.guard), and nothing else.
    assert len(report["errors"]) == len(report["failed"]), report["errors"]


def test_every_tools_module_imports(tmp_path):
    modules = _modules(TOOLS, REPO)
    assert "tools.difftest.scenario" in modules and "tools.typing_ratchet" in modules
    if not (STOCK_SRC / "merc.h").is_file():
        modules = [name for name in modules if name not in NEEDS_STOCK_SOURCE]

    result = _run(["-c", _IMPORT_EACH, str(REPO), *modules], tmp_path)

    assert result.returncode == 0, result.stderr[-4000:]
    assert json.loads(result.stdout.splitlines()[-1]) == [], result.stderr[-4000:]
