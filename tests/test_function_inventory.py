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

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL = os.path.join(REPO, "tools", "stock_audit", "function_inventory.py")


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
