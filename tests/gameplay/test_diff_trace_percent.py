"""Parity wave 5 Task 2: every stock number_percent() is number_percent().

Stock has 52 calls of number_percent() and none of number_range(1, 100)
(a grep of the stock sources). The port wrote each of the 52 as
number_range(1, 100) (or ctx.rand(1, 100)). Both mask number_mm() with
127 and draw again above 99, so the draws and the results agreed, and
only the RNG trace shows the difference: stock writes ``percent - -``,
the port wrote ``range 1 100``.

The scan pins every site at once. The trace tests pin the sites the
sweeps reach first: do_cast (magic.c 539), can_see's sneak roll
(handler.c 2478), saves_spell (magic.c 234), check_improve (skills.c
937 and 950), and the hide and sneak skills (act_move.c 1345, 1372).
"""
import ast
import io
import pathlib

import pytest

from helpers import _room, make_pc, run, spawn_mob
from rom24 import handler_magic, instance, merc, rng_trace, stock_rng
from rom24.flags import AffectFlag

ROOT = pathlib.Path(__file__).resolve().parents[2] / "src"
ROOM = 3008
MOB_VNUM = 3068
SEED = 85  # the first number_range(1, 1000) after srandom(85) is 6: within the learning chance


def _percent_stand_ins():
    """Every call ``number_range(1, 100)`` or ``rand(1, 100)`` in the
    port's code, as "file:line"."""
    found = []
    for folder in ("rom24", "packs"):
        for path in sorted((ROOT / folder).rglob("*.py")):
            tree = ast.parse(path.read_text(), filename=str(path))
            for node in ast.walk(tree):
                if not isinstance(node, ast.Call) or len(node.args) != 2:
                    continue
                name = getattr(node.func, "attr", None) or getattr(node.func, "id", None)
                if name not in ("number_range", "rand"):
                    continue
                if all(isinstance(a, ast.Constant) for a in node.args) and [a.value for a in node.args] == [1, 100]:
                    found.append("%s:%d" % (path.relative_to(ROOT), node.lineno))
    return found


def test_no_port_code_draws_number_range_1_100():
    assert _percent_stand_ins() == []


@pytest.fixture
def trace(monkeypatch):
    buf = io.StringIO()
    monkeypatch.setattr(rng_trace, "out", buf)
    return buf


def own(buf, caller):
    return [line.split()[:4] for line in buf.getvalue().splitlines() if line.split()[5] == caller]


@pytest.fixture
def room(booted_world):
    room = _room(ROOM)
    yield room
    for cid in list(room.people):
        ch = instance.characters.get(cid)
        if ch is not None and ch.is_npc():
            ch.extract(True)


def test_do_cast_rolls_number_percent_for_concentration(room, trace):
    """magic.c 539: `if ( number_percent( ) > get_skill(ch,sn) )`."""
    mage = make_pc(name="Magus", guild="mage", room_vnum=ROOM, level=20)
    mage.learned["armor"] = 75
    mage.mana = mage.max_mana = 500
    try:
        stock_rng.srandom(7)
        run(mage, "cast armor")
    finally:
        mage.extract(True)
    assert own(trace, "do_cast")[0][:3] == ["percent", "-", "-"]


def test_can_see_rolls_number_percent_against_a_sneaker(room, trace):
    """handler.c 2478: a sneaking victim, `if (number_percent() < chance)`."""
    looker = make_pc(name="Looker", room_vnum=ROOM, level=10)
    sneaker = make_pc(name="Sneaker", guild="thief", room_vnum=ROOM, level=10)
    sneaker.affected_by |= AffectFlag.SNEAK
    try:
        looker.can_see(sneaker)
    finally:
        looker.extract(True)
        sneaker.extract(True)
    # Stock's rule is Living.stock_can_see, the answer of the hook sees.
    assert own(trace, "stock_can_see") == [own(trace, "stock_can_see")[0]]
    assert own(trace, "stock_can_see")[0][:3] == ["percent", "-", "-"]


def test_saves_spell_rolls_number_percent(room, trace):
    """magic.c 234: `return number_percent( ) < save;` (stock_saves_spell: the
    decision saving_throw's stock body)."""
    mob = spawn_mob(MOB_VNUM, room, level=10)
    handler_magic.saves_spell(10, mob, merc.DAM_FIRE)
    assert own(trace, "stock_saves_spell")[0][:3] == ["percent", "-", "-"]


def test_check_improve_rolls_number_percent(room, trace):
    """skills.c 929: number_range(1, 1000), then 937: number_percent().
    The seed is one whose first learning roll lets the character try
    (the public RNG, so no private wrapper is needed)."""
    pc = make_pc(name="Learner", room_vnum=ROOM, level=10)
    pc.learned["kick"] = 50
    try:
        stock_rng.srandom(SEED)
        pc.check_improve("kick", True, 1)
    finally:
        pc.extract(True)
    ops = own(trace, "stock_check_improve")
    assert [line[:3] for line in ops[:2]] == [["range", "1", "1000"], ["percent", "-", "-"]]


@pytest.mark.parametrize("skill, stock_line", [("hide", "act_move.c 1372"), ("sneak", "act_move.c 1345")])
def test_hide_and_sneak_roll_number_percent(room, trace, skill, stock_line):
    thief = make_pc(name="Shade", guild="thief", room_vnum=ROOM, level=20)
    thief.learned[skill] = 75
    try:
        run(thief, skill)
    finally:
        thief.extract(True)
    assert own(trace, "do_" + skill)[0][:3] == ["percent", "-", "-"], stock_line
