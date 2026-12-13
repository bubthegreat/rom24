"""KBK's fight skills of fight.c 7403-8202 (commands/skills_fight_c.py):
throw, palm, nerve, blindness dust, poison dust, warcry, enlist, tame, find
water and track."""

import pytest
from helpers import pin_range, run, spawn_mob

from rom24 import fight, game_utils, instance, merc
from rom24.flags import ActFlag, AffectFlag, ImmFlag

CITYGUARD = 3060


@pytest.fixture
def mob(players):
    """A cityguard by a player, with much life and no flags of its own."""
    made = []

    def make(ch, level=10):
        guard = spawn_mob(CITYGUARD, ch.in_room, level=level)
        guard.hit = guard.max_hit = 100000
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        guard.act &= ~(ActFlag.AGGRESSIVE | ActFlag.WARRIOR)
        made.append(guard)
        return guard

    yield make
    for guard in made:
        if guard.instance_id in instance.characters:
            guard.fighting = None
            guard.extract(True)


def percents(monkeypatch, *rolls):
    """number_percent gives ``rolls`` in turn, then 50; every other draw its
    lowest value."""
    left = list(rolls)

    def roll(a, b):
        if (a, b) == (1, 100):
            return left.pop(0) if left else 50
        return a

    pin_range(monkeypatch, roll)


def engaged(ch, victim):
    fight.set_fighting(ch, victim)
    fight.set_fighting(victim, ch)


# --- throw ------------------------------------------------------------------------------


def test_throw_throws_the_foe_to_the_ground(players, mob, monkeypatch):
    ch = players("Sfcthrow", guild="assassin")
    ch.learned = {"throw": 100}
    victim = mob(ch)
    engaged(ch, victim)
    percents(monkeypatch, 1)
    out = run(ch, "throw")
    assert "You grab" in out and "to the ground with stunning force!" in out
    assert victim.wait >= 2 * merc.PULSE_VIOLENCE
    assert ch.wait >= 2 * merc.PULSE_VIOLENCE


def test_throw_needs_a_fight_and_the_skill(players, mob):
    ch = players("Sfcthrow2", guild="assassin")
    assert run(ch, "throw") == "Throwing? What's that?\n"
    ch.learned = {"throw": 100}
    victim = mob(ch)
    assert run(ch, "throw " + victim.name.split()[0]) == "But you aren't engaged in combat with them.\n"


# --- palm -------------------------------------------------------------------------------


def test_palm_opens_the_hands(players, monkeypatch):
    ch = players("Sfcpalm", guild="warrior", level=53)
    ch.learned = {"palm": 100}
    percents(monkeypatch, 1)
    assert run(ch, "palm") == "You feel your mind relax and pass power to your opened hands.\n"
    paf = next(paf for paf in ch.affected if paf.type == "palm")
    assert paf.duration == 53 // 3
    assert paf.packs["kbk"].affect_list_msg == "utilizing open palm martial arts"
    assert run(ch, "palm") == "You're already fighting with concentrated open hand martial arts.\n"


# --- nerve ------------------------------------------------------------------------------


def test_nerve_weakens_strength(players, mob, monkeypatch):
    ch = players("Sfcnerve", guild="assassin")
    ch.learned = {"nerve": 100}
    victim = mob(ch)
    engaged(ch, victim)
    percents(monkeypatch, 1)
    out = run(ch, "nerve")
    assert "You grasp" in out and "with pressure points." in out
    paf = next(paf for paf in victim.affected if paf.type == "nerve")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_STR, -3, 10)
    assert run(ch, "nerve") == "They have already been weakened using nerve pressure.\n"


# --- blindness and poison dust ------------------------------------------------------------


def test_blindness_dust_blinds_the_room(players, mob, monkeypatch):
    ch = players("Sfcblind", guild="assassin")
    ch.learned = {"blindness dust": 100}
    victim = mob(ch)
    percents(monkeypatch, 1, 100)  # the skill, then the victim's save
    out = run(ch, "blindness")
    assert "You throw a handful of blindness dust into the room!" in out
    assert victim.is_affected(AffectFlag.BLIND) and victim.is_affected("blindness dust")
    assert victim.fighting is ch  # it fights back
    assert ch.mana == 1000 - 18


def test_poison_dust_poisons_and_a_miss_costs_half(players, mob, monkeypatch):
    ch = players("Sfcpoison", guild="assassin")
    ch.learned = {"poisondust": 100}
    victim = mob(ch)
    percents(monkeypatch, 1, 100)
    assert "You throw a handful of poison dust into the room!" in run(ch, "poisondust")
    assert victim.is_affected(AffectFlag.POISON) and victim.is_affected("poisondust")
    ch.learned = {"poisondust": 50}
    ch.mana = 1000
    percents(monkeypatch, 100)
    assert run(ch, "poisondust") == "You throw out some dust but it is blown away.\n"
    assert ch.mana == 990


# --- warcry -----------------------------------------------------------------------------


def test_warcry_gives_hitroll_and_saves(players, monkeypatch):
    ch = players("Sfcwarcry", guild="warrior", level=35)
    ch.learned = {"warcry": 100}
    hitroll, saves = ch.hitroll, ch.saving_throw
    percents(monkeypatch, 1)
    assert run(ch, "warcry") == "You let out a fierce warcry!\n"
    assert ch.hitroll == hitroll + 5 and ch.saving_throw == saves - 3
    assert ch.mana == 980
    assert run(ch, "warcry") == "You are already affected by a warcry.\n"


# --- enlist -----------------------------------------------------------------------------


def test_enlist_charms_a_warrior(players, mob, monkeypatch):
    ch = players("Sfcenlist", guild="warrior")
    ch.learned = {"enlist": 100}
    victim = mob(ch)
    assert run(ch, "enlist cityguard") == "You may only enlist the aid of those trained as warriors.\n"
    victim.act |= ActFlag.WARRIOR
    percents(monkeypatch, 100)  # no save
    out = run(ch, "enlist cityguard")
    assert "salutes you and prepares to follow into combat." in out
    assert victim.master == ch.instance_id and victim.is_affected(AffectFlag.CHARM)
    assert ch.is_affected("enlist")
    assert run(ch, "enlist cityguard") == "You haven't built up the nerve to recruit anyone else yet.\n"


def test_enlist_refused_means_a_fight(players, mob, monkeypatch):
    ch = players("Sfcenlist2", guild="warrior")
    ch.learned = {"enlist": 100}
    victim = mob(ch, level=45)  # too high: level 50 - 4 for neutral, less than 45 + 8
    victim.act |= ActFlag.WARRIOR
    percents(monkeypatch, 100, 1)
    out = run(ch, "enlist cityguard")
    assert "You yell 'Help! I'm being attacked by" in out
    assert victim.fighting is ch


# --- tame -------------------------------------------------------------------------------


def test_tame_calms_an_aggressive_mob(players, mob, monkeypatch):
    ch = players("Sfctame", guild="ranger")
    ch.learned = {"tame": 100}
    victim = mob(ch)
    assert run(ch, "tame cityguard") == "They are as tame as they can be.\n"
    victim.act |= ActFlag.AGGRESSIVE
    percents(monkeypatch, 1)
    assert "You calm" in run(ch, "tame cityguard")
    assert not victim.act & ActFlag.AGGRESSIVE


# --- find water -------------------------------------------------------------------------


def test_find_water_digs_a_spring(players, monkeypatch):
    ch = players("Sfcwater", guild="ranger")
    ch.learned = {"find water": 100}
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FIELD)
    before = set(ch.in_room.items)
    percents(monkeypatch, 1)
    assert run(ch, "fw") == "You poke about for a bit and eventually dig up a spring of water.\n"
    new = [instance.items[i] for i in ch.in_room.items if i not in before]
    assert [item.vnum for item in new] == [merc.OBJ_VNUM_SPRING]
    assert ch.mana == 985
    for item in new:
        item.extract()
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_WATER_SWIM)
    assert run(ch, "fw") == "Water water all around but not a drop to drink..\n"


# --- track ------------------------------------------------------------------------------


def test_track_finds_nothing_as_in_kbk(players):
    """KBK's gsn_track is never set: no mortal has the skill."""
    ch = players("Sfctrack", guild="ranger")
    assert run(ch, "track someone") == "You peer intently at the ground but discern nothing.\n"


def test_unpinned_draws_still_run(players, mob):
    """The commands run with real draws too."""
    ch = players("Sfcreal", guild="assassin")
    ch.learned = {"throw": 100, "nerve": 100}
    victim = mob(ch)
    engaged(ch, victim)
    game_utils.number_percent()
    run(ch, "throw")
    run(ch, "nerve")
