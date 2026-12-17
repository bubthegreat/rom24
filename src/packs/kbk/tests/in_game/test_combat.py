"""KBK's combat core (lib/fight.py), KBK's state of a character and an affect
(sections.py, lib/state.py), and KBK's score and affects (hooks/info.py)."""

import os

import pytest
from helpers import _room, pin_range, run, spawn_item, spawn_mob

from rom24 import api, fight, handler_game, handler_pc, instance, merc, state_checks
from rom24.flags import AffectFlag, ImmFlag

CITYGUARD, SWORD, DAGGER = 3060, 3022, 3021


def kfight():
    return api.pack_module("kbk/lib/fight.py")


def kstate():
    return api.pack_module("kbk/lib/state.py")


# --- shared code ---------------------------------------------------------------------------


def test_the_pack_shares_its_code(booted_world):
    assert kfight().__name__ == "rom24_pack.kbk.lib.fight"
    assert kfight().damage_new.__doc__.startswith("KBK fight.c damage_new")
    with pytest.raises(LookupError):
        api.pack_module("kbk/lib/nothing.py")


# --- the arithmetic, against KBK's C compiled with gcc -----------------------------------------
# The scratch comparison (kbk_math.c, KBK's functions and damage_newer's sums
# copied out of fight.c, against compare.py) ran 1,185,859 sums with 0
# differences. A few of its cases are here, each from the compiled C.

FROM_C_CON = {
    (25, 100): 95,
    (16, 100): 100,
    (15, 100): 102,
    (3, 77): 97,
    (2, 10): 13,
    (1, 10): 14,
    (0, 10): 20,
    (26, 10): 20,
    (18, 999): 989,
}
FROM_C_CHAIN = [
    # dam con ac dt add mult moron edm stone wraith shield barrier aura rage protect dam_mod sanct shroud resist -> C's
    (120, 16, 0, 1000, 0, 1, 0, 100.0, 0, 0, 0, 0, 0, 0, 0, 100, 0, 0, 0, 112),
    (500, 12, -750, 1005, 25, 150, 0, 125.0, 1, 0, 1, 0, 0, 0, 1, 100, 1, 0, 1, 148),
    (4000, 20, -9000, 1000, 0, 1, 0, 100.0, 0, 0, 0, 0, 0, 1, 0, 80, 0, 0, 2, 607),
    (60, 9, 200, -1, 0, 1, 0, 50.0, 0, 1, 0, 1, 1, 0, 0, 10, 1, 1, 0, 1),
    (300, 3, -6000, 1010, 0, 115, 0, 175.5, 0, 0, 1, 0, 1, 1, 1, 140, 1, 1, 1, 35),
    (9000, 16, 0, 1000, 0, 1, 0, 100.0, 0, 0, 0, 0, 0, 0, 0, 100, 0, 0, 0, 2416),  # the cap of 3000
]


@pytest.mark.parametrize("con_dam", list(FROM_C_CON))
def test_constitution_as_kbks_c(booted_world, con_dam):
    assert kfight().con_multiplier(*con_dam) == FROM_C_CON[con_dam]


@pytest.fixture
def mob(players):
    """A cityguard by a player, with much life, all of its blows let through
    by its constitution (16), and no armor, resistance or sanctuary."""
    made = []

    def make(ch):
        guard = spawn_mob(CITYGUARD, ch.in_room)
        guard.hit = guard.max_hit = 100000
        guard.stat = lambda stat: 16
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        bare(guard)
        made.append(guard)
        return guard

    yield make
    for guard in made:
        if guard.instance_id in instance.characters:
            guard.fighting = None
            guard.extract(True)


def bare(ch, ac=0):
    """Armor such that GET_AC is ``ac``, whatever the dexterity adds."""
    ch.armor = [0] * 4
    ch.armor = [ac - state_checks.GET_AC(ch, merc.AC_EXOTIC)] * 4


def _victim_as(victim, con, ac, stone, wraith, shield, barrier, aura, protect, dam_mod, sanct, shroud, resist):
    victim.stat = lambda stat: con
    bare(victim, ac)
    for on, name in (
        (stone, "stone skin"),
        (wraith, "wraithform"),
        (shield, "shield"),
        (barrier, "barrier"),
        (aura, "aura"),
    ):
        if on:
            victim.affected.append(handler_game.AFFECT_DATA(type=name, duration=5))
    if protect:
        victim.affected_by |= AffectFlag.PROTECT_EVIL
    if sanct:
        victim.affected_by |= AffectFlag.SANCTUARY
    if shroud:
        victim.affected.append(handler_game.AFFECT_DATA(type="shroud", duration=5))
    flag = {1: "res_flags", 2: "vuln_flags", 3: "imm_flags"}.get(resist)
    if flag:
        setattr(victim, flag, getattr(victim, flag) | ImmFlag.ENERGY)
    kstate().char(victim).dam_mod = dam_mod
    return victim


@pytest.mark.parametrize("case", FROM_C_CHAIN)
def test_damage_newer_as_kbks_c(players, mob, case):
    """The whole of damage_newer's sums, through the real damage_newer, for
    cases of the 200,000 the scratch comparison ran."""
    dam, con, ac, dt, add, mult, moron, edm, *rest, want = case
    stone, wraith, shield, barrier, aura, rage, protect, dam_mod, sanct, shroud, resist = rest
    ch = players("Combatch")
    ch.alignment = -1000 if protect else 0
    kstate().char(ch).enhanced_dam_mod = edm
    if rage:
        ch.affected.append(handler_game.AFFECT_DATA(type="rage", duration=5))
    victim = _victim_as(mob(ch), con, ac, stone, wraith, shield, barrier, aura, protect, dam_mod, sanct, shroud, resist)
    kfight().damage_newer(
        ch,
        victim,
        dam,
        dt,
        merc.DAM_ENERGY,
        False,
        kfight().HIT_UNBLOCKABLE,
        add,
        mult,
        None,
        True,
        True,
        None,
        True,
    )
    assert victim.max_hit - victim.hit == want


# --- damage -------------------------------------------------------------------------------------


def test_the_engines_damage_is_kbks(players, mob, said):
    """A spell of core under KBK: fight.damage asks the engine's decision, and
    KBK's damage answers it, with KBK's words and the damage in brackets."""
    ch, other = players("Combatch"), players("Combatsee")
    victim = mob(ch)
    assert fight.damage(ch, victim, 50, "magic missile", merc.DAM_ENERGY, True) is True
    assert victim.max_hit - victim.hit == 49  # 50 * 100 / 100.01
    assert "Your magic missile EVISCERATES the cityguard! [49]" in said(ch)
    assert "Combatch's magic missile EVISCERATES the cityguard! [49]" in said(other)
    assert kstate().char(ch).pause == 1 and kstate().char(victim).pause == 10  # KBK's numbers


def test_a_mana_shield_takes_the_damage(players, mob):
    ch = players("Combatch")
    victim = mob(ch)
    victim.affected.append(handler_game.AFFECT_DATA(type="mana shield", duration=5))
    victim.mana, hit = 1000, victim.hit
    kfight().damage(ch, victim, 101, "magic missile", merc.DAM_ENERGY, False)
    assert (victim.hit, victim.mana) == (hit, 1000 - 96)  # 85 and 80% of 16, times 100 / 100.01


def test_fire_leaves_wounds_that_do_not_regenerate(players, mob):
    ch = players("Combatch")
    victim = mob(ch)
    victim.hit = victim.max_hit = 1000
    kfight().damage(ch, victim, 40, "fireball", merc.DAM_FIRE, False)
    lost = victim.max_hit - victim.hit
    assert lost > 0 and kstate().char(victim).noregen_dam == lost


def test_an_affect_deals_damage_for_its_owner(players, mob, monkeypatch):
    owner = players("Combatch")
    victim = mob(owner)
    victim.hit = 10
    poison = handler_game.AFFECT_DATA(type="poison", duration=5)
    kstate().affect(poison).owner_name = "Combatch"
    killers = []
    monkeypatch.setattr(fight, "slain", lambda ch, dead: killers.append((ch, dead)))
    kfight().damage_newer(
        owner, victim, 50000, "poison", merc.DAM_POISON, False, False, 0, 1, None, True, True, poison, False
    )
    assert killers == [(owner, victim)]  # the kill is the poisoner's


# --- blows ----------------------------------------------------------------------------------------


@pytest.fixture
def counted(monkeypatch):
    """The blows of a round: each one_hit's dt."""
    blows = []
    monkeypatch.setattr(kfight(), "one_hit", lambda ch, victim, dt: blows.append(dt))
    return blows


def test_a_round_is_kbks(players, counted, monkeypatch):
    ch, victim = players("Combatch"), players("Combatvict")
    ch.fighting = victim
    pin_range(monkeypatch, lambda a, b: b)  # every roll its most: no extra attack lands
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    assert counted == [merc.TYPE_UNDEFINED]
    kstate().char(ch).num_attacks = 3  # KBK's extra attacks
    counted.clear()
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    assert len(counted) == 4


def test_the_second_weapon_strikes(players, counted, monkeypatch):
    ch, victim = players("Combatch"), players("Combatvict")
    ch.fighting = victim
    ch.learned.update({"second attack": 75, "dual wield": 75})
    ch.hitroll = 50
    sword, dagger = spawn_item(SWORD, ch), spawn_item(DAGGER, ch)
    ch.equip(sword, True, False, False)
    ch.raw_equip(dagger, "dual_wield")
    assert kstate().second_weapon(ch) is dagger and kstate().count_hands(ch) == 2
    pin_range(monkeypatch, lambda a, b: a)  # every roll its least: each attack lands
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    assert "dual wield" in counted


def test_a_mobs_round_has_its_extra_attacks(players, counted, monkeypatch):
    ch = players("Combatch")
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.fighting, mob.wait = ch, 0
    kstate().char(mob).num_attacks = 2
    pin_range(monkeypatch, lambda a, b: b)
    fight.multi_hit(mob, ch, merc.TYPE_UNDEFINED)
    assert counted.count(merc.TYPE_UNDEFINED) >= 3
    mob.extract(True)


def test_a_fight_goes_on(players, said):
    """A real fight under KBK, a few rounds: blows land with KBK's words."""
    ch = players("Combatch", level=20)
    mob = spawn_mob(CITYGUARD, ch.in_room)
    mob.hit = mob.max_hit = 100000
    run(ch, "kill guard")
    for _round in range(3):
        fight.violence_update()
    heard = said(ch)
    assert "[" in heard and "]" in heard
    ch.fighting = mob.fighting = None
    mob.extract(True)


# --- KBK's state ------------------------------------------------------------------------------------


def test_a_mob_gets_its_index_s_numbers(booted_world):
    """The area files say damage_percent (DMOD), attacks (AMOD), regen and
    enhanced_percent (ENHA); they are the mob's dam_mod and the rest."""
    mobs = list(instance.npc_templates.values())
    assert any(mob.packs["kbk"].dam_mod != 100 for mob in mobs)
    assert any(mob.packs["kbk"].num_attacks for mob in mobs)
    copy = spawn_mob(next(mob.vnum for mob in mobs if mob.packs["kbk"].dam_mod != 100), _room(3001))
    assert copy.packs["kbk"].dam_mod == instance.npc_templates[copy.vnum].packs["kbk"].dam_mod
    copy.extract(True)


def test_an_affect_moves_kbks_numbers(players):
    ch = players("Combatch")
    held = kstate().char(ch)
    for location, field, more in (
        (28, "dam_mod", -20),
        (27, "regen_rate", 5),
        (29, "num_attacks", 2),
        (30, "enhanced_dam_mod", 25),
    ):
        before = getattr(held, field)
        paf = handler_game.AFFECT_DATA(type="giant strength", duration=5, location=location, modifier=more)
        ch.affect_add(paf)
        assert getattr(held, field) == before + more
        ch.affect_remove(ch.affected[0])
        assert getattr(held, field) == before


def test_regeneration_at_each_round(players, monkeypatch):
    ch = players("Combatch")
    ch.hit = 10
    kstate().char(ch).regen_rate = 5
    pin_range(monkeypatch, lambda a, b: b)
    api.hooks.pulse("violence")
    assert ch.hit == 15


def test_kbks_state_is_saved(players):
    ch = players("Combatsave")
    held = kstate().char(ch)
    held.ethos, held.hometown, held.dam_mod, held.kills = -1000, 2, 80, [1, 0, 0, 1]
    held.enhanced_dam_mod, held.zombies = 125.0, [("a zombie", 20, 300)]
    paf = handler_game.AFFECT_DATA(type="poison", duration=5, location=merc.APPLY_STR, modifier=-2)
    kstate().affect(paf).aftype = kstate().AFT_MALADY
    kstate().affect(paf).affect_list_msg = "makes you sick"
    ch.affect_add(paf)
    ch.save(force=True)
    folder = handler_pc.pfile_dir(ch.name)
    ch.extract(True)
    back = handler_pc.Pc.load("Combatsave")
    assert back is not None
    again = kstate().char(back)
    assert (again.ethos, again.hometown, again.dam_mod, again.kills) == (-1000, 2, 80, [1, 0, 0, 1])
    assert again.enhanced_dam_mod == 125.0 and again.zombies == [("a zombie", 20, 300)]
    poison = next(paf for paf in back.affected if paf.type == "poison")
    assert (kstate().affect(poison).aftype, kstate().affect(poison).affect_list_msg) == (3, "makes you sick")
    assert os.path.isdir(folder)


# --- score and affects ------------------------------------------------------------------------------


def test_score_is_kbks(players, said):
    ch = players("Combatch", level=35)
    held = kstate().char(ch)
    held.hometown, held.ethos, held.dam_mod, held.num_attacks = 1, 1000, 70, 2
    held.warrior_specs[0] = 6
    text = run(ch, "score")
    assert text.startswith("Combatch")
    assert "Ethos    : Lawful" in text and "Hometown : Midgaard" in text
    assert "All damage received decreased by 30%. " in text
    assert "Number of attacks increased by 2." in text
    assert "You are specialized in whip/flail." in text
    assert "AC magic  :" in text


def test_affects_are_kbks(players):
    ch = players("Combatch")
    assert run(ch, "affects") == "You are not affected by anything.\n"
    poison = handler_game.AFFECT_DATA(type="poison", duration=1, location=merc.APPLY_STR, modifier=-2)
    kstate().affect(poison).aftype = kstate().AFT_MALADY
    ch.affect_add(poison)
    hidden = handler_game.AFFECT_DATA(type="sneak", duration=-1)
    kstate().affect(hidden).aftype = kstate().AFT_INVIS
    ch.affect_add(hidden)
    shown = handler_game.AFFECT_DATA(type="bless", duration=0)
    kstate().affect(shown).affect_list_msg = "blesses you"
    ch.affect_add(shown)
    text = run(ch, "affects")
    assert text == (
        "You are affected by:\n"
        "Spell: bless               : blesses you for less than an hour.\n"
        "Malady: poison             : modifies strength by -2 for 1 hour.\n"
    )


def test_an_objects_kbk_locations_count_when_worn(players, said):
    """KBK handler.c equip_char 2220-2245 and affect_modify 1344-1357: an
    object's affects of KBK's own locations (here 28, the share of damage
    taken, and 29, the number of attacks) count while it is worn."""
    ch = players("Combatring")
    spawn_item(244, ch)  # a turquoise ring: -50% damage taken, four attacks more
    spawn_item(214, ch)  # 'Dusk': one attack more
    held = kstate().char(ch)
    dam_mod, attacks = held.dam_mod, held.num_attacks
    run(ch, "wear ring")
    run(ch, "wear boots")
    assert held.dam_mod == dam_mod - 50 and held.num_attacks == attacks + 5
    run(ch, "remove ring")
    run(ch, "remove boots")
    assert held.dam_mod == dam_mod and held.num_attacks == attacks
