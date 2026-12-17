"""The RNG draw trace (parity wave 5 Task 1; rom24.rng_trace).

Under the harness, each outermost draw writes one line,
``<op> <a> <b> <result> <n> <caller>``, the same line that
tools/stock_c/patches/0003-rngtrace.patch writes from stock db.c. A draw
made inside another RNG function (dice's number_range calls,
number_fuzzy's number_bits) adds to the outer line's ``n``. With the
trace off, nothing is written and nothing about the draws changes.
"""

import io
import os

import pytest

from rom24 import comm, game_utils, rng_trace, stock_rng


def _traced(monkeypatch):
    buf = io.StringIO()
    monkeypatch.setattr(rng_trace, "out", buf)
    return buf


def _ops(buf):
    return [line.split()[:5] for line in buf.getvalue().splitlines()]


def test_each_outer_draw_writes_one_line(monkeypatch):
    buf = _traced(monkeypatch)
    stock_rng.srandom(7)
    r = game_utils.number_range(3, 9)
    p = game_utils.number_percent()
    assert _ops(buf)[0][:3] == ["range", "3", "9"]
    assert _ops(buf)[0][3] == str(r)
    assert _ops(buf)[1][:3] == ["percent", "-", "-"]
    assert _ops(buf)[1][3] == str(p)


def test_dice_is_one_line_counting_its_inner_draws(monkeypatch):
    buf = _traced(monkeypatch)
    stock_rng.srandom(7)
    before = stock_rng.calls
    total = game_utils.dice(3, 6)
    ops = _ops(buf)
    assert len(ops) == 1
    assert ops[0][:4] == ["dice", "3", "6", str(total)]
    assert ops[0][4] == str(stock_rng.calls - before)


def test_the_caller_is_the_game_function(monkeypatch):
    buf = _traced(monkeypatch)

    def one_hit():
        return game_utils.number_bits(2)

    one_hit()
    assert buf.getvalue().split()[-1] == "one_hit"


def test_the_trace_changes_no_draw(monkeypatch):
    def run():
        stock_rng.srandom(11)
        start = stock_rng.calls
        rolls = [
            game_utils.number_range(1, 100),
            game_utils.dice(2, 8),
            game_utils.number_fuzzy(10),
            game_utils.number_door(),
        ]
        return rolls, stock_rng.calls - start

    monkeypatch.setattr(rng_trace, "out", None)
    off = run()
    _traced(monkeypatch)
    on = run()
    assert on == off


def test_off_writes_nothing(monkeypatch):
    monkeypatch.setattr(rng_trace, "out", None)
    game_utils.number_range(1, 6)  # must not raise


# --- every op, its arguments and its n ------------------------------------------


def test_every_op_writes_its_arguments_or_a_dash(monkeypatch):
    """The line format of tools/stock_c/README.md: unused arguments are
    "-"; the result and n are decimal."""
    buf = _traced(monkeypatch)
    stock_rng.srandom(3)
    before = stock_rng.calls  # srandom does not reset the counter
    results = [
        game_utils.number_mm(),
        game_utils.number_range(1, 6),
        game_utils.number_percent(),
        game_utils.number_door(),
        game_utils.number_bits(3),
        game_utils.dice(2, 4),
        game_utils.number_fuzzy(5),
    ]
    ops = _ops(buf)
    assert [op[:3] for op in ops] == [
        ["mm", "-", "-"],
        ["range", "1", "6"],
        ["percent", "-", "-"],
        ["door", "-", "-"],
        ["bits", "3", "-"],
        ["dice", "2", "4"],
        ["fuzzy", "5", "-"],
    ]
    assert [op[3] for op in ops] == [str(r) for r in results]
    assert ops[0][4] == "1" and ops[4][4] == "1" and ops[6][4] == "1"
    assert sum(int(op[4]) for op in ops) == stock_rng.calls - before
    # every field is there: op a b result n caller
    assert all(len(line.split()) == 6 for line in buf.getvalue().splitlines())


def test_n_counts_every_number_mm_of_the_draw(monkeypatch):
    """number_range redraws until the value fits; n is the number of
    number_mm() calls, so it is the redraw count plus one."""
    buf = _traced(monkeypatch)
    stock_rng.srandom(5)
    total = 0
    for _ in range(200):
        before = stock_rng.calls
        game_utils.number_range(0, 4)  # power 8: 3 of 8 values redraw
        total += stock_rng.calls - before
    ns = [int(op[4]) for op in _ops(buf)]
    assert sum(ns) == total
    assert max(ns) > 1, "some draw must have redrawn"


def test_a_draw_with_no_number_mm_call_writes_n_zero(monkeypatch):
    """number_range(5, 5) and dice(3, 1) answer with no draw (db.c
    2959-2963, 3090-3094); the trace still writes them, with n 0, as the
    stock patch does."""
    buf = _traced(monkeypatch)
    assert game_utils.number_range(5, 5) == 5
    assert game_utils.dice(3, 1) == 3
    assert _ops(buf) == [["range", "5", "5", "5", "0"], ["dice", "3", "1", "3", "0"]]


def test_fuzzy_is_one_line_with_its_bits_draw_inside(monkeypatch):
    buf = _traced(monkeypatch)

    def create_object():
        return game_utils.number_fuzzy(game_utils.number_fuzzy(7))

    create_object()
    lines = buf.getvalue().splitlines()
    # the inner fuzzy is an outer draw of its own: it is an argument, made
    # before the outer call starts
    assert [line.split()[0] for line in lines] == ["fuzzy", "fuzzy"]
    assert [line.split()[4] for line in lines] == ["1", "1"]
    assert [line.split()[5] for line in lines] == ["create_object", "create_object"]


def test_a_bool_argument_is_written_as_c_writes_an_int(monkeypatch):
    buf = _traced(monkeypatch)
    game_utils.number_range(True, 3)
    assert _ops(buf)[0][:3] == ["range", "1", "3"]


def test_a_draw_that_raises_writes_nothing_and_the_next_one_is_written(monkeypatch):
    buf = _traced(monkeypatch)
    with pytest.raises(TypeError):
        game_utils.number_range("1", 2)
    with pytest.raises(TypeError):
        game_utils.dice(1.5, 6)
    assert buf.getvalue() == ""
    game_utils.number_range(1, 2)
    assert _ops(buf)[0][:3] == ["range", "1", "2"]
    assert rng_trace._depth == 0


# Each traced function takes its arguments under its own names. Stock db.c
# names them number_fuzzy(int number) 2938, number_bits(int width) 3004 and
# dice(int number, int size) 3083. number_range(int from, int to) 2954 keeps
# the port's names a and b: "from" is a Python keyword.
KEYWORD_CALLS = [
    ("number_range", (3, 9), (), {"a": 3, "b": 9}),
    ("number_range", (3, 9), (3,), {"b": 9}),
    ("number_bits", (3,), (), {"width": 3}),
    ("dice", (2, 4), (), {"number": 2, "size": 4}),
    ("dice", (2, 4), (), {"size": 4, "number": 2}),
    ("dice", (2, 4), (2,), {"size": 4}),
    ("number_fuzzy", (5,), (), {"number": 5}),
]
_OPS = {"number_range": "range", "number_bits": "bits", "dice": "dice", "number_fuzzy": "fuzzy"}


@pytest.mark.parametrize("name, positional, args, kwargs", KEYWORD_CALLS)
def test_a_keyword_call_draws_and_traces_as_a_positional_call(monkeypatch, name, positional, args, kwargs):
    """A keyword call works with the trace off and on. It makes the same
    draws as the positional call, and its trace line names the arguments in
    the function's own order."""
    function = getattr(game_utils, name)
    fields = [_OPS[name], *(str(value) for value in positional), "-", "-"][:3]
    monkeypatch.setattr(rng_trace, "out", None)
    stock_rng.srandom(13)
    expected = function(*positional)
    stock_rng.srandom(13)
    assert function(*args, **kwargs) == expected
    buf = _traced(monkeypatch)
    stock_rng.srandom(13)
    assert function(*args, **kwargs) == expected
    assert _ops(buf) == [[*fields, str(expected), _ops(buf)[0][4]]]
    assert buf.getvalue().split()[-1] == "test_a_keyword_call_draws_and_traces_as_a_positional_call"


def test_a_keyword_call_with_a_missing_argument_raises_and_writes_nothing(monkeypatch):
    buf = _traced(monkeypatch)
    with pytest.raises(TypeError):
        game_utils.dice(size=4)
    assert buf.getvalue() == ""
    assert rng_trace._depth == 0


def test_a_pinned_number_range_still_counts_into_dice(monkeypatch):
    """dice calls the public number_range, as stock's dice does (db.c
    3096-3097), so a test that pins number_range pins dice too."""
    monkeypatch.setattr(rng_trace, "out", None)
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: b)
    assert game_utils.dice(3, 6) == 18


# --- the trace changes nothing it watches (Review Focus 1) -----------------------


def _fight_transcript(seed):
    """A short fight from one seed: its output and its draw count."""
    from helpers import _room, extract_new_objects, live_ids, make_pc, run, spawn_mob

    from rom24 import fight, merc

    before = live_ids()
    stock_rng.srandom(seed)
    start = stock_rng.calls
    pc = make_pc(name="Tracer", level=20, room_vnum=3001)
    victim = spawn_mob(3068, _room(3001), level=5)  # a cityguard
    out = [run(pc, "kill cityguard")]
    for _ in range(4):
        if not pc.fighting:
            break
        fight.multi_hit(pc, victim, merc.TYPE_UNDEFINED)
        out.append("".join(pc.captured))
    out.append(run(pc, "look"))
    draws = stock_rng.calls - start
    extract_new_objects(before)  # the second run starts from the same room
    return out, draws


def test_a_fight_sends_the_same_output_and_draws_with_the_trace_on_or_off(booted_world, monkeypatch):
    monkeypatch.setattr(rng_trace, "out", None)
    off = _fight_transcript(91)
    buf = _traced(monkeypatch)
    on = _fight_transcript(91)
    assert on == off
    assert off[1] > 0
    assert sum(int(op[4]) for op in _ops(buf)) == on[1], "every draw of the fight is in the trace"


# --- the harness opens it at boot --------------------------------------------------


def _harness_env(monkeypatch, harness, trace):
    for name, value in (("PYROM_HARNESS", harness), ("PYROM_RNG_TRACE", trace)):
        if value is None:
            monkeypatch.delenv(name, raising=False)
        else:
            monkeypatch.setenv(name, value)
    monkeypatch.delenv("PYROM_EPOCH", raising=False)
    for name in ("harness_epoch", "harness_passes"):
        monkeypatch.setattr(comm, name, getattr(comm, name))
    monkeypatch.setattr(rng_trace, "out", None)


def test_harness_init_opens_the_trace_line_buffered(monkeypatch, tmp_path):
    path = tmp_path / "rngtrace.txt"
    _harness_env(monkeypatch, "1", str(path))
    comm.harness_init()
    try:
        assert rng_trace.out is not None
        game_utils.number_bits(1)
        # line-buffered: the line is in the file before any close or flush
        assert path.read_text().split()[:3] == ["bits", "1", "-"]
    finally:
        rng_trace.out.close()


@pytest.mark.parametrize("harness, trace", [(None, "set"), ("1", None), ("1", ""), ("0", "set")])
def test_the_trace_stays_off_without_the_harness_or_a_path(monkeypatch, tmp_path, harness, trace):
    path = str(tmp_path / "rngtrace.txt") if trace == "set" else trace
    _harness_env(monkeypatch, harness, path)
    comm.harness_init()
    assert rng_trace.out is None
    assert not os.path.exists(tmp_path / "rngtrace.txt")


RNG_PUBLIC = ("number_mm", "number_range", "number_percent", "number_door", "number_bits", "dice", "number_fuzzy")


@pytest.mark.parametrize("name", RNG_PUBLIC)
def test_each_public_rng_function_keeps_its_body_docstring(name):
    """The trace wrappers took the public names (Task 1); each public
    function still documents what it does: the body's docstring."""
    public = getattr(game_utils, name)
    body = public.__wrapped__  # _traced wraps the body with functools.update_wrapper
    assert body.__doc__ and "Stock db.c" in body.__doc__
    assert public.__doc__ == body.__doc__
    assert public.__name__ == name
