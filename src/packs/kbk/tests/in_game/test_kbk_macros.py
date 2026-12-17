"""KBK's macros (merc.h) are not stock's, or are, and bite.

- IS_GOOD, IS_EVIL, IS_NEUTRAL (3262-3264): any alignment above or below 0,
  where stock asks for 350 (hooks/spells.py alignment_side).
- UMIN, UMAX (3227-3228), as in stock, work out the argument they choose a
  second time: a roll in it is rolled again.
"""

import pytest
from helpers import run, spawn_mob

from rom24 import api, fight, game_utils, handler_magic, instance, merc
from rom24.flags import AffectFlag, OffFlag

CITYGUARD = 3060


@pytest.fixture
def guards(players):
    """Two cityguards who help only by alignment, with a player in their room."""
    ch = players("Macroman", level=50)
    ch.packs["kbk"].newbie = False
    made = [spawn_mob(CITYGUARD, ch.in_room) for _ in range(2)]
    for mob in made:
        mob.hit = mob.max_hit = 5000
        mob.group, mob.off_flags = 0, OffFlag.ASSIST_ALIGN
    yield ch, *made
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def test_an_aura_shows_at_the_first_point(guards, said):
    ch, good, evil = guards
    good.alignment, evil.alignment = 1, -1
    ch.affected_by |= AffectFlag.DETECT_GOOD | AffectFlag.DETECT_EVIL
    run(ch, "look")
    assert said(ch).count("(Golden Aura)") == 1 and good.alignment == 1
    run(ch, "look")
    assert said(ch).count("(Red Aura)") == 1


def test_one_point_parts_a_group(players, said):
    leader, follower = players("Macroled"), players("Macrofol")
    follower.master = leader.instance_id
    leader.alignment, follower.alignment = -1, 1
    run(leader, "group macrofol")
    assert said(leader) == "That person is too pure to group with you.\n"
    leader.alignment, follower.alignment = 1, -1
    run(leader, "group macrofol")
    assert said(leader) == "That person is too evil to group with you.\n"


@pytest.mark.parametrize(("theirs", "helps"), [(1, True), (0, False), (-1, False)])
def test_mobs_help_their_own_side(guards, monkeypatch, theirs, helps):
    ch, one, other = guards
    one.alignment, other.alignment = 1000, theirs
    blows = []
    monkeypatch.setattr(fight, "multi_hit", lambda attacker, victim, dt: blows.append(attacker))
    monkeypatch.setattr(game_utils, "number_bits", lambda width: 1)
    one.fighting = ch
    api.pack_module("kbk/lib/sys_fight.py").check_assist(one, ch)
    assert blows == ([other] if helps else [])


@pytest.mark.parametrize(
    ("spell", "alignment", "hit", "rolls", "dealt"),
    [
        ("harm", 0, 60, [1, 4], 56),  # magic.c 3589: UMAX(20, hit - dice): 59 is more, so it rolls again
        ("harm", 0, 10, [1], 20),
        ("dispel evil", -1000, 60, [150, 130], 130),  # magic.c 2719: UMAX(hit, dice)
        ("dispel evil", -1000, 160, [150], 160),
        ("dispel good", 1000, 60, [150, 130], 130),  # magic.c 2749
    ],
)
def test_a_roll_that_wins_is_rolled_again(guards, monkeypatch, spell, alignment, hit, rolls, dealt):
    from rom24 import const

    ch, victim, _other = guards
    ch.alignment = 1000 if spell == "dispel evil" else -1000
    victim.alignment, victim.hit = alignment, hit
    left, blows = [*rolls], []
    monkeypatch.setattr(game_utils, "dice", lambda number, size: left.pop(0))
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    for module in (api.pack_module("kbk/lib/fight.py"), fight):
        monkeypatch.setattr(module, "damage", lambda a, b, dam, *rest: blows.append(dam))
    const.skill_table[spell].spell_fun(spell, 50, ch, victim, merc.TARGET_CHAR)
    assert blows == [dealt] and left == []


# --- stock's spells with KBK's details (hooks/spells.py) ----------------------------------


def test_stocks_code_serves_kbks_spells(booted_world):
    """KBK changes these by hooks and rows, with no copy of them."""
    from rom24 import const

    changed = api.pack_module("kbk/hooks/spells.py").AFFECTS
    for name in (
        *changed,
        "magic missile",
        "lightning bolt",
        "chill touch",
        "shocking grasp",
        "acid blast",
        "flamestrike",
        "acid breath",
        "lightning breath",
        "harm",
        "fireproof",
        "dispel good",
        "dispel evil",
        "cure disease",
    ):
        assert const.SPELLS.source(name).startswith("core/spells/"), name
    assert (const.skill_table["acid blast"].beats, const.skill_table["stone skin"].min_mana) == (24, 50)


def test_detect_hidden_is_no_spell(players, said):
    """KBK's row has spell_null (const.c 2149): the skill is the command detect."""
    from rom24 import const

    ch = players("Macrodet")
    const.skill_table["detect hidden"].spell_fun("detect hidden", 50, ch, ch, merc.TARGET_CHAR)
    assert said(ch) == "That's not a spell!\n" and ch.affected == []
