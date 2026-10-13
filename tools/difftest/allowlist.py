"""Diffs that are allowed, each for a stated reason.

An ``Allow`` covers one diff hunk when all three match:

- ``scenario_glob`` matches the scenario name (fnmatch);
- ``port_regex`` matches the port's lines of the hunk, joined with "\\n"
  (``re.search``; an empty side is the empty string);
- ``stock_regex`` matches stock's lines of the hunk the same way.

An RNG count difference is a hunk too: its lines are "RNG calls: <n>".

``reason`` must quote, in double quotes, the Global Constraints ruling
that makes the diff port design (Diff Protocol: PORT-DESIGN), or name the
wave-5 backlog item that defers it (DEFERRED). The plan for these rulings
is docs/superpowers/plans/2026-10-12-parity-wave-4.md, "Global
Constraints". tests/tools/test_difftest.py checks each quote against it.
"""

import fnmatch
import re
from dataclasses import dataclass

QUOTE_RE = re.compile(r'"([^"]+)"|“([^”]+)”')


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
        if not quotes(self.reason):
            raise ValueError("an Allow reason must quote its Global Constraints ruling: %r" % self.reason)
        for pattern in (self.port_regex, self.stock_regex):
            try:
                re.compile(pattern)
            except re.error as exc:
                raise ValueError("bad regex %r in Allow: %s" % (pattern, exc)) from None

    def covers(self, scenario, hunk):
        return (
            fnmatch.fnmatchcase(scenario, self.scenario_glob)
            and re.search(self.port_regex, "\n".join(hunk.port)) is not None
            and re.search(self.stock_regex, "\n".join(hunk.stock)) is not None
        )


def find(scenario, hunk, allows=None):
    """The first Allow that covers ``hunk``, or None."""
    for allow in ALLOWS if allows is None else allows:
        if allow.covers(scenario, hunk):
            return allow
    return None


ALLOWS = []
