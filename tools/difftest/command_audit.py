"""Which mortal commands of stock's cmd_table no sweep types (parity wave 5,
Task 12; the reader hardened in wave 6, Task 7).

The audit reads two things:

- Stock's command table: the entries of ``cmd_table`` in stock interp.c,
  with each entry's level (interp.h and merc.h give the level names, such
  as ``L8`` and ``IM``). A commented-out entry is not in the table.
- The sweeps: every line a scenario in tools/difftest/scenarios types as
  a step. That is the line argument of ``s.cmd``, ``s.send`` and
  ``s.final``, read statically from the Python source. The reader is
  ``StepLines``, in tools/difftest/step_lines.py.

A mortal entry is one below LEVEL_IMMORTAL. An entry counts as typed when
some step line's command word is the entry's own name. The command word
is the word stock's interpret reads (interp.c 400-413): a line that starts
with a character that is not a letter or a digit has that one character
as its word (so "'hello" types `'`); any other line has its first word.
An abbreviation does not count. Entries such as `murde`, `qui`, `delet`,
`alia` and `bs` exist to catch one exact word, so only that word types
them.

Which step calls count. A call counts only when all three hold:

- Its receiver is the session: the name ``s``, or ``self.s`` in a helper
  class. ``self.cmd``, another object's ``send``, or the session under
  another name does not count.
- A scenario's ``steps(s)`` can run it. The reader starts at each
  module's ``steps`` (and at module-level code) and follows calls: to a
  function, to a class it makes (its ``__init__``), and to a method on an
  object whose class it can read. That class comes from an assignment
  from a class, a parameter whose callers pass one, or a function that
  returns one. For ``self``, it is each class that the method's own
  callers run it on, so ``self.block`` runs a subclass's override only
  when live code makes that subclass. A function named as a value (a
  callback) is reached too. A lambda is a unit of its own, like a
  function: it is reached when live code calls it or passes it on (as an
  argument, or a value that is not a bare statement), or calls or names
  a name it is bound to. Its parameters read its callers. A function,
  method or lambda nothing reaches is dead, and so is a call inside it,
  also as a caller whose argument a parameter would read.
- It is not in a dead branch: the body of an ``if`` or ``while`` whose
  test is false, the ``else`` of an ``if`` whose test is true, or a
  statement after one that always ends its block. That is ``return``,
  ``raise``, ``break`` or ``continue``, or an ``if`` whose live branches
  all end (an ``if`` with no ``else`` does not). A test is decided only
  when it is a constant, a module constant bound once to a constant, or
  ``not`` of one of those.

How a line gives its word. A line is often built, not written out. The
reader follows the common shapes: a string literal; ``+``, an f-string, a
``%`` format (``%s`` and ``%d``) and ``.format`` (plain fields), read
piece by piece; a name bound by an assignment, by a ``for`` loop over a
literal sequence (also through ``enumerate`` and a dict's ``items``), or
by a parameter, whose live callers it reads (and its default, when a
caller leaves the argument out); a module constant, also from another
scenario module; and a list that a function builds with ``append`` and
returns. A word counts only when it ends inside the piece it came from:
the next text starts with a space, or the line ends. So ``"murde" +
"r"`` types "murder", and a word glued to a piece the reader cannot
follow gives nothing. A name that ``+=`` extends keeps only its words that
end inside its own text. An if-expression gives the branch its test
decides; when the reader cannot decide the test, neither branch counts.

A name gives only the bindings that reach the line, in statement order: a
later assignment replaces an earlier one, and a function reads a module
name as the module's code leaves it. When more than one binding can
reach the line (the branches of an ``if``, a loop that comes round, a
name that a nested function or lambda reads from the function around
it), a run gets one of them, so a word counts only when every one gives
it the same way. After a loop, its target holds an element the reader
does not pick, so it gives nothing.
Text in docstrings and comments, login answers, and any string that never
reaches a step are never read.

A line it cannot follow gives no word. That can only make the gate fail.

What the reader still does not see. Each can count a word that no run
types:

- An ``if`` statement whose test it cannot decide: both branches count,
  since each is code a run can reach.
- A loop that runs no times: its body counts.

The wave-7 backlog (Tests and harness 24) tracks these two shapes.
"""

import pathlib
import re

from tools.difftest.step_lines import AuditError, StepLines

REPO = pathlib.Path(__file__).resolve().parents[2]
STOCK_SRC = REPO / ".superpowers" / "ref" / "rom24b6" / "src"
SCENARIOS = REPO / "tools" / "difftest" / "scenarios"

DEFINE_RE = re.compile(r"^#define\s+(\w+)\s+(.+?)\s*(?:/\*.*)?$", re.M)
ENTRY_RE = re.compile(r'\{\s*"([^"]*)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*([\w ]+?)\s*,\s*(\w+)\s*,\s*(\d+)\s*\}')


def _strip_comments(text):
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def _defines(text):
    return {name: value.strip() for name, value in DEFINE_RE.findall(_strip_comments(text))}


def _level(expr, defines, seen=()):
    """Evaluate a level: an integer, a defined name, or a sum or
    difference of those (interp.h ``MAX_LEVEL - 1``)."""
    tokens = re.findall(r"\w+|[+-]", expr)
    total, sign = 0, 1
    for token in tokens:
        if token == "+":
            sign = 1
        elif token == "-":
            sign = -1
        elif token.isdigit():
            total += sign * int(token)
        elif token in defines and token not in seen:
            total += sign * _level(defines[token], defines, seen + (token,))
        else:
            raise AuditError("cannot read the level %r" % expr)
    return total


def stock_levels(src=STOCK_SRC):
    """The level names stock's cmd_table uses, and LEVEL_IMMORTAL."""
    defines = _defines((src / "merc.h").read_text(errors="replace"))
    defines.update(_defines((src / "interp.h").read_text(errors="replace")))
    return defines, _level("LEVEL_IMMORTAL", defines)


def cmd_table(src=STOCK_SRC):
    """[(name, level)] for every entry of stock interp.c's cmd_table, in
    table order, up to the empty-name entry that ends it."""
    defines, _ = stock_levels(src)
    text = _strip_comments((src / "interp.c").read_text(errors="replace"))
    start = re.search(r"cmd_table\s*\[\s*\]\s*=\s*\{", text)
    if start is None:
        raise AuditError("no cmd_table in interp.c")
    entries = []
    for match in ENTRY_RE.finditer(text, start.end()):
        name, _fun, _position, level, _log, _show = match.groups()
        if name == "":
            return entries
        entries.append((name, _level(level, defines)))
    raise AuditError("cmd_table has no end entry")


def mortal_entries(src=STOCK_SRC):
    """The names of the entries below LEVEL_IMMORTAL, in table order."""
    _, immortal = stock_levels(src)
    return [name for name, level in cmd_table(src) if level < immortal]


def typed_words(scenarios=SCENARIOS):
    return StepLines(sorted(pathlib.Path(scenarios).glob("*.py"))).typed_words()


def untyped_mortal_entries(src=STOCK_SRC, scenarios=SCENARIOS):
    """The mortal cmd_table entries no scenario types, in table order."""
    typed = typed_words(scenarios)
    return [name for name in mortal_entries(src) if name not in typed]
