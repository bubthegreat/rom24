"""Stock-table audit: a machine diff of stock ROM 2.4b6's tables against the port.

Run from the repo root:

    uv run python tools/stock_audit/audit_tables.py [--md]

It parses the stock C initializers (const.c skill_table and group_table,
interp.c cmd_table, special.c spec_table) and the stock #define constants
(merc.h, interp.h, interp.c). It loads the port's tables the way the game
boots them: `packs.load_pack_code()` imports the pack code, so every
`api.register` and `@api.spell` runs, then `read_tables()` loads the JSON
tables. It prints one row per field that differs, for every stock entry.
Every verdict starts from a computed row; none is written by hand.

The stock source is git-ignored. Set ROM_STOCK_SRC to point somewhere other
than .superpowers/ref/rom24b6/src (re-clone MUDOmnibus/Rom24b6 if missing).

Comparison rules:
- Class order is const.c class_table order: mage, cleric, thief, warrior.
- A stock NULL string and "" compare equal (act() prints nothing for either).
- spell_fun: a stock spell_x must match the port function's __name__.
  spell_null matches the port's None. Stock NULL (only "reserved") is "NULL",
  which the port's const.SPELL_FUN_NULL names itself.
- pgsn is not compared: the port names skills by string, not by gsn pointer.
- A stock do_X whose whole body is `do_function(ch, &do_Y, ARG)` must be
  registered in the port as do_Y with default_arg=ARG (None for `argument`).
"""

from __future__ import annotations

import ast
import logging
import os
import re
import sys
from typing import TYPE_CHECKING, cast, override

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping, Sized
    from types import ModuleType
    from typing import Any

    # A parsed C initializer is a str, a number, a list of those, or a list of
    # (kind, value) tokens. Its shape differs per table, so callers index it
    # freely: `Any`.
    type Init = Any
    type Tok = tuple[str | None, str | int]  # (kind, value): a "num" value is an int, every other kind's a str
    # A stock table row is a dict that mixes str, int, list and dict values.
    type Rec = dict[str, Any]
    type Row = tuple[object, ...]
    type Diff = tuple[Sized, list[Row], list[str]]

logging.disable(logging.CRITICAL)

REPO = os.path.abspath(os.getcwd())
STOCK = os.environ.get("ROM_STOCK_SRC", os.path.join(REPO, ".superpowers", "ref", "rom24b6", "src"))
CLASSES = ("mage", "cleric", "thief", "warrior")  # const.c class_table order


# --- A small C initializer parser ---------------------------------------------


def strip_comments(src: str) -> str:
    """The C source with /* */ and // comments replaced by a space."""
    src = re.sub(r"/\*.*?\*/", " ", src, flags=re.S)
    return re.sub(r"//[^\n]*", " ", src)


TOKEN = re.compile(r'\s*(?:(?P<str>"(?:[^"\\]|\\.)*")|(?P<num>-?\d+)|(?P<id>[A-Za-z_]\w*)' r"|(?P<p>[{}(),&+\-]))")


def tokenize(text: str) -> list[Tok]:
    """Split C initializer text into (kind, value) tokens. Strings are unescaped and numbers become ints. Raises
    ValueError at text it cannot read.
    """
    pos = 0
    out: list[Tok] = []
    while pos < len(text):
        if text[pos:].strip() == "":
            break
        m = TOKEN.match(text, pos)
        if not m:
            raise ValueError("bad token at %r" % text[pos : pos + 40])
        pos = m.end()
        kind = m.lastgroup
        val = m.group(cast("str", kind))  # m matched, so one named group did: lastgroup is a str
        if kind == "str":
            val = bytes(val[1:-1], "utf-8").decode("unicode_escape")
        elif kind == "num":
            val = int(val)
        out.append((kind, val))
    return out


def parse_init(tokens: list[Tok], i: int = 0) -> tuple[Init, int]:
    """Parse one initializer element at tokens[i]; return (value, next_i).

    A brace list becomes a Python list, adjacent string literals are joined
    (as the C compiler does), `&name` becomes "&name", SLOT(n) becomes n, and
    anything else is kept as a list of (kind, value) tokens for ev()."""
    kind, val = tokens[i]
    if kind == "p" and val == "{":
        items, i = [], i + 1
        while True:
            if tokens[i] == ("p", "}"):
                return items, i + 1
            item, i = parse_init(tokens, i)
            items.append(item)
            if tokens[i] == ("p", ","):
                i += 1
    if kind == "str":
        s, i = cast("str", val), i + 1  # str: a "str" token's value is a str (tokenize)
        while i < len(tokens) and tokens[i][0] == "str":
            s += cast("str", tokens[i][1])  # str: the test above found a "str" token
            i += 1
        return s, i
    if kind == "p" and val == "&":
        # str: an element that starts with & takes an address, so a name (or a
        # parenthesis) follows; C has no address of a number literal.
        return "&" + cast("str", tokens[i + 1][1]), i + 2
    parts = []
    while i < len(tokens) and tokens[i] not in (("p", ","), ("p", "}")):
        k, v = tokens[i]
        if k == "id" and v == "SLOT":
            parts.append(("num", tokens[i + 2][1]))
            i += 4
            continue
        parts.append((k, v))
        i += 1
    return parts, i


def table_body(src: str, header_regex: str) -> str:
    """The text of the table's braces in the C source, from the opening { to its matching }. Comments and strings
    are skipped. Raises AttributeError if the header is not found.
    """
    src = strip_comments(src)
    m = re.search(header_regex + r"\s*=\s*", src)
    start = m.end()  # ty: ignore[missing-union-attribute] a missing header raises AttributeError, as before (backlog)
    depth, j = 0, start
    while True:
        c = src[j]
        if c == '"':
            j += 1
            while src[j] != '"':
                j += 2 if src[j] == "\\" else 1
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return src[start : j + 1]
        j += 1


def read_c(name: str) -> str:
    """The text of a stock C file, by name, from the stock source folder."""
    with open(os.path.join(STOCK, name), encoding="latin-1") as fp:
        return fp.read()


# --- Stock #define constants ---------------------------------------------------

DEFINE = re.compile(r"^\s*#\s*define\s+([A-Za-z_]\w*)(?![\w(])\s+(.+?)\s*$", re.M)
DEFINE_FILES = ("merc.h", "interp.h", "interp.c")


def _eval_define(node: ast.AST, raw: Mapping[str, str], done: dict[str, int], seen: tuple[str, ...]) -> int:
    if isinstance(node, ast.Expression):
        return _eval_define(node.body, raw, done, seen)
    if isinstance(node, ast.Constant) and type(node.value) is int:
        return node.value
    if isinstance(node, ast.Name):
        return define_value(node.id, raw, done, seen)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_eval_define(node.operand, raw, done, seen)
    if isinstance(node, ast.BinOp):
        left = _eval_define(node.left, raw, done, seen)
        right = _eval_define(node.right, raw, done, seen)
        ops: dict[type[ast.operator], Callable[[int, int], int]] = {
            ast.Add: int.__add__,
            ast.Sub: int.__sub__,
            ast.Mult: int.__mul__,
            ast.LShift: int.__lshift__,
            ast.BitOr: int.__or__,
        }
        if type(node.op) in ops:
            return ops[type(node.op)](left, right)
    raise ValueError("not an integer constant")


def define_value(name: str, raw: Mapping[str, str], done: dict[str, int], seen: tuple[str, ...] = ()) -> int:
    """The int value of a stock #define, working out the names it uses. Results are kept in `done`. Raises
    ValueError for an unknown or circular name.
    """
    if name in done:
        return done[name]
    if name not in raw or name in seen:
        raise ValueError("unknown name %s" % name)
    value = _eval_define(ast.parse(raw[name], mode="eval"), raw, done, seen + (name,))
    done[name] = value
    return value


def stock_defines() -> dict[str, int]:
    """Every stock #define (merc.h, interp.h, interp.c) that is an integer."""
    raw: dict[str, str] = {}
    for fname in DEFINE_FILES:
        for name, body in DEFINE.findall(strip_comments(read_c(fname))):
            raw.setdefault(name, body)
    done: dict[str, int] = {}
    for name in raw:
        try:
            define_value(name, raw, done)
        except (ValueError, SyntaxError):
            pass
    return done


STOCK_DEFINES = stock_defines()


def ev(expr: Init) -> Init:
    """Evaluate a parsed initializer expression with the stock constants.
    An unknown name (a function: spell_x, do_x, spec_x) is returned as is."""
    if isinstance(expr, (int, str)):
        return expr
    if len(expr) == 1:
        k, v = expr[0]
        if k == "num":
            return v
        if v == "NULL":
            return None
        return STOCK_DEFINES.get(v, v)
    total, sign = 0, 1
    for k, v in expr:
        if (k, v) == ("p", "+"):
            sign = 1
        elif (k, v) == ("p", "-"):
            sign = -1
        else:
            total += sign * (v if k == "num" else STOCK_DEFINES[v])
    return total


# --- Stock tables --------------------------------------------------------------


def stock_skills() -> list[Rec]:
    """The rows of stock's skill_table: name, levels, ratings, spell function, target, position, slot, mana, beats
    and messages.
    """
    toks = tokenize(table_body(read_c("const.c"), r"skill_table\s*\[MAX_SKILL\]"))
    rows, _ = parse_init(toks)
    out = []
    for r in rows:
        r = r + [""] * (13 - len(r))  # missing trailing initializers are NULL
        fun = ev(r[3])
        # Three kinds: a real spell_x; spell_null (a skill), which the port
        # stores as None; and NULL ("reserved" writes a literal 0), "NULL".
        if fun in (0, None):
            fun = "NULL"
        elif fun == "spell_null":
            fun = None
        out.append(
            dict(
                name=r[0],
                skill_level=dict(zip(CLASSES, [ev(x) for x in r[1]])),
                rating=dict(zip(CLASSES, [ev(x) for x in r[2]])),
                spell_fun=fun,
                target=ev(r[4]),
                minimum_position=ev(r[5]),
                slot=ev(r[7]),
                min_mana=ev(r[8]),
                beats=ev(r[9]),
                noun_damage=r[10] or "",
                msg_off=r[11] or "",
                msg_obj=r[12] or "",
            )
        )
    return out


def stock_groups() -> list[Rec]:
    """The rows of stock's group_table: name, rating per class, and spells."""
    toks = tokenize(table_body(read_c("const.c"), r"group_table\s*\[MAX_GROUP\]"))
    rows, _ = parse_init(toks)
    return [dict(name=r[0], rating=dict(zip(CLASSES, [ev(x) for x in r[1]])), spells=list(r[2])) for r in rows]


def stock_cmds() -> list[Rec]:
    """The rows of stock's cmd_table, without the end-of-list row."""
    toks = tokenize(table_body(read_c("interp.c"), r"cmd_table\s*\[\]"))
    rows, _ = parse_init(toks)
    return [
        dict(name=r[0], do_fun=ev(r[1]), position=ev(r[2]), level=ev(r[3]), log=ev(r[4]), show=ev(r[5]))
        for r in rows
        if r[0] != ""  # the end-of-list sentinel
    ]


def stock_specs() -> list[Rec]:
    """The rows of stock's spec_table: name and function."""
    toks = tokenize(table_body(read_c("special.c"), r"spec_table\s*\[\]"))
    rows, _ = parse_init(toks)
    return [dict(name=r[0], function=ev(r[1])) for r in rows if isinstance(r[0], str)]


WRAPPER = re.compile(
    r"void\s+(do_\w+)\s*\(\s*CHAR_DATA\s*\*\s*ch\s*,\s*char\s*\*\s*argument\s*\)\s*\{\s*"
    r"do_function\s*\(\s*ch\s*,\s*&\s*(do_\w+)\s*,\s*(\"[^\"]*\"|argument)\s*\)\s*;\s*(?:return\s*;\s*)?\}"
)


def stock_wrappers() -> dict[str, tuple[str, str | None]]:
    """do_X -> (do_Y, arg) for every stock do_X whose whole body is one
    do_function(ch, &do_Y, ARG) call; arg is None when ARG is `argument`."""
    out: dict[str, tuple[str, str | None]] = {}
    for fname in sorted(os.listdir(STOCK)):
        if fname.endswith(".c"):
            for m in WRAPPER.finditer(strip_comments(read_c(fname))):
                out[m.group(1)] = (m.group(2), None if m.group(3) == "argument" else m.group(3)[1:-1])
    return out


# --- The port, loaded the way the game boots it -------------------------------


def load_port() -> tuple[ModuleType, ModuleType, ModuleType]:
    """Load the port's tables as the game boots them. Gives the const, interp and special modules."""
    from rom24.database.read import read_tables
    from rom24.packs import load_pack_code

    load_pack_code()
    read_tables.read_tables()
    from rom24 import const, interp, special

    return const, interp, special


# --- Diffs -----------------------------------------------------------------------

SKILL_FIELDS = (
    "skill_level",
    "rating",
    "spell_fun",
    "target",
    "minimum_position",
    "slot",
    "min_mana",
    "beats",
    "noun_damage",
    "msg_off",
    "msg_obj",
)


def _names(prefix: str) -> dict[int, str]:
    return {v: k for k, v in STOCK_DEFINES.items() if k.startswith(prefix)}


def fmt(field: str, v: object) -> object:
    """Show a field's value for the report: constants by name, a per-class dict by its class letters, else repr."""
    if field == "target":
        return _names("TAR_").get(v, v)
    if field in ("minimum_position", "position"):
        return _names("POS_").get(v, v)
    if field == "log":
        return _names("LOG_").get(v, v)
    if isinstance(v, dict):
        return "{%s}" % ", ".join("%s:%s" % (c[0], v.get(c)) for c in CLASSES)
    return repr(v)


def port_fun_name(f: object) -> str | None:
    """The name of a port function, or None when there is none."""
    return None if f is None else cast("str", getattr(f, "__name__", repr(f)))


def diff_skills(const: ModuleType) -> Diff:
    """Compare stock's skill_table with the port's. Gives the stock rows, the rows that differ, and the skills only the
    port has.
    """
    rows: list[Row] = []
    stock = stock_skills()
    for s in stock:
        p = const.skill_table.get(s["name"])
        if p is None:
            rows.append((s["name"], "MISSING", "(whole entry)", "-", "-"))
            continue
        for f in SKILL_FIELDS:
            sv, pv = s[f], getattr(p, f)
            if f == "spell_fun":
                pv = port_fun_name(pv)
            if f in ("skill_level", "rating"):
                pv = {c: cast("Mapping[str, object]", pv).get(c) for c in CLASSES}
            if f in ("noun_damage", "msg_off", "msg_obj"):
                pv = pv or ""
            if sv != pv:
                rows.append((s["name"], "DIFF", f, fmt(f, sv), fmt(f, pv)))
    names = {s["name"] for s in stock}
    return stock, rows, [k for k in const.skill_table if k not in names]


def diff_skill_order(const: ModuleType) -> Diff:
    """Prefix lookups whose answer differs: stock skill_lookup (first
    str_prefix match in const.c order) against handler_magic.skill_lookup."""
    from rom24 import handler_magic

    stock = [s["name"] for s in stock_skills()]
    rows: list[Row] = []
    for pre in sorted({n[:i] for n in stock for i in range(1, len(n) + 1)}):
        want = next((n for n in stock if n.startswith(pre)), None)
        got = handler_magic.skill_lookup(pre)
        if want != got:
            rows.append((repr(pre), "ORDER", "skill_lookup", want, got))
    return stock, rows, []


class _PcShim:
    """Runs the Pc group methods on a plain namespace (no live character)."""

    _ns: object

    def __init__(self, ns: object) -> None:
        self.__dict__["_ns"] = ns

    def __getattr__(self, k: str) -> object:
        from rom24 import handler_pc

        if k in ("group_add", "gn_add", "group_remove", "gn_remove"):
            return getattr(handler_pc.Pc, k).__get__(self)
        return getattr(self._ns, k)

    @override
    def __setattr__(self, k: str, v: object) -> None:
        setattr(self._ns, k, v)


def diff_groups(const: ModuleType) -> Diff:
    """Compare stock's group_table with the port's, and what a character learns from each group. Gives the stock rows,
    the rows that differ, and the groups only the port has.
    """
    rows: list[Row] = []
    stock = stock_groups()
    for g in stock:
        p = const.group_table.get(g["name"])
        if p is None:
            rows.append((g["name"], "MISSING", "(whole entry)", "-", "-"))
            continue
        pr = {c: p.rating.get(c) for c in CLASSES}
        if pr != g["rating"]:
            rows.append((g["name"], "DIFF", "rating", fmt("rating", g["rating"]), fmt("rating", pr)))
        if list(p.spells) != g["spells"]:
            rows.append((g["name"], "DIFF", "spells", repr(g["spells"]), repr(list(p.spells))))

    # What a character learns from each group: stock gn_add -> group_add ->
    # skill_lookup / group_lookup (prefix matches, first in stock order),
    # against the port's real group_add.
    stock_sk = [s["name"] for s in stock_skills()]
    stock_gr = [g["name"] for g in stock]
    by_name = {g["name"]: g for g in stock}

    def stock_learns(gname: str, learned: set[str]) -> set[str]:
        for m in by_name[gname]["spells"]:
            sk = next((n for n in stock_sk if n.lower().startswith(m.lower())), None)
            if sk is not None:
                learned.add(sk)
                continue
            gr = next((n for n in stock_gr if n.lower().startswith(m.lower())), None)
            if gr is not None:
                stock_learns(gr, learned)
        return learned

    from types import SimpleNamespace

    from rom24 import handler_pc, skills

    def fake_ch() -> SimpleNamespace:
        return SimpleNamespace(
            learned={}, group_known={}, points=0, is_npc=lambda: False, guild=SimpleNamespace(name="mage")
        )

    adders = [
        (
            "Pc.group_add",
            lambda ch, name: handler_pc.Pc.group_add(_PcShim(ch), name, False),  # ty: ignore[invalid-argument-type] not a Pc: a _PcShim, the duck-typed stand-in that runs the Pc group methods on a plain namespace
        )
    ]
    if hasattr(skills, "group_add"):  # a second copy, removed in Task 19 round 1
        adders.append(("skills.group_add", lambda ch, name: skills.group_add(ch, name, False)))
    for g in stock:
        if g["name"] not in const.group_table:
            continue
        want = stock_learns(g["name"], set())
        for label, add in adders:
            ch = fake_ch()
            add(ch, g["name"])
            got = set(ch.learned)
            if got != want:
                rows.append((g["name"], "LEARNS", label, "+%s" % sorted(want - got), "+%s" % sorted(got - want)))
    names = {g["name"] for g in stock}
    if [k for k in const.group_table if k in names] != stock_gr:
        rows.append(("(group order)", "DIFF", "order", "stock order", "port order differs"))
    return stock, rows, [k for k in const.group_table if k not in names]


def diff_cmds(interp: ModuleType) -> Diff:
    """Compare stock's cmd_table with the port's, including position, level, log, show, function, default argument and
    order. Gives the stock rows, the rows that differ, and the commands only the port has.
    """
    rows: list[Row] = []
    stock, wrappers, seen = stock_cmds(), stock_wrappers(), set()
    for c in stock:
        if c["name"] in seen:
            rows.append((c["name"], "STOCK-DUP", "(duplicate stock row)", "-", "-"))
            continue
        seen.add(c["name"])
        p = interp.cmd_table.get(c["name"])
        if p is None:
            rows.append((c["name"], "MISSING", "(whole entry)", c["do_fun"], "-"))
            continue
        for f in ("position", "level", "log", "show"):
            if c[f] != getattr(p, f):
                rows.append((c["name"], "DIFF", f, fmt(f, c[f]), fmt(f, getattr(p, f))))
        pf = port_fun_name(p.do_fun)
        sfun, sarg = c["do_fun"], None
        if pf != sfun and sfun in wrappers:
            sfun, sarg = wrappers[sfun]
        if pf != sfun:
            rows.append((c["name"], "FUN", "do_fun", c["do_fun"], pf))
        elif p.default_arg != sarg:
            rows.append(
                (
                    c["name"],
                    "DIFF",
                    "default_arg",
                    "%s -> %s(%r)" % (c["do_fun"], sfun, sarg),
                    "%s(%r)" % (pf, p.default_arg),
                )
            )
    if tuple(c["name"] for c in stock) != tuple(interp.command_order):
        rows.append(("(command_order)", "DIFF", "order", "stock order", "port command_order differs"))
    return stock, rows, [k for k, v in interp.cmd_table.items() if k not in seen and v is not None]


def diff_specs(special: ModuleType) -> Diff:
    """Compare stock's spec_table with the port's, by function and order. Gives the stock rows, the rows that differ,
    and the specs only the port has.
    """
    rows: list[Row] = []
    stock = stock_specs()
    for s in stock:
        p = special.spec_table.get(s["name"])
        if p is None:
            rows.append((s["name"], "MISSING", "(whole entry)", s["function"], "-"))
            continue
        if port_fun_name(p) != s["function"]:
            rows.append((s["name"], "FUN", "function", s["function"], port_fun_name(p)))
    names = [s["name"] for s in stock]
    if list(special.spec_table) != names:
        rows.append(("(spec_table order)", "DIFF", "order", repr(names), repr(list(special.spec_table))))
    return stock, rows, [k for k in special.spec_table if k not in names]


def table(title: str, stock: Sized, rows: list[Row], extra: list[str], md: bool) -> None:
    """Print one table's report: a heading, then the divergence rows (markdown with `md`) and the port-only names."""
    print()
    print("### %s: %d stock entries, %d divergence rows" % (title, len(stock), len(rows)))
    print()
    if md:
        if rows:
            print("| entry | kind | field | stock | port |")
            print("|---|---|---|---|---|")
            for r in rows:
                print("| " + " | ".join(str(x).replace("|", "\\|") for x in r) + " |")
        else:
            print("No divergences.")
    else:
        for r in rows:
            print("  %-22s %-10s %-18s stock=%-28s port=%s" % r)
    print()
    print("Port-only entries (not in stock): %s" % (", ".join(sorted(map(str, extra))) or "none"))


def main() -> None:
    """Command line: print the divergence of each table. `--md` makes markdown."""
    md = "--md" in sys.argv
    const, interp, special = load_port()
    table("const.c skill_table", *diff_skills(const), md)
    table("const.c skill_table order (prefix lookups)", *diff_skill_order(const), md)
    table("const.c group_table", *diff_groups(const), md)
    table("interp.c cmd_table", *diff_cmds(interp), md)
    table("special.c spec_table", *diff_specs(special), md)


if __name__ == "__main__":
    main()
