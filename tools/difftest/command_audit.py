"""Which mortal commands of stock's cmd_table no sweep types (parity wave 5,
Task 12; the reader hardened in wave 6, Task 7, and wave 7, Task 6).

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

Which step calls count. A call counts only when all four hold:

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
  also as a caller whose argument a parameter would read. Only a live
  call (see the next two points) reaches anything.
- It is not in a dead branch: the body of an ``if`` or ``while`` whose
  test is false, the ``else`` of an ``if`` whose test is true, or a
  statement after one that always ends its block. That is ``return``,
  ``raise``, ``break`` or ``continue``, or an ``if`` whose live branches
  all end (an ``if`` with no ``else`` does not). A test is decided only
  when it is a constant, a module constant bound once to a constant, or
  ``not`` of one of those.
- It is not in a part a run can skip: a branch of an ``if`` or an
  if-expression whose test the reader cannot decide, a part of
  ``and``/``or`` after the first, an ``except`` handler, a ``match``
  case, a comprehension's element or condition, or a loop body the
  reader cannot see run. A ``while`` body runs only when its test is a
  constant true. A ``for`` body runs only when the reader can see that
  the iterable is not empty: a non-empty literal (also through a name
  whose every binding is one, ``enumerate``, ``sorted`` and the like, or
  a dict's ``items``), a list with a live ``append``, a function that
  returns only such values, a ``range`` of numbers the reader knows to
  be positive, or an if-expression whose test it can decide (also
  ``name is None``, when it knows every value the name can have). A
  statement after one that can end its block early is skippable too: a
  ``return``, ``raise``, ``break`` or ``continue`` in an ``if`` whose
  test the reader cannot decide (or in a ``with``, ``try`` or
  ``match``), a loop that holds a ``return`` or ``raise``, or a ``while
  True`` loop with no ``break``. A step line in a branch the reader
  cannot decide never counts, even when every branch types the same
  word: each branch's words can come from other runs.

How a line gives its word. A line is often built, not written out. The
reader follows the common shapes: a string literal; ``+``, an f-string, a
``%`` format (plain ``%s``, ``%d`` and ``%i``) and ``.format`` (plain
fields), read piece by piece; a name bound by an assignment, by a ``for``
loop over a literal sequence (also through ``enumerate`` and a dict's
``items``), or by a parameter, whose live callers it reads (and its
default, when a caller leaves the argument out); a module constant, also
from another scenario module; and a list that a function builds with
``append`` and returns. A line that starts with a character that is not a
letter or a digit gives that character, whatever follows it. A word counts
only when it ends inside the piece it came from: the next text starts with
a space, or the line ends. So ``"murde" + "r"`` types "murder", and a word
glued to a piece the reader cannot follow gives nothing. A name that
``+=`` extends keeps only its words that end inside its own text. An
if-expression gives the branch its test decides; when the reader cannot
decide the test, neither branch counts.

A name gives only the bindings that reach the line, in statement order: a
later assignment replaces an earlier one, and a function reads a module
name as the module's code leaves it. When more than one binding can
reach the line (the branches of an ``if``, a loop that comes round, a
name that a nested function or lambda reads from the function around
it), the name gives nothing, unless every one assigns the same constant:
a run gets one of them, and each one can give values from many runs
(every caller, every element), so no mix of them is safe. In the same
way, a function's return value counts only when it has one live
``return``. After a loop, its target holds an element the reader does
not pick, so it gives nothing; inside a loop that can stop early (a
``break``, ``return`` or ``raise`` in its body), the target gives
nothing either.

Text in docstrings and comments, login answers, and any string that never
reaches a step are never read.

A line it cannot follow gives no word. That can only make the gate fail.

What the reader still does not see. Each can count a word that no run
types; none carries the gate today:

- A list's elements: every live ``append`` gives one, also an ``append``
  in a part a run can skip (the skills sweep's ``skill_blocks`` appends a
  block only when one of its players knows the skill at that level), and
  such an ``append`` is enough to show that a loop over the list runs.
- The order of appends: the reader scans the whole scope that binds the
  list, so it counts an ``append`` made after the loop that reads the
  list, one made before the name is bound to a new list, and one to a
  nested function's own list of the same name; it ignores ``.clear()``.
- A callback's defaults: a function that only a callback reaches has no
  callers the reader can see, so it reads each parameter as its
  default. Its loop proofs (``name is None``, ``range``) then hold for a
  call the real caller makes with other values (``keep(sweep, s)``
  calling ``sweep(s, [])``).
- An exit through a call: a helper that always raises (or
  ``sys.exit()``) ends the run, but the statements after the call still
  count.
- A lambda stored in a container or an attribute counts as passed on,
  even when nothing calls it.

The wave-7 backlog ("Found in wave 7") tracks them.
"""

from __future__ import annotations

import pathlib
import re
from typing import TYPE_CHECKING

from tools.difftest.step_lines import AuditError, StepLines

if TYPE_CHECKING:
    import os

REPO = pathlib.Path(__file__).resolve().parents[2]
STOCK_SRC = REPO / ".superpowers" / "ref" / "rom24b6" / "src"
SCENARIOS = REPO / "tools" / "difftest" / "scenarios"

DEFINE_RE = re.compile(r"^#define\s+(\w+)\s+(.+?)\s*(?:/\*.*)?$", re.M)
ENTRY_RE = re.compile(r'\{\s*"([^"]*)"\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*([\w ]+?)\s*,\s*(\w+)\s*,\s*(\d+)\s*\}')


def _strip_comments(text: str) -> str:
    return re.sub(r"/\*.*?\*/", "", text, flags=re.S)


def _defines(text: str) -> dict[str, str]:
    return {name: value.strip() for name, value in DEFINE_RE.findall(_strip_comments(text))}


def _level(expr: str, defines: dict[str, str], seen: tuple[str, ...] = ()) -> int:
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


def stock_levels(src: pathlib.Path = STOCK_SRC) -> tuple[dict[str, str], int]:
    """The level names stock's cmd_table uses, and LEVEL_IMMORTAL."""
    defines = _defines((src / "merc.h").read_text(errors="replace"))
    defines.update(_defines((src / "interp.h").read_text(errors="replace")))
    return defines, _level("LEVEL_IMMORTAL", defines)


def cmd_table(src: pathlib.Path = STOCK_SRC) -> list[tuple[str, int]]:
    """[(name, level)] for every entry of stock interp.c's cmd_table, in
    table order, up to the empty-name entry that ends it."""
    defines, _ = stock_levels(src)
    text = _strip_comments((src / "interp.c").read_text(errors="replace"))
    start = re.search(r"cmd_table\s*\[\s*\]\s*=\s*\{", text)
    if start is None:
        raise AuditError("no cmd_table in interp.c")
    entries: list[tuple[str, int]] = []
    for match in ENTRY_RE.finditer(text, start.end()):
        name, _fun, _position, level, _log, _show = match.groups()
        if name == "":
            return entries
        entries.append((name, _level(level, defines)))
    raise AuditError("cmd_table has no end entry")


def mortal_entries(src: pathlib.Path = STOCK_SRC) -> list[str]:
    """The names of the entries below LEVEL_IMMORTAL, in table order."""
    _, immortal = stock_levels(src)
    return [name for name, level in cmd_table(src) if level < immortal]


def typed_words(scenarios: str | os.PathLike[str] = SCENARIOS) -> set[str]:
    """The command words that the scenarios in the folder type, as a set."""
    return StepLines(sorted(pathlib.Path(scenarios).glob("*.py"))).typed_words()


def untyped_mortal_entries(src: pathlib.Path = STOCK_SRC, scenarios: str | os.PathLike[str] = SCENARIOS) -> list[str]:
    """The mortal cmd_table entries no scenario types, in table order."""
    typed = typed_words(scenarios)
    return [name for name in mortal_entries(src) if name not in typed]
