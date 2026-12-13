"""Differential harness only: a trace of every random draw.

Each line is one outermost draw (the one game code made):
``<op> <a> <b> <result> <n> <caller>``. tools/stock_c's 0003-rngtrace.patch
writes the same lines from stock C. tools/difftest compares the two traces
at each rngcheck. Off (``out is None``) unless PYROM_HARNESS and
PYROM_RNG_TRACE are both set at boot (comm.harness_init).

- ``op`` is mm, range, percent, door, bits, dice or fuzzy.
- ``a`` and ``b`` are the arguments, or ``-`` where the function takes
  fewer. They and ``result`` are written as C writes an int (``%d``).
- ``n`` is the number of number_mm() calls the draw made. A draw made
  inside another RNG function (dice's number_range calls, number_fuzzy's
  number_bits) writes no line of its own; it adds to the outer ``n``.
- ``caller`` is the name of the Python function that made the draw. The
  harness never compares it (stock writes a return address there).

game_utils' RNG functions (wrapped by ``_traced``) call enter() and
leave() only while ``out`` is set, so with the trace off a draw costs one
attribute check and one extra call (the wrapper's call to the body).
"""

from __future__ import annotations

import sys
from typing import TYPE_CHECKING

from rom24 import stock_rng

if TYPE_CHECKING:
    from typing import TextIO

ENV = "PYROM_RNG_TRACE"

out: TextIO | None = None  # an open text file while the trace is on
_depth: int = 0
_start: int = 0


def enter() -> bool:
    """Called first by each RNG function; returns True for an outer draw."""
    global _depth, _start
    _depth += 1
    if _depth == 1:
        _start = stock_rng.calls
        return True
    return False


def _field(value: int | str) -> str:
    """An argument or result as C's %d writes it; "-" stays "-"."""
    return value if value == "-" else str(int(value))


def leave(outer: bool, op: str, a: int | str, b: int | str, result: int | None) -> int | None:
    """Called last by each RNG function, with enter()'s value. ``result``
    None means the draw raised (no RNG function returns None): the depth
    still drops, and no line is written."""
    global _depth
    _depth -= 1
    if outer and out is not None and result is not None:
        # update.stock_char_update and the like: stock's body of a hook's
        # decision, under its C name (char_update).
        caller = sys._getframe(2).f_code.co_name.removeprefix("stock_")
        out.write(
            "%s %s %s %s %d %s\n" % (op, _field(a), _field(b), _field(result), stock_rng.calls - _start, caller)
        )
    return result


def open_trace(path: str) -> TextIO:
    """Open the trace file (line-buffered, so each draw's line is in the
    file when the pass that made it is acked). A trace already open is
    closed first."""
    global out, _depth
    if out is not None:
        out.close()
    out = open(path, "w", buffering=1)
    _depth = 0
    return out
