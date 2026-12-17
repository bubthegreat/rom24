"""Diffs that are allowed, each for a stated reason.

``Allow(scenario_glob, port_lines, stock_lines, reason, kind="*",
step="*")`` covers one diff hunk when all of these match:

- ``scenario_glob`` matches the scenario name (fnmatch);
- ``step`` matches the label of the step the hunk is in (fnmatch; a
  command step's label is "<player>: <line>", for example
  "Hearer: auction"). The default "*" is any step. Use it to keep an Allow
  whose lines could also appear elsewhere (a lone prompt, a timing line)
  to the step that the ruling is about;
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

``LineEndAllow(scenario_glob, reason)`` is the exact form of the "Line
ends" ruling (the port sends every line end as "\\r\\n"; stock's
occasional bare "\\n" is not copied). It covers a "changed" hunk only
when both sides have the same number of lines and each port line equals
its paired stock line once the "⏎LF" mark (normalize.BARE_LF) is taken
off the end of the stock line. Every stock line must carry the mark, and
nothing else may differ, so a wrong word next to a bare LF is never
covered. Its reason must quote the "Line ends" ruling itself.
"""

from __future__ import annotations

import fnmatch
import functools
import pathlib
import re
import string
from dataclasses import dataclass
from typing import TYPE_CHECKING, cast

from tools.difftest.normalize import BARE_LF

if TYPE_CHECKING:
    from collections.abc import Iterable, Sequence

    from tools.difftest.normalize import Hunk

    # Every kind of rule that ``find`` can give back for a hunk.
    type Rule = Allow | LineEndAllow | SocketsAllow | DumpSizesAllow

QUOTE_RE = re.compile(r'"([^"]+)"|“([^”]+)”')
MIN_QUOTE = 20
REPO = pathlib.Path(__file__).resolve().parents[2]
PLAN = REPO / "docs" / "superpowers" / "plans" / "2026-10-12-parity-wave-4.md"
SDD_CONSTRAINTS = REPO / ".superpowers" / "sdd" / "2026-10-12-parity-wave-4" / "global-constraints.md"
BACKLOG = REPO / "docs" / "superpowers" / "plans" / "2026-10-12-parity-wave-5-backlog.md"


def _squash(text: str) -> str:
    return " ".join(text.split())


@functools.lru_cache(maxsize=1)
def ruling_text() -> str:
    """Every text a reason may quote, white space squashed."""
    parts: list[str] = []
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


def quotes(reason: str) -> list[str]:
    """The quoted fragments in a reason."""
    return [a or b for a, b in QUOTE_RE.findall(reason)]


HUNK_KINDS = ("changed", "port only", "stock only", "rng", "timing")
# Hunk kinds that no Allow ever covers, whatever its kind glob says. An RNG
# TRACE hunk (report.TRACE_KIND) is fixed by making the port draw as stock
# does (wave-5 Global Constraints: "Trace hunks are never allowed").
NEVER_ALLOWED = ("rng trace",)


CR_STAND_INS = string.printable.replace("\r", "")  # what a wildcard could match in place of a CR


def _line_match(regex: str, line: str) -> bool:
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


def _lines_match(regexes: Sequence[str], lines: Sequence[str]) -> bool:
    """One regex per line, in order; each must match its whole line."""
    return len(regexes) == len(lines) and all(_line_match(rx, line) for rx, line in zip(regexes, lines))


@dataclass(frozen=True)
class Allow:
    """A hunk that may differ for a stated reason: it names the scenario, the lines of each side as regexes, and a reason
    that quotes a ruling. The kind and step may be globs."""

    scenario_glob: str
    port_lines: list[str] | tuple[str, ...]  # __post_init__ makes it a tuple
    stock_lines: list[str] | tuple[str, ...]  # __post_init__ makes it a tuple
    reason: str
    kind: str = "*"
    step: str = "*"

    def __post_init__(self) -> None:
        if not isinstance(self.step, str) or not self.step:
            raise ValueError('Allow step must be a step-label glob ("*" for any step): %r' % (self.step,))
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
        # The casts: the loop above made both sides tuples (or raised).
        for pattern in cast("tuple[str, ...]", self.port_lines) + cast("tuple[str, ...]", self.stock_lines):
            try:
                re.compile(pattern)
            except re.error as exc:
                raise ValueError("bad regex %r in Allow: %s" % (pattern, exc)) from None

    def covers(self, scenario: str, hunk: Hunk, step: str | None = None) -> bool:
        """``step`` is the label of the hunk's step (StepRecord.label); an
        Allow with a step glob other than "*" covers no hunk without one."""
        if self.step != "*" and (step is None or not fnmatch.fnmatchcase(step, self.step)):
            return False
        return (
            fnmatch.fnmatchcase(scenario, self.scenario_glob)
            and fnmatch.fnmatchcase(hunk.kind, self.kind)
            and _lines_match(self.port_lines, hunk.port)
            and _lines_match(self.stock_lines, hunk.stock)
        )


LINE_ENDS_RE = re.compile(r"\*Line ends:\*(.*?)(?=\n\s*- |\Z)", re.S)


@functools.lru_cache(maxsize=1)
def line_ends_ruling() -> str:
    """The "Line ends" ruling's text, white space squashed (from the SDD
    Global Constraints, or the plan's copy)."""
    for path in (SDD_CONSTRAINTS, PLAN):
        if path.is_file():
            found = LINE_ENDS_RE.search(path.read_text())
            if found:
                return _squash(found.group(1))
    return ""


@dataclass(frozen=True)
class LineEndAllow:
    """A "changed" hunk whose only difference is stock's bare LF (the
    "Line ends" ruling): see the module docstring."""

    scenario_glob: str
    reason: str
    kind = "changed"

    def __post_init__(self) -> None:
        ruling = line_ends_ruling()
        if not ruling or not any(len(_squash(q)) >= MIN_QUOTE and _squash(q) in ruling for q in quotes(self.reason)):
            raise ValueError(
                "a LineEndAllow reason must quote, word for word, %d or more characters of the "
                '"Line ends" ruling: %r' % (MIN_QUOTE, self.reason)
            )

    def covers(self, scenario: str, hunk: Hunk, step: str | None = None) -> bool:
        """True for a "changed" hunk in a matching scenario where each stock line is the port's line plus a bare LF."""
        if not fnmatch.fnmatchcase(scenario, self.scenario_glob) or hunk.kind != self.kind:
            return False
        if not hunk.port or len(hunk.port) != len(hunk.stock):
            return False
        return all(
            stock.endswith(BARE_LF) and BARE_LF not in port and stock[: -len(BARE_LF)] == port
            for port, stock in zip(hunk.port, hunk.stock)
        )


@functools.lru_cache(maxsize=None)
def named_ruling(name: str) -> str:
    """The text of the Global Constraints ruling written "*<name>:*",
    white space squashed (from the SDD copy, or the plan's)."""
    pattern = re.compile(r"\*%s:\*(.*?)(?=\n\s*- |\Z)" % re.escape(name), re.S)
    for path in (SDD_CONSTRAINTS, PLAN):
        if path.is_file():
            found = pattern.search(path.read_text())
            if found:
                return _squash(found.group(1))
    return ""


def _quotes_ruling(reason: str, name: str) -> bool:
    ruling = named_ruling(name)
    return bool(ruling) and any(len(_squash(q)) >= MIN_QUOTE and _squash(q) in ruling for q in quotes(reason))


def _needs_step(kind_name: str, step: str) -> None:
    if not isinstance(step, str) or not step or step == "*":
        raise ValueError('a %s must name its step (a step-label glob other than "*"): %r' % (kind_name, step))


# Stock act_wiz.c do_sockets 4064-4070: "[%3d %2d] %s@%s".
SOCKETS_LINE_RE = re.compile(r"\[(?P<number>[ \d]{2}\d) (?P<state>[ \d]\d)\] (?P<name>\S+)@(?P<host>\S+)")
PORT_HOST = "127.0.0.1"  # the port's host: the client's IP address
STOCK_HOST = "localhost"  # stock's: its reverse-DNS name for 127.0.0.1


@dataclass(frozen=True)
class SocketsAllow:
    """A "changed" `sockets` hunk whose lines differ only in the
    descriptor number and the host (the "Environment numbers" and "Hosts
    are IP addresses" rulings; see tests/tools/test_allowlist_environment.py).
    The connected state, the name, the order and the line count must
    match, and the hosts must be the port's 127.0.0.1 and stock's
    localhost. Its reason quotes both rulings, and it names its step."""

    scenario_glob: str
    reason: str
    step: str = "*"
    kind = "changed"

    def __post_init__(self) -> None:
        _needs_step("SocketsAllow", self.step)
        for name in ("Environment numbers", "Hosts are IP addresses"):
            if not _quotes_ruling(self.reason, name):
                raise ValueError(
                    "a SocketsAllow reason must quote, word for word, %d or more characters of the %r ruling: %r"
                    % (MIN_QUOTE, name, self.reason)
                )

    def covers(self, scenario: str, hunk: Hunk, step: str | None = None) -> bool:
        """True for a "changed" hunk in a matching step where each pair of lines has the same state and name,
        and only the descriptor number and the host differ (the port's 127.0.0.1, stock's localhost)."""
        if step is None or not fnmatch.fnmatchcase(step, self.step):
            return False
        if not fnmatch.fnmatchcase(scenario, self.scenario_glob) or hunk.kind != self.kind:
            return False
        if not hunk.port or len(hunk.port) != len(hunk.stock):
            return False
        for port, stock in zip(hunk.port, hunk.stock):
            p, s = SOCKETS_LINE_RE.fullmatch(port), SOCKETS_LINE_RE.fullmatch(stock)
            if p is None or s is None:
                return False
            if (p["state"], p["name"]) != (s["state"], s["name"]):
                return False
            if (p["host"], s["host"]) != (PORT_HOST, STOCK_HOST):
                return False
        return True


# Stock db.c do_dump 2814-2891: a count, then "(%8d bytes)", and for some
# lines ", %2d free (%d bytes)". The port writes the name and the count.
DUMP_SIZES_RE = re.compile(r" \( *\d+ bytes\)(, +\d+ free \(\d+ bytes\))?$")


@dataclass(frozen=True)
class DumpSizesAllow:
    """A "changed" mem.dmp hunk whose stock lines equal the port's once
    the byte sizes and free counts are taken off (the "Environment
    numbers" ruling). Every stock line must carry them, and the counts
    must match. Its reason quotes the ruling, and it names its step."""

    scenario_glob: str
    reason: str
    step: str = "*"
    kind = "changed"

    def __post_init__(self) -> None:
        _needs_step("DumpSizesAllow", self.step)
        if not _quotes_ruling(self.reason, "Environment numbers"):
            raise ValueError(
                "a DumpSizesAllow reason must quote, word for word, %d or more characters of the "
                '"Environment numbers" ruling: %r' % (MIN_QUOTE, self.reason)
            )

    def covers(self, scenario: str, hunk: Hunk, step: str | None = None) -> bool:
        """True for a "changed" hunk in a matching step where each stock line is the port's line plus the byte sizes
        and free counts."""
        if step is None or not fnmatch.fnmatchcase(step, self.step):
            return False
        if not fnmatch.fnmatchcase(scenario, self.scenario_glob) or hunk.kind != self.kind:
            return False
        if not hunk.port or len(hunk.port) != len(hunk.stock):
            return False
        for port, stock in zip(hunk.port, hunk.stock):
            bare, taken = DUMP_SIZES_RE.subn("", stock)
            if not taken or bare != port:
                return False
        return True


def find(scenario: str, hunk: Hunk, allows: Iterable[Rule] | None = None, step: str | None = None) -> Rule | None:
    """The first Allow that covers ``hunk`` (in the step labelled
    ``step``), or None. A hunk of a NEVER_ALLOWED kind is never covered."""
    if hunk.kind in NEVER_ALLOWED:
        return None
    for allow in ALLOWS if allows is None else allows:
        if allow.covers(scenario, hunk, step):
            return allow
    return None


ALLOWS: list[Rule] = [
    # Owner's order, 2026-12-17: the port's MOTD says it runs in Python.
    # Every login shows the MOTD, so the one line is allowed in every
    # scenario, and only as a line by itself.
    Allow(
        "*",
        [r"\* Now running in Python, ported from the original C code\."],
        [],
        "PORT-DESIGN. Port extras kept: the MOTD line “Now running in Python, ported from the original C code.”",
        kind="port only",
    ),
    # The login screen has the line too. `help greeting` shows that screen.
    Allow(
        "help_keywords",
        [r" {9}Now running in Python, ported from the original C code", r""],
        [],
        'PORT-DESIGN. Port extras kept: "The connection greeting art."',
        kind="port only",
        step="*: help GREETING",
    ),
    # The "Line ends" ruling, for every scenario (controller ruling, Task 9
    # fix round 2): a hunk whose only difference is stock's bare \n, for
    # example do_ostat's "Adds <bit> affect." (act_wiz.c 1448-1460 and
    # 1491-1499).
    LineEndAllow(
        "*",
        'PORT-DESIGN. The ruling on line ends: "(for example act_wiz.c 1448-1499) is not copied".',
    ),
    # Task 11 (creation): a level-1 mortal's `commands` (act_info.c
    # do_commands, "%-12s", six to a line). The port lists its three kept
    # mortal commands after stock's last one, "where".
    Allow(
        "creation",
        [r"steal {7}train {7}visible {5}wake {8}where {7}authenticator", r"scan {8}term {8}"],
        [r"steal {7}train {7}visible {5}wake {8}where {7}"],
        'PORT-DESIGN. Port extras kept: "The mortal commands `scan` (stock ships do_scan but left it out of '
        'cmd_table), `term` and `authenticator`".',
        kind="changed",
    ),
    # Task 11 (idle_reset): the WIZ_SITES lines at the mortal's logins.
    # Stock d->host is the client's reverse-DNS name (comm.c
    # new_descriptor, gethostbyaddr), "localhost" here; the port's d.host
    # is the IP address (comm.init_descriptor: d.host = d.address). The
    # character's name is pinned on both sides.
    Allow(
        "idle_reset",
        [r"Autoquitter@127\.0\.0\.1 (new player|has connected)\."],
        [r"Autoquitter@localhost (new player|has connected)\."],
        "PORT-DESIGN. Hosts are IP addresses: \"the port shows a connection's host as the client's IP address "
        'and does no reverse DNS lookup".',
        kind="changed",
    ),
]

# Task 12 (help_keywords, socials, communication). Each line regex is the
# exact text (re.escape) unless it is a prompt.
_PROMPT = r"<<\d+>> "  # the sentinel prompt; stock do_prompt adds the space (act_info.c 889-890)
_STROKE_CONSPIRE = (
    'PORT-DESIGN. Stock bugs the port fixes: "The `stroke` and `conspire` socials get corrected strings". '
    "Stock social.are (844-852, 2067-2075) ends each after seven lines with a '# ' line; the space keeps "
    "it from ending the social, so stock reads it as the last message (db2.c load_socials 150-171)."
)
_AUCTION = (
    'PORT-DESIGN. Stock bugs the port fixes: "An empty `auction` only toggles the channel". Stock '
    "act_comm.c do_auction 276-285 toggles, then falls through to 304-317, which send You auction '' to all."
)
_GUILD = (
    'PORT-DESIGN. Stock bugs the port fixes: "`guild` tells the new member". Stock act_wiz.c do_guild '
    "224-225 builds the new member's message but never sends it."
)
_PORT_HELPS = (
    'PORT-DESIGN. The "Port-only helps" ruling: "help entries the port adds for its own or stock immortal '
    'commands (for example DEBUG, SSET, OWHERE) are kept as port design". Stock has no such help.'
)


def _exact(*lines: str) -> list[str]:
    return [re.escape(line) for line in lines]


ALLOWS += [
    # socials, "stroke self": stock's others_auto is "# ", the port's is
    # empty, so the room hears nothing (step 292).
    Allow(
        "socials", [], _exact("# ", "") + [_PROMPT], _STROKE_CONSPIRE, kind="stock only", step="Socactor: stroke self"
    ),
    Allow(
        "socials", ["no output"], ["output at passes 1"], _STROKE_CONSPIRE, kind="timing", step="Socactor: stroke self"
    ),
    # socials, "conspire self": stock reads the lines one off (step 717).
    Allow(
        "socials",
        _exact("Socactor is paranoid enough to distrust even himself."),
        _exact("# "),
        _STROKE_CONSPIRE,
        kind="changed",
        step="Socactor: conspire self",
    ),
    Allow(
        "socials",
        _exact("Even you conspire against yourself."),
        _exact("Socactor is paranoid enough to distrust even himself. "),
        _STROKE_CONSPIRE,
        kind="changed",
        step="Socactor: conspire self",
    ),
    # communication, an empty "auction" (steps 122 and 125): stock also
    # sends "You auction ''" and "<name> auctions ''" with its prompt.
    Allow(
        "communication",
        [],
        _exact("Hearer auctions ''", "") + [_PROMPT],
        _AUCTION,
        kind="stock only",
        step="Hearer: auction",
    ),
    Allow("communication", [], _exact("Hearer auctions ''"), _AUCTION, kind="stock only", step="Hearer: auction"),
    Allow("communication", [], [_PROMPT], _AUCTION, kind="stock only", step="Hearer: auction"),
    Allow("communication", [], _exact("You auction ''"), _AUCTION, kind="stock only", step="Hearer: auction"),
    Allow("communication", ["no output"], ["output at passes 1"], _AUCTION, kind="timing", step="Hearer: auction"),
    # communication, "guild <name> rom" (steps 175 and 176): the port tells
    # the new member, with its prompt.
    Allow(
        "communication",
        _exact("You are now a member of clan Rom.", "") + [_PROMPT],
        [],
        _GUILD,
        kind="port only",
        step="Harnessimp: guild * rom",
    ),
    Allow(
        "communication", ["output at passes 1"], ["no output"], _GUILD, kind="timing", step="Harnessimp: guild * rom"
    ),
    # Task 13 (skills), "guild Pilfer rom": the thief joins a clan, since
    # stock do_steal fails for a thief outside one (act_obj.c 2184-2187).
    # The port tells the new member, with its prompt.
    Allow(
        "skills",
        _exact("You are now a member of clan Rom.", "") + [_PROMPT],
        [],
        _GUILD,
        kind="port only",
        step="Harnessimp: guild Pilfer rom",
    ),
    Allow("skills", ["output at passes 1"], ["no output"], _GUILD, kind="timing", step="Harnessimp: guild Pilfer rom"),
    # help_keywords, the helps the port adds for immortal commands: its own
    # debug and sset, and stock's owhere (steps 668, 670 and 671).
    Allow(
        "help_keywords",
        _exact(
            "DEBUG",
            "Syntax: debug <command> <arguments>",
            "",
            "Safely execute commands and get valuable debugging information.",
        ),
        _exact("No help on that word."),
        _PORT_HELPS,
        kind="changed",
        step="Harnessimp: help debug",
    ),
    Allow(
        "help_keywords",
        _exact(
            "OWHERE",
            "Syntax: owhere <key word>",
            "",
            "owhere command will allow you to find the vnum and location of keywords.  The",
            "result is the short description, vnum, and then the room or mob that carries It",
            "along with the room vnum.",
            "",
            "<551hp 218m 454mv> owhere vorpal",
            "  1) the Vorpal Blade (10407) is carried by skeletal warrior [Room 10426]",
            "  2) the Vorpal Blade (10407) is carried by skeletal warrior [Room 10428]",
            "",
            "see also: OLOAD",
        ),
        _exact("No help on that word."),
        _PORT_HELPS,
        kind="changed",
        step="Harnessimp: help owhere",
    ),
    Allow(
        "help_keywords",
        _exact(
            "SSET",
            "Syntax: sset mob   <mobile> <field> <value>",
            "\tsset <char> <name> <rating>",
            "\tsset <char> all <rating>",
            "",
            "The sset command is a shortcut for `set skill`.",
            "(see also set)",
        ),
        _exact("No help on that word."),
        _PORT_HELPS,
        kind="changed",
        step="Harnessimp: help sset",
    ),
]

# Task 16 (imm_info): the immortal-command sweep.
_PORT_TOOLS = (
    'PORT-DESIGN. Port extras kept: "The immortal tools `apickle`, `debug`, `freset`, `mfind`, `mload`, `mset`, '
    "`mstat`, `ofind`, `oload`, `omni` (with PLR_OMNI; item 7), `oset`, `ostat`, `reload`, `rstat`, `slookup`, "
    '`sset`, `tabledump` and `tableload`". Stock interp.c do_wizhelp 772-794 lists cmd_table in order, six to a '
    "line; the harness commands rngseed and rngstat end stock's list, and the port's tools join that last line. "
    "The cleanup wave (2026-12-11) took `reload` out; platform step 5 brought a new one."
)
_PREFIX = (
    'PORT-DESIGN. Stock bugs the port fixes: "`prefix` confirms the new prefix". Stock act_wiz.c do_prefix '
    "4367-4377 builds the 'Prefix set to' or 'Prefix changed to' line and never sends it."
)
_SMOTE = (
    'PORT-DESIGN. Stock bugs the port fixes: "`smote` resets its match count for each listener". Stock '
    "act_wiz.c do_smote declares matches once (348), so a name cut short at the end of the text for one "
    "listener starts the next listener's match part way: Viewer became youwer."
)
_HOSTS = (
    "PORT-DESIGN. Hosts are IP addresses: \"the port shows a connection's host as the client's IP address "
    'and does no reverse DNS lookup".'
)


def _padded(*lines: str) -> list[str]:
    """Exact lines that may end in the spaces only one server sent."""
    return [re.escape(line) + " *" for line in lines]


ALLOWS += [
    # wizhelp (step 17): the port's immortal tools on the last lines.
    Allow(
        "imm_info",
        _padded(
            "apickle     debug       freset      mfind       mload       mset",
            "mstat       ofind       oload       omni        oset        ostat",
            "reload      tableload   rngseed     rngstat     rstat       slookup",
            "sset        tabledump",
        ),
        _padded("rngseed     rngstat"),
        _PORT_TOOLS,
        kind="changed",
        step="Harnessimp: wizhelp",
    ),
    # memory (imm_info step 62, imm_world's memory steps): the help count
    # holds the port's DEBUG, OWHERE and SSET helps (db.c do_memory 2768,
    # top_help).
    Allow(
        "imm_*",
        _exact("Helps     251"),
        _exact("Helps     248"),
        _PORT_HELPS,
        kind="changed",
        step="Harnessimp: memory",
    ),
    # Otherone's second login (step 80): the WIZ_SITES line names the host.
    Allow(
        "imm_info",
        _exact("--> Otherone@127.0.0.1 has connected."),
        _exact("--> Otherone@localhost has connected."),
        _HOSTS,
        kind="changed",
        step="login Otherone",
    ),
    # prefix (steps 177 and 179).
    Allow("imm_info", _exact("Prefix set to say."), [], _PREFIX, kind="port only", step="Harnessimp: prefix say"),
    Allow(
        "imm_info", _exact("Prefix changed to emote."), [], _PREFIX, kind="port only", step="Harnessimp: prefix emote"
    ),
    # smote with a name cut short at the end (step 187): Otherone hears it
    # first, then Viewer.
    Allow(
        "imm_info",
        _exact("Harnessimp sees you and Otherone near Oth"),
        _exact("Harnessimp sees youwer and Otherone near Oth"),
        _SMOTE,
        kind="changed",
        step="Harnessimp: smote Harnessimp sees Viewer and Otherone near Oth",
    ),
]

# Task 16 fix round 1: the "Environment numbers" ruling (sockets numbers,
# memory's allocator lines, mem.dmp sizes).
_ENVIRONMENT = (
    'PORT-DESIGN. Environment numbers: "shows each server\'s own OS socket descriptor numbers" and '
    '"have no port counterpart; neither is compared". Stock act_wiz.c do_sockets 4064-4070 prints d->descriptor, '
    "and db.c do_memory 2779-2785 its C string space and alloc_perm blocks."
)
_DUMP_SIZES = (
    'PORT-DESIGN. Environment numbers: "neither are the byte sizes and free counts in `dump`\'s mem.dmp". '
    "Stock db.c do_dump 2815-2893 writes each count with its C byte size, and some with a free count."
)

ALLOWS += [
    # memory (imm_info step 62, imm_world's memory steps): stock's C
    # allocator lines.
    Allow(
        "imm_*",
        [],
        [r"Strings +\d+ strings of +\d+ bytes \(max \d+\)\.", r"Perms +\d+ blocks  of +\d+ bytes\."],
        _ENVIRONMENT,
        kind="stock only",
        step="Harnessimp: memory",
    ),
    # sockets: each server's own descriptor numbers, and the host.
    SocketsAllow("imm_info", _ENVIRONMENT + " " + _HOSTS, step="Harnessimp: sockets*"),
    SocketsAllow("imm_switch", _ENVIRONMENT + " " + _HOSTS, step="*: sockets"),
    # dump's mem.dmp (imm_world): the byte sizes and free counts.
    DumpSizesAllow("imm_world", _DUMP_SIZES, step="files: mem.dmp*"),
]

# Task 15 fix round 1: the "Out-of-range sector" ruling (doors_moves, the
# four moves into and out of immort.are 1221 and sewer.are 7426). The port
# charges 1 move point (SECT_INSIDE), so Walker always has 199. Stock reads
# outside the array, and the value depends on the build
# (tools/stock_c/README.md, "Build-dependent behavior": -6 in wave 4's
# build, 0 since 0003-rngtrace.patch, where stock also says 199 and no hunk
# comes). Wave 5 Task 2: any stock total, on the four sector -1 report
# steps only (doors_moves labels them), with the port's exact line.
ALLOWS += [
    Allow(
        "doors_moves",
        [r"You say 'I have 562/562 hp 200/200 mana 199/200 mv 51000 xp\.'"],
        [r"You say 'I have 562/562 hp 200/200 mana -?\d+/200 mv 51000 xp\.'"],
        'STOCK-BUILD. Out-of-range sector: "the port treats a negative sector as SECT_INSIDE (move cost 1)". '
        "Stock move_char (act_move.c 168-169) reads movement_loss[-1] for immort.are 1221 and sewer.are 7426, "
        "outside the array; the value it reads depends on the build.",
        kind="changed",
        step="Walker: report (sector -1)",
    ),
]

# Task 17 (notes, bans, music): the wave-2 systems and persistence sweeps.
_NOTE_REMOVE = (
    'PORT-DESIGN. Owner-approved deliberate differences: "A recipient\'s `note remove` persists." '
    "Stock note.c note_remove 395-416 changes the recipient list in memory only, and load_thread reads "
    "the old list back at the next boot, so Perusa sees the note again."
)
_BAN_MATCHING = (
    'PORT-DESIGN. Ban matching: "`ban <site>` with no `*` bans that exact address, and `ban *<name>*` bans '
    'any address that contains <name>". Stock check_ban (ban.c 117-128) matches neither ban here, so its '
    "connection gets in, and the wizlock closes it at the name (comm.c 1601-1610)."
)
_PLAY_LOUD = (
    'PORT-DESIGN. Owner-approved deliberate differences: "`play loud` is immortal-only." Stock music.c '
    "do_play 290-306 lets a mortal queue a global song; here the global queue is full, or no song is named."
)

ALLOWS += [
    # notes: the new clan member is told (as in communication and skills).
    Allow(
        "notes",
        _exact("You are now a member of clan Rom.", "") + [_PROMPT],
        [],
        _GUILD,
        kind="port only",
        step="Harnessimp: guild Clansa rom",
    ),
    Allow("notes", ["output at passes 1"], ["no output"], _GUILD, kind="timing", step="Harnessimp: guild Clansa rom"),
    # notes, after the first reboot: Perusa's remove (before the reboot)
    # was saved by the port only.
    Allow(
        "notes",
        _exact("[  0 ] Quillon: For everyone", "[  1N] Quillon: While you were away"),
        _exact(
            "[  0 ] Quillon: Plans for the-weekend",
            "[  1 ] Quillon: For everyone",
            "[  2N] Quillon: While you were away",
        ),
        _NOTE_REMOVE,
        kind="changed",
        step="Perusa: note list",
    ),
    Allow(
        "notes",
        _exact("To: witnessa"),
        _exact("To: Perusa Witnessa"),
        _NOTE_REMOVE,
        kind="changed",
        step="Witnessa: note read 0",
    ),
    # music: a mortal's `play loud`.
    Allow(
        "music",
        _exact("Only immortals can play music to the whole realm."),
        _exact("The jukebox is full up right now."),
        _PLAY_LOUD,
        kind="changed",
        step="Bopper: play loud bullet",
    ),
    Allow(
        "music",
        _exact("Only immortals can play music to the whole realm."),
        _exact("Play what?"),
        _PLAY_LOUD,
        kind="changed",
        step="Bopper: play loud",
    ),
]
# bans: an exact ban and a "*x*" ban with x in the middle of the host.
for _step in ("login Regulara as Exact from 127.0.0.2", "login Regulara as Middle from 127.0.0.25"):
    ALLOWS += [
        Allow(
            "bans",
            _exact("Your site has been banned from this mud."),
            _exact("By what name do you wish to be known? The game is wizlocked."),
            _BAN_MATCHING,
            kind="changed",
            step=_step,
        ),
        Allow("bans", ["prompts at passes 1 0"], ["prompts at passes 2 1"], _BAN_MATCHING, kind="timing", step=_step),
        Allow("bans", ["output at passes 1"], ["output at passes 2-3"], _BAN_MATCHING, kind="timing", step=_step),
        Allow("bans", ["closed at pass 1"], ["closed at pass 3"], _BAN_MATCHING, kind="timing", step=_step),
    ]


# Wave 5 Task 9 (player_text): the prefix confirmations, which stock builds
# and never sends; the port's line shows the player's prefix as typed.
def _step_glob(label: str) -> str:
    """A step label as an fnmatch pattern that matches only itself: the
    player's "[" and "]" are not a character class."""
    return re.sub(r"([\[\]*?])", r"[\1]", label)


ALLOWS += [
    Allow(
        "player_text",
        _exact("Prefix %s to %s." % (verb, text)),
        [],
        _PREFIX,
        kind="port only",
        step=_step_glob("Harnessimp: prefix " + text),
    )
    for verb, text in (("set", "a ]]b[[ c"), ("changed", "x [y] z"), ("changed", "[[[ ]]]"))
]


# Wave 5 Task 11 (connections): the pager. Stock show_string (comm.c
# 2370-2420) ends a full page between a line's "\n" and its "\r", so the
# next page starts with that lone "\r" and counts it as a line (N, N-1, N,
# ...: backlog item 27). The port keeps even pages by ruling, so a second
# page starts with no "\r" and, when it is not the last, holds one more
# line.
_EVEN_PAGES = (
    'PORT-DESIGN. Owner-approved deliberate differences: "Paged text keeps even pages (backlog item 27)." '
    "Stock show_string (comm.c 2395-2402) stops a full page between the \\n and the \\r of its last line; "
    "the next page starts with that \\r and counts it as a line."
)

ALLOWS += [
    # 12-line FLEE at scroll 10 (8 lines a page): the last page.
    Allow(
        "connections",
        _exact("If you lose your link during a fight, then your character will keep"),
        ["\\r" + re.escape("If you lose your link during a fight, then your character will keep")],
        _EVEN_PAGES,
        kind="changed",
        step="Pagemort: (empty line, the last page)",
    ),
    # 64-line ROM at scroll 10: page 2 is 7 lines and the \r on stock, 8 on the port.
    Allow(
        "connections",
        _exact("The following people contributed to the ROM flavor of the merc base code:"),
        ["\\r" + re.escape("The following people contributed to the ROM flavor of the merc base code:")],
        _EVEN_PAGES,
        kind="changed",
        step="Pagemort: (empty line, page 2)",
    ),
    Allow(
        "connections", _exact("    Liralen"), [], _EVEN_PAGES, kind="port only", step="Pagemort: (empty line, page 2)"
    ),
    # 31-line PROMPT at the race prompt (22 lines a page): the last page.
    Allow(
        "connections",
        _exact("\t%e :  Display the exits from the room in NESWDU style"),
        ["\\r" + re.escape("\t%e :  Display the exits from the room in NESWDU style")],
        _EVEN_PAGES,
        kind="changed",
        step="Pagenew: ",
    ),
    # sockets: each server's own descriptor numbers, and the host.
    SocketsAllow("connections", _ENVIRONMENT + " " + _HOSTS, step="Harnessimp: *sockets*"),
]

ALLOWS += [
    # mortal_more (wave 5, Task 12): Pilgrim, Rival and Quester join clan
    # Rom for the player paths of murder and consider (fight.c is_safe
    # 1063-1088). The port tells the new member, with its prompt.
    Allow(
        "mortal_more",
        _exact("You are now a member of clan Rom.", "") + [_PROMPT],
        [],
        _GUILD,
        kind="port only",
        step="Harnessimp: guild * rom",
    ),
    Allow("mortal_more", ["output at passes 1"], ["no output"], _GUILD, kind="timing", step="Harnessimp: guild * rom"),
]


# Wave 6 Task 1d (output_caps): Witness's tells, replayed by Afker at
# `scroll 24` (22 lines a page: do_scroll keeps lines - 2, act_info.c 582).
# The replay buffer keeps 65 tells, one line each. Stock pages them 22,
# then the lone \r and 21 (tells 23-43), then 22 (44-65); the port by the
# ruling pages 22, 22 (23-44) and 21 (45-65). So the port's page 2 starts
# with no \r and ends with tell 44, which starts stock's page 3. The text
# is the scenario's tell_text (tools/difftest/scenarios/output_caps.py;
# tests/tools/test_wave6_output_caps_scenario.py checks the two agree).
def _replay_line(n: int) -> str:
    words = "Tell %02d of the replay test, the quick brown fox jumps over the lazy dog" % n
    text = ((words + " ") * (230 // len(words) + 2))[:230].rstrip()
    return "Witness tells you '%s'" % (text + "." * (230 - len(text)))


ALLOWS += [
    Allow(
        "output_caps",
        _exact(_replay_line(23)),
        ["\\r" + re.escape(_replay_line(23))],
        _EVEN_PAGES,
        kind="changed",
        step="Afker: (empty line, page 2)",
    ),
    Allow(
        "output_caps", _exact(_replay_line(44)), [], _EVEN_PAGES, kind="port only", step="Afker: (empty line, page 2)"
    ),
    Allow(
        "output_caps", [], _exact(_replay_line(44)), _EVEN_PAGES, kind="stock only", step="Afker: (empty line, page 3)"
    ),
]
