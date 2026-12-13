"""KBK's special procedures (specials/), the spells and the command of
special.c (spells/specials_spells.py, commands/specials_ram.py) and their
shared code (lib/specials_helpers.py)."""

import pytest
from helpers import pin_bits, pin_range, run, spawn_mob

from rom24 import api, const, game_utils, hooks, instance, merc, special
from rom24.flags import AffectFlag, ImmFlag

CITYGUARD = 3060


def kstate():
    return api.pack_module("kbk/lib/state.py")


@pytest.fixture
def mob(booted_world):
    """mob(ch, spec, level=50): a cityguard by ``ch`` with that special
    procedure, much life and no resistance."""
    made = []

    def make(ch, spec=None, level=50, vnum=CITYGUARD):
        it = spawn_mob(vnum, ch.in_room, level=level)
        it.spec_fun = spec
        it.hit = it.max_hit = 100000
        it.imm_flags = it.res_flags = it.vuln_flags = ImmFlag(0)
        it.affected_by = AffectFlag(0)
        made.append(it)
        return it

    yield make
    for it in made:
        if it.instance_id in instance.characters:
            it.fighting = None
            it.extract(True)


@pytest.fixture
def casts(monkeypatch):
    """casts(*names): each spell of those names only notes its casts, in a
    list of (spell, sn, level, caster, victim) that it returns."""

    def watch(*names):
        seen = []
        for name in names:
            row = const.skill_table[name]

            def note(sn, level, ch, victim, target, name=name):
                seen.append((name, sn, level, ch, victim))

            monkeypatch.setitem(const.skill_table, name, row.model_copy(update={"spell_fun": note}))
        return seen

    return watch


def fight_each_other(ch, victim):
    ch.fighting = victim
    victim.fighting = ch
    ch.position = victim.position = merc.POS_FIGHTING


def helpers():
    return api.pack_module("kbk/lib/specials_helpers.py")


def yells(monkeypatch):
    """The yells that the game makes (do_myell), as (who, text)."""
    heard = []
    monkeypatch.setattr(helpers(), "myell", lambda ch, text: heard.append((ch, text)))
    return heard


def says(monkeypatch):
    """What mobs say (do_say), as (who, text)."""
    heard = []
    monkeypatch.setattr(helpers(), "say", lambda ch, text: heard.append((ch, text)))
    return heard


def spec(name):
    return special.spec_table[name]


# --- when a special procedure runs, and the stock ones KBK changed -----------------------------


def test_a_mob_that_waits_does_not_run_its_special(players, mob):
    """KBK update.c 580: the special procedure runs only while the mob does
    not wait."""
    guard = mob(players("Specwait"))
    assert hooks.special_may_run(guard) is True
    guard.wait = 2
    assert hooks.special_may_run(guard) is False


def test_dragon_breath_is_cast_through_the_table(players, mob, casts, monkeypatch):
    ch = players("Specdragon")
    dragon = mob(ch, "spec_breath_fire")
    fight_each_other(ch, dragon)
    seen = casts("fire breath")
    pin_bits(monkeypatch, lambda width: 0)
    assert spec("spec_breath_fire")(dragon) is True
    assert seen == [("fire breath", "fire breath", 50, dragon, ch)]


def test_cast_cleric_blinds_where_stock_curses(players, mob, casts, monkeypatch):
    """KBK special.c 674: number_bits(4) 5 is blindness (stock: curse)."""
    ch = players("Speccleric")
    cleric = mob(ch, "spec_cast_cleric")
    fight_each_other(ch, cleric)
    seen = casts("blindness", "curse")
    rolls = iter([0, 5])  # the pick of the victim, then the spell
    pin_bits(monkeypatch, lambda width: next(rolls))
    assert spec("spec_cast_cleric")(cleric) is True
    assert seen == [("blindness", "blindness", 50, cleric, ch)]


def test_cast_mage_and_undead_have_kbks_lists(players, mob, casts, monkeypatch):
    ch = players("Specmage")
    mage = mob(ch, "spec_cast_mage")
    fight_each_other(ch, mage)
    seen = casts("fire and ice", "harm")
    rolls = iter([0, 8, 0, 15])
    pin_bits(monkeypatch, lambda width: next(rolls))
    assert spec("spec_cast_mage")(mage) is True
    mage.spec_fun = "spec_cast_undead"
    assert spec("spec_cast_undead")(mage) is True
    assert [cast[0] for cast in seen] == ["fire and ice", "harm"]


def test_cast_adept_nods_at_a_young_player(players, mob, casts, monkeypatch, said):
    ch = players("Specadept", level=5)
    adept = mob(ch, "spec_cast_adept")
    seen = casts("bless")
    rolls = iter([0, 1])
    pin_bits(monkeypatch, lambda width: next(rolls))
    assert spec("spec_cast_adept")(adept) is True
    assert seen == [("bless", "bless", 50, adept, ch)]
    assert "the cityguard closes his eyes for a moment and nods at you" in said(ch).lower()


def test_the_guard_and_executioner_go_for_a_criminal(players, mob, said, monkeypatch):
    ch = players("Speccrim")
    guard = mob(ch, "spec_guard")
    heard = yells(monkeypatch)
    assert spec("spec_guard")(guard) is False
    ch.act |= kstate().flag(api.PlrFlag, "criminal")
    assert spec("spec_guard")(guard) is True
    assert heard == [(guard, "Speccrim is a criminal!  PROTECT THE INNOCENT!!")]
    assert guard.fighting is ch
    other = mob(ch, "spec_executioner")
    assert spec("spec_executioner")(other) is True
    assert heard[-1] == (other, "Speccrim is a criminal!  PROTECT THE INNOCENT!  MORE BLOOOOD!!!")


def test_spec_poison_bites_by_kbks_odds(players, mob, casts, monkeypatch, said):
    ch = players("Specpoison")
    snake = mob(ch, "spec_poison")
    fight_each_other(ch, snake)
    seen = casts("poison")
    pin_range(monkeypatch, lambda low, high: 70 if low == 60 else 71)
    assert spec("spec_poison")(snake) is False  # 71 > 70
    pin_range(monkeypatch, lambda low, high: 70)
    assert spec("spec_poison")(snake) is True
    assert "bites you!" in said(ch)
    assert seen and seen[0][0] == "poison"


def test_spec_thief_takes_gold_and_no_silver(players, mob, monkeypatch):
    ch = players("Specthief")
    thief = mob(ch, "spec_thief", level=20)
    ch.gold, ch.silver = 1000, 1000
    pin_bits(monkeypatch, lambda width: 0)
    pin_range(monkeypatch, lambda low, high: 10 if high == 20 else 1)
    ch.position = merc.POS_SLEEPING
    assert spec("spec_thief")(thief) is True
    assert ch.gold == 1000 - 1000 * 10 // 100 and ch.silver == 1000
