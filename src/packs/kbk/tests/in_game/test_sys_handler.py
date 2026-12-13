"""KBK's saving throws and dispels (magic.c, lib/sys_handler.py and
hooks/sys_handler.py): every caller of the engine's gets KBK's."""

import pytest
from helpers import _room, spawn_mob

from rom24 import fight, game_utils, handler_game, handler_magic, merc
from rom24.flags import AffectFlag, ImmFlag

VAGABOND = 3063  # Midgaard: no special, no shop, not aggressive


@pytest.fixture
def rolls(monkeypatch):
    """rolls(*values): number_percent gives these in turn; the list of what
    is left tells how many draws there were."""
    left = []

    def give(*values):
        left[:] = values
        monkeypatch.setattr(game_utils, "number_percent", lambda: left.pop(0))
        return left

    return give


@pytest.fixture
def mob(booted_world):
    made = []

    def make(level):
        one = spawn_mob(VAGABOND, _room(3001), level=level)
        made.append(one)
        return one

    yield make
    for one in made:
        fight.stop_fighting(one, True)
        one.extract(True)


def test_a_player_saves_at_kbks_odds(players, rolls):
    """KBK magic.c 253-301: 35 for the same levels, times 9/10: 31. Stock's is
    50 (45 for a caster): a roll of 31 would save there."""
    ch = players("Saver", level=30)
    ch.saving_throw = 0
    left = rolls(30, 31)
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is True
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is False
    assert left == []


def test_two_thirds_of_the_saving_throw_and_a_cap_of_85(players, rolls):
    ch = players("Saverb", level=30)
    ch.saving_throw = -100  # 35 + 66 = 101, 90, then 85
    rolls(84, 85)
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is True
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is False


def test_a_mob_adds_a_third_of_its_level(mob, rolls):
    victim = mob(30)
    victim.saving_throw = 0
    victim.res_flags = ImmFlag(0)
    victim.vuln_flags = ImmFlag(0)
    victim.imm_flags = ImmFlag(0)
    rolls(39, 40)  # 35 + 10 = 45, times 9/10: 40
    assert handler_magic.saves_spell(30, victim, merc.DAM_FIRE) is True
    assert handler_magic.saves_spell(30, victim, merc.DAM_FIRE) is False
    victim.res_flags = ImmFlag.FIRE  # 45 * 1.3 = 58, 52
    rolls(51, 52)
    assert handler_magic.saves_spell(30, victim, merc.DAM_FIRE) is True
    assert handler_magic.saves_spell(30, victim, merc.DAM_FIRE) is False


def test_berserk_adds_a_fifth_of_level_and_drain(players, rolls):
    ch = players("Saverc", level=30)
    ch.saving_throw = 0
    ch.affected_by |= AffectFlag.BERSERK
    ch.packs["kbk"].drain_level = 5
    rolls(36, 37)  # 35 + (5 + 30) / 5 = 42, times 9/10: 37
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is True
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is False


def test_none_saves_while_fighting_the_highest_trust(players, rolls):
    ch, god = players("Saverd", level=30), players("Saverg", level=merc.MAX_LEVEL)
    ch.saving_throw = -1000
    ch.fighting = god
    left = rolls(1)
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is False
    assert left == [1]  # no draw
    ch.fighting = None


def test_strength_of_faith_saves_half_the_time_and_always_from_holy(players, rolls):
    ch = players("Savere", level=30)
    ch.saving_throw = 0
    ch.affect_add(handler_game.AFFECT_DATA(type="strength of faith", level=30, duration=5))
    rolls(49)
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is True
    left = rolls(50, 99)  # the draw comes first, holy saves anyway
    assert handler_magic.saves_spell(30, ch, merc.DAM_HOLY) is True and left == [99]
    rolls(50, 30)  # 31 left after the faith fails
    assert handler_magic.saves_spell(30, ch, merc.DAM_FIRE) is True


def test_elemental_affinity_raises_the_save_against_magic(players, rolls):
    ch = players("Saverf", level=50, guild="warrior")  # a warrior has it at 50
    ch.saving_throw = 0
    ch.learned["elemental affinity"] = 100
    left = rolls(90, 58)  # 35 * (10 + 9) / 10 = 66, times 9/10: 59
    assert handler_magic.saves_spell(50, ch, merc.DAM_FIRE) is True and left == []
    left = rolls(31)  # a blow's kind (slash, 3) gets no affinity and no draw
    assert handler_magic.saves_spell(50, ch, merc.DAM_SLASH) is False and left == []
    ch.learned["elemental affinity"] = 75  # past 75 only
    left = rolls(31)
    assert handler_magic.saves_spell(50, ch, merc.DAM_FIRE) is False and left == []


def test_a_dispel_at_kbks_odds(booted_world, rolls):
    """KBK magic.c saves_dispel 304-314: 68 and 5 a level, 20 to 80; a
    permanent affect holds without a draw."""
    left = rolls(79, 80, 19, 20)
    assert handler_magic.saves_dispel(10, 20, 5) is True  # 118, 80
    assert handler_magic.saves_dispel(10, 20, 5) is False
    assert handler_magic.saves_dispel(30, 10, 5) is True  # -32, 20
    assert handler_magic.saves_dispel(30, 10, 5) is False
    assert handler_magic.saves_dispel(99, 1, -1) is True and left == []


def test_an_affect_that_holds_keeps_its_level(players, rolls, said):
    """KBK magic.c check_dispel 10479-10503 (stock's loses a level)."""
    ch = players("Dispelled", level=30)
    ch.affect_add(handler_game.AFFECT_DATA(type="armor", level=20, duration=5, location=merc.APPLY_AC, modifier=-20))
    rolls(1)
    assert handler_magic.check_dispel(10, ch, "armor") is False
    assert [af.level for af in ch.affected] == [20]
    said(ch)
    rolls(99)
    assert handler_magic.check_dispel(10, ch, "armor") is True
    assert ch.affected == []
    assert "You feel less armored." in said(ch)
