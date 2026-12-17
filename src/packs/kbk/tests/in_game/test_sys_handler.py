"""KBK's saving throws and dispels (magic.c, lib/sys_handler.py and
hooks/sys_handler.py): every caller of the engine's gets KBK's."""

import pytest
from helpers import _room, run, spawn_mob

from rom24 import api, fight, game_utils, handler_game, handler_magic, hooks, instance, merc
from rom24.flags import ActFlag, AffectFlag, ImmFlag, OffFlag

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


# --- a skill's value (handler.c get_skill) ------------------------------------------------


def test_a_mob_has_kbks_skills(mob):
    victim = mob(20)
    victim.off_flags = OffFlag.TAIL
    victim.act &= ~(ActFlag.THIEF | ActFlag.WARRIOR)
    assert victim.get_skill("tail") == 80  # 3 * 20 + 20; stock: none
    assert victim.get_skill("crush") == 60
    assert victim.get_skill("palm") == 60
    assert victim.get_skill("hide") == 0  # only a thief hides; stock: 60
    assert victim.get_skill("sneak") == 60
    victim.act |= ActFlag.THIEF
    assert victim.get_skill("hide") == 60
    victim.packs["kbk"].specs = ["cheap_shot", "sword_spec"]
    assert victim.get_skill("cheap shot") == 50
    assert victim.get_skill("flurry") == 55  # "mob sword", 35 + 20
    assert victim.get_skill("gouge") == 0  # "mob dagger": not specced


def test_a_weapon_specialization_gates_its_skills(players):
    ch = players("Specced", level=30, guild="warrior")
    ch.learned["flurry"] = 80
    assert ch.get_skill("flurry") == 0  # "ws sword", and no sword chosen
    ch.packs["kbk"].warrior_specs[0] = 1  # WEAPON_SWORD
    assert ch.get_skill("flurry") == 80
    ch.learned["spin"] = 70  # "ws spear"; a staff counts as a spear
    ch.packs["kbk"].warrior_specs[1] = 9
    assert ch.get_skill("spin") == 70


def test_an_immortal_has_the_classes_skills_at_any_level(players):
    ch = players("Highone", level=52, guild="warrior")
    ch.learned["cleave"] = 60  # a warrior's at 53
    assert ch.get_skill("cleave") == 60
    ch.level = ch.trust = 50
    assert ch.get_skill("cleave") == 0


def test_a_moron_and_forget_cut_the_skill(players, rolls):
    from rom24.flags import PlrFlag

    ch = players("Moron", level=30, guild="warrior")
    ch.learned["kick"] = 90
    ch.act |= PlrFlag(1 << 21)
    assert ch.get_skill("kick") == 30
    ch.act &= ~PlrFlag(1 << 21)
    ch.affect_add(handler_game.AFFECT_DATA(type="forget", level=30, duration=5))
    left = rolls(46, 45)
    assert ch.get_skill("kick") == 30  # 46 > 45: a third
    assert ch.get_skill("kick") == 90 and left == []


# --- learning (skills.c check_improve) --------------------------------------------------


def test_a_player_learns_at_kbks_odds_and_gets_no_experience(players, monkeypatch, said):
    from helpers import pin_range

    ch = players("Learner", level=30, guild="warrior")
    ch.packs["kbk"].newbie = False
    ch.learned["kick"] = 50
    exp = ch.exp
    draws = []

    def roll(a, b):
        draws.append((a, b))
        return {(1, 500): 1, (1, 100): 30}[(a, b)]

    pin_range(monkeypatch, roll)  # 30 < 50 (100 - 50): stock's 1000 and 5% need not apply
    ch.check_improve("kick", True, 1)
    assert ch.learned["kick"] == 51 and ch.exp == exp
    assert "You have become better at kick!" in said(ch)
    assert draws == [(1, 500), (1, 100)]


def test_a_failure_teaches_at_25_percent_and_more(players, monkeypatch, said):
    from helpers import pin_range

    ch = players("Learnerb", level=30, guild="warrior")
    ch.packs["kbk"].newbie = False
    ch.learned["kick"] = 98
    pin_range(monkeypatch, lambda a, b: {(1, 500): 1, (1, 100): 24, (1, 3): 3}[(a, b)])
    ch.check_improve("kick", False, 1)
    assert ch.learned["kick"] == 100
    assert "You learn from your mistakes, and manage to perfect kick!" in said(ch)


def test_a_newbie_learns_no_cleave_and_the_scrolls_teach_six_times(players, monkeypatch, said):
    from helpers import pin_range, spawn_item

    ch = players("Learnerc", level=53, guild="warrior")
    ch.learned["cleave"] = 50
    draws = []
    pin_range(monkeypatch, lambda a, b: draws.append((a, b)) or 1)
    ch.check_improve("cleave", True, 1)
    assert draws == [] and ch.learned["cleave"] == 50
    ch.learned["kick"] = 50
    ch.packs["kbk"].newbie = False
    # 45 * learn (int 18: 40) / (4 * 4) = 112; with the scrolls 672, past 500.
    pin_range(monkeypatch, lambda a, b: {(1, 500): 500, (1, 100): 1}[(a, b)])
    ch.check_improve("kick", True, 4)
    assert ch.learned["kick"] == 50
    scrolls = spawn_item(1231, ch)
    ch.equip(scrolls, to_loc="held")
    assert ch.get_eq("held") is scrolls
    ch.check_improve("kick", True, 4)
    assert ch.learned["kick"] == 51


# --- affects ---------------------------------------------------------------------------


def test_a_joined_affect_of_more_than_20_hours_keeps_its_time(players):
    ch = players("Joiner", level=30)
    ch.affect_join(handler_game.AFFECT_DATA(type="bless", level=30, duration=30))
    ch.affect_join(handler_game.AFFECT_DATA(type="bless", level=30, duration=10))
    assert [af.duration for af in ch.affected] == [30]
    ch.affect_strip("bless")
    ch.affect_join(handler_game.AFFECT_DATA(type="bless", level=30, duration=20))
    ch.affect_join(handler_game.AFFECT_DATA(type="bless", level=30, duration=10))
    assert [af.duration for af in ch.affected] == [30]


def test_one_immune_to_sleep_is_unaffected(players, said):
    ch, other = players("Sleepless", level=30), players("Watcher", level=30)
    ch.imm_flags |= ImmFlag(1 << 26)
    said(other)
    ch.affect_add(
        handler_game.AFFECT_DATA(type="sleep", level=30, duration=5, where=merc.TO_AFFECTS, bitvector=AffectFlag.SLEEP)
    )
    assert ch.affected == [] and "You are unaffected." in said(ch)
    assert "Sleepless is unaffected." in said(other)


# --- rooms -----------------------------------------------------------------------------


def test_no_room_is_private(players):
    from rom24.flags import RoomFlag

    ch = players("Alone", level=30)
    room = ch.in_room
    was = room.room_flags
    room.room_flags |= RoomFlag.SOLITARY
    try:
        assert room.stock_is_private() is True and room.is_private() is False
    finally:
        room.room_flags = was


def test_a_spell_of_an_object_fizzles_without_magic(players, said):
    ch = players("Quaffer", level=30)
    room = ch.in_room
    was = room.room_flags
    room.room_flags |= api.RoomFlag(1 << 28)
    try:
        handler_magic.obj_cast_spell("armor", 30, ch, ch, None)
    finally:
        room.room_flags = was
    assert ch.affected == [] and "Your spell fizzles and dies." in said(ch)


def test_the_rooms_of_the_low_levels_and_of_no_newbies(players):
    from helpers import _room

    ch = players("Highlow", level=20)
    room = _room(3001)
    was = room.room_flags
    room.room_flags |= api.RoomFlag(1 << 27)  # low_only
    try:
        assert ch.can_see_room(room) is False
        ch.level = ch.trust = 10
        assert ch.can_see_room(room) is True
        room.room_flags = was | api.RoomFlag(1 << 1)  # no_newbie
        assert ch.can_see_room(room) is False
        ch.packs["kbk"].newbie = False
        assert ch.can_see_room(room) is True
    finally:
        room.room_flags = was


# --- what an affect keeps one from typing (interp.c) ---------------------------------------------


def _held_by(ch, name):
    from rom24 import handler_game

    ch.affect_add(handler_game.AFFECT_DATA(type=name, level=50, duration=5))


def test_forget_keeps_one_from_a_command_of_a_fight_three_times_in_four(players, monkeypatch):
    """KBK interp.c interpret 706-710: forget refuses a command that needs
    one to fight, but flee, when number_percent is under 75."""
    ch = players("Shforget")
    _held_by(ch, "forget")
    rolls = iter([74, 75])
    monkeypatch.setattr(game_utils, "number_percent", lambda: next(rolls))
    assert run(ch, "kill nobody") == "You can't remember how to do that!\n"
    assert run(ch, "kill nobody") == "They aren't here.\n"
    monkeypatch.setattr(game_utils, "number_percent", lambda: 0)
    assert "You can't remember" not in run(ch, "flee")
    assert "You can't remember" not in run(ch, "score")


def test_hold_person_snare_and_resurrect_freeze_all_but_immtalk(players):
    """KBK interp.c 687-704: one held, snared or rising from the dead may do
    nothing but immtalk and astrip; a social is no exception."""
    for name, words in (
        ("hold person", "You are totally frozen.\n"),
        ("resurrect", "You cannot concentrate while resurrecting.\n"),
        ("snare", "Your futile struggling only manages to entangle you further!\n"),
    ):
        ch = players("Shheld" + name.split()[0][:4])
        _held_by(ch, name)
        assert run(ch, "score") == words and run(ch, "smile") == words


def test_timestop_and_power_word_stun(players):
    """KBK interp.c 668-685: timestop leaves immtalk only; power word stun
    leaves score, look, who, affects, group, gt, gtell, astrip and immtalk."""
    ch = players("Shtime")
    _held_by(ch, "timestop")
    assert run(ch, "look") == "Time has frozen for you and you are trapped between ticks of the clock...\n"
    stunned = players("Shstun")
    _held_by(stunned, "power word stun")
    assert run(stunned, "north") == "You are far too stunned by the power word to move.\n"
    assert run(stunned, "smile") == "You are far too stunned by the power word to move.\n"
    assert "far too stunned" not in run(stunned, "score")


def test_the_mud_school_takes_any_low_level_player(players):
    """Stock's rule alone (Living.can_see_room: level 5 and under). KBK let
    only a newbie in, and a cabal ends one's newbie days at the first tick:
    such a level 1 character was locked in the room of the school it was in."""
    school = instance.rooms[instance.instances_by_room[3757][0]]
    low, high = players("Schoollow", level=5), players("Schoolhigh", level=6)
    low.packs["kbk"].newbie = False
    high.packs["kbk"].newbie = True
    assert low.can_see_room(school) and not hooks.refusal(low, "enter", school)
    assert not high.can_see_room(school)
