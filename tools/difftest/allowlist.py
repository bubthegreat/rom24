"""Diffs that are allowed, each for a stated reason.

An ``Allow`` covers one diff hunk when all three match:

- ``scenario_glob`` matches the scenario name (fnmatch);
- ``port_regex`` matches ALL of the port's lines of the hunk, joined with
  "\\n" (``re.fullmatch`` with DOTALL). An empty side is the empty
  string, so ``""`` matches only an empty side;
- ``stock_regex`` matches all of stock's lines of the hunk the same way.

The whole-side match matters: difflib merges neighbouring changed lines
into one hunk, and an Allow written for one line must not cover a real
diff merged next to it.

An RNG count difference is a hunk too: its lines are "RNG calls: <n>". A
timing difference is a hunk whose lines are "ended at pass <n>" (or, for
a login, "prompts at passes <n> <n> ...").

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


@dataclass(frozen=True)
class Allow:
    scenario_glob: str
    port_regex: str
    stock_regex: str
    reason: str

    def __post_init__(self):
        rulings = ruling_text()
        if not any(len(q) >= MIN_QUOTE and _squash(q) in rulings for q in quotes(self.reason)):
            raise ValueError(
                "an Allow reason must quote, word for word, %d or more characters of a Global Constraints "
                "ruling or a wave-5 backlog item: %r" % (MIN_QUOTE, self.reason)
            )
        for pattern in (self.port_regex, self.stock_regex):
            try:
                re.compile(pattern)
            except re.error as exc:
                raise ValueError("bad regex %r in Allow: %s" % (pattern, exc)) from None

    def covers(self, scenario, hunk):
        return (
            fnmatch.fnmatchcase(scenario, self.scenario_glob)
            and re.fullmatch(self.port_regex, "\n".join(hunk.port), re.DOTALL) is not None
            and re.fullmatch(self.stock_regex, "\n".join(hunk.stock), re.DOTALL) is not None
        )


def find(scenario, hunk, allows=None):
    """The first Allow that covers ``hunk``, or None."""
    for allow in ALLOWS if allows is None else allows:
        if allow.covers(scenario, hunk):
            return allow
    return None


ALLOWS = []
