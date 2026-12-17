"""Stock function inventory: every stock ROM 2.4b6 function, and where (if
anywhere) the port implements it.

Run from the repo root:

    uv run python tools/stock_audit/function_inventory.py [--md] [--module act_obj.c]

For every function *definition* (not prototype) in the stock .c files under
.superpowers/ref/rom24b6/src (ROM_STOCK_SRC overrides the path), prints one
row:

    stock_file, stock_line, function, port_location, kind

``port_location`` is ``path:line`` relative to the repo root, ``MISSING``, or
``AMBIGUOUS: path1:line1, path2:line2, ...`` when the name matches more than
one real port definition -- this tool never silently picks a winner; the
audit tasks (6-18) read the candidates and decide. ``kind`` is one of
``command`` / ``spell`` / ``spec`` / ``engine``.

Without ``--md``, each row is five tab-separated fields, one per line (easy
to filter/parse). With ``--md``, rows are a Markdown table, grouped under one
heading per stock file, preceded by a per-file summary (function count,
MISSING count, AMBIGUOUS count) and each file's MISSING and AMBIGUOUS lists
-- this is the form written to
docs/superpowers/audits/2026-10-09-function-inventory.md. An unrecognized
``--module`` exits non-zero with the available files listed on stderr,
rather than silently printing an empty, falsely-zero report.

Method (see the task brief):
- A definition is a return type and a name at column 0, followed by ``(``,
  with the opening ``{`` at column 0 on a later line. Everything else --
  prototypes (``args(...)`` or otherwise, always closed by ``;``), and table
  initializers (no ``(`` on the header line) -- is skipped.
- A stock ``do_X`` is mapped by finding which stock cmd_table command(s) it
  serves (tools/stock_audit/audit_tables.stock_cmds), then reading the
  PORT's interp.cmd_table entry for that same command name after booting the
  port the way the game does (packs.load_pack_code + read_tables). The
  port's do_fun for a command is a ctx-shim closure (api._command_shim /
  api.spell), so inspect on it resolves to api.py, not the real file -- we
  take the shim's __name__ instead (it is copied from the wrapped function)
  and resolve THAT name with the engine AST scan. This also covers stock-to
  -port renames the port already documents (e.g. flags.c's do_flag is
  implemented by the port's do_flags).
- A stock ``spell_X`` / ``spec_X`` is mapped the same way, through
  const.skill_table[...].spell_fun / special.spec_table.
- Everything else is looked up directly by name in the same AST index
  (every ``def`` across src/rom24 and src/packs, however nested; a row
  ``api.channel("gossip", ...)`` counts as do_gossip).
- A name that resolves to a live port function, or that matches the AST
  index directly, but isn't found in either, is reported MISSING -- honestly,
  not fuzzy-matched. The audit tasks (6-18) resolve those by reading code.
- A name with more than one AST hit is reported AMBIGUOUS, with every
  candidate, rather than silently picking one (see WRAPPER_CLASSES below for
  the one case this deliberately prunes first: ctx-sugar methods that just
  forward to the real function under the same name, e.g. api.py's
  BaseCtx.damage calling fight.damage -- without pruning those, "damage"
  would resolve to api.py, which sorts before fight.py, every time).
"""

from __future__ import annotations

import argparse
import ast
import os
import re
import sys
from typing import TYPE_CHECKING, cast

if TYPE_CHECKING:
    from collections.abc import Collection, Iterable, Sequence
    from types import ModuleType

    type Index = dict[str, list[tuple[str, int]]]
    type StockMaps = tuple[dict[str, list[str]], dict[str, list[str]], dict[str, list[str]]]
    type Port = tuple[ModuleType, ModuleType, ModuleType]
    type Row = tuple[str, int, str, str, str]

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_tables as at  # noqa: E402

REPO = at.REPO
STOCK = at.STOCK


# --- Comment stripping that keeps line numbers intact ---------------------


def strip_comments_keep_lines(text: str) -> str:
    """The C text with comments blanked out to spaces, so line numbers and offsets stay the same."""
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        two = text[i : i + 2]
        if two == "/*":
            end = text.find("*/", i + 2)
            if end == -1:
                end = n - 2
            chunk = text[i : end + 2]
            out.append(re.sub(r"[^\n]", " ", chunk))
            i = end + 2
        elif two == "//":
            end = text.find("\n", i)
            if end == -1:
                end = n
            out.append(" " * (end - i))
            i = end
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


# --- Stock function-definition scanner -------------------------------------

_NAME_BEFORE_PAREN = re.compile(r"(\w+)\s*$")


def find_definitions(text: str) -> list[tuple[str, int]]:
    """Return [(name, line_no)] for each real function definition at column
    0 (1-based line numbers). See the module docstring for the rule."""
    lines = text.split("\n")
    n = len(lines)
    out: list[tuple[str, int]] = []
    i = 0
    while i < n:
        line = lines[i]
        if line and (line[0].isalpha() or line[0] == "_") and "(" in line:
            paren_col = line.index("(")
            m = _NAME_BEFORE_PAREN.search(line[:paren_col])
            if not m:
                i += 1
                continue
            name = m.group(1)

            # Balance parens from paren_col, possibly across later lines.
            depth, j, closed = 0, i, None
            while j < n and closed is None:
                cur = lines[j]
                p = paren_col if j == i else 0
                while p < len(cur):
                    c = cur[p]
                    if c == "(":
                        depth += 1
                    elif c == ")":
                        depth -= 1
                        if depth == 0:
                            closed = (j, p)
                            break
                    p += 1
                j += 1
            if closed is None:
                i += 1
                continue

            cj, ck = closed
            tail = lines[cj][ck + 1 :]
            recorded = False
            if tail.strip() == "":
                k = cj + 1
                while k < n and lines[k].strip() == "":
                    k += 1
                if k < n and lines[k][:1] == "{":
                    out.append((name, i + 1))
                    i = k + 1
                    recorded = True
            if not recorded:
                i = cj + 1
            continue
        i += 1
    return out


def stock_files() -> list[str]:
    """The stock .c files, sorted."""
    return sorted(f for f in os.listdir(STOCK) if f.endswith(".c"))


def stock_definitions(fname: str) -> list[tuple[str, int]]:
    """The functions defined in a stock .c file, as (name, line)."""
    with open(os.path.join(STOCK, fname), encoding="latin-1") as fp:
        text = fp.read()
    return find_definitions(strip_comments_keep_lines(text))


# --- Port: an AST index of every `def NAME` under src/rom24 and src/packs --

PORT_ROOTS = ("src/rom24", "src/packs")

# Delegation-wrapper classes: every method here just forwards to the real
# engine implementation under the same name (BaseCtx.damage calls
# fight.damage; Ctx.damage calls fight.damage through a different path).
# Their methods are excluded from the AST index -- otherwise a stock C
# function name like "damage" would have two AST hits, and whichever path
# sorts first alphabetically ("src/rom24/api.py" before "src/rom24/fight.py")
# would silently win, pointing every caller at the wrapper instead of the
# real body. A genuine ambiguity (two REAL implementations, e.g. act_info.c's
# check_blind matching both state_checks.check_blind and living.check_blind)
# is not something this tool guesses past -- see classify_and_resolve.
WRAPPER_CLASSES = {
    "src/rom24/api.py": {"BaseCtx"},
    "src/rom24/prog_context.py": {"Ctx"},
}


def _is_type_checking(test: ast.expr) -> bool:
    """True for the test of an ``if TYPE_CHECKING:`` (or typing.TYPE_CHECKING)."""
    if isinstance(test, ast.Name):
        return test.id == "TYPE_CHECKING"
    return isinstance(test, ast.Attribute) and test.attr == "TYPE_CHECKING"


def _channel(node: ast.AST) -> str | None:
    """The name in a row `api.channel("gossip", ...)`: it makes do_gossip."""
    if not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Call)):
        return None
    call = node.value
    if ast.unparse(call.func) != "api.channel" or not call.args or not isinstance(call.args[0], ast.Constant):
        return None
    return str(call.args[0].value)


def _collect_defs(node: ast.AST, rel: str, exclude_classes: Collection[str], excluded: bool, index: Index) -> None:
    for child in ast.iter_child_nodes(node):
        if isinstance(child, ast.If) and _is_type_checking(child.test):
            # A def under `if TYPE_CHECKING:` is a stub for the type checker
            # (living.py declares the commands interp puts on Living); it
            # never runs, so it is no definition. The else branch does run.
            _collect_defs(ast.Module(body=child.orelse, type_ignores=[]), rel, exclude_classes, excluded, index)
            continue
        if isinstance(child, ast.ClassDef):
            _collect_defs(child, rel, exclude_classes, excluded or child.name in exclude_classes, index)
        elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if not excluded:
                index.setdefault(child.name, []).append((rel, child.lineno))
            _collect_defs(child, rel, exclude_classes, excluded, index)
        else:
            channel = _channel(child)
            if channel:
                index.setdefault("do_" + channel, []).append(
                    (rel, cast("ast.Expr", child).lineno)
                )  # Expr: _channel gave a name
            _collect_defs(child, rel, exclude_classes, excluded, index)


def build_ast_index() -> Index:
    """Walk the port's source roots and index each function defined, by name, with its file and line."""
    index: Index = {}
    for root in PORT_ROOTS:
        abs_root = os.path.join(REPO, root)
        for dirpath, dirnames, filenames in os.walk(abs_root):
            dirnames[:] = sorted(d for d in dirnames if d != "__pycache__")
            for fn in sorted(filenames):
                if not fn.endswith(".py"):
                    continue
                full = os.path.join(dirpath, fn)
                try:
                    with open(full, encoding="utf-8") as fp:
                        src = fp.read()
                    tree = ast.parse(src, filename=full)
                except (SyntaxError, UnicodeDecodeError, OSError):
                    continue
                rel = os.path.relpath(full, REPO)
                _collect_defs(tree, rel, WRAPPER_CLASSES.get(rel, set()), False, index)
    for locs in index.values():
        locs.sort()
    return index


def resolve_in_index(index: Index, name: str) -> tuple[str, bool]:
    """(port_location, is_ambiguous) for `name`'s AST hits: MISSING for zero,
    the one path:line for exactly one, or AMBIGUOUS plus every candidate,
    verbatim, for more than one. Never silently picks a winner."""
    locs = index.get(name)
    if not locs:
        return "MISSING", False
    if len(locs) == 1:
        path, line = locs[0]
        return "%s:%d" % (path, line), False
    return "AMBIGUOUS: " + ", ".join("%s:%d" % loc for loc in locs), True


# --- Stock-name -> port-registration-name maps ------------------------------


def build_stock_maps() -> StockMaps:
    """For each of stock's commands, skills and special functions, the names that use each C function. Gives three
    dicts, in that order.
    """
    cmd_by_fun: dict[str, list[str]] = {}
    skill_by_fun: dict[str, list[str]] = {}
    spec_by_fun: dict[str, list[str]] = {}
    for c in at.stock_cmds():
        cmd_by_fun.setdefault(c["do_fun"], []).append(c["name"])
    for s in at.stock_skills():
        fn = s["spell_fun"]
        if isinstance(fn, str) and fn != "NULL":
            skill_by_fun.setdefault(fn, []).append(s["name"])
    for s in at.stock_specs():
        fn = s["function"]
        if isinstance(fn, str):
            spec_by_fun.setdefault(fn, []).append(s["name"])
    return cmd_by_fun, skill_by_fun, spec_by_fun


def registered_name(
    kind: str, keys: Iterable[str], const: ModuleType, interp: ModuleType, special: ModuleType
) -> str | None:
    """The __name__ the port actually registered for one of `keys` (command
    names / skill names / spec names), or None if none of them resolve."""
    for key in keys:
        if kind == "command":
            entry = interp.cmd_table.get(key)
            fn = entry.do_fun if entry is not None else None
        elif kind == "spell":
            entry = const.skill_table.get(key)
            fn = entry.spell_fun if entry is not None else None
        else:  # spec
            fn = special.spec_table.get(key)
        name = getattr(fn, "__name__", None)
        if name:
            return cast("str", name)  # a __name__ is a str
    return None


def classify_and_resolve(name: str, stock_maps: StockMaps, ast_index: Index, port: Port) -> tuple[str, str]:
    """Tell what kind of thing a stock function is (command, spell, spec or engine) and where the port has it. Gives
    the kind and the place, MISSING or AMBIGUOUS where they apply.
    """
    cmd_by_fun, skill_by_fun, spec_by_fun = stock_maps
    const, interp, special = port
    if name.startswith("do_") and name in cmd_by_fun:
        kind, resolved = "command", registered_name("command", cmd_by_fun[name], const, interp, special)
    elif name.startswith("spell_") and name in skill_by_fun:
        kind, resolved = "spell", registered_name("spell", skill_by_fun[name], const, interp, special)
    elif name.startswith("spec_") and name in spec_by_fun:
        kind, resolved = "spec", registered_name("spec", spec_by_fun[name], const, interp, special)
    else:
        kind, resolved = "engine", name

    if not resolved:
        return kind, "MISSING"
    port_location, _ambiguous = resolve_in_index(ast_index, resolved)
    return kind, port_location


# --- Output -----------------------------------------------------------------


def all_rows(stock_maps: StockMaps, ast_index: Index, port: Port, only_module: str | None = None) -> list[Row]:
    """One row for each stock function: file, line, name, port place and kind. `only_module` limits it to one file."""
    rows: list[Row] = []
    for fname in stock_files():
        if only_module and fname != only_module:
            continue
        for name, line in stock_definitions(fname):
            kind, port_location = classify_and_resolve(name, stock_maps, ast_index, port)
            rows.append((fname, line, name, port_location, kind))
    return rows


def print_plain(rows: Iterable[Row]) -> None:
    """Print each row, tab separated."""
    for r in rows:
        print("\t".join(str(x) for x in r))


def print_md(rows: Iterable[Row], files: Sequence[str]) -> None:
    """`files` lists every stock .c file in scope, even ones with zero
    function definitions (const.c, tables.c -- pure data), so the summary
    is an honest count per stock file, not just the ones with rows."""
    by_file: dict[str, list[Row]] = {}
    for r in rows:
        by_file.setdefault(r[0], []).append(r)

    print("# Stock function inventory")
    print()
    print("| stock_file | functions | MISSING | AMBIGUOUS |")
    print("|---|---|---|---|")
    for fname in files:
        frows = by_file.get(fname, [])
        missing = sum(1 for r in frows if r[3] == "MISSING")
        ambiguous = sum(1 for r in frows if r[3].startswith("AMBIGUOUS"))
        print("| %s | %d | %d | %d |" % (fname, len(frows), missing, ambiguous))
    print()

    for fname in files:
        frows = by_file.get(fname, [])
        missing_names = [r[2] for r in frows if r[3] == "MISSING"]
        ambiguous_names = [r[2] for r in frows if r[3].startswith("AMBIGUOUS")]
        print("## %s" % fname)
        print()
        print("MISSING (%d): %s" % (len(missing_names), ", ".join(missing_names) or "none"))
        print("AMBIGUOUS (%d): %s" % (len(ambiguous_names), ", ".join(ambiguous_names) or "none"))
        print()
        if frows:
            print("| stock_line | function | port_location | kind |")
            print("|---|---|---|---|")
            for _, line, name, loc, kind in frows:
                print("| %d | %s | %s | %s |" % (line, name, loc, kind))
        else:
            print("No function definitions in this file (data tables only).")
        print()


def main() -> None:
    """Command line: print the inventory as tab separated rows, or markdown with `--md`. `--module` limits it to one
    stock file, and an unknown one exits with 1.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--md", action="store_true", help="emit Markdown instead of tab-separated rows")
    parser.add_argument("--module", default=None, help="limit output to one stock file, e.g. act_obj.c")
    args = parser.parse_args()

    available = stock_files()
    if args.module is not None and args.module not in available:
        print("error: unknown stock file %r (not found under %s)" % (args.module, STOCK), file=sys.stderr)
        print("available files: %s" % ", ".join(available), file=sys.stderr)
        sys.exit(1)

    const, interp, special = at.load_port()
    stock_maps = build_stock_maps()
    ast_index = build_ast_index()
    rows = all_rows(stock_maps, ast_index, (const, interp, special), only_module=args.module)

    if args.md:
        files = [args.module] if args.module else stock_files()
        print_md(rows, files)
    else:
        print_plain(rows)


if __name__ == "__main__":
    main()
