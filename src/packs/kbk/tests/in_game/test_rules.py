"""KBK's armor, weight limits and level costs (hooks/armor.py, weight.py, experience.py)."""

import sys

import pytest
from helpers import run, spawn_item, spawn_mob

from rom24 import fight, hooks, merc

CITYGUARD, SWORD = 3060, 3022


def pack_module(name):
    return next(
        m for m in sys.modules.values() if (getattr(m, "__file__", "") or "").endswith("kbk/hooks/%s.py" % name)
    )


# KBK fight.c calculate_ac_redux and `dam -= dam * redux`, from KBK's C
# compiled with gcc: armor to (redux, the cut of 1, 7, 100, 999 and 3000).
FROM_C = {
    200: (-0.0266666673, [1, 7, 102, 1025, 3080]),
    0: (0.0, [1, 7, 100, 999, 3000]),
    -75: (0.00999999978, [0, 6, 99, 989, 2970]),
    -750: (0.100000001, [0, 6, 90, 899, 2700]),
    -5624: (0.749866664, [0, 1, 25, 249, 750]),
    -5625: (0.75, [0, 1, 25, 249, 750]),
    -5626: (0.75999999, [0, 1, 24, 239, 720]),
    -9000: (0.850000024, [0, 1, 15, 149, 450]),
    -20000: (0.930000007, [0, 0, 7, 69, 210]),
}


@pytest.mark.parametrize("ac", list(FROM_C))
def test_armor_cuts_damage_as_kbks_c(booted_world, ac):
    armor = pack_module("armor")
    redux, cuts = FROM_C[ac]
    assert armor.redux(ac) == pytest.approx(redux, abs=1e-9)
    assert [armor.cut(dam, ac) for dam in (1, 7, 100, 999, 3000)] == cuts


def test_every_kind_of_damage_meets_the_armor_against_magic(players):
    """KBK fight.c 1446-1461 switches on dt, the attack, not on the kind of
    damage: a blow's dt is 1000 and more, so only the armor against magic
    counts."""
    ch = players("Rulearmor")
    ch.armor = [-750, -75, 0, -9000]  # pierce, bash, slash, exotic
    ch.stat = lambda stat: 10  # dex 10 adds no armor
    assert [
        hooks.armor_cut(ch, 100, kind) for kind in (merc.DAM_PIERCE, merc.DAM_BASH, merc.DAM_SLASH, merc.DAM_FIRE)
    ] == [15] * 4


def test_a_blow_lands_without_a_roll(players):
    ch = players("Ruleswing")
    mob = spawn_mob(CITYGUARD, ch.in_room)
    assert not any(hooks.swing_missed(ch, mob, merc.TYPE_HIT, merc.DAM_SLASH, 20) for _ in range(50))
    mob.extract(True)


def test_rings_count_once(booted_world):
    assert [hooks.armor_times(slot) for slot in ("left_finger", "right_finger", "body", "main_hand")] == [1, 1, 3, 0]


def test_what_a_level_costs(booted_world):
    experience = pack_module("experience")
    assert experience.per_level("dwarf", "necromancer", 1) == 1850
    assert experience.per_level("human", "warrior", 51) == 7500
    assert experience.per_level("elf", "paladin", 10) == int(2400 + 9 * 2400 * 0.08)
    assert experience.per_level("giant", "mage", 1) == 1500  # neither is KBK's: no more


def test_the_experience_of_each_level(players):
    experience = pack_module("experience")
    ch = players("Rulelevel", race="dwarf", guild="necromancer", level=10)
    assert hooks.exp_for_level(ch, 1) == 0
    assert hooks.exp_for_level(ch, 11) == experience.per_level("dwarf", "necromancer", 10) * 10
    ch.exp = hooks.exp_for_level(ch, 11) - 1
    assert "(1 exp to level)" in run(ch, "worth")


def test_what_one_carries_and_wields(players):
    ch = players("Ruleweight", level=10)
    ch.stat = lambda stat: 18
    assert (ch.can_carry_n(), ch.can_carry_w(), hooks.wield_weight(ch)) == (21 + 1 + 3, 21 + 80 + 300, 54)
    sword = spawn_item(SWORD, ch)
    sword.level, sword.weight = 1, 55
    assert "too heavy for you to wield" in run(ch, "wield sword")
    sword.weight = 54
    assert "too heavy" not in run(ch, "wield sword")


def test_damage_takes_the_cut(players):
    ch = players("Rulehit")
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.hit = mob.max_hit = 5000
    mob.armor = [-750] * 4
    mob.position = merc.POS_SLEEPING  # dex adds no armor to one asleep
    mob.stat = lambda stat: 16  # constitution 16 lets all of it through (con_multiplier)
    fight.damage(ch, mob, 30, merc.TYPE_HIT, merc.DAM_SLASH, False)
    # 30 less a tenth is 27; KBK's dam_mod of 100 then takes 27 * 100 / 100.01.
    assert mob.hit == 5000 - 26
    mob.extract(True)


def test_a_weapon_too_heavy_goes_back_in_the_bag(players, said):
    from rom24 import handler_game

    ch = players("Ruleheavy", level=10)
    sword = spawn_item(SWORD, ch)
    sword.level, sword.weight = 1, 20
    run(ch, "wield sword")
    assert ch.slots.main_hand is sword
    bread = spawn_item(3010, ch)  # picked up after: it is first of what one carries
    assert ch.inventory[0] == bread.instance_id
    said(ch)
    sword.weight = 1000
    ch.affect_modify(handler_game.AFFECT_DATA(location=merc.APPLY_STR, modifier=0), True)
    assert ch.slots.main_hand is None and sword.in_living is ch
    assert ch.inventory[0] == sword.instance_id  # KBK's obj_to_char puts it first again
    assert "You can no longer find the strength to wield" in said(ch)


def test_a_weapon_that_cannot_be_disarmed_stays(players):
    from rom24 import api, flags, handler_game

    ch = players("Rulestays", level=10)
    sword = spawn_item(SWORD, ch)
    sword.level, sword.weight = 1, 20
    run(ch, "wield sword")
    sword.weight = 1000
    sword.extra_flags |= flags.names(api.ExtraFlag)["no_disarm"]
    ch.affect_modify(handler_game.AFFECT_DATA(location=merc.APPLY_STR, modifier=0), True)
    assert ch.slots.main_hand is sword


def test_experience_has_no_floor(players):
    from rom24 import update

    ch = players("Rulefloor", level=10)
    ch.exp = 100
    update.gain_exp(ch, -1000)
    assert ch.exp == -900
