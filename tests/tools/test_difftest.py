"""The differential runner (tools/difftest), parity wave 4 Task 8.

The runner plays one scenario on the patched stock C server and on the
Python port at the same time, in lockstep, with the same RNG seed, and
diffs their transcripts.

The first half of this file tests the parts that need no server: the
normalizer, the allowlist, the report and scenario loading. The second
half boots both real servers. Those tests carry the ``stock_c`` marker
and skip when the C build is missing.
"""

import os
import pathlib
import re
import signal
import subprocess
import sys
import time
import types

import pytest

from tools.difftest import allowlist, normalize, report, scenario, servers

REPO = pathlib.Path(__file__).resolve().parents[2]
STOCK_BINARY = REPO / ".superpowers" / "stock_c" / "src" / "rom"
PLAN = REPO / "docs" / "superpowers" / "plans" / "2026-10-12-parity-wave-4.md"
BACKLOG = REPO / "docs" / "superpowers" / "plans" / "2026-10-12-parity-wave-5-backlog.md"

IAC, SB, SE, WILL, WONT, DO, DONT, GA = 255, 250, 240, 251, 252, 253, 254, 249
RULING = 'ruling: "The authenticator (TOTP) step is a port feature."'
ECHO, TTYPE, NAWS = 1, 24, 31


# --- normalize ---------------------------------------------------------------


def test_strip_iac_removes_every_negotiation_sequence():
    data = (
        b"Password: "
        + bytes([IAC, WILL, ECHO])
        + b"\n\r"
        + bytes([IAC, DO, TTYPE, IAC, DO, NAWS])
        + b"x"
        + bytes([IAC, SB, TTYPE, 1, IAC, SE])
        + b"<<20>> "
        + bytes([IAC, GA])
        + bytes([IAC, WONT, ECHO, IAC, DONT, NAWS])
    )
    assert normalize.strip_iac(data) == b"Password: \n\rx<<20>> "


def test_strip_iac_keeps_an_escaped_255_as_data():
    assert normalize.strip_iac(b"a" + bytes([IAC, IAC]) + b"b") == b"a\xffb"


def test_iac_filter_handles_a_sequence_split_across_reads():
    stream = normalize.IacFilter()
    out = stream.feed(b"one" + bytes([IAC]))
    out += stream.feed(bytes([WILL]))
    out += stream.feed(bytes([ECHO]) + b"two" + bytes([IAC, SB, NAWS, 0]))
    out += stream.feed(bytes([80, IAC]))
    out += stream.feed(bytes([SE]) + b"three")
    assert out == b"onetwothree"


def test_iac_filter_records_each_sequence_by_name_and_place():
    stream = normalize.IacFilter()
    out = stream.feed(
        b"ab" + bytes([IAC, WILL, ECHO]) + b"c" + bytes([IAC, SB, TTYPE, 1, IAC, SE, IAC, GA, IAC, DO, 99])
    )
    assert out == b"abc"
    assert stream.sequences == [(2, "WILL ECHO"), (3, "SB TTYPE"), (3, "GA"), (3, "DO 99")]


def test_strip_ansi_removes_color_and_cursor_escapes():
    text = "\x1b[1;31mred\x1b[0m plain \x1b[2J\x1b[Hhome\x1b7"
    assert normalize.strip_ansi(text) == "red plain home"


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("a\n\rb\n\r", "a\nb\n"),  # stock
        ("a\r\nb\r\n", "a\nb\n"),  # the port
        ("\n\r\n\r", "\n\n"),  # stock blank line
        ("\r\n\r\n", "\n\n"),  # the port's blank line
        ("a\nb", "a⏎LF\nb"),  # a bare LF (some stock lines) is marked, never equal to a full line end
        ("x\n\n\r", "x⏎LF\n\n"),  # stock "Adds ... affect.\n" then the "\n\r" before the prompt
        ("a\rb", "a\rb"),  # a lone CR is kept: it may be a real difference
    ],
)
def test_fix_newlines_maps_both_line_ends_to_one_newline(raw, expected):
    assert normalize.fix_newlines(raw) == expected


def test_strip_greeting_drops_everything_before_by_what_name():
    text = "   ROM art\n  lots of it\nBy what name do you wish to be known? "
    assert normalize.strip_greeting(text) == "By what name do you wish to be known? "
    assert normalize.strip_greeting("no greeting here") == "no greeting here"


def test_normalize_runs_every_step_in_order():
    raw = b"\x1b[1mART\x1b[0m\r\n" + bytes([IAC, DO, TTYPE]) + b"By what name do you wish to be known? "
    assert normalize.normalize(raw, greeting=True) == "By what name do you wish to be known? "
    assert normalize.normalize("You smile.\n\r\n\r<<20>> ") == "You smile.\n\n<<20>> "


def test_only_the_trailing_spaces_both_servers_send_are_stripped():
    port = "same \nport only \nboth differ  \nend\n<<20>>  "
    stock = "same \nport only\nboth differ \nend\n<<20>> "
    result = normalize.compare(port, stock)
    assert result.port_lines == ["same", "port only ", "both differ ", "end", "<<20>> "]
    assert result.stock_lines == ["same", "port only", "both differ", "end", "<<20>>"]
    assert [(h.kind, h.port, h.stock) for h in result.hunks] == [
        ("changed", ["port only ", "both differ "], ["port only", "both differ"]),
        ("changed", ["<<20>> "], ["<<20>>"]),
    ]


def test_shared_trailing_spaces_are_stripped_on_changed_lines_too():
    """A changed line pair keeps only its unshared trailing spaces, so the
    hunk shows the text difference, not a space both servers sent."""
    hunks = normalize.compare("Hello  \n<<1>>", "Hallo \n<<1>>").hunks
    assert [(h.port, h.stock) for h in hunks] == [(["Hello "], ["Hallo"])]


def test_compare_finds_each_hunk_with_its_kind():
    port = "a\nb\nextra\nc\nd"
    stock = "a\nB\nc\nd\nstock tail"
    hunks = normalize.compare(port, stock).hunks
    assert [(h.kind, h.port, h.stock) for h in hunks] == [
        ("changed", ["b", "extra"], ["B"]),
        ("stock only", [], ["stock tail"]),
    ]
    assert normalize.compare("same\n", "same\n").hunks == []


# --- allowlist ---------------------------------------------------------------


def _hunk(port, stock, kind="changed"):
    return normalize.Hunk(kind, port.split("\n") if port else [], stock.split("\n") if stock else [])


def test_an_allow_must_quote_its_ruling():
    with pytest.raises(ValueError, match="quote"):
        allowlist.Allow("*", ["x"], ["y"], "the port does this on purpose")
    with pytest.raises(ValueError, match="regex"):
        allowlist.Allow("*", ["("], ["y"], RULING)
    with pytest.raises(ValueError, match="list of line regexes"):
        allowlist.Allow("*", "x", ["y"], RULING)
    allowlist.Allow("*", ["x"], ["y"], RULING)


def test_an_allow_kind_must_name_a_real_hunk_kind():
    for bad in (None, "port-only", "timeing"):
        with pytest.raises(ValueError, match="kind"):
            allowlist.Allow("*", ["x"], ["y"], RULING, kind=bad)
    for good in ("*", "port only", "port*", "timing", "rng", "changed", "stock only"):
        allowlist.Allow("*", ["x"], ["y"], RULING, kind=good)


def test_a_line_regex_covers_a_lone_cr_only_when_it_names_it():
    """A lone CR moves the cursor back on a real terminal; a trailing ".*"
    must not quietly cover the text after it."""
    hunk = normalize.Hunk("changed", ["Hello\rWorld"], ["Hello"])
    loose = allowlist.Allow("*", [r"Hello.*"], [r"Hello"], RULING)
    named = allowlist.Allow("*", [r"Hello\rWorld"], [r"Hello"], RULING)
    assert allowlist.find("smoke", hunk, [loose]) is None
    assert allowlist.find("smoke", hunk, [named]) is named


def test_a_lone_cr_must_be_matched_as_a_cr_at_its_place():
    """Naming the CR somewhere in the regex is not enough: the CR in the
    line must be matched as a CR, at its place, not by a wildcard."""
    hunk = normalize.Hunk("changed", ["Hello\rWorld"], ["Hello"])
    for regex in (r"Hello.*|\r", r"Hello(\r|.)World", r"Hello.World", r"Hello\sWorld"):
        allow = allowlist.Allow("*", [regex], [r"Hello"], RULING)
        assert allowlist.find("smoke", hunk, [allow]) is None, regex
    for regex in (r"Hello\r.*", r"Hello[\r]World"):
        allow = allowlist.Allow("*", [regex], [r"Hello"], RULING)
        assert allowlist.find("smoke", hunk, [allow]) is allow, regex


def test_a_lone_cr_can_be_named_with_a_raw_cr_too():
    hunk = normalize.Hunk("changed", ["Hello\rWorld"], ["Hello"])
    raw = allowlist.Allow("*", ["Hello\rWorld"], [r"Hello"], RULING)  # a real CR, not backslash-r
    assert allowlist.find("smoke", hunk, [raw]) is raw
    two = normalize.Hunk("changed", ["a\rb\rc"], ["Hello"])
    first_only = allowlist.Allow("*", ["a\rb.c"], [r"Hello"], RULING)
    assert allowlist.find("smoke", two, [first_only]) is None, "each CR must be matched as a CR"


def test_no_character_class_that_also_matches_a_printable_character_can_cover_a_lone_cr():
    """Fail-closed: a negated class, or a class that adds a space or a LF
    to the CR, could stand for other text in the CR's place."""
    hunk = normalize.Hunk("changed", ["Hello\rWorld"], ["Hello"])
    for regex in (r"Hello[^\nx ]*", r"Hello[ \r]World", r"Hello[\r\n]World"):
        allow = allowlist.Allow("*", [regex], [r"Hello"], RULING)
        assert allowlist.find("smoke", hunk, [allow]) is None, regex


def test_an_allow_matches_by_scenario_glob_kind_and_each_line_in_full():
    allow = allowlist.Allow("smoke*", [r"Port says \w+"], [r"Stock says \w+"], RULING)
    hunk = _hunk("Port says hi", "Stock says hi")
    assert allowlist.find("smoke", hunk, [allow]) is allow
    assert allowlist.find("smoke-two", hunk, [allow]) is allow
    assert allowlist.find("login", hunk, [allow]) is None
    assert allowlist.find("smoke", _hunk("Port says hi", "Other"), [allow]) is None
    # The regex must account for the whole line, not a piece of it.
    assert allowlist.find("smoke", _hunk("Port says hi there", "Stock says hi"), [allow]) is None
    # One regex per line: two lines need two regexes, in order.
    two = allowlist.Allow("*", [r"Port says", r"hi there"], [r"Stock says hi"], RULING)
    assert allowlist.find("smoke", _hunk("Port says\nhi there", "Stock says hi"), [two]) is two
    assert allowlist.find("smoke", _hunk("Port says hi there", "Stock says hi"), [two]) is None
    # The hunk kind: any by default, or the one named.
    changed = allowlist.Allow("*", [r"x"], [r"y"], RULING, kind="changed")
    assert allowlist.find("smoke", _hunk("x", "y", "changed"), [changed]) is changed
    assert allowlist.find("smoke", _hunk("x", "y", "timing"), [changed]) is None


def test_a_one_line_allow_does_not_cover_a_hunk_with_an_extra_line():
    """difflib merges neighbouring changed lines into one hunk. An Allow
    written for the terminal line must not also cover a real diff merged
    next to it."""
    allow = allowlist.Allow("*", ["", "", r"Terminal Type is ANSI \(80 columns, 24 rows\)"], [], RULING)
    alone = normalize.Hunk("port only", ["", "", "Terminal Type is ANSI (80 columns, 24 rows)"], [])
    merged = normalize.Hunk(
        "port only", ["", "", "Terminal Type is ANSI (80 columns, 24 rows)", "You have 50 extra gold."], []
    )
    assert allowlist.find("smoke", alone, [allow]) is allow
    assert allowlist.find("smoke", merged, [allow]) is None


def test_no_line_regex_can_reach_into_a_neighbouring_line():
    alone = normalize.Hunk("port only", ["", "Terminal Type is ANSI (80 columns, 24 rows)"], [])
    merged = normalize.Hunk(
        "port only", ["", "Terminal Type is ANSI (80 columns, 24 rows)", "You have 50 extra gold."], []
    )
    for regex in (r"\nTerminal Type is ANSI.*", r".*Terminal Type is ANSI.*", r"\s*Terminal Type is ANSI.*\s*.*"):
        allow = allowlist.Allow("*", [regex], [], RULING)
        assert allowlist.find("smoke", alone, [allow]) is None, regex
        assert allowlist.find("smoke", merged, [allow]) is None, regex
    dot_star = allowlist.Allow("*", [r".*"], [], RULING)
    assert allowlist.find("smoke", normalize.Hunk("port only", ["a", "b", "c"], []), [dot_star]) is None


def test_an_empty_side_matches_only_an_empty_side():
    allow = allowlist.Allow("*", [r"extra"], [], RULING)
    assert allowlist.find("smoke", _hunk("extra", "", "port only"), [allow]) is allow
    assert allowlist.find("smoke", _hunk("extra", "You feel hungry."), [allow]) is None
    x_only = allowlist.Allow("*", [r"X"], [], RULING)
    assert allowlist.find("smoke", normalize.Hunk("changed", ["X"], [""]), [x_only]) is None, (
        "one blank line is not none"
    )
    one_blank = allowlist.Allow("*", [r""], [], RULING)
    assert allowlist.find("smoke", normalize.Hunk("port only", ["", ""], []), [one_blank]) is None
    lax = allowlist.Allow("*", [], [], RULING)
    assert allowlist.find("smoke", normalize.Hunk("rng", ["RNG calls: 9"], ["RNG calls: 8"]), [lax]) is None


def test_an_allow_quote_must_be_a_real_ruling_of_twenty_characters_or_more():
    with pytest.raises(ValueError, match="quote"):
        allowlist.Allow("*", ["x"], ["y"], 'ruling: "item 1"')  # too short to name a ruling
    with pytest.raises(ValueError, match="quote"):
        allowlist.Allow("*", ["x"], ["y"], 'ruling: "The port may do anything it likes here."')  # not a ruling
    with pytest.raises(ValueError, match="quote"):
        # 23 characters as typed, but only "Bans are by IP" (14) once the white space is squashed.
        allowlist.Allow("*", ["x"], ["y"], 'ruling: "Bans   are   by    IP"')
    allowlist.Allow("*", ["x"], ["y"], 'ruling: "The connection greeting art."')


def _ruling_text():
    """The Global Constraints section of the plan, and the wave-5 backlog."""
    plan = PLAN.read_text()
    start = plan.index("## Global Constraints")
    end = plan.index("\n## ", start + 1)
    text = plan[start:end]
    if BACKLOG.is_file():
        text += BACKLOG.read_text()
    return " ".join(text.split())


def test_every_shipped_allow_quotes_a_real_ruling_or_backlog_item():
    rulings = _ruling_text()
    for allow in allowlist.ALLOWS:
        quotes = allowlist.quotes(allow.reason)
        assert quotes, allow
        for quote in quotes:
            assert " ".join(quote.split()) in rulings, "not a ruling: %r" % quote


# --- report ------------------------------------------------------------------


def _step(index, label, kind="cmd", who="Mort", port="", stock="", rng=None, passes=(1, 1)):
    step = report.StepRecord(index=index, label=label, kind=kind, who=who)
    step.outputs[who] = {"port": port, "stock": stock}
    step.passes = {"stock": passes[0], "port": passes[1]}
    step.total_passes = max(passes)
    if rng is not None:
        step.rng = {"stock": rng[0], "port": rng[1]}
    return step


def _run(*steps, failure=None):
    run = report.RunRecord(scenario="unit", seed=7, epoch=1700000000)
    run.steps.extend(steps)
    run.failure = failure
    return run


def test_report_marks_the_first_rng_divergence_after_each_seed_as_drift_start():
    run = _run(
        _step(1, "Imp: rngseed 5", kind="seed", who="Imp", port="<<20>> ", stock="<<20>> "),
        _step(2, "Imp: rngstat", kind="rng", who="Imp", rng=(3, 3)),
        _step(3, "Imp: rngstat", kind="rng", who="Imp", rng=(9, 8)),
        _step(4, "Imp: rngstat", kind="rng", who="Imp", rng=(12, 10)),
        _step(5, "Imp: rngseed 6", kind="seed", who="Imp"),
        _step(6, "Imp: rngstat", kind="rng", who="Imp", rng=(4, 5)),
    )
    analysis = report.analyze(run, allows=[])
    assert analysis.drift_starts == [3, 6]
    text = report.render(run, analysis)
    sections = _sections(text)
    assert "DRIFT START" in sections[3] and "DRIFT START" in sections[6]
    assert "DRIFT START" not in sections[2] + sections[4]
    assert "RNG calls stock 9, port 8" in sections[3]
    assert "9 / 8" in text  # the summary table: stock / port
    assert analysis.exit_code == 1


def _sections(text):
    """The report's per-step sections, by step number."""
    parts = re.split(r"^### Step (\d+)", text, flags=re.M)
    return {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}


def test_report_shows_both_outputs_side_by_side_only_when_they_differ():
    same = "You are carrying:\n     Nothing.\n\n<<20>> "
    run = _run(
        _step(1, "Mort: inventory", port=same, stock=same),
        _step(2, "Mort: look", port="The Temple\nA <b>.\n<<20>> ", stock="The Temple\nA bed.\n<<20>> "),
    )
    analysis = report.analyze(run, allows=[])
    text = report.render(run, analysis)
    step1, step2 = _sections(text)[1], _sections(text)[2]
    assert "<table>" not in step1 and "Same on both" in step1
    assert "<table>" in step2
    assert "A &lt;b&gt;." in step2, "HTML in the outputs is escaped"
    assert "-A bed." in step2 and "+A <b>." in step2  # the hunk, stock "-", port "+"
    assert "2.1" in text  # the hunk id in the triage table
    assert analysis.exit_code == 1


def test_report_shows_a_one_sided_trailing_space():
    run = _run(_step(1, "Mort: look", port="Hi \n<<1>> ", stock="Hi\n<<1>> "))
    text = report.render(run, report.analyze(run, allows=[]))
    assert "+Hi␠" in text
    assert not any(line.endswith(" ") for line in text.splitlines()), "the report has no raw trailing space"


def test_allowed_hunks_give_exit_code_zero_and_name_their_reason():
    allow = allowlist.Allow("uni*", [r"A <b>\."], [r"A bed\."], RULING)
    run = _run(_step(1, "Mort: look", port="A <b>.\n<<20>> ", stock="A bed.\n<<20>> "))
    analysis = report.analyze(run, allows=[allow])
    assert analysis.exit_code == 0
    assert "The authenticator (TOTP) step is a port feature." in report.render(run, analysis)


def test_rng_counts_can_be_allowed_too():
    allow = allowlist.Allow("*", [r"RNG calls: 9"], [r"RNG calls: 8"], RULING, kind="rng")
    run = _run(_step(1, "Imp: rngstat", kind="rng", who="Imp", rng=(8, 9)))
    assert report.analyze(run, allows=[allow]).exit_code == 0


def test_a_failure_names_the_step_and_the_server_and_gives_exit_code_two():
    failure = report.Failure(
        step_index=4, step_label="Mort: look", server="stock", message="server exited with code -9", log_tail="boom"
    )
    run = _run(_step(1, "Mort: look", port="x", stock="x"), failure=failure)
    analysis = report.analyze(run, allows=[])
    assert analysis.exit_code == 2
    text = report.render(run, analysis)
    assert "HARNESS FAILURE" in text
    assert "step 4 (Mort: look): stock: server exited with code -9" in text
    assert "boom" in text


def test_drift_start_again_after_the_counts_agree_without_a_reseed():
    """Equal counts after the same seed mean the same generator state, so
    a later mismatch is a new drift."""
    run = _run(
        _step(1, "Imp: rngseed 5", kind="seed", who="Imp"),
        _step(2, "Imp: rngstat", kind="rng", who="Imp", rng=(9, 8)),
        _step(3, "Imp: rngstat", kind="rng", who="Imp", rng=(12, 12)),
        _step(4, "Imp: rngstat", kind="rng", who="Imp", rng=(14, 13)),
    )
    assert report.analyze(run, allows=[]).drift_starts == [2, 4]


def test_an_rng_step_gives_one_hunk_not_a_second_text_hunk():
    step = _step(1, "Imp: rngstat", kind="rng", who="Imp", rng=(8, 9))
    step.outputs["Imp"] = {"port": "RNG calls: 9\n\n<<20>> ", "stock": "RNG calls: 8\n\n<<20>> "}
    hunks = report.analyze(_run(step), allows=[]).hunks
    assert [h.hunk.kind for h in hunks] == ["rng"]


def test_a_timing_difference_alone_is_a_hunk():
    run = _run(_step(1, "Mort: kick", port="x\n<<20>> ", stock="x\n<<20>> ", passes=(1, 13)))
    analysis = report.analyze(run, allows=[])
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in analysis.hunks] == [
        ("timing", ["ended at pass 13"], ["ended at pass 1"])
    ]
    assert analysis.exit_code == 1
    text = report.render(run, analysis)
    row = [line for line in text.splitlines() if line.startswith("| 1 |")][0]
    assert "timing" in row
    assert "1 timing" in text.split("## Summary")[0]
    allow = allowlist.Allow("*", [r"ended at pass 13"], [r"ended at pass 1"], RULING, kind="timing")
    assert report.analyze(run, allows=[allow]).exit_code == 0


def test_a_login_with_different_prompt_timing_is_a_hunk():
    step = _step(1, "login Mort", kind="login", port="a", stock="a", passes=(13, 13))
    step.rounds = {"stock": [2, 1, 1], "port": [1, 1, 1]}
    hunks = report.analyze(_run(step), allows=[]).hunks
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", ["prompts at passes 1 1 1"], ["prompts at passes 2 1 1"])
    ]


def test_an_rng_step_gets_timing_hunks_and_lag_flags_too():
    timing = report.analyze(_run(_step(1, "Imp: rngstat", kind="rng", who="Imp", rng=(5, 5), passes=(1, 3))), [])
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in timing.hunks] == [
        ("timing", ["ended at pass 3"], ["ended at pass 1"])
    ]
    lagged = report.analyze(_run(_step(1, "Imp: rngstat", kind="rng", who="Imp", rng=(5, 5), passes=(2, 2))), [])
    assert lagged.steps[0].lagged is True


def test_a_prompt_at_pass_two_is_already_a_lag():
    analysis = report.analyze(_run(_step(1, "Mort: look", port="x", stock="x", passes=(2, 2))), allows=[])
    assert analysis.steps[0].lagged is True


def test_steps_and_drains_with_output_at_the_same_passes_have_no_timing_hunk():
    step = _step(1, "step 5", kind="step", port="", stock="", passes=(5, 5))
    step.arrivals = {"Mort": {"stock": [2, 4], "port": [2, 4]}}
    assert report.analyze(_run(step), allows=[]).hunks == []


def test_output_that_arrives_at_different_passes_in_a_step_or_drain_is_a_timing_hunk():
    for kind in ("step", "drain"):
        step = _step(1, "final drain", kind=kind, port="Boo\n", stock="Boo\n", passes=(60, 60))
        step.arrivals = {"Mort": {"stock": [10], "port": [12]}}
        hunks = report.analyze(_run(step), allows=[]).hunks
        assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
            ("timing", "Mort", ["output at passes 12"], ["output at passes 10"])
        ], kind


def test_output_at_different_middle_passes_is_a_timing_hunk():
    step = _step(1, "step 12", kind="step", port="a\nb\nc\n", stock="a\nb\nc\n", passes=(12, 12))
    step.arrivals = {"Mort": {"stock": [3, 7, 12], "port": [3, 9, 12]}}
    hunks = report.analyze(_run(step), allows=[]).hunks
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", ["output at passes 3 9 12"], ["output at passes 3 7 12"])
    ]


def test_arrival_passes_are_written_as_runs():
    step = _step(1, "step 9", kind="step", passes=(9, 9))
    step.arrivals = {"Mort": {"stock": [1, 2, 3, 5, 7, 8], "port": []}}
    hunks = report.analyze(_run(step), allows=[]).hunks
    assert [(h.hunk.port, h.hunk.stock) for h in hunks] == [(["no output"], ["output at passes 1-3 5 7-8"])]


def test_a_seed_step_at_different_passes_is_a_timing_hunk_in_the_report():
    """The session refuses such a seed (a harness failure); the failed
    step still goes in the report, and must show the timing."""
    step = _step(1, "Imp: rngseed 5", kind="seed", who="Imp", passes=(1, 3))
    assert [h.hunk.kind for h in report.analyze(_run(step), allows=[]).hunks] == ["timing"]


@pytest.mark.parametrize("kind", ["seed", "rng"])
def test_a_seed_or_rng_step_with_a_timing_hunk_does_not_compare_its_own_players_arrivals_again(kind):
    step = _step(1, "Imp: x", kind=kind, who="Imp", rng=(5, 5) if kind == "rng" else None, passes=(1, 3))
    step.arrivals = {"Imp": {"stock": [1], "port": [3]}}
    hunks = report.analyze(_run(step), allows=[]).hunks
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", ["ended at pass 3"], ["ended at pass 1"])
    ]


def test_a_seed_step_whose_prompt_came_at_pass_two_is_a_lag():
    analysis = report.analyze(_run(_step(1, "Imp: rngseed 5", kind="seed", who="Imp", passes=(2, 2))), allows=[])
    assert analysis.steps[0].lagged is True


def test_a_command_whose_prompt_came_after_pass_one_is_flagged_lagged():
    run = _run(
        _step(1, "Mort: look", port="x\n<<20>> ", stock="x\n<<20>> ", passes=(49, 49)),
        _step(2, "Mort: look", port="x\n<<20>> ", stock="x\n<<20>> ", passes=(1, 1)),
    )
    analysis = report.analyze(run, allows=[])
    assert [s.lagged for s in analysis.steps] == [True, False]
    assert analysis.exit_code == 0, "a lag on both servers is not a diff"
    text = report.render(run, analysis)
    rows = [line for line in text.splitlines() if line.startswith("| 1 |") or line.startswith("| 2 |")]
    assert "lagged" in rows[0] and "lagged" not in rows[1]
    assert "lagged" in _sections(text)[1]


def test_a_late_close_is_a_timing_hunk_but_not_a_lag():
    step = _step(1, "Mort: quit", port="Alas.\n", stock="Alas.\n", passes=(1, 2))
    step.ends = {"stock": "closed", "port": "closed"}
    analysis = report.analyze(_run(step), allows=[])
    assert [h.hunk.kind for h in analysis.hunks] == ["timing"]
    assert analysis.steps[0].lagged is False
    assert "stock 1 (closed), port 2 (closed)" in report.render(_run(step), analysis)


def test_cmd_records_how_each_server_ended_the_step():
    s, run = _session({1: "Alas.\r\n"}, {1: "Alas.\r\n"})
    s.players["Mort"]["stock"].closed_at = 1
    s.players["Mort"]["port"].closed_at = 2
    s.cmd("Mort", "quit")
    assert run.steps[-1].ends == {"stock": "closed", "port": "closed"}
    assert run.steps[-1].passes == {"stock": 1, "port": 2}


def test_report_notes_telnet_sequences_that_differ_without_changing_the_exit_code():
    step = _step(1, "login Mort", kind="login", port="a", stock="a")
    step.iac = {"Mort": {"stock": ["WILL ECHO", "WONT ECHO"], "port": ["DO TTYPE", "WILL ECHO", "WONT ECHO"]}}
    same = _step(2, "Mort: look", port="b", stock="b")
    same.iac = {"Mort": {"stock": ["GA"], "port": ["GA"]}}
    run = _run(step, same)
    analysis = report.analyze(run, allows=[])
    assert analysis.exit_code == 0
    sections = _sections(report.render(run, analysis))
    assert "Telnet differs" in sections[1] and "DO TTYPE" in sections[1]
    assert "Telnet differs" not in sections[2]


def test_report_lists_passes_per_server():
    run = _run(_step(1, "Mort: look", port="a", stock="a", passes=(2, 1)))
    text = report.render(run, report.analyze(run, allows=[]))
    assert "stock 2, port 1" in text


# --- scenario loading --------------------------------------------------------


def test_load_finds_a_shipped_scenario_by_name():
    module = scenario.load("smoke")
    assert callable(module.steps)
    assert scenario.scenario_name("smoke") == "smoke"


def test_load_reads_a_scenario_file_by_path(tmp_path):
    path = tmp_path / "mine.py"
    path.write_text("def steps(s):\n    s.step(1)\n")
    module = scenario.load(str(path))
    calls = []
    module.steps(types.SimpleNamespace(step=calls.append))
    assert calls == [1]
    assert scenario.scenario_name(str(path)) == "mine"


def test_load_refuses_a_module_without_steps(tmp_path):
    path = tmp_path / "empty.py"
    path.write_text("x = 1\n")
    with pytest.raises(scenario.ScenarioError, match="steps"):
        scenario.load(str(path))
    with pytest.raises(scenario.ScenarioError, match="no scenario"):
        scenario.load("no_such_scenario")


def test_load_refuses_a_file_that_is_not_a_python_module(tmp_path, capsys):
    """Wave 7 Task 18: a path with no Python suffix has no module spec
    (importlib.util.spec_from_file_location returns None). load raised an
    AttributeError for it, so the runner died with a traceback. It is a
    ScenarioError: the runner prints it and exits 2."""
    from tools.difftest import __main__ as cli

    path = tmp_path / "notes.txt"
    path.write_text("def steps(s):\n    s.step(1)\n")
    with pytest.raises(scenario.ScenarioError, match="not a Python module"):
        scenario.load(str(path))
    assert cli.run_scenario(str(path), report_path=tmp_path / "report.md") == 2
    assert "difftest: scenario file %s is not a Python module" % path in capsys.readouterr().err


def test_login_answers_match_only_the_last_line():
    rules = scenario.login_rules("Harness", "pw12345", {r"What is your race": "elf"})
    assert scenario.answer_for("blah\nWhat is your race (help for more information)? ", rules) == "elf"
    assert scenario.answer_for("Did I get that right, Harness (Y/N)? ", rules) == "y"
    assert scenario.answer_for("Password: ", rules) == "pw12345"
    assert scenario.answer_for("Your password was\nnot asked yet", rules) is None
    assert scenario.answer_for("[Hit Return to continue]\n", rules) == ""


def test_a_list_answer_sends_its_lines_in_order_per_server_then_stops_matching():
    """Task 11: a nanny prompt that comes back (a refused answer, the
    customize menu) gets the next line of its list each time, counted per
    server; a used-up list falls through to the later rules."""
    rules = scenario.login_rules("Harness", "pw12345", {r"What is your race": ["help", "xyz", "elf"]})
    stock, port = {}, {}
    prompt = "What is your race (help for more information)? "
    assert [scenario.answer_for(prompt, rules, stock) for _ in range(3)] == ["help", "xyz", "elf"]
    assert scenario.answer_for(prompt, rules, port) == "help", "each server keeps its own count"
    assert scenario.answer_for(prompt, rules, stock) == "human", "a used-up list falls through to the default"
    assert scenario.answer_for("Did I get that right, Harness (Y/N)? ", rules, stock) == "y"


def test_login_answers_a_repeated_prompt_from_its_list(monkeypatch):
    s, run = _session({}, {})
    del s.players["Mort"]
    replies = [
        "What is your race (help for more information)? ",
        "That is not a valid race.\nWhat is your race? (help for more information) ",
        "Welcome.\n<20hp 100m 100mv> ",
        "Prompt set to <<%h>>\n<<20>> ",
    ]
    clients = {}

    def client(side, port, timeout):
        clients[side] = _NannyClient(s.servers[side], 1, list(replies))
        return clients[side]

    monkeypatch.setattr(scenario, "Client", client)
    s.login("Mort", answers={r"What is your race": ["xyz", "elf"]})
    for side in ("stock", "port"):
        assert clients[side].sent == ["Mort", "xyz", "elf", "prompt <<%h>>"]


def _nanny_clients(s, monkeypatch, replies, closes_at=None):
    clients = {}

    def client(side, port, timeout):
        clients.setdefault(side, []).append(_NannyClient(s.servers[side], s.servers[side].passes + 1, list(replies)))
        if closes_at is not None:
            clients[side][-1].closed_at = s.servers[side].passes + closes_at
        return clients[side][-1]

    monkeypatch.setattr(scenario, "Client", client)
    return clients


def test_a_login_that_should_be_refused_ends_at_the_close(monkeypatch):
    """Task 11: ``closes=True`` is a login the server refuses (wizlock,
    a wrong password): it ends when the server closes the connection,
    sets no sentinel prompt, and the player is gone."""
    s, run = _session({}, {})
    del s.players["Mort"]
    clients = _nanny_clients(s, monkeypatch, ["The game is wizlocked.\n\r"], closes_at=2)
    s.login("Mort", closes=True)
    assert len(run.steps) == 1, "no sentinel prompt step"
    step = run.steps[0]
    assert step.passes == {"stock": 2, "port": 2}
    assert step.outputs["Mort"]["stock"].endswith("The game is wizlocked.\n[connection closed]\n")
    assert "Mort" not in s.players
    for side in ("stock", "port"):
        assert clients[side][0].sent == ["Mort"]


def test_a_login_that_closes_without_closes_is_a_harness_failure(monkeypatch):
    s, run = _session({}, {})
    del s.players["Mort"]
    _nanny_clients(s, monkeypatch, ["The game is wizlocked.\n"], closes_at=2)
    with pytest.raises(servers.HarnessError, match="closed during login"):
        s.login("Mort")


def test_a_login_with_until_stops_at_that_nanny_prompt(monkeypatch):
    """Wave 5 Task 11: ``until=`` ends the login at the first nanny prompt
    its regex matches, on each server. The connection stays open at that
    prompt, so ``send`` can answer it later and ``sockets`` can list it.
    No sentinel prompt is set (there is no game prompt yet)."""
    s, run = _session({}, {})
    del s.players["Mort"]
    clients = _nanny_clients(s, monkeypatch, ["Password: ", "Welcome.\n<20hp 100m 100mv> "])
    s.login("Mort", player="AtPassword", until=r"^Password: *$")
    assert len(run.steps) == 1, "no sentinel prompt step"
    step = run.steps[0]
    assert step.label == "login Mort as AtPassword, up to /^Password: *$/"
    assert step.passes == {"stock": 2, "port": 2}
    assert step.outputs["AtPassword"]["stock"] == "By what name do you wish to be known? Password: "
    assert "AtPassword" in s.players
    for side in ("stock", "port"):
        assert clients[side][0].sent == ["Mort"], "nothing is sent at the prompt it stops at"


def test_a_login_with_until_can_stop_at_the_name_prompt(monkeypatch):
    s, run = _session({}, {})
    del s.players["Mort"]
    clients = _nanny_clients(s, monkeypatch, [])
    s.login("Mort", player="AtName", until=r"^By what name")
    assert run.steps[0].label == "login Mort as AtName, up to /^By what name/"
    assert "AtName" in s.players
    for side in ("stock", "port"):
        assert clients[side][0].sent == []


def test_a_login_with_until_refuses_closes_and_imp(monkeypatch):
    s, run = _session({}, {})
    del s.players["Mort"]
    for extra in ({"closes": True}, {"imp": True}):
        with pytest.raises(scenario.ScenarioError, match="until"):
            s.login("Mort", until=r"^Password", **extra)
    assert run.steps == []


def test_a_second_connection_for_one_character_logs_in_under_its_own_player_name(monkeypatch):
    """Task 11: ``player=`` names the connection in the session, so the
    same character can connect twice (stock check_playing)."""
    s, run = _session({}, {})
    replies = ["Password: ", "Welcome.\n<20hp 100m 100mv> ", "Prompt set to <<%h>>\n<<20>> "]
    clients = _nanny_clients(s, monkeypatch, replies)
    s.login("Mort", player="Mort2")
    assert set(s.players) == {"Mort", "Mort2"}
    assert run.steps[0].label == "login Mort as Mort2"
    assert clients["stock"][0].sent == ["Mort", scenario.DEFAULT_PASSWORD, "prompt <<%h>>"]
    with pytest.raises(scenario.ScenarioError, match="already logged in"):
        s.login("Other", player="Mort2")


def test_drop_hangs_up_on_both_servers_and_runs_passes(monkeypatch):
    """Task 11: ``drop`` closes the player's sockets, as a client that
    hangs up, and runs passes so each server notices (stock comm.c
    739-746: the read fails, close_socket)."""
    s, run = _players_session(
        {"Mort": ({}, {}), "Imp": ({1: "Mort has lost his link.\n\r"}, {1: "Mort has lost his link.\r\n"})}
    )
    closed = []
    for client in s.players["Mort"].values():
        client.close = lambda c=client: closed.append(c.server.name)
    s.drop("Mort")
    step = run.steps[-1]
    assert step.label == "Mort: drop" and step.kind == "drop"
    assert sorted(closed) == ["port", "stock"]
    assert "Mort" not in s.players
    assert step.outputs["Imp"]["stock"] == "Mort has lost his link.\n"
    assert step.total_passes == scenario.DROP_PASSES


def test_a_new_connections_close_is_reported_even_if_python_reuses_the_object_id(monkeypatch):
    """Task 11: the close mark was keyed by id(client). A closed client's
    object is freed, and the next connection's object may get its id, so
    its close was never marked "[connection closed]". Each login now gives
    its connection a number of its own."""
    s, run = _session({}, {})
    del s.players["Mort"]
    replies = ["The game is wizlocked.\n\r"]
    fakes = {side: _NannyClient(s.servers[side], 1, replies) for side in ("stock", "port")}

    def same_object(side, port, timeout):  # what an id() reuse looks like to the session
        fake = fakes[side]
        fake.closed, fake.replies, fake.text = False, list(replies), ""
        fake.script[s.servers[side].passes + 1] = "By what name do you wish to be known? "
        fake.closed_at = s.servers[side].passes + 2
        return fake

    monkeypatch.setattr(scenario, "Client", same_object)
    s.login("Mort", closes=True)
    s.login("Mort", closes=True)
    for step in run.steps:
        assert step.outputs["Mort"]["stock"].endswith("[connection closed]\n"), step.label


def test_send_runs_a_fixed_number_of_passes_and_compares_the_output():
    """Task 11: ``prompt`` with no argument turns the prompt off, so no
    sentinel ends the step; ``send`` runs n passes instead."""
    s, run = _session({1: "You will no longer see prompts.\n\r\n\r"}, {2: "You will no longer see prompts.\r\n\r\n"})
    s.send("Mort", "prompt", passes=3)
    step = run.steps[-1]
    assert step.label == "Mort: prompt" and step.kind == "send"
    assert s.players["Mort"]["stock"].sent == ["prompt"] and s.players["Mort"]["port"].sent == ["prompt"]
    assert step.total_passes == 3 and step.passes == {"stock": 3, "port": 3}
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", ["output at passes 2"], ["output at passes 1"])
    ]


def test_prompt_detectors():
    assert scenario.at_sentinel("You smile.\n\n<<20>> ")
    assert scenario.at_sentinel("<<-3>> ")
    assert not scenario.at_sentinel("<<20>> \nmore text")
    assert scenario.at_game_prompt("Welcome.\n\n<20hp 100m 100mv> ")
    assert scenario.at_pager("line\n[Hit Return to continue]\n")


# --- the session, with fake servers --------------------------------------------


class _FakeServer:
    def __init__(self, name):
        self.name = name
        self.port = 0
        self.passes = 0

    def send_steps(self, n):
        pass

    def wait_acks(self, n):
        self.passes += n


class _FakeClient:
    """Gets ``script[k]`` after pass k (1-based). A script value is text,
    or a list of parts: text, and lists of telnet sequence names that
    arrive at that place."""

    def __init__(self, server, script):
        self.server = server
        self.script = dict(script)
        self.text = ""
        self.closed = False
        self.sent = []
        self.sequences = []

    def send_line(self, line):
        self.sent.append(line)

    closed_at = None
    late = None  # pass -> text that only a waiting read (the end-of-step grace) picks up
    late_close = None  # pass from which only a waiting read sees the close

    def pump(self, wait=0.0):
        if wait and self.late and self.server.passes in self.late:
            self.text += self.late.pop(self.server.passes)
        if wait and self.late_close is not None and self.server.passes >= self.late_close:
            self.closed = True
        parts = self.script.pop(self.server.passes, "")
        for part in [parts] if isinstance(parts, str) else parts:
            if isinstance(part, str):
                self.text += part
            else:
                self.sequences += [(len(self.text), name) for name in part]
        if self.closed_at is not None and self.server.passes >= self.closed_at:
            self.closed = True

    def close(self):
        pass


def _session(stock_script, port_script, cap=200):
    return _players_session({"Mort": (stock_script, port_script)}, cap=cap)


def _players_session(scripts, cap=200):
    """A session with fake servers and one fake player per name:
    ``scripts`` maps a name to its (stock script, port script)."""
    servers = {"stock": _FakeServer("stock"), "port": _FakeServer("port")}
    run = report.RunRecord(scenario="unit", seed=1, epoch=0)
    s = scenario.Session(servers, run, timeout=1, cap=cap)
    for name, (stock_script, port_script) in scripts.items():
        s.players[name] = {
            "stock": _FakeClient(servers["stock"], stock_script),
            "port": _FakeClient(servers["port"], port_script),
        }
    return s, run


def test_cmd_steps_both_servers_until_each_prompts_and_records_each_pass_count():
    s, run = _session({1: "You smile.\n\r\n\r<<20>> "}, {2: "You smile.\r\n\r\n<<20>> "})
    s.cmd("Mort", "smile")
    step = run.steps[-1]
    assert step.passes == {"stock": 1, "port": 2}
    assert step.total_passes == 2
    assert step.outputs["Mort"] == {"stock": "You smile.\n\n<<20>> ", "port": "You smile.\n\n<<20>> "}
    assert s.servers["stock"].passes == s.servers["port"].passes == 2, "both servers run the same passes"


def test_a_server_that_never_prompts_is_a_harness_failure_naming_it():
    s, run = _session({1: "<<20>> "}, {1: "You smile.\r\n"}, cap=5)
    with pytest.raises(servers.HarnessError) as caught:
        s.cmd("Mort", "smile")
    assert caught.value.server == "port"
    assert "no prompt in 5 passes" in caught.value.message
    assert run.steps[-1].passes == {"stock": 1, "port": None}


def test_the_greeting_is_stripped_only_in_the_login_step():
    s, run = _session(
        {1: "Earlier line\nYou say 'By what name'\n<<20>> "}, {1: "Earlier line\nYou say 'By what name'\n<<20>> "}
    )
    s._greeting_for = "Mort"  # as login leaves it
    s.cmd("Mort", "say By what name")
    assert run.steps[-1].outputs["Mort"]["stock"].startswith("Earlier line")


def test_a_seed_that_runs_at_different_passes_is_a_harness_failure():
    s, run = _session({1: "<<20>> "}, {2: "<<20>> "})
    s.imp = "Mort"
    with pytest.raises(servers.HarnessError) as caught:
        s.seed(5)
    assert caught.value.server == "stock and port"
    assert "rngseed" in caught.value.message


def test_the_final_drain_waits_out_the_longest_lag_and_records_late_output():
    late = scenario.DRAIN_QUIET - 1  # output after a silence just short of the quiet window
    s, run = _session({late: "You look around.\n\r<<20>> "}, {late: "You look around.\r\n<<20>> "})
    s.drain()
    step = run.steps[-1]
    assert step.kind == "drain" and step.label == "final drain"
    assert step.outputs["Mort"]["stock"] == "You look around.\n<<20>> "
    assert step.total_passes == late + scenario.DRAIN_QUIET
    assert scenario.DRAIN_QUIET > 48, "stock's longest wait state is 4 * PULSE_VIOLENCE (save)"


def test_the_final_drain_stops_at_its_cap():
    noisy = {k: "tick\n" for k in range(1, scenario.DRAIN_CAP + 10)}
    s, run = _session(dict(noisy), dict(noisy))
    s.drain()
    assert run.steps[-1].total_passes == scenario.DRAIN_CAP
    assert "cap" in run.steps[-1].note


class _NannyClient(_FakeClient):
    """Greets at pass ``greet``; answers each line one pass later."""

    def __init__(self, server, greet, replies):
        super().__init__(server, {greet: "ART\r\nBy what name do you wish to be known? "})
        self.replies = list(replies)

    def send_line(self, line):
        super().send_line(line)
        if self.replies:
            self.script[self.server.passes + 1] = self.replies.pop(0)


def test_login_records_each_servers_prompt_timing(monkeypatch):
    s, run = _session({}, {})
    del s.players["Mort"]
    replies = ["Welcome.\n<20hp 100m 100mv> ", "Prompt set to <<%h>>\n<<20>> "]
    greet = {"stock": 2, "port": 1}
    monkeypatch.setattr(
        scenario, "Client", lambda side, port, timeout: _NannyClient(s.servers[side], greet[side], replies)
    )
    s.login("Mort")
    login = run.steps[0]
    assert login.rounds == {"stock": [2, 1], "port": [1, 1]}
    assert login.outputs["Mort"]["stock"].startswith("By what name")
    hunks = report.analyze(run, allows=[]).hunks
    assert [h.hunk.kind for h in hunks] == ["timing"]


def test_wait_out_sends_an_empty_line_and_compares_the_wait_length():
    s, run = _session({3: "\n\r<<20>> "}, {5: "\r\n<<20>> "})
    s.wait_out("Mort")
    step = run.steps[-1]
    assert step.label == "Mort: wait_out" and step.kind == "wait"
    assert s.players["Mort"]["stock"].sent == [""] and s.players["Mort"]["port"].sent == [""]
    assert step.passes == {"stock": 3, "port": 5}
    analysis = report.analyze(run, allows=[])
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in analysis.hunks] == [
        ("timing", ["ended at pass 5"], ["ended at pass 3"])
    ]
    assert analysis.steps[0].lagged is False, "waiting is what wait_out is for"


def test_step_and_drain_record_every_pass_that_brought_output():
    s, run = _session({3: "Boo\n\r", 7: "Boo\n\r", 12: "Boo\n\r"}, {3: "Boo\r\n", 9: "Boo\r\n", 12: "Boo\r\n"})
    s.step(12)
    assert run.steps[-1].arrivals == {"Mort": {"stock": [3, 7, 12], "port": [3, 9, 12]}}
    assert [h.hunk.kind for h in report.analyze(run, allows=[]).hunks] == ["timing"]
    s, run = _session({12: "Late\n\r"}, {14: "Late\r\n"})
    s.drain()
    assert run.steps[-1].arrivals == {"Mort": {"stock": [12], "port": [14]}}
    assert [h.hunk.kind for h in report.analyze(run, allows=[]).hunks] == ["timing"]


def test_late_bytes_of_the_last_pass_count_as_arriving_in_it():
    s, run = _session({}, {2: "x\r\n"})
    s.players["Mort"]["stock"].late = {2: "x\n\r"}
    s.step(2)
    assert run.steps[-1].arrivals == {"Mort": {"stock": [2], "port": [2]}}


def test_a_bystanders_output_at_different_passes_inside_wait_out_is_a_timing_hunk():
    s, run = _players_session(
        {
            "Mort": ({3: "\n\r<<20>> "}, {3: "\r\n<<20>> "}),
            "Imp": ({2: "The guard leaves north.\n\r"}, {3: "The guard leaves north.\r\n"}),
        }
    )
    s.wait_out("Mort")
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", "Imp", ["output at passes 3"], ["output at passes 2"])
    ]


def test_a_bystanders_output_at_different_passes_inside_a_lagged_cmd_is_a_timing_hunk():
    s, run = _players_session(
        {
            "Mort": ({4: "You look.\n\r<<20>> "}, {4: "You look.\r\n<<20>> "}),
            "Imp": ({1: "Boo\n\r", 3: "Boo\n\r"}, {1: "Boo\r\n", 2: "Boo\r\n"}),
        }
    )
    s.cmd("Mort", "look")
    analysis = report.analyze(run, allows=[])
    assert analysis.steps[0].lagged is True
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in analysis.hunks] == [
        ("timing", "Imp", ["output at passes 1-2"], ["output at passes 1 3"])
    ]


def test_the_step_players_own_arrivals_are_not_compared_twice_in_a_timed_step():
    """Its end pass is compared already ("ended at pass N")."""
    s, run = _session({1: "You smile.\n\r<<20>> "}, {2: "You smile.\r\n<<20>> "})
    s.cmd("Mort", "smile")
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", ["ended at pass 2"], ["ended at pass 1"])
    ]


def test_output_in_the_last_pass_and_in_its_late_bytes_counts_that_pass_once():
    s, run = _session({2: "a\n\r"}, {2: "a\r\nb\r\n"})
    s.players["Mort"]["stock"].late = {2: "b\n\r"}
    s.step(2)
    assert run.steps[-1].arrivals == {"Mort": {"stock": [2], "port": [2]}}
    assert report.analyze(run, allows=[]).hunks == []


def test_the_step_players_own_arrivals_are_compared_when_both_servers_end_at_the_same_pass():
    """No "ended at pass" hunk covers them then: same end, same text, but
    the port sent part of the reply two passes early."""
    s, run = _session({3: "X\n\r\n\r<<20>> "}, {1: "X\r\n", 3: "\r\n<<20>> "})
    s.cmd("Mort", "look")
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", "Mort", ["output at passes 1 3"], ["output at passes 3"])
    ]


def test_a_bystanders_output_at_different_passes_inside_a_login_is_a_timing_hunk(monkeypatch):
    """The nanny rounds are the same on both servers; only the bystander
    differs."""
    s, run = _players_session({"Imp": ({1: "Boo\n\r<<20>> "}, {2: "Boo\r\n<<20>> "})})
    replies = ["Welcome.\n<20hp 100m 100mv> ", "Prompt set to <<%h>>\n<<20>> "]
    monkeypatch.setattr(scenario, "Client", lambda side, port, timeout: _NannyClient(s.servers[side], 2, replies))
    s.login("Mort")
    assert run.steps[0].rounds == {"stock": [2, 1], "port": [2, 1]}
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.step.index, h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        (1, "timing", "Imp", ["output at passes 2"], ["output at passes 1"])
    ]


@pytest.mark.parametrize("kind", ["seed", "rng"])
def test_a_bystanders_output_at_different_passes_inside_seed_and_rng_steps_is_a_timing_hunk(kind):
    reply = "RNG calls: 4\n\r<<20>> " if kind == "rng" else "<<20>> "
    s, run = _players_session(
        {"Imp": ({3: reply}, {3: reply.replace("\n\r", "\r\n")}), "Mort": ({1: "Boo\n\r"}, {2: "Boo\r\n"})}
    )
    s.imp = "Imp"
    if kind == "seed":
        s.seed(5)
    else:
        s.rngcheck()
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", "Mort", ["output at passes 2"], ["output at passes 1"])
    ]


def test_a_bystanders_close_at_different_passes_inside_a_step_is_a_timing_hunk():
    """A close sends no bytes, and the "[connection closed]" mark looks the
    same on both sides. The pass of the close is compared."""
    s, run = _players_session({"Mort": ({}, {}), "Imp": ({}, {})})
    s.players["Imp"]["stock"].closed_at = 3
    s.players["Imp"]["port"].closed_at = 5
    s.step(10)
    step = run.steps[-1]
    assert step.closes == {"Imp": {"stock": 3, "port": 5}}
    assert step.outputs["Imp"]["stock"] == step.outputs["Imp"]["port"]
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", "Imp", ["closed at pass 5"], ["closed at pass 3"])
    ]


def test_a_bystanders_close_at_different_passes_inside_a_cmd_is_a_timing_hunk():
    s, run = _players_session({"Mort": ({6: "Ok.\n\r<<20>> "}, {6: "Ok.\r\n<<20>> "}), "Imp": ({}, {})})
    s.players["Imp"]["stock"].closed_at = 2
    s.players["Imp"]["port"].closed_at = 5
    s.cmd("Mort", "disconnect imp")
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", "Imp", ["closed at pass 5"], ["closed at pass 2"])
    ]


@pytest.mark.parametrize("kind", ["step", "drain"])
def test_a_players_close_at_different_passes_in_a_step_or_drain_is_a_timing_hunk(kind):
    s, run = _session({}, {})
    s.players["Mort"]["stock"].closed_at = 3
    s.players["Mort"]["port"].closed_at = 5
    if kind == "step":
        s.step(10)
    else:
        s.drain()
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", "Mort", ["closed at pass 5"], ["closed at pass 3"])
    ]
    s, run = _session({}, {})
    s.players["Mort"]["stock"].closed_at = 3
    if kind == "step":
        s.step(10)
    else:
        s.drain()
    assert [(h.hunk.port, h.hunk.stock) for h in report.analyze(run, allows=[]).hunks if h.hunk.kind == "timing"] == [
        (["not closed"], ["closed at pass 3"])
    ]


def test_a_close_seen_only_by_the_end_of_step_read_counts_for_the_last_pass():
    s, run = _session({}, {})
    s.players["Mort"]["stock"].late_close = 2
    s.players["Mort"]["port"].closed_at = 2
    s.step(2)
    assert run.steps[-1].closes == {"Mort": {"stock": 2, "port": 2}}
    assert report.analyze(run, allows=[]).hunks == []


def test_an_allowed_end_pass_hunk_does_not_hide_the_own_players_output_and_close():
    """Stock prompts at pass 1 and closes at 2; the port prompts and closes
    at 3. An Allow for "ended at pass" covers that fact only."""
    s, run = _session({1: "X\n\r<<20>> "}, {3: "X\r\n<<20>> "})
    s.players["Mort"]["stock"].closed_at = 2
    s.players["Mort"]["port"].closed_at = 3
    s.cmd("Mort", "smile")
    end = allowlist.Allow("*", [r"ended at pass 3"], [r"ended at pass 1"], RULING, kind="timing")
    analysis = report.analyze(run, allows=[end])
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock, h.allow) for h in analysis.hunks] == [
        ("timing", "Mort", ["ended at pass 3"], ["ended at pass 1"], end),
        ("timing", "Mort", ["output at passes 3"], ["output at passes 1"], None),
        ("timing", "Mort", ["closed at pass 3"], ["closed at pass 2"], None),
    ]
    assert analysis.exit_code == 1
    assert [h.hunk.port for h in report.analyze(run, allows=[]).hunks] == [["ended at pass 3"]]


def test_a_bystanders_output_and_close_are_compared_in_a_step_with_its_own_end_pass_hunk():
    s, run = _players_session(
        {"Mort": ({1: "X\n\r<<20>> "}, {3: "X\r\n<<20>> "}), "Imp": ({1: "Boo\n\r"}, {2: "Boo\r\n"})}
    )
    s.players["Imp"]["stock"].closed_at = 2
    s.players["Imp"]["port"].closed_at = 3
    s.cmd("Mort", "smile")
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.hunk.kind, h.player, h.hunk.port, h.hunk.stock) for h in hunks] == [
        ("timing", "Mort", ["ended at pass 3"], ["ended at pass 1"]),
        ("timing", "Imp", ["output at passes 2"], ["output at passes 1"]),
        ("timing", "Imp", ["closed at pass 3"], ["closed at pass 2"]),
    ]


@pytest.mark.parametrize("kind", ["cmd", "wait"])
def test_the_step_players_own_close_is_compared_when_both_servers_end_at_the_same_pass(kind):
    """Both prompt at pass 2. Stock closes then too; the port closes one
    pass later, in the next step."""
    s, run = _session({2: "X\n\r<<20>> "}, {2: "X\r\n<<20>> "})
    s.players["Mort"]["stock"].closed_at = 2
    s.players["Mort"]["port"].closed_at = 3
    if kind == "cmd":
        s.cmd("Mort", "smile")
    else:
        s.wait_out("Mort")
    s.step(2)
    hunks = report.analyze(run, allows=[]).hunks
    assert [(h.step.index, h.player, h.hunk.port, h.hunk.stock) for h in hunks if h.hunk.kind == "timing"] == [
        (1, "Mort", ["not closed"], ["closed at pass 2"]),
        (2, "Mort", ["closed at pass 1"], ["not closed"]),
    ]


def test_a_pass_that_brings_only_a_telnet_sequence_counts_as_output():
    s, run = _session({2: [["GA"]]}, {})
    s.step(3)
    assert run.steps[-1].arrivals == {"Mort": {"stock": [2]}}


def test_each_step_keeps_only_its_own_telnet_sequences_with_their_place():
    s, run = _session(
        {1: ["one\n\r<<20>> ", ["GA"]], 2: ["two\n\r<<20>> ", ["GA"]]},
        {1: ["one\r\n", ["GA"], "<<20>> "], 2: "two\r\n<<20>> "},
    )
    s.cmd("Mort", "a")
    s.cmd("Mort", "b")
    first, second = run.steps
    assert first.iac["Mort"] == {"stock": ["GA after '<<20>> ' (end)"], "port": ["GA after ''"]}
    assert second.iac["Mort"] == {"stock": ["GA after '<<20>> ' (end)"], "port": []}
    analysis = report.analyze(run, allows=[])
    assert [bool(st.telnet) for st in analysis.steps] == [True, True]


def test_rngcheck_needs_an_imp():
    s, _run = _session({}, {})
    with pytest.raises(scenario.ScenarioError, match="imp"):
        s.rngcheck()
    with pytest.raises(scenario.ScenarioError, match="not logged in"):
        s.cmd("Nobody", "look")


def test_the_default_report_path_is_outside_the_working_dir(tmp_path, monkeypatch):
    from tools.difftest import __main__ as cli

    monkeypatch.chdir(tmp_path)
    path = cli.default_report_path("smoke")
    try:
        assert tmp_path not in path.resolve().parents
        assert REPO not in path.resolve().parents
        assert path.name.startswith("difftest-smoke-") and path.suffix == ".md"
    finally:
        path.unlink()


def test_port_sources_name_every_dir_the_port_runs_from():
    """Code, packs, area JSON (settings.AREAS_DIR) and the legacy area dir
    (settings.AREA_DIR: area.lst, helps, socials)."""
    from tools.difftest import __main__ as cli

    assert set(cli.PORT_SOURCES) == {"src/rom24", "src/packs", "src/areas", "src/area"}
    for source in cli.PORT_SOURCES:
        assert (REPO / source).is_dir(), source


def test_the_port_label_flags_untracked_and_changed_files_in_the_port_sources(tmp_path, monkeypatch):
    from tools.difftest import __main__ as cli

    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    git("init", "-q")
    (tmp_path / "src" / "rom24").mkdir(parents=True)
    (tmp_path / "src" / "rom24" / "a.py").write_text("x = 1\n")
    (tmp_path / "notes.txt").write_text("n\n")
    git("add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", "commit", "-q", "-m", "base")
    monkeypatch.setattr(cli, "REPO", tmp_path)
    assert "uncommitted" not in cli._port_version()
    (tmp_path / "notes.txt").write_text("changed outside the port\n")
    (tmp_path / "scratch.md").write_text("untracked outside the port\n")
    assert "uncommitted" not in cli._port_version()
    new_area = tmp_path / "src" / "areas" / "newarea"
    new_area.mkdir(parents=True)
    (new_area / "area.json").write_text("{}\n")
    assert "uncommitted changes" in cli._port_version(), "an untracked new area changes the port's world"
    new_area.joinpath("area.json").unlink()
    assert "uncommitted" not in cli._port_version()
    (tmp_path / "src" / "rom24" / "a.py").write_text("x = 2\n")
    assert "uncommitted changes" in cli._port_version()


# --- end to end: both real servers --------------------------------------------

needs_stock_c = pytest.mark.skipif(
    not STOCK_BINARY.is_file(), reason="stock C build missing: run `uv run python tools/stock_c/build.py`"
)


def _pid_alive(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    # A zombie is dead for this purpose.
    stat = pathlib.Path("/proc/%d/stat" % pid)
    return not (stat.is_file() and stat.read_text().split(") ", 1)[1].startswith("Z"))


@pytest.fixture
def runner(tmp_path):
    """Run the CLI in a subprocess with its own TMPDIR. Scenario files
    write the server pids to ``pids``; teardown kills any still alive."""
    tmpdir = tmp_path / "tmp"
    tmpdir.mkdir()
    pids = tmp_path / "pids"
    players_before = _players_snapshot()

    def _run(scenario_text, *args, timeout=600):
        path = tmp_path / "scenario_under_test.py"
        path.write_text(scenario_text.replace("PIDS", repr(str(pids))))
        env = dict(os.environ, TMPDIR=str(tmpdir))
        start = time.monotonic()
        done = subprocess.run(
            [sys.executable, "-m", "tools.difftest", "run", str(path), *args],
            cwd=REPO,
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        done.elapsed = time.monotonic() - start
        return done

    _run.tmpdir = tmpdir
    _run.pids = pids
    _run.players_before = players_before
    yield _run
    if pids.is_file():
        for pid in map(int, pids.read_text().split()):
            if _pid_alive(pid):
                os.kill(pid, signal.SIGKILL)


RECORD_PIDS = """
import pathlib
def record_pids(s):
    pathlib.Path(PIDS).write_text(" ".join(str(srv.proc.pid) for srv in s.servers.values()))
    pathlib.Path(PIDS + ".workdir").write_text(str(s.servers["port"].workdir))
"""

REAL_PLAYERS = REPO / "src" / "data" / "players"


def _players_snapshot():
    """Every file under the real players dir, with its size and mtime."""
    if not REAL_PLAYERS.is_dir():
        return {}
    return {
        str(path.relative_to(REAL_PLAYERS)): (path.stat().st_size, path.stat().st_mtime_ns)
        for path in REAL_PLAYERS.rglob("*")
    }


def _assert_clean(runner):
    assert list(runner.tmpdir.iterdir()) == [], "the runner left temp files"
    for pid in map(int, runner.pids.read_text().split()):
        assert not _pid_alive(pid), "server pid %d is still running" % pid
    workdir = pathlib.Path(pathlib.Path(str(runner.pids) + ".workdir").read_text()).resolve()
    assert runner.tmpdir.resolve() in workdir.parents, "the port ran outside the runner's TMPDIR"
    assert REPO not in workdir.parents, "the port's workdir is inside the repo"
    assert _players_snapshot() == runner.players_before, "the real players dir changed"


@pytest.mark.stock_c
@needs_stock_c
def test_smoke_runs_to_the_end_and_writes_a_report(runner, tmp_path):
    text = (
        RECORD_PIDS
        + "from tools.difftest.scenarios import smoke\n\ndef steps(s):\n    record_pids(s)\n    smoke.steps(s)\n"
    )
    out = tmp_path / "smoke.md"
    done = runner(text, "--report", str(out))
    assert done.returncode in (0, 1), done.stdout[-2000:] + done.stderr[-3000:]
    body = out.read_text()
    assert "HARNESS FAILURE" not in body
    for label in (
        "login Harnessimp",
        "login Harnessmort",
        "Harnessmort: look",
        "Harnessmort: score",
        "Harnessmort: inventory",
        "Harnessimp: rngstat",
        "Harnessmort: save",
        "Harnessmort: wait_out",
        "final drain",
    ):
        assert label in body, label
    assert re.search(r"RNG calls stock \d+, port \d+", body)
    _assert_clean(runner)


KILL_STOCK = (
    RECORD_PIDS
    + """
def steps(s):
    record_pids(s)
    s.login("Harnessmort")
    s.servers["stock"].proc.kill()
    s.cmd("Harnessmort", "look")
"""
)


@pytest.mark.stock_c
@needs_stock_c
def test_a_killed_stock_server_gives_exit_two_naming_the_step_and_server(runner, tmp_path):
    out = tmp_path / "kill.md"
    done = runner(KILL_STOCK, "--report", str(out), "--timeout", "10")
    assert done.returncode == 2, done.stdout[-2000:] + done.stderr[-3000:]
    assert re.search(r"step \d+ \(Harnessmort: look\): stock: server exited", done.stderr), done.stderr[-3000:]
    body = out.read_text()
    assert "HARNESS FAILURE" in body and "Harnessmort: look" in body
    _assert_clean(runner)


STALL_PORT = (
    RECORD_PIDS
    + """
import os, signal, time
def steps(s):
    record_pids(s)
    s.login("Harnessmort")
    pathlib.Path(PIDS + ".stalled").write_text(repr(time.time()))
    os.kill(s.servers["port"].proc.pid, signal.SIGSTOP)
    s.cmd("Harnessmort", "look")
"""
)


@pytest.mark.stock_c
@needs_stock_c
def test_a_stalled_port_lockstep_socket_gives_exit_two_within_the_timeout(runner, tmp_path):
    out = tmp_path / "stall.md"
    timeout = 5
    done = runner(STALL_PORT, "--report", str(out), "--timeout", str(timeout))
    finished = time.time()
    assert done.returncode == 2, done.stdout[-2000:] + done.stderr[-3000:]
    assert re.search(r"step \d+ \(Harnessmort: look\): port: no lockstep ack", done.stderr), done.stderr[-3000:]
    stalled = float(pathlib.Path(str(runner.pids) + ".stalled").read_text())
    assert finished - stalled < timeout + 10, "the runner took %.1f s after the stall" % (finished - stalled)
    assert "HARNESS FAILURE" in out.read_text()
    _assert_clean(runner)


LAG = (
    RECORD_PIDS
    + """
def steps(s):
    record_pids(s)
    s.make_imp("Lagimp")
    s.login("Lagmort")
    s.cmd("Lagmort", "save")
    s.cmd("Lagmort", "look")  # waits out save's 48-pass lag
    s.cmd("Lagmort", "save")
    for client in s.players["Lagimp"].values():
        client.send_line("gecho Boo from the imp.")
    s.cmd("Lagmort", "look")  # ends at pass 1 on the gecho; the look itself is still lagged
"""
)


@pytest.mark.stock_c
@needs_stock_c
def test_lagged_steps_are_flagged_and_the_final_drain_catches_a_last_lagged_command(runner, tmp_path):
    out = tmp_path / "lag.md"
    done = runner(LAG, "--report", str(out))
    assert done.returncode in (0, 1), done.stdout[-2000:] + done.stderr[-3000:]
    sections = _sections(out.read_text())
    looks = [n for n, text in sections.items() if text.startswith(": `Lagmort: look`")]
    assert len(looks) == 2
    assert "lagged" in sections[looks[0]].split("####")[0], "the look that waited out the save is flagged"
    assert "Boo from the imp." in sections[looks[1]]
    assert "Entrance to Mud School" not in sections[looks[1]], "the second look had not run yet"
    drain = [n for n, text in sections.items() if text.startswith(": `final drain`")]
    assert drain == [max(sections)], "the final drain is the last step"
    assert "Entrance to Mud School" in sections[drain[0]], "the drain caught the lagged look"
    _assert_clean(runner)


def test_cmd_takes_a_label_for_its_step():
    """s.cmd(who, line, label=...) names the step, so an Allow can name one
    use of a command (wave 5 Task 2: doors_moves' sector -1 reports)."""
    s, run = _session({1: "<<20>> "}, {1: "<<20>> "})
    s.cmd("Mort", "report", label="Mort: report (sector -1)")
    assert run.steps[-1].label == "Mort: report (sector -1)"
    assert s.players["Mort"]["stock"].sent == ["report"]
