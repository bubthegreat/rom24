"""Task 5: the stock function inventory tool.

tools/stock_audit/function_inventory.py parses every stock ROM 2.4b6 .c file
for function definitions and maps each one to where the port implements it
(a command via interp.cmd_table, a spell via const.skill_table[...].spell_fun,
a spec via special.spec_table, or an engine helper found by an AST scan of
src/rom24 and src/packs). This test runs it on act_enter.c, which stock
defines in exactly two functions (act_enter.c:42 get_random_room, act_enter.c:64
do_enter), and checks both resolve to where the port actually put them:
get_random_room is an engine helper living in src/rom24/handler_room.py;
do_enter is the command "enter"/"go", registered into interp.cmd_table and
implemented in src/packs/core/commands/do_enter.py.
"""

import os
import subprocess
import sys

import pytest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(REPO, "tools", "stock_audit", "function_inventory.py")
# The tool reads stock C from here (tools/stock_audit/audit_tables.py STOCK;
# ROM_STOCK_SRC overrides it). The tree is git-ignored, so a clean checkout
# has none, and every test here needs it (wave 4 final review Minor 5).
STOCK_SRC = os.environ.get(
    "ROM_STOCK_SRC", os.path.join(REPO, ".superpowers", "ref", "rom24b6", "src")
)
pytestmark = pytest.mark.skipif(
    not os.path.isfile(os.path.join(STOCK_SRC, "merc.h")),
    reason="needs the git-ignored stock C source: %s is missing"
    " (ROM_STOCK_SRC overrides the path)" % os.path.join(STOCK_SRC, "merc.h"),
)


def run_tool(*args):
    result = subprocess.run(
        [sys.executable, TOOL, *args],
        cwd=REPO,
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout


def _rows(out):
    rows = {}
    for line in out.strip().splitlines():
        if not line.strip() or "\t" not in line:
            continue
        fields = line.split("\t")
        if len(fields) != 5:
            continue
        rows[fields[2]] = fields
    return rows


def test_act_enter_functions_resolve_to_their_port_locations():
    out = run_tool("--module", "act_enter.c")
    rows = _rows(out)

    assert "get_random_room" in rows, out
    stock_file, stock_line, function, port_location, kind = rows["get_random_room"]
    assert stock_file == "act_enter.c"
    assert port_location.startswith("src/rom24/handler_room.py:"), port_location
    assert kind == "engine"

    assert "do_enter" in rows, out
    stock_file, stock_line, function, port_location, kind = rows["do_enter"]
    assert stock_file == "act_enter.c"
    assert port_location.startswith("src/packs/core/commands/do_enter.py:"), port_location
    assert kind == "command"


def test_module_filter_only_returns_that_files_rows():
    out = run_tool("--module", "act_enter.c")
    rows = _rows(out)
    assert all(r[0] == "act_enter.c" for r in rows.values())
    assert set(rows) == {"get_random_room", "do_enter"}


def test_md_flag_emits_a_markdown_table():
    out = run_tool("--module", "act_enter.c", "--md")
    assert "|" in out
    assert "do_enter" in out


def test_ambiguous_wrapper_never_wins_silently():
    """fight.c's damage, multi_hit, is_safe, check_killer all collide in the
    AST with api.py's BaseCtx pass-through methods of the same name (and
    damage also collides with prog_context.py's Ctx.damage). api.py sorts
    before fight.py alphabetically, so a naive "first AST hit wins" pick
    would silently resolve every one of them to the wrapper, not the real
    body. Fix round 1: those wrapper classes are pruned from the AST index,
    so each of these resolves cleanly to fight.py -- or, if some other real
    ambiguity remains, is reported AMBIGUOUS with fight.py among the
    candidates. Either way it must never be src/rom24/api.py alone.
    """
    out = run_tool("--module", "fight.c")
    rows = _rows(out)
    for name in ("damage", "multi_hit", "is_safe", "check_killer"):
        assert name in rows, out
        port_location = rows[name][3]
        assert port_location != "src/rom24/api.py", (name, port_location)
        assert not port_location.startswith("src/rom24/api.py:"), (name, port_location)
        if port_location.startswith("AMBIGUOUS"):
            assert "src/rom24/fight.py" in port_location, (name, port_location)
        else:
            assert port_location.startswith("src/rom24/fight.py:"), (name, port_location)


def test_two_real_implementations_reported_ambiguous():
    """act_info.c's check_blind (a real stock function, act_info.c:522) has
    two genuine, unrelated port implementations -- state_checks.check_blind
    and living.Living.check_blind -- neither a ctx-sugar wrapper. The tool
    must report this honestly as AMBIGUOUS with both candidates, not guess.
    """
    out = run_tool("--module", "act_info.c")
    rows = _rows(out)
    assert "check_blind" in rows, out
    port_location = rows["check_blind"][3]
    assert port_location.startswith("AMBIGUOUS:"), port_location
    assert "src/rom24/state_checks.py" in port_location
    assert "src/rom24/living.py" in port_location


def test_unknown_module_fails_loudly():
    result = subprocess.run(
        [sys.executable, TOOL, "--module", "no_such_file.c"],
        cwd=REPO,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode != 0
    assert result.stdout.strip() == ""
    assert "no_such_file.c" in result.stderr
    assert "act_enter.c" in result.stderr  # a real file, named as available


_STUB_PROBE = """
import ast, importlib.util, json, sys
spec = importlib.util.spec_from_file_location("function_inventory", sys.argv[1])
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)
tree = ast.parse(
    "from typing import TYPE_CHECKING\\n"
    "import typing\\n"
    "class Living:\\n"
    "    if TYPE_CHECKING:\\n"
    "        def do_enter(self, argument: str) -> None: ...\\n"
    "    else:\\n"
    "        def runtime_only(self): pass\\n"
    "    if typing.TYPE_CHECKING:\\n"
    "        def do_exits(self, argument: str) -> None: ...\\n"
    "    def real(self): pass\\n"
)
index = {}
tool._collect_defs(tree, "x.py", set(), False, index)
print(json.dumps(sorted(index)))
"""


def test_a_type_checking_stub_is_not_a_definition():
    """Wave 7 Task 15: living.py declares the commands the engine calls on a
    character (``def do_enter(self, argument: str) -> None: ...``) inside
    ``if TYPE_CHECKING:``, for the type checker only. Such a stub has no
    body that runs, so the AST index must not count it; otherwise each of
    those commands reads AMBIGUOUS. A def in the else branch still counts.
    The probe runs in a child process from the repo root, as run_tool does:
    loading the tool reads the stock source and the port's tables."""
    result = subprocess.run(
        [sys.executable, "-c", _STUB_PROBE, TOOL],
        cwd=REPO,
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip().splitlines()[-1] == '["real", "runtime_only"]'


def test_a_channels_row_is_its_command():
    """rom24.api.channel makes do_gossip and the rest from one row each."""
    rows = _rows(run_tool("--module", "act_comm.c"))
    for name in ("gossip", "music", "quote", "grats"):
        assert rows["do_" + name][3].startswith("src/packs/core/commands/channels.py:"), rows["do_" + name]
