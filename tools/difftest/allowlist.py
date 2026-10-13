"""Diffs that are allowed, each for a stated reason.

``Allow(scenario_glob, port_lines, stock_lines, reason, kind="*")``
covers one diff hunk when all of these match:

- ``scenario_glob`` matches the scenario name (fnmatch);
- ``kind`` matches the hunk kind ("changed", "port only", "stock only",
  "rng", "timing"; fnmatch, so "*" is any kind). A kind that matches none
  of them is refused;
- ``port_lines`` is a list of line regexes, one per line of the port's
  side of the hunk. The counts must be equal, and each regex must
  ``re.fullmatch`` its own line (no DOTALL). So no regex can reach into a
  neighbouring line, and ``[]`` (no lines) differs from ``[""]`` (one
  blank line). A line holding a lone CR matches only a regex that matches
  each CR as a CR, at its place (``\\r`` or a raw CR there), not with a
  wildcard (see ``_line_match``);
- ``stock_lines`` matches stock's side the same way.

The per-line match matters: difflib merges neighbouring changed lines
into one hunk, and an Allow written for one line must not cover a real
diff merged next to it.

An RNG count difference is a hunk too: its lines are "RNG calls: <n>".
A timing difference is a hunk of kind "timing" with one line per side,
in one of these forms:

- "ended at pass <n>": a cmd, seed, rng or wait step's end;
- "prompts at passes <n> <n> ...": a login's nanny prompts, round by
  round;
- "output at passes 1-3 5 7-8" (runs of passes) or "no output": the
  passes that brought a player output;
- "closed at pass <n>" or "not closed": the pass at which the server
  closed a player's connection.

``reason`` must quote, in double quotes, at least 20 characters that
appear word for word in a ruling: the plan's Global Constraints section
(docs/superpowers/plans/2026-10-12-parity-wave-4.md), the SDD copy of it,
or the wave-5 backlog (for a DEFERRED item). Runs of white space count as
one space.
"""

import fnmatch
import functools
import pathlib
import re
import string
from dataclasses import dataclass

QUOTE_RE = re.compile(r'"([^"]+)"|“([^”]+)”')
MIN_QUOTE = 20
REPO = pathlib.Path(__file__).resolve().parents[2]
PLAN = REPO / "docs" / "superpowers" / "plans" / "2026-10-12-parity-wave-4.md"
SDD_CONSTRAINTS = REPO / ".superpowers" / "sdd" / "2026-10-12-parity-wave-4" / "global-constraints.md"
BACKLOG = REPO / "docs" / "superpowers" / "plans" / "2026-10-12-parity-wave-5-backlog.md"


def _squash(text):
    return " ".join(text.split())


@functools.lru_cache(maxsize=1)
def ruling_text():
    """Every text a reason may quote, white space squashed."""
    parts = []
    if PLAN.is_file():
        plan = PLAN.read_text()
        start = plan.find("## Global Constraints")
        if start >= 0:
            end = plan.find("\n## ", start + 1)
            parts.append(plan[start : end if end >= 0 else len(plan)])
    for path in (SDD_CONSTRAINTS, BACKLOG):
        if path.is_file():
            parts.append(path.read_text())
    return _squash("\n".join(parts))


def quotes(reason):
    """The quoted fragments in a reason."""
    return [a or b for a, b in QUOTE_RE.findall(reason)]


HUNK_KINDS = ("changed", "port only", "stock only", "rng", "timing")


CR_STAND_INS = string.printable.replace("\r", "")  # what a wildcard could match in place of a CR


def _line_match(regex, line):
    """``regex`` matches all of ``line``.

    A lone CR moves a real terminal's cursor back, so the text after it
    overwrites the text before it. A line holding one matches only when
    the regex matches each CR as a CR, at its place: put any other
    printable character there instead (a letter, a digit, a space, a LF
    ...), and the regex must stop matching. So ".*", "\\s", a negated
    class ("[^x]") and a class that adds another character ("[ \\r]")
    cannot cover a CR, and naming "\\r" in another branch ("Hello.*|\\r")
    does not count. This is a fail-closed check: a regex it turns down
    only leaves the hunk not allowed."""
    if re.fullmatch(regex, line) is None:
        return False
    for at, char in enumerate(line):
        if char == "\r" and any(
            re.fullmatch(regex, line[:at] + stand_in + line[at + 1 :]) is not None for stand_in in CR_STAND_INS
        ):
            return False
    return True


def _lines_match(regexes, lines):
    """One regex per line, in order; each must match its whole line."""
    return len(regexes) == len(lines) and all(_line_match(rx, line) for rx, line in zip(regexes, lines))


@dataclass(frozen=True)
class Allow:
    scenario_glob: str
    port_lines: tuple
    stock_lines: tuple
    reason: str
    kind: str = "*"

    def __post_init__(self):
        for name in ("port_lines", "stock_lines"):
            side = getattr(self, name)
            if not isinstance(side, (list, tuple)) or not all(isinstance(rx, str) for rx in side):
                raise ValueError("%s must be a list of line regexes, one per line: %r" % (name, side))
            object.__setattr__(self, name, tuple(side))
        if not isinstance(self.kind, str) or not any(fnmatch.fnmatchcase(k, self.kind) for k in HUNK_KINDS):
            raise ValueError("Allow kind %r matches no hunk kind (%s)" % (self.kind, ", ".join(HUNK_KINDS)))
        rulings = ruling_text()
        if not any(len(_squash(q)) >= MIN_QUOTE and _squash(q) in rulings for q in quotes(self.reason)):
            raise ValueError(
                "an Allow reason must quote, word for word, %d or more characters of a Global Constraints "
                "ruling or a wave-5 backlog item: %r" % (MIN_QUOTE, self.reason)
            )
        for pattern in self.port_lines + self.stock_lines:
            try:
                re.compile(pattern)
            except re.error as exc:
                raise ValueError("bad regex %r in Allow: %s" % (pattern, exc)) from None

    def covers(self, scenario, hunk):
        return (
            fnmatch.fnmatchcase(scenario, self.scenario_glob)
            and fnmatch.fnmatchcase(hunk.kind, self.kind)
            and _lines_match(self.port_lines, hunk.port)
            and _lines_match(self.stock_lines, hunk.stock)
        )


def find(scenario, hunk, allows=None):
    """The first Allow that covers ``hunk``, or None."""
    for allow in ALLOWS if allows is None else allows:
        if allow.covers(scenario, hunk):
            return allow
    return None


ALLOWS = []
