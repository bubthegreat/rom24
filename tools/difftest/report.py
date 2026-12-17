"""The run record, its analysis and the markdown report.

A run is a list of steps. Each step keeps, for every player that got
output during it, the normalized text from each server, the passes each
server took, and (for ``rngcheck``) both RNG counts.

``analyze`` diffs every step and matches each hunk against the
allowlist. The first RNG divergence after a seed (or after the counts
agreed again) is a DRIFT START: the same seed and the same count mean
the same generator state, so equal counts are back in step.

Timing is compared too. A cmd, seed, rng or wait step whose prompt came
at a different pass on each server gives a "timing" hunk ("ended at pass
N"), as does a final step (s.final) whose last connection closed at a
different pass; so does a login whose nanny prompts came at different passes
("prompts at passes ..."). In every step, each player's arrivals (the
passes that brought output) and close (the pass at which the server
closed the connection) are compared as well: "output at passes 1-3 5"
or "no output", and "closed at pass N" or "not closed". The step's own
player is left out of those two only when its step already has an
"ended at pass" or "prompts at passes" hunk that is not allowed. A cmd,
seed or rng step whose prompt came after pass 1 is flagged "lagged": the
command waited on a wait state or behind an earlier line, so its step
may hold other output, and its own reply may land in a later step.
Telnet sequences that differ get a note; they never change the exit
code.

An rngcheck also compares the two RNG draw traces (scenario.compare_traces).
A difference is an "RNG TRACE" hunk (kind ``TRACE_KIND``): the report
shows the draws around the first difference on each side, next to each
other, with the step and pass that made it. No Allow ever covers a trace
hunk (allowlist.NEVER_ALLOWED), so it always makes the exit code 1.

Exit codes: 0 when every hunk is allowed, 1 when any is not, 2 when the
harness failed (a server crashed, hung or never prompted).
"""

from __future__ import annotations

import html
import re
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, TypedDict, cast

from tools.difftest import allowlist, normalize

if TYPE_CHECKING:
    from collections.abc import Sequence

    from tools.difftest.allowlist import Rule

    class TraceDiff(TypedDict):
        """scenario.compare_traces: where two RNG traces first differ."""

        index: int  # the first line that differs (or that one side lacks)
        first: int  # the first line shown
        stock: list[str]  # the lines shown, from ``first``
        port: list[str]

    class TraceCheck(TypedDict):
        """scenario.Session._check_traces: one check of the two traces."""

        lines: dict[str, int]  # side -> trace lines since the last check
        draws: dict[str, int]  # side -> the sum of their n
        diff: TraceDiff | None
        where: dict[str, str] | None  # side -> the step and pass of the first different draw
        callers: dict[str, str]  # stock return address -> "function file:line"
        callers_error: str | None


SIDES = ("stock", "port")
# Steps that end where the step's own line asked: at a prompt, or (final) at the last close.
TIMED = ("cmd", "seed", "rng", "wait", "final")
LAG_KINDS = ("cmd", "seed", "rng")  # a late prompt is a lag; for "wait" (wait_out) waiting is the point
# Every step compares, for each player, the passes that brought output on
# each server, and the pass at which the server closed the connection. In
# a timed step and a login that already has a timing hunk ("ended at pass
# N" or the nanny rounds) that is not allowed, the step's own player is
# left out, so the same difference is not reported twice.
OWN_TIMING_KINDS = TIMED + ("login",)
RNG_RE = re.compile(r"RNG calls: \d+")
TRACE_KIND = "rng trace"  # a hunk from the RNG draw traces; never allowed
TRIAGE_CLASSES = "DIVERGENCE, PORT-DESIGN, STOCK-BUILD or DEFERRED"


@dataclass
class StepRecord:
    """What one step did on both servers: its label, kind, who ran it, each side's output, and pass counts."""

    index: int
    label: str
    kind: str  # login, cmd, seed, rng, wait, step, send, drop, drain, final, files
    who: str | None = None
    outputs: dict[str, dict[str, str]] = field(default_factory=dict)  # player -> {"stock": text, "port": text}
    passes: dict[str, int | None] = field(default_factory=dict)  # side -> passes until its end, None if never
    total_passes: int = 0
    rng: dict[str, int] | None = None  # side -> RNG count, for rngcheck
    trace: TraceCheck | None = None  # rngcheck: the trace comparison (scenario.Session._check_traces), None when off
    seed: int | None = None
    rounds: dict[str, list[int | None]] | None = None  # login: side -> passes to each nanny prompt, round by round
    ends: dict[str, str] = field(default_factory=dict)  # side -> how the step ended: "prompt", "pager" or "closed"
    # player -> side -> every pass that brought output
    arrivals: dict[str, dict[str, list[int]]] = field(default_factory=dict)
    # player -> side -> the pass at which the connection closed
    closes: dict[str, dict[str, int]] = field(default_factory=dict)
    iac: dict[str, dict[str, list[str]]] = field(default_factory=dict)  # player -> side -> telnet sequences, by name
    note: str = ""


@dataclass
class Failure:
    """Why a run stopped early: the step, which server (stock, port or runner), and the message."""

    step_index: int
    step_label: str
    server: str  # "stock", "port" or "runner"
    message: str
    log_tail: str = ""

    def line(self) -> str:
        """The failure on one line: step number, label, server and message."""
        return "step %d (%s): %s: %s" % (self.step_index, self.step_label, self.server, self.message)


@dataclass
class RunRecord:
    """The record of one scenario run: its name, seed, epoch, the steps, any failure, and extra info."""

    scenario: str
    seed: int
    epoch: int
    steps: list[StepRecord] = field(default_factory=list)
    failure: Failure | None = None
    info: dict[str, str] = field(default_factory=dict)


@dataclass
class HunkResult:
    """One differing hunk of one step and player, with an id like 3.1, and the allowlist rule that covers it (None
    if none does).
    """

    id: str
    step: StepRecord
    player: str | None  # None: a hunk of a step that has no player (an RNG TRACE in a drain or a restart)
    hunk: normalize.Hunk
    allow: Rule | None = None


@dataclass
class StepAnalysis:
    """One step after comparison: the comparison per player, its hunks, and the drift, lag and telnet flags."""

    step: StepRecord
    comparisons: dict[str, normalize.Comparison]
    hunks: list[HunkResult]
    drift_start: bool = False
    lagged: bool = False
    # player -> {side: sequences}, where they differ
    telnet: dict[str, dict[str, list[str]]] = field(default_factory=dict)


@dataclass
class Analysis:
    """The comparison of a whole run: each step's analysis and the failure, if any."""

    steps: list[StepAnalysis]
    failure: Failure | None = None

    @property
    def hunks(self) -> list[HunkResult]:
        """Every hunk of every step."""
        return [h for s in self.steps for h in s.hunks]

    @property
    def unallowed(self) -> list[HunkResult]:
        """The hunks that no allowlist rule covers."""
        return [h for h in self.hunks if h.allow is None]

    @property
    def allowed(self) -> list[HunkResult]:
        """The hunks that an allowlist rule covers."""
        return [h for h in self.hunks if h.allow is not None]

    @property
    def drift_starts(self) -> list[int]:
        """The indexes of steps where drift starts."""
        return [s.step.index for s in self.steps if s.drift_start]

    @property
    def lagged(self) -> list[int]:
        """The indexes of steps that lagged."""
        return [s.step.index for s in self.steps if s.lagged]

    @property
    def telnet(self) -> list[int]:
        """The indexes of steps where the two sides' telnet sequences differ."""
        return [s.step.index for s in self.steps if s.telnet]

    @property
    def exit_code(self) -> int:
        """The exit code of the run: 2 if it failed, 1 if a hunk is not allowed, else 0."""
        if self.failure is not None:
            return 2
        return 1 if self.unallowed else 0


def analyze(run: RunRecord, allows: Sequence[Rule] | None = None) -> Analysis:
    """Compare both sides of every step in the run. Each differing hunk is matched against the allowlist rules."""
    steps: list[StepAnalysis] = []
    in_drift = False
    for step in run.steps:
        if step.kind == "seed":
            in_drift = False
        # The casts type the empty literals: ty does not carry a declared type into a tuple assignment.
        results, comparisons = cast("list[HunkResult]", []), cast("dict[str, normalize.Comparison]", {})

        def add(player: str | None, hunk: normalize.Hunk) -> None:
            hunk_id = "%d.%d" % (step.index, len(results) + 1)
            allow = allowlist.find(run.scenario, hunk, allows, step=step.label)
            results.append(HunkResult(hunk_id, step, player, hunk, allow))

        drift_start = False
        if step.rng is not None and step.rng.get("stock") != step.rng.get("port"):
            add(
                step.who,
                normalize.Hunk(
                    "rng", ["RNG calls: %s" % step.rng.get("port")], ["RNG calls: %s" % step.rng.get("stock")]
                ),
            )
            drift_start = not in_drift
            in_drift = True
        elif step.rng is not None:
            in_drift = False

        found = (step.trace or {}).get("diff")
        if found is not None:
            add(step.who, normalize.Hunk(TRACE_KIND, list(found["port"]), list(found["stock"])))

        timing = _timing_hunk(step)
        if timing is not None:
            add(step.who, timing)
            if results[-1].allow is not None:
                timing = None  # an allowed end-pass hunk covers that fact only, not the own player's others
        for player in dict.fromkeys([*step.arrivals, *step.closes]):
            if player == step.who and step.kind in OWN_TIMING_KINDS and timing is not None:
                continue  # the step's own timing hunk covers it
            sides = step.arrivals.get(player, {})
            stock, port = list(sides.get("stock") or []), list(sides.get("port") or [])
            if stock != port:
                add(player, normalize.Hunk("timing", [_arrival(port)], [_arrival(stock)]))
            sides = step.closes.get(player, {})
            if sides.get("stock") != sides.get("port"):
                add(player, normalize.Hunk("timing", [_closed(sides.get("port"))], [_closed(sides.get("stock"))]))

        for player, out in step.outputs.items():
            port, stock = out.get("port", ""), out.get("stock", "")
            if step.kind == "rng" and player == step.who:
                # The counts are compared above; the text would only repeat them.
                port, stock = RNG_RE.sub("RNG calls: N", port), RNG_RE.sub("RNG calls: N", stock)
            comparison = normalize.compare(port, stock)
            comparisons[player] = comparison
            for hunk in comparison.hunks:
                add(player, hunk)
        # A late prompt (or pager line) means the line waited; a late close
        # alone is a timing hunk, not a lag.
        lagged = step.kind in LAG_KINDS and any(
            passes is not None and passes > 1 and step.ends.get(side) != "closed"
            for side, passes in step.passes.items()
        )
        telnet = {
            player: sides
            for player, sides in step.iac.items()
            if list(sides.get("stock", [])) != list(sides.get("port", []))
        }
        steps.append(StepAnalysis(step, comparisons, results, drift_start, lagged, telnet))
    return Analysis(steps, run.failure)


def _arrival(passes: list[int]) -> str:
    """ "output at passes 1-3 5 7-8": runs of passes, or "no output"."""
    if not passes:
        return "no output"
    runs: list[tuple[int, int]] = []
    start = prev = passes[0]
    for cur in passes[1:]:
        if cur != prev + 1:
            runs.append((start, prev))
            start = cur
        prev = cur
    runs.append((start, prev))
    return "output at passes " + " ".join(str(a) if a == b else "%d-%d" % (a, b) for a, b in runs)


def _closed(at: int | None) -> str:
    """ "closed at pass N", or "not closed" in this step."""
    return "not closed" if at is None else "closed at pass %d" % at


def _timing_hunk(step: StepRecord) -> normalize.Hunk | None:
    """A hunk when the servers' prompts came at different passes."""
    if step.kind in TIMED:
        stock, port = step.passes.get("stock"), step.passes.get("port")
        if stock is not None and port is not None and stock != port:
            return normalize.Hunk("timing", ["ended at pass %d" % port], ["ended at pass %d" % stock])
    if step.kind == "login" and step.rounds:
        stock, port = step.rounds.get("stock", []), step.rounds.get("port", [])
        if stock != port:

            def line(rounds: list[int | None]) -> str:
                return "prompts at passes " + " ".join(map(str, rounds))

            return normalize.Hunk("timing", [line(port)], [line(stock)])
    return None


# --- rendering ---------------------------------------------------------------


def _visible(line: str) -> str:
    """Show control characters and trailing spaces, which markdown and
    editors would hide or eat."""
    line = "".join(chr(0x2400 + ord(c)) if ord(c) < 32 and c != "\t" else c for c in line)
    body = line.rstrip(" ")
    return body + "␠" * (len(line) - len(body))


def _fence(lines: list[str], lang: str = "text") -> str:
    longest = max((len(m) for line in lines for m in re.findall(r"`+", line)), default=0)
    fence = "`" * max(3, longest + 1)
    return "\n".join([fence + lang] + lines + [fence])


def _pre(lines: list[str]) -> str:
    return "<pre>" + "\n".join(html.escape(_visible(line), quote=False) for line in lines) + "</pre>"


def _cell(lines: list[str], width: int = 60) -> str:
    text = " / ".join(_visible(line) for line in lines) or "(none)"
    if len(text) > width:
        text = text[: width - 1] + "…"
    return text.replace("\\", "\\\\").replace("|", "\\|").replace("`", "'")


def _code(text: str) -> str:
    return "`%s`" % text if "`" not in text else "``%s``" % text


def _passes(step: StepRecord) -> tuple[str, str]:
    def one(side: str) -> str:
        value = step.passes.get(side)
        text = "never" if value is None and side in step.passes else ("-" if value is None else str(value))
        return "%s (%s)" % (text, step.ends[side]) if side in step.ends else text

    return one("stock"), one("port")


def _rng(step: StepRecord) -> str:
    if step.rng is None:
        return ""
    return "%s / %s" % (step.rng.get("stock"), step.rng.get("port"))


def _result(analysis_step: StepAnalysis) -> str:
    parts: list[str] = []
    if analysis_step.drift_start:
        parts.append("**DRIFT START**")
    bad = [h for h in analysis_step.hunks if h.allow is None]
    ok = [h for h in analysis_step.hunks if h.allow is not None]
    if bad:
        parts.append("%d hunk%s" % (len(bad), "" if len(bad) == 1 else "s"))
    if ok:
        parts.append("%d allowed" % len(ok))
    if any(h.hunk.kind == "timing" for h in analysis_step.hunks):
        parts.append("timing")
    if analysis_step.lagged:
        parts.append("lagged")
    if analysis_step.telnet:
        parts.append("telnet")
    return ", ".join(parts) or "same"


def _header(run: RunRecord, analysis: Analysis) -> list[str]:
    out = ["# Differential run: %s" % _code(run.scenario), ""]
    rows = [("Scenario", _code(run.scenario)), ("Seed", str(run.seed)), ("Epoch", str(run.epoch))]
    rows += [(key, str(value)) for key, value in run.info.items()]
    drift = analysis.drift_starts
    timing = sum(1 for h in analysis.unallowed if h.hunk.kind == "timing")
    trace = sum(1 for h in analysis.unallowed if h.hunk.kind == TRACE_KIND)
    result = "exit %d: %d hunk%s not allowed (%d timing, %d trace), %d allowed" % (
        analysis.exit_code,
        len(analysis.unallowed),
        "" if len(analysis.unallowed) == 1 else "s",
        timing,
        trace,
        len(analysis.allowed),
    )
    if drift:
        result += "; DRIFT START at step %s" % ", ".join(map(str, drift))
    if analysis.failure is not None:
        result += "; HARNESS FAILURE"
    rows.append(("Result", result))
    rows.append(("Lagged steps", ", ".join(map(str, analysis.lagged)) or "none"))
    rows.append(("Telnet differs", ", ".join(map(str, analysis.telnet)) or "none"))
    rows.append(("Steps", "%d, %d passes" % (len(run.steps), sum(s.total_passes for s in run.steps))))
    out += ["| | |", "|---|---|"] + ["| %s | %s |" % (k, v.replace("|", "\\|")) for k, v in rows] + [""]
    if analysis.failure is not None:
        failure = analysis.failure
        out += ["> **HARNESS FAILURE** at %s" % failure.line(), ""]
        if failure.log_tail:
            out += ["Last lines of the %s server's log:" % failure.server, ""]
            out += [_fence([_visible(line) for line in failure.log_tail.splitlines()]), ""]
    return out


def _summary(analysis: Analysis) -> list[str]:
    out = [
        "## Summary",
        "",
        "| Step | Command | Passes stock / port | RNG stock / port | Result |",
        "|---|---|---|---|---|",
    ]
    for item in analysis.steps:
        step = item.step
        stock, port = _passes(step)
        out.append(
            "| %d | %s | %s / %s | %s | %s |"
            % (step.index, _cell([step.label], 80), stock, port, _rng(step), _result(item))
        )
    return out + [""]


def _step_section(item: StepAnalysis) -> list[str]:
    step = item.step
    stock, port = _passes(step)
    out: list[str] = ["### Step %d: %s" % (step.index, _code(step.label)), ""]
    out.append("Passes: stock %s, port %s (ran %d)." % (stock, port, step.total_passes))
    if step.seed is not None:
        out.append("Seeded both servers with %d." % step.seed)
    if step.rng is not None:
        line = "RNG calls stock %s, port %s." % (step.rng.get("stock"), step.rng.get("port"))
        if item.drift_start:
            line += " **DRIFT START**"
        out.append(line)
    if step.trace is not None:
        out.append(_trace_counts(step.trace))
    if step.note:
        out.append(step.note)
    out.append("")
    if item.lagged:
        out += [
            "**lagged**: a prompt came after pass 1. The command waited on a wait state or behind an earlier "
            "line, so this step may hold other output, and a reply may land in a later step.",
            "",
        ]
    for h in item.hunks:
        if h.hunk.kind in ("rng", "timing"):
            status = "NOT ALLOWED" if h.allow is None else "allowed: %s" % h.allow.reason
            out += [
                "%s hunk %s%s: stock %s, port %s: %s"
                % (
                    h.hunk.kind.upper() if h.hunk.kind == "rng" else "Timing",
                    h.id,
                    " (%s)" % h.player if h.player else "",
                    _code(" / ".join(h.hunk.stock)),
                    _code(" / ".join(h.hunk.port)),
                    status,
                ),
                "",
            ]
    for h in item.hunks:
        if h.hunk.kind == TRACE_KIND:
            out += _trace_section(h, cast("TraceCheck", step.trace))  # a trace hunk comes only from step.trace
    for player, sides in item.telnet.items():
        out += [
            "Telnet differs for %s: stock %s; port %s."
            % (player, ", ".join(sides.get("stock", [])) or "none", ", ".join(sides.get("port", [])) or "none"),
            "",
        ]
    if not any(o.get("port") or o.get("stock") for o in step.outputs.values()):
        return out + ["No output.", ""]
    for player, comparison in item.comparisons.items():
        out += ["#### %s" % player, ""]
        hunks = [h for h in item.hunks if h.player == player and h.hunk.kind not in ("rng", "timing", TRACE_KIND)]
        if not hunks:
            lines = comparison.port_lines
            out += [
                "Same on both (%d lines)." % len(lines),
                "",
                "<details><summary>output</summary>",
                "",
                _fence([_visible(line) for line in lines]),
                "",
                "</details>",
                "",
            ]
            continue
        out += [
            "<table><tr><th>stock</th><th>port</th></tr>",
            "<tr><td>%s</td><td>%s</td></tr></table>" % (_pre(comparison.stock_lines), _pre(comparison.port_lines)),
            "",
        ]
        diff: list[str] = []
        for h in hunks:
            status = "NOT ALLOWED" if h.allow is None else "allowed: %s" % h.allow.reason
            diff.append("@@ hunk %s (%s) %s @@" % (h.id, h.hunk.kind, status))
            diff += ["-" + _visible(line) for line in h.hunk.stock]
            diff += ["+" + _visible(line) for line in h.hunk.port]
        out += [_fence(diff, "diff"), ""]
    return out


def _trace_counts(trace: TraceCheck) -> str:
    """One line: how many draws (the sum of n) in how many lines each
    trace held since the last check."""
    lines, draws = trace["lines"], trace["draws"]
    if lines["stock"] == lines["port"] and draws["stock"] == draws["port"]:
        same = "the same" if trace.get("diff") is None else "but they differ"
        return "RNG trace: %d draws in %d lines on both, %s." % (draws["stock"], lines["stock"], same)
    return "RNG trace: stock %d draws in %d lines, port %d draws in %d lines." % (
        draws["stock"],
        lines["stock"],
        draws["port"],
        lines["port"],
    )


def _trace_section(h: HunkResult, trace: TraceCheck) -> list[str]:
    """An RNG TRACE hunk: where the first different draw came from, and
    the draws around it on each side, next to each other. Stock's return
    addresses get the function addr2line names; the callers are context
    only and never compared."""
    found = cast("TraceDiff", trace["diff"])  # analyze makes a trace hunk only when the diff is not None
    index = found["index"]
    first = found["first"]  # scenario.compare_traces: the first draw shown
    callers = trace.get("callers") or {}
    where = trace.get("where") or {}

    def numbered(lines: list[str], resolve: bool) -> list[str]:
        out: list[str] = []
        for offset, line in enumerate(lines):
            at = first + offset
            fields = line.split()
            if resolve and len(fields) > 5 and fields[5] in callers:
                line = "%s (%s)" % (line, callers[fields[5]])
            out.append("%s %d %s" % (">" if at == index else " ", at + 1, line))
        return out or ["(no draws)"]

    return (
        [
            "RNG TRACE hunk %s%s: NOT ALLOWED. The first draw that differs is draw %d since the last check. "
            "It came from %s on stock and %s on the port. Only op, arguments, result and n are compared."
            % (
                h.id,
                " (%s)" % h.player if h.player else "",
                index + 1,
                where.get("stock", "?"),
                where.get("port", "?"),
            ),
            "",
        ]
        + (["callers not resolved: %s" % trace["callers_error"], ""] if trace.get("callers_error") else [])
        + [
            "<table><tr><th>stock</th><th>port</th></tr>",
            "<tr><td>%s</td><td>%s</td></tr></table>"
            % (_pre(numbered(found["stock"], True)), _pre(numbered(found["port"], False))),
            "",
        ]
    )


def _triage(analysis: Analysis) -> list[str]:
    out = [
        "## Triage",
        "",
        "One row per hunk that is not allowed. Class: %s (Diff Protocol)." % TRIAGE_CLASSES,
        "",
        "| Hunk | Step | Kind | Stock | Port | Class | Owner | Note |",
        "|---|---|---|---|---|---|---|---|",
    ]
    rows = analysis.unallowed
    for h in rows:
        out.append(
            "| %s | %s | %s | %s | %s | untriaged | | |"
            % (h.id, _cell([h.step.label], 40), h.hunk.kind, _cell(h.hunk.stock), _cell(h.hunk.port))
        )
    if not rows:
        out.append("| - | - | - | - | - | none | | |")
    return out + [""]


def render(run: RunRecord, analysis: Analysis) -> str:
    """The whole report of a run as markdown text, without trailing spaces."""
    out = _header(run, analysis) + _summary(analysis) + ["## Steps", ""]
    for item in analysis.steps:
        out += _step_section(item)
    out += _triage(analysis)
    text = "\n".join(out).rstrip("\n") + "\n"
    return "\n".join(line.rstrip(" ") for line in text.split("\n"))
