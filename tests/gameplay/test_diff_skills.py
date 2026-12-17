"""Parity wave 4, Task 13 (the skills sweep): differences the lockstep
sweep found in the port's skills.

Each test fails on the port code before its fix, for the reason its
docstring gives, and cites the stock line.
"""

import pytest
from helpers import _room, make_pc, spawn_item, spawn_mob

from rom24 import fight, game_utils, instance, merc, state_checks
from rom24.flags import WeaponFlag

ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe
CITYGUARD = 3068


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
            continue
        if thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


def _backstab_damage(monkeypatch, level, vnum):
    """The damage one_hit passes on for a backstab by a level-``level``
    thief wielding object ``vnum``, with every roll pinned: diceroll 19
    (a hit), and the low end of every other draw."""
    pc = make_pc(name="Diffstabber%d" % vnum, guild="thief", level=level, room_vnum=ROOM)
    for skill in ("backstab", "dagger", "sword"):
        pc.learned[skill] = 100
    mob = spawn_mob(CITYGUARD, _room(ROOM), level=level)
    mob.hit = mob.max_hit = 30000
    weapon = spawn_item(vnum, pc)
    weapon.value[1], weapon.value[2] = 10, 4  # the same dice for both weapons
    weapon.weapon_flags &= ~WeaponFlag.SHARP
    pc.equip(weapon, to_loc="main_hand")
    dealt = []
    monkeypatch.setattr(fight, "damage", lambda ch, victim, dam, dt, dtype, show: dealt.append(dam) or True)
    monkeypatch.setattr(game_utils, "number_range", lambda low, high: low)
    monkeypatch.setattr(game_utils, "number_percent", lambda: 1)
    monkeypatch.setattr(game_utils, "number_bits", lambda width: 19)  # the d20 (fight.c 499): a hit
    monkeypatch.setattr(state_checks, "GET_DAMROLL", lambda ch: 0)
    try:
        fight.one_hit(pc, mob, "backstab")
        return dealt[0]
    finally:
        _gone(weapon, pc, mob)


# --- skills: backstab with a dagger ---------------------------------------------
#
# Stock fight.c one_hit 571-575 multiplies a backstab by 2 + level / 10,
# or by 2 + level / 8 when the weapon's value[0] is 2 (WEAPON_DAGGER). The
# port keeps a weapon's class as its name ("dagger"), so its
# `wield.value[0] != 2` was always true and a dagger got the / 10
# multiplier. Levels 10 and 30 give the same multiplier either way; at
# level 51 stock's is 8 and the port's was 7 (skills sweep step 949: the
# beggar at 29984 hit points on stock, 29986 on the port).


@pytest.mark.parametrize("level, dagger, sword", [(51, 8, 7), (40, 7, 6), (30, 5, 5)])
def test_a_dagger_backstab_multiplies_by_two_plus_level_over_eight(
    monkeypatch, discord, booted_world, level, dagger, sword
):
    """fight.c 571-575: a dagger's backstab is 2 + level / 8 times the
    hit; any other weapon's is 2 + level / 10."""
    with_dagger = _backstab_damage(monkeypatch, level, merc.OBJ_VNUM_SCHOOL_DAGGER)
    with_sword = _backstab_damage(monkeypatch, level, merc.OBJ_VNUM_SCHOOL_SWORD)
    assert with_dagger > 0
    assert with_dagger * sword == with_sword * dagger, (with_dagger, with_sword)
    assert discord.drain() == []
