"""Print stock ROM 2.4b6's tables as Python literals.

Run from the repo root:

    uv run python tools/stock_audit/gen_test_data.py

The output is the `# fmt: off` data block of
tests/gameplay/test_stock_tables.py, pasted verbatim. The stock source is
git-ignored, so the test carries the rows as literals instead of parsing C.

Constants in the rows stay as their stock C names (POS_DEAD, L4, TAR_IGNORE,
...), so each row reads like its line in the C table. STOCK_CONSTANTS gives
their stock values, evaluated from the #defines in merc.h, interp.h and
interp.c, so the test does not take them from the port's merc.
"""

from __future__ import annotations

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_tables as audit  # noqa: E402

CONSTANT_NAMES = re.compile(r"^(POS_|TAR_|LOG_)\w+$|^(MAX_LEVEL|LEVEL_HERO|LEVEL_IMMORTAL|ML|L[1-8]|IM|HE)$")


def raw(expr: audit.Init) -> object:
    """An initializer as its C spelling: a number, or a constant's name."""
    if isinstance(expr, (int, str)):
        return expr
    if len(expr) == 1:
        return expr[0][1]
    return "".join(str(v) for _, v in expr)


def constants() -> None:
    """Print STOCK_CONSTANTS: the stock values of the position, target, log and level constants."""
    print("STOCK_CONSTANTS = {")
    for name, value in sorted(audit.STOCK_DEFINES.items(), key=lambda kv: (kv[0].split("_")[0], kv[1], kv[0])):
        if CONSTANT_NAMES.match(name):
            print("    %r: %r," % (name, value))
    print("}")


def skills() -> None:
    """Print STOCK_SKILLS: a tuple for each skill row of stock's const.c skill_table."""
    rows, _ = audit.parse_init(
        audit.tokenize(audit.table_body(audit.read_c("const.c"), r"skill_table\s*\[MAX_SKILL\]"))
    )
    print("STOCK_SKILLS = (")
    for r in rows:
        r = r + [""] * (13 - len(r))
        fun = raw(r[3])
        if fun in (0, "NULL"):
            fun = "NULL"  # stock NULL: neither a spell nor spell_null
        elif fun == "spell_null":
            fun = None  # the port's spell_null is None
        print(
            "    (%r, %r, %r, %r, %r, %r, %r, %r, %r, %r, %r, %r),"
            % (
                r[0],
                tuple(raw(x) for x in r[1]),
                tuple(raw(x) for x in r[2]),
                fun,
                raw(r[4]),
                raw(r[5]),
                raw(r[7]),
                raw(r[8]),
                raw(r[9]),
                r[10] or "",
                r[11] or "",
                r[12] or "",
            )
        )
    print(")")


def groups() -> None:
    """Print STOCK_GROUPS: each stock skill group with its rating for each class and its spells."""
    print("STOCK_GROUPS = (")
    for g in audit.stock_groups():
        print("    (%r, %r, %r)," % (g["name"], tuple(g["rating"][c] for c in audit.CLASSES), tuple(g["spells"])))
    print(")")


def cmds() -> None:
    """Print STOCK_COMMANDS: each stock cmd_table row of interp.c."""
    rows, _ = audit.parse_init(audit.tokenize(audit.table_body(audit.read_c("interp.c"), r"cmd_table\s*\[\]")))
    print("STOCK_COMMANDS = (")
    for r in rows:
        if r[0] != "":
            print("    (%r, %r, %r, %r, %r, %r)," % (r[0], raw(r[1]), raw(r[2]), raw(r[3]), raw(r[4]), raw(r[5])))
    print(")")


def specs() -> None:
    """Print STOCK_SPECS: the names of stock's spec functions."""
    print("STOCK_SPECS = (")
    for s in audit.stock_specs():
        print("    %r," % s["name"])
    print(")")


def wrappers() -> None:
    """Print STOCK_WRAPPERS: for each stock command function in use, the function it wraps and its argument."""
    used = {c["do_fun"] for c in audit.stock_cmds()}
    print("STOCK_WRAPPERS = {")
    for fun, (target, arg) in sorted(audit.stock_wrappers().items()):
        if fun in used:
            print("    %r: (%r, %r)," % (fun, target, arg))
    print("}")


if __name__ == "__main__":
    constants()
    print()
    skills()
    print()
    groups()
    print()
    cmds()
    print()
    specs()
    print()
    wrappers()
