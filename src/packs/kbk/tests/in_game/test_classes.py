"""KBK's class code (tracerah.c, necro.c, assassin.c, ranger.c): commands/classes_*.py,
spells/classes_*.py, lib/classes_helpers.py and hooks/classes_hooks.py."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import (
    api,
    const,
    fight,
    handler_game,
    handler_magic,
    hooks,
    instance,
    interp,
    merc,
    object_creator,
    registry,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, ImmFlag, OffFlag, RoomFlag

SPECCED = [1, 2, 3, 4, 5, 6, 8, 10]  # KBK merc.h WEAPON_*: all, staff as spear and whip as flail

# ==================== tracerah ====================


TR_CITYGUARD, TR_SWORD, TR_SHIELD = 3060, 3022, 3097


def tr_low(a, b):
    return a


def tr_state():
    return api.pack_module("kbk/lib/state.py")


def tr_teach(monkeypatch, ch, *names):
    """``ch`` has learned each skill at 100%, and may use it from level 1,
    specialized in every weapon (KBK get_skill)."""
    ch.packs["kbk"].warrior_specs = SPECCED
    for name in names:
        monkeypatch.setitem(ch.guild.skills, name, (1, 1))
        ch.learned[name] = 100


def tr_wield(ch, kind, vnum=TR_SWORD):
    item = spawn_item(vnum, ch)
    item.value[0] = kind
    ch.equip(item, True, False, False, "main_hand")
    return item


def tr_stop(*chars):
    for ch in chars:
        ch.fighting = None
        ch.position = merc.POS_STANDING


@pytest.fixture
def tr_mob():
    made = []

    def make(ch, hit=100000, level=None):
        guard = spawn_mob(TR_CITYGUARD, ch.in_room, level)
        guard.hit = guard.max_hit = hit
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        made.append(guard)
        return guard

    yield make
    for guard in made:
        if guard.instance_id in instance.characters:
            guard.fighting = None
            guard.extract(True)


@pytest.fixture
def tr_pvp(monkeypatch):
    """Players may fight here (the engine asks for a clan)."""
    monkeypatch.setattr(fight, "is_safe", lambda ch, victim: False)


def tr_fighting(ch, victim):
    fight.set_fighting(ch, victim)
    fight.set_fighting(victim, ch)


# --- cranial, blackjack, garrotte: to sleep ----------------------------------------------------


def test_cranial_knocks_out_with_a_mace(players, tr_mob, monkeypatch):
    ch = players("Trcranial")
    tr_teach(monkeypatch, ch, "cranial")
    guard = tr_mob(ch)
    assert run(ch, "cranial") == "They aren't here.\n"  # as KBK: no word finds no one
    assert run(ch, "cranial cityguard") == "You must be wielding an mace to do that.\n"
    tr_wield(ch, "mace")
    pin_range(monkeypatch, tr_low)
    out = run(ch, "cranial cityguard")
    assert "You strike the cityguard over the head with" in out.replace("The cityguard", "the cityguard")
    paf = next(paf for paf in guard.affected if paf.type == "cranial")
    assert paf.bitvector & AffectFlag.SLEEP and paf.duration == 2 and paf.level == ch.level + guard.level
    assert tr_state().affect(paf).affect_list_msg == "knocked unconscious"
    assert guard.position == merc.POS_SLEEPING and ch.wait == 24
    assert run(ch, "cranial cityguard") == "They are already dazed with a strike to the head.\n"
    tr_stop(ch, guard)


def test_cranial_that_fails_hurts_and_dazes(players, tr_mob, monkeypatch):
    ch = players("Trcranial2")
    tr_teach(monkeypatch, ch, "cranial")
    tr_wield(ch, "mace")
    guard = tr_mob(ch)
    pin_range(monkeypatch, lambda a, b: b)
    run(ch, "cranial cityguard")
    assert not guard.is_affected("cranial") and guard.hit < guard.max_hit
    assert guard.wait >= merc.PULSE_VIOLENCE and ch.wait >= 24
    tr_stop(ch, guard)


def test_blackjack_puts_to_sleep_and_guards_the_head(players, tr_mob, monkeypatch):
    ch = players("Trblackjack")
    tr_teach(monkeypatch, ch, "blackjack")
    guard = tr_mob(ch)
    assert run(ch, "blackjack") == "Blackjack who?\n"
    pin_range(monkeypatch, tr_low)
    out = run(ch, "blackjack cityguard")
    assert "You whack the cityguard over the head with a heavy looking sack. Ouch." in out.replace("The c", "the c")
    assert guard.position == merc.POS_SLEEPING
    sleep = next(paf for paf in guard.affected if paf.type == "blackjack")
    assert sleep.duration == 2 and sleep.bitvector & AffectFlag.SLEEP
    guard_paf = next(paf for paf in guard.affected if paf.type == "black guard")
    assert guard_paf.duration == 6 and tr_state().affect(guard_paf).aftype == tr_state().AFT_INVIS
    assert run(ch, "blackjack cityguard") == "They are already sleeping.\n"
    tr_stop(ch, guard)


def test_blackjack_missed_hits_for_85(players, tr_pvp, monkeypatch):
    ch, victim = players("Trbjack"), players("Trbjacked")
    tr_teach(monkeypatch, ch, "blackjack")
    pin_range(monkeypatch, lambda a, b: b)
    out = run(ch, "blackjack trbjacked")
    assert "You attempt to blackjack Trbjacked but fail." in out
    assert victim.hit < victim.max_hit and victim.is_affected("black guard")
    assert tr_state().char(victim).last_fight_name == "Trbjack"
    tr_stop(ch, victim)


def test_garrotte_chokes_to_sleep(players, tr_mob, monkeypatch):
    ch = players("Trgarrotte")
    tr_teach(monkeypatch, ch, "garrotte")
    guard = tr_mob(ch)
    assert run(ch, "garrotte") == "They aren't here.\n"
    pin_range(monkeypatch, tr_low)
    out = run(ch, "garrotte cityguard")
    assert "you manage to slip a length of cord around" in out
    paf = next(paf for paf in guard.affected if paf.type == "garrotte")
    assert paf.duration == 2 and paf.bitvector & AffectFlag.SLEEP and guard.position == merc.POS_SLEEPING
    assert ch.wait == 36
    tr_stop(ch, guard)


def test_garrotte_that_fails_weakens_and_warns(players, tr_mob, monkeypatch):
    ch = players("Trgarrotte2")
    tr_teach(monkeypatch, ch, "garrotte")
    guard = tr_mob(ch)
    pin_range(monkeypatch, lambda a, b: b)
    run(ch, "garrotte cityguard")
    timers = [paf for paf in guard.affected if paf.type == "garrotte timer"]
    assert {paf.location for paf in timers} == {merc.APPLY_CON, merc.APPLY_HITROLL}
    assert next(paf for paf in timers if paf.location == merc.APPLY_CON).modifier == -6
    assert guard.hit < guard.max_hit and guard.fighting is ch
    tr_stop(ch, guard)
    assert "is alert and too prepared" in run(ch, "garrotte cityguard")
    tr_stop(ch, guard)


def test_a_sleeper_immune_to_sleep_is_unaffected(players, tr_mob, monkeypatch):
    ch = players("Trgarrotte3")
    tr_teach(monkeypatch, ch, "garrotte")
    guard = tr_mob(ch)
    guard.imm_flags = tr_state().flag(ImmFlag, "sleep")
    pin_range(monkeypatch, tr_low)
    run(ch, "garrotte cityguard")
    assert not guard.is_affected("garrotte")
    tr_stop(ch, guard)


# --- weapon blows ------------------------------------------------------------------------------


def test_entwine_holds_the_legs(players, tr_mob, monkeypatch):
    ch = players("Trentwine")
    tr_teach(monkeypatch, ch, "entwine")
    guard = tr_mob(ch)
    assert run(ch, "entwine") == "You need a whip or flail to entwine with.\n"
    tr_wield(ch, "whip")
    assert run(ch, "entwine") == "But you aren't fighting anyone!\n"
    tr_fighting(ch, guard)
    pin_range(monkeypatch, tr_low)
    out = run(ch, "entwine")
    assert "around the cityguard's legs, entwining" in out.replace("The c", "the c")
    paf = next(paf for paf in guard.affected if paf.type == "entwine")
    assert paf.duration == 1 and tr_state().affect(paf).affect_list_msg == "unable to flee"
    tr_stop(ch, guard)


def test_legsweep_sends_down(players, tr_mob, monkeypatch):
    ch = players("Trlegsweep")
    tr_teach(monkeypatch, ch, "legsweep")
    guard = tr_mob(ch)
    tr_wield(ch, "sword")
    assert run(ch, "legsweep cityguard") == "You can't do that with your weapon.\n"
    ch.unequip("main_hand")
    tr_wield(ch, "staff")
    pin_range(monkeypatch, tr_low)
    out = run(ch, "legsweep cityguard")
    assert "You legsweep the cityguard and" in out.replace("The c", "the c")
    assert guard.wait >= 21 and ch.wait == 24
    tr_stop(ch, guard)


def test_rising_phoenix_kick_kicks_the_foes(players, tr_mob, monkeypatch):
    ch = players("Trphoenix")
    tr_teach(monkeypatch, ch, "rising pheonix kick")
    guard = tr_mob(ch)
    assert run(ch, "risingphoenixkick") == "You aren't fighting anyone.\n"
    tr_fighting(ch, guard)
    pin_range(monkeypatch, tr_low)
    out = run(ch, "risingphoenixkick")
    assert "With a powerful leap, you execute the rising pheonix kick on" in out
    assert guard.hit < guard.max_hit and guard.wait >= 24 and ch.wait == 24
    tr_stop(ch, guard)


def test_double_spin_kick_kicks_twice(players, tr_mob, monkeypatch):
    ch = players("Trspin")
    tr_teach(monkeypatch, ch, "double spin kick")
    guard = tr_mob(ch)
    tr_fighting(ch, guard)
    pin_range(monkeypatch, tr_low)
    out = run(ch, "doublespinkick")
    assert "With a quick hop, you spin your leg around and smash" in out
    assert "Seizing upon natural rhythm, you spin around again" in out
    assert guard.wait >= 12 and ch.wait == 24
    tr_stop(ch, guard)


def test_charge_with_a_polearm(players, tr_mob, monkeypatch):
    ch = players("Trcharge")
    tr_teach(monkeypatch, ch, "charge")
    guard = tr_mob(ch)
    assert run(ch, "charge") == "Charge into who?\n"
    assert run(ch, "charge cityguard") == "You must be wielding a polearm to do that.\n"
    tr_wield(ch, "polearm")
    pin_range(monkeypatch, tr_low)
    out = run(ch, "charge cityguard")
    assert "You lower your weapon and charge" in out and ch.wait == 24
    ch.position = merc.POS_STANDING  # the engine lets no one fighting use a command of the standing
    assert run(ch, "charge cityguard") == "You can't charge while fighting.n"
    tr_stop(ch, guard)


def test_kotegaeshi_saps_strength_and_dexterity(players, tr_mob, monkeypatch):
    ch = players("Trkote")
    tr_teach(monkeypatch, ch, "kotegaeshi")
    guard = tr_mob(ch)
    tr_fighting(ch, guard)
    pin_range(monkeypatch, tr_low)
    out = run(ch, "kotegaeshi")
    assert "You grab the cityguard's wrist and twist it violently." in out.replace("The c", "the c")
    mods = sorted((paf.location, paf.modifier) for paf in guard.affected if paf.type == "kotegaeshi")
    assert mods == [(merc.APPLY_STR, -9), (merc.APPLY_DEX, -9)] or mods == [(merc.APPLY_DEX, -9), (merc.APPLY_STR, -9)]
    assert ch.wait == 24
    tr_stop(ch, guard)


def test_impale_wounds_the_chest(players, tr_mob, monkeypatch):
    ch = players("Trimpale")
    tr_teach(monkeypatch, ch, "impale")
    guard = tr_mob(ch)
    tr_wield(ch, "sword")
    assert run(ch, "impale cityguard") == "You must be wielding a spear to impale people.\n"
    ch.unequip("main_hand")
    tr_wield(ch, "spear")
    pin_range(monkeypatch, tr_low)
    out = run(ch, "impale cityguard")
    assert "You drive" in out and "impaling" in out
    wounds = [paf for paf in guard.affected if paf.type == "impale"]
    assert {paf.location for paf in wounds} == {merc.APPLY_DEX, merc.APPLY_STR, merc.APPLY_NONE}
    assert all(paf.modifier == -10 and paf.duration == 5 for paf in wounds)
    assert run(ch, "impale cityguard") == "They already have a chest wound.\n"
    tr_stop(ch, guard)


def test_impale_of_a_master_may_burst_the_heart(players, tr_mob, monkeypatch):
    ch = players("Trimpale2")
    tr_teach(monkeypatch, ch, "impale")
    guard = tr_mob(ch)
    tr_wield(ch, "spear")
    percents = iter([98, 1])
    pin_range(monkeypatch, lambda a, b: next(percents, a) if (a, b) == (1, 100) else a)
    out = run(ch, "impale cityguard")
    assert "straight through" in out and "heart!" in out
    assert guard.instance_id not in instance.characters or guard.in_room is None


def test_chop_strikes_overhead(players, tr_mob, monkeypatch):
    ch = players("Trchop")
    tr_teach(monkeypatch, ch, "chop")
    guard = tr_mob(ch)
    tr_fighting(ch, guard)
    assert run(ch, "chop") == "You need a weapon to chop with.\n"
    tr_wield(ch, "polearm")
    pin_range(monkeypatch, tr_low)
    assert "You execute a controlled overhead attack with your polearm." in run(ch, "chop")
    assert ch.wait == 24
    tr_stop(ch, guard)


def test_crescent_slashes_the_chest(players, tr_mob, monkeypatch):
    ch = players("Trcrescent")
    tr_teach(monkeypatch, ch, "crescent")
    guard = tr_mob(ch)
    tr_fighting(ch, guard)
    tr_wield(ch, "spear")
    pin_range(monkeypatch, tr_low)
    assert "in a wide arc, slashing the cityguard across the chest." in run(ch, "crescent").replace("The c", "the c")
    tr_stop(ch, guard)
    pin_range(monkeypatch, lambda a, b: b)
    tr_fighting(ch, guard)
    assert "in a wide arc, but miss!" in run(ch, "crescent")
    tr_stop(ch, guard)


def test_weapon_trip_strikes_the_legs(players, tr_mob, monkeypatch):
    ch = players("Trwtrip")
    tr_teach(monkeypatch, ch, "weapon trip")
    guard = tr_mob(ch)
    assert run(ch, "weapontrip cityguard") == "You need a weapon to trip with.\n"
    tr_wield(ch, "sword")
    pin_range(monkeypatch, tr_low)
    out = run(ch, "weapontrip cityguard")
    assert "low and deliver a punishing blow to the cityguard's legs!" in out.replace("The c", "the c")
    assert guard.hit < guard.max_hit and ch.wait == 24
    tr_stop(ch, guard)


def test_dent_destroys_armor(players, tr_mob, monkeypatch):
    ch = players("Trdent")
    tr_teach(monkeypatch, ch, "dent")
    guard = tr_mob(ch)
    shield = spawn_item(TR_SHIELD, guard)
    guard.equip(shield, True, False, False, "off_hand")
    tr_fighting(ch, guard)
    tr_wield(ch, "mace")
    pin_range(monkeypatch, tr_low)
    word = shield.name.split()[0]
    out = run(ch, "dent " + word)
    assert "with your mace" in out
    assert shield.instance_id not in instance.items and ch.wait == 24
    assert "fail to make contact" in run(ch, "dent nothing")
    tr_stop(ch, guard)


def test_dent_leaves_a_brand_alone(players, tr_mob, monkeypatch):
    """KBK tracerah.c 1764: a brand (WEAR_BRAND) is unaffected, as energy is."""
    ch = players("Trdentb")
    tr_teach(monkeypatch, ch, "dent")
    guard = tr_mob(ch)
    brand = spawn_item(TR_SHIELD, guard)
    guard.raw_equip(brand, "brand")
    tr_fighting(ch, guard)
    tr_wield(ch, "mace")
    pin_range(monkeypatch, tr_low)
    out = run(ch, "dent " + brand.name.split()[0])
    assert "Your mace makes contact with" in out and "but it seems unaffected." in out
    assert brand.instance_id in instance.items and guard.get_eq("brand") is brand
    tr_stop(ch, guard)


def test_pummel_with_bare_fists(players, tr_mob, monkeypatch):
    ch = players("Trpummel")
    tr_teach(monkeypatch, ch, "pummel")
    guard = tr_mob(ch)
    tr_fighting(ch, guard)
    first = iter([100])
    pin_range(monkeypatch, lambda a, b: next(first, a) if (a, b) == (1, 100) else a)
    out = run(ch, "pummel")
    assert "You pummel the cityguard with your fists." in out.replace("The c", "the c")
    assert "they look battered and bruised" in out
    paf = next(paf for paf in guard.affected if paf.type == "pummel")
    assert (paf.where, paf.location, paf.modifier) == (merc.TO_VULN, tr_state().APPLY_DAM_MOD, 30)
    tr_stop(ch, guard)
    tr_wield(ch, "sword")
    tr_fighting(ch, guard)
    assert run(ch, "pummel") == "You need both hands free to pummel with.\n"
    tr_stop(ch, guard)


# --- the rest ----------------------------------------------------------------------------------


def test_barkskin_hardens_the_skin(players, monkeypatch):
    ch = players("Trbark")
    assert run(ch, "barkskin") == "You do not know how to turn your skin to bark.\n"
    tr_teach(monkeypatch, ch, "barkskin")
    assert run(ch, "barkskin") == "Your skin slowly becomes covered in hardened bark.\n"
    paf = next(paf for paf in ch.affected if paf.type == "barkskin")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_AC, -750, 12)
    assert ch.mana == 960
    assert run(ch, "barkskin") == "Your skin is already covered in bark.\n"


def test_jinx_counts_the_skills(players):
    ch = players("Trjinx", level=60)
    out = run(ch, "jinx")
    assert out.startswith("Entries found in skill table: ") and "\n0) " in out


def test_jinx_writes_the_cabals_info(players, monkeypatch, tmp_path):
    """KBK tracerah.c 1299 and db.c printCabalInfo 5584-5681."""
    from rom24 import settings

    monkeypatch.setattr(settings, "SYSTEM_DIR", str(tmp_path))
    ch = players("Trjinxc", level=60)
    run(ch, "jinx")
    text = (tmp_path / "cinfo.txt").read_text()
    assert text.startswith("ancient------------------------\nLong Name: Masters of Intrigue\nRaces Allowed: human ")
    assert "\nAlign: evil\nEthos: any\nPowers: " in text and text.count("------------------------") == 9


def test_throwdown_drops_what_is_held(players):
    ch = players("Trthrow")
    assert run(ch, "throwdown") == "You have nothing to throw down.\n"
    sword = tr_wield(ch, "sword")
    assert "You throw" in run(ch, "throwdown")
    assert sword.instance_id in ch.in_room.items and ch.get_eq("main_hand") is None


def test_darkshout_only_at_night(players, monkeypatch):
    ch = players("Trshout")
    tr_teach(monkeypatch, ch, "darkshout")
    monkeypatch.setattr(handler_game.weather_info, "sunlight", merc.SUN_LIGHT)
    assert run(ch, "darkshout") == "You can only darkshout during the night.\n"


def test_darkshout_belal_gives_hit_and_damage(players, monkeypatch):
    ch = players("Trshout2")
    tr_teach(monkeypatch, ch, "darkshout")
    monkeypatch.setattr(handler_game.weather_info, "sunlight", merc.SUN_DARK)
    pin_range(monkeypatch, tr_low)
    assert "The will of The Devil Be'lal overcomes you." in run(ch, "darkshout")
    mods = sorted((paf.location, paf.modifier) for paf in ch.affected if paf.type == "darkshout")
    assert mods == sorted([(merc.APPLY_DAMROLL, 20), (merc.APPLY_HITROLL, 20)])
    assert run(ch, "darkshout") == "You already embrace the will of an unholy shade.\n"


def test_darkshout_mephistopheles_leaves_its_mark(players, monkeypatch):
    ch = players("Trshout3")
    tr_teach(monkeypatch, ch, "darkshout")
    monkeypatch.setattr(handler_game.weather_info, "sunlight", merc.SUN_DARK)
    pin_range(monkeypatch, lambda a, b: 4 if (a, b) == (1, 8) else a)
    assert "Mephistopheles overcomes you." in run(ch, "darkshout")
    assert api.pack_module("kbk/lib/fight.py").affect_modifier(ch, "darkshout", -1) == 4


def test_darkshout_baalzebub_sends_a_nightwalker(players, monkeypatch):
    ch = players("Trshout4")
    tr_teach(monkeypatch, ch, "darkshout")
    monkeypatch.setattr(handler_game.weather_info, "sunlight", merc.SUN_DARK)
    pin_range(monkeypatch, lambda a, b: 5 if (a, b) == (1, 8) else a)
    out = run(ch, "darkshout")
    assert "A nightwalker appears before you, bound to your servitude." in out
    walkers = [mob for mob in instance.npcs.values() if mob.vnum == 1200 and mob.master == ch.instance_id]
    assert len(walkers) == 1 and walkers[0].level == ch.level and walkers[0].is_affected(AffectFlag.CHARM)
    walkers[0].extract(True)


def test_each_name_finds_its_command(players):
    names = (
        "crescent",
        "dent",
        "weapontrip",
        "chop",
        "garrotte",
        "kotegaeshi",
        "blackjack",
        "impale",
        "risingphoenixkick",
        "doublespinkick",
        "entwine",
        "tripwire",
        "charge",
        "throwdown",
        "darkshout",
        "barkskin",
        "cranial",
        "legsweep",
        "pummel",
        "intercept",
        "jinx",
    )
    for name in names:
        found = interp.find_command(name, merc.MAX_LEVEL)
        assert found is not None and found.name == name


def test_intercept_on_and_off(players, monkeypatch):
    ch = players("Trintercept")
    assert run(ch, "intercept on") == "You don't know how to do that.\n"
    tr_teach(monkeypatch, ch, "intercept")
    assert run(ch, "intercept") == "Syntax: intercept <on/off>\n"
    assert run(ch, "intercept on") == "You will now attempt to intercept items from other thieves.\n"
    paf = next(paf for paf in ch.affected if paf.type == "intercept")
    assert paf.duration == -1 and not tr_state().affect(paf).strippable
    assert run(ch, "intercept off") == "You will no longer attempt to intercept items from other thieves.\n"
    assert not ch.is_affected("intercept")


# ==================== necro ====================


NE_CITYGUARD, NE_SWORD, NE_TEMPLE = 3060, 3022, 3001
NE_ZOMBIE, NE_L_GOLEM, NE_G_GOLEM, NE_SKELETON_MOB, NE_MUMMY = 2901, 2911, 2915, 2921, 2922
NE_SKELETON_OBJ, NE_CORPSE_NPC, NE_CORPSE_PC, NE_HEAD = 2925, 10, 11, 12


def ne_cast(name, ch, target, level=None, kind=merc.TARGET_CHAR):
    const.skill_table[name].spell_fun(name, ch.level if level is None else level, ch, target, kind)


def ne_lib(name):
    return registry.module_of("kbk/lib/%s.py" % name)


def ne_teach(monkeypatch, ch, name, percent=100):
    monkeypatch.setitem(ch.guild.skills, name, (1, 1))
    ch.learned[name] = percent


def ne_target(monkeypatch, text):
    monkeypatch.setattr(handler_magic, "target_name", text)


@pytest.fixture
def ne_mobs():
    made = []

    def make(vnum, room, master=None):
        mob = spawn_mob(vnum, room)
        if master is not None:
            mob.affected_by |= AffectFlag.CHARM
            mob.master = mob.leader = master.instance_id
        made.append(mob)
        return mob

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def ne_followers(ch, vnum=None):
    return [
        mob for mob in instance.npcs.values() if mob.master == ch.instance_id and (vnum is None or mob.vnum == vnum)
    ]


@pytest.fixture
def ne_gone():
    """Extracts, after the test, what a spell made for these casters."""
    casters = []
    yield casters.append
    for ch in casters:
        for mob in ne_followers(ch):
            mob.extract(True)


def ne_corpse(room, vnum, whose, level=30):
    corpse = spawn_item(vnum, room)
    corpse.short_descr = "the corpse of %s" % whose
    corpse.level = level
    return corpse


# --- registration ------------------------------------------------------------------------------


def test_ne_spells_and_commands_are_here(booted_world):
    tracerah = (
        "true sight",
        "resistance",
        "charge weapon",
        "chromatic fire",
        "blizzard",
        "sequester demon",
        "sigil of pain",
    )
    necro = (
        "hex",
        "dark summons",
        "banshee call",
        "minion tactics",
        "minion sanc",
        "minion flight",
        "minion sneak",
        "minion haste",
        "minion recall",
        "minion trans",
        "maledict corpse",
        "decay corpse",
        "preserve",
        "lesser golem",
        "greater golem",
        "mummify",
        "animate skeleton",
    )
    for name in tracerah:
        assert const.SPELLS.source(name) == "kbk/spells/classes_tracerah.py", name
    for name in necro:
        assert const.SPELLS.source(name) == "kbk/spells/classes_necro.py", name
    assert interp.cmd_table["ritual"].position == merc.POS_STANDING
    lich = interp.cmd_table["lich"]
    assert (lich.position, lich.level, lich.log) == (merc.POS_DEAD, merc.MAX_LEVEL, merc.LOG_ALWAYS)


# --- tracerah.c spells -------------------------------------------------------------------------


def test_ne_true_sight_cures_blindness(players, said):
    ch = players("Netrue")
    ch.affect_add(handler_game.AFFECT_DATA(type="blindness", duration=3, bitvector=AffectFlag.BLIND))
    ne_cast("true sight", ch, ch)
    text = said(ch)
    assert "You can see again!" in text and "Your vision sharpens!" in text
    assert not ch.is_affected("blindness") and ch.affected_by & AffectFlag.DETECT_INVIS
    assert ch.wait == 2 * merc.PULSE_VIOLENCE
    ne_cast("true sight", ch, ch)
    assert "You already see truly." in said(ch)


def test_ne_resistance_is_armor(players, said):
    ch = players("Neresist")
    before = ch.armor[merc.AC_EXOTIC]
    ne_cast("resistance", ch, None)
    assert "You build up an intense mental resolve" in said(ch)
    paf = state_checks.affect_find(ch.affected, "resistance")
    assert (paf.location, paf.modifier, paf.duration) == (merc.APPLY_AC, -1500, 50 // 3)
    assert ch.armor[merc.AC_EXOTIC] == before - 1500
    ne_cast("resistance", ch, None)
    assert "You already resist blows." in said(ch)


def test_ne_charge_weapon_and_its_end(players, said, monkeypatch):
    ch = players("Necharge")
    sword = spawn_item(NE_SWORD, ch)
    sword.value[3] = 3  # slash
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("charge weapon", ch, sword, kind=merc.TARGET_ITEM)
    shock = registry.module_of("kbk/lib/sys_handler.py").attack_lookup("shbite")
    assert shock and const.attack_table[shock].damage == merc.DAM_LIGHTNING
    assert "becomes electrified." in said(ch) and sword.value[3] == shock
    paf = state_checks.affect_find(sword.affected, "charge weapon")
    assert paf.duration == 8
    ne_cast("charge weapon", ch, sword, kind=merc.TARGET_ITEM)
    assert "That weapon is already charged." in said(ch)
    sword.affect_remove(paf)  # its time ran out: the hook gives the attack back
    assert sword.value[3] == instance.item_templates[NE_SWORD].value[3]
    sword.extract()


def test_ne_chromatic_fire_casts_a_random_spell(players, said, ne_mobs, monkeypatch):
    ch = players("Nechroma")
    mob = ne_mobs(NE_CITYGUARD, ch.in_room)
    cast = []
    monkeypatch.setattr(ne_lib("magic"), "cast_spell", lambda name, lvl, c, v, t: cast.append((name, lvl, v)))
    pin_range(monkeypatch, lambda low, high: low)  # offensive[0]; one in four: yes
    ne_cast("chromatic fire", ch, mob)
    assert cast == [("blindness", 50, mob)]
    assert "A fiery mass appears at your bidding" in said(ch)
    assert ch.is_affected("chromatic fire")
    ne_cast("chromatic fire", ch, mob)
    assert "Nothing happens." in said(ch)


def test_ne_blizzard_needs_the_open_sky(players, said, monkeypatch):
    ch = players("Neblizin")
    monkeypatch.setattr(state_checks, "IS_OUTSIDE", lambda c: False)
    ne_cast("blizzard", ch, None)
    assert "You can't cast this spell outside." in said(ch)


def test_ne_sequester_demon(players, said, monkeypatch):
    ch, victim = players("Neseq"), players("Neseqv")
    ne_target(monkeypatch, "Neseqv")
    monkeypatch.setattr(fight, "is_safe", lambda a, b: False)
    hits = []
    monkeypatch.setattr(ne_lib("fight"), "multi_hit", lambda m, v, dt: hits.append((m, v)))
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("sequester demon", ch, victim)
    assert "You sequester a demonic creature to assault Neseqv!" in said(ch)
    [(demon, target)] = hits
    state = ne_lib("state")
    assert demon.vnum == 200 and target is victim and state.char(demon).owner == ch.instance_id
    assert state.char(demon).hunting == victim.instance_id
    ne_cast("sequester demon", ch, victim)
    assert "You have already sequestered a being of the night." in said(ch)
    demon.extract(True)


def test_ne_sigil_of_pain(players, said, ne_mobs, monkeypatch):
    ch = players("Nesigil")
    mob = ne_mobs(NE_CITYGUARD, ch.in_room)
    blows = []
    monkeypatch.setattr(ne_lib("fight"), "damage_new", lambda *a: blows.append((a[2], a[3], a[4], a[9])) or True)
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("sigil of pain", ch, mob)
    assert blows == [(50, "sigil of pain", merc.DAM_NEGATIVE, "sigil of pain")]
    mods = sorted((paf.location, paf.modifier) for paf in mob.affected if paf.type == "sigil of pain")
    assert mods == [(merc.APPLY_DAMROLL, -10), (28, 40)]


# --- necro.c spells ----------------------------------------------------------------------------


def test_ne_hex_at_full_power(players, said, ne_mobs, monkeypatch):
    ch = players("Nehex")
    mob = ne_mobs(NE_CITYGUARD, ch.in_room)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    pin_range(monkeypatch, lambda low, high: high)
    ne_cast("hex", ch, mob)
    text = said(ch)
    assert (
        "unleashing a hex upon the cityguard!" in text.lower()
        and "You feel drained from the power of your hex." in text
    )
    assert mob.affected_by & AffectFlag.CURSE and mob.affected_by & AffectFlag.BLIND
    assert mob.affected_by & AffectFlag.PLAGUE and mob.affected_by & AffectFlag.POISON
    assert ch.hit == int(1000 * ((98 - 12.0) / 100.1))
    ne_cast("hex", ch, mob)
    assert "They are already hexed." in said(ch)


def test_ne_hex_resisted(players, said, ne_mobs, monkeypatch):
    ch = players("Nehexr")
    mob = ne_mobs(NE_CITYGUARD, ch.in_room)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: True)
    pin_range(monkeypatch, lambda low, high: high)
    ne_cast("hex", ch, mob)
    assert "staggers for a moment, but resists the hex." in said(ch) and not mob.is_affected("hex")


def test_ne_dark_summons(players, said, ne_mobs):
    ch = players("Nedark")
    far = ne_mobs(NE_ZOMBIE, instance.rooms[instance.instances_by_room[NE_TEMPLE][0]], master=ch)
    ne_cast("dark summons", ch, None)
    assert far.in_room is ch.in_room and "kneeling before Nedark outside the circle." in said(ch)
    assert ch.is_affected("dark summons")
    ne_cast("dark summons", ch, None)
    assert "You cannot summon your minions again yet." in said(ch)


def test_ne_dark_summons_unanswered(players, said):
    ch = players("Nedarkn")
    ne_cast("dark summons", ch, None)
    assert "Your summonings went unanswered." in said(ch) and not ch.is_affected("dark summons")


def test_ne_banshee_call(players, said, ne_gone, monkeypatch):
    ch = players("Nebansh")
    ne_gone(ch)
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("banshee call", ch, None)
    banshees = ne_followers(ch, NE_ZOMBIE)
    assert len(banshees) == 5 and all(b.short_descr == "a banshee spirit" and b.level == 47 for b in banshees)
    assert said(ch).count("A banshee rises from the earth before you.") == 5
    ne_cast("banshee call", ch, None)
    assert "You already control an army of banshees." in said(ch)


def test_ne_minion_tactics_and_sneak(players, said, ne_mobs):
    ch = players("Netactic")
    zombie = ne_mobs(NE_ZOMBIE, ch.in_room, master=ch)
    ne_cast("minion tactics", ch, ch)
    assert zombie.off_flags & OffFlag.BASH and zombie.off_flags & OffFlag.CRUSH and "Ok." in said(ch)
    ne_cast("minion sneak", ch, ch)
    assert zombie.affected_by & AffectFlag.SNEAK


@pytest.mark.parametrize(
    "spell, cast_as",
    [("minion sanc", "sanctuary"), ("minion flight", "fly"), ("minion haste", "haste"), ("minion trans", "pass door")],
)
def test_ne_minion_spells_cast_on_zombies(players, said, ne_mobs, monkeypatch, spell, cast_as):
    ch = players("Neminion")
    zombie = ne_mobs(NE_ZOMBIE, ch.in_room, master=ch)
    golem = ne_mobs(NE_G_GOLEM, ch.in_room, master=ch)
    cast = []
    monkeypatch.setattr(ne_lib("magic"), "cast_spell", lambda name, lvl, c, v, t: cast.append((name, c, v)))
    ne_cast(spell, ch, ch)
    caster = zombie if cast_as == "pass door" else ch
    assert cast == [(cast_as, caster, zombie)] and golem not in [v for _, _, v in cast]
    assert "Ok." in said(ch)


def test_ne_minion_recall(players, said, ne_mobs, monkeypatch):
    ch = players("Nerecall")
    zombie = ne_mobs(NE_ZOMBIE, ch.in_room, master=ch)
    temple = instance.rooms[instance.instances_by_room[NE_TEMPLE][0]]
    move = ne_lib("state").move
    monkeypatch.setattr(ne_lib("magic"), "cast_spell", lambda name, lvl, c, v, t: move(c, temple))
    ne_cast("minion recall", ch, ch)
    assert ch.in_room is temple and zombie.in_room is temple


def test_ne_maledict_corpse(players, said, monkeypatch):
    ch = players("Nemaled")
    corpse = ne_corpse(ch.in_room, NE_CORPSE_PC, "Someone")
    ne_target(monkeypatch, "corpse")
    ne_cast("maledict corpse", ch, None)
    assert "You kneel down and pronounce a maledictive curse upon the corpse of Someone." in said(ch)
    assert corpse.extra_flags & ne_lib("state").flag(ExtraFlag, "maledicted")
    corpse.extract()
    other = ne_corpse(ch.in_room, NE_CORPSE_NPC, "a fido")
    ne_cast("maledict corpse", ch, None)
    assert "You can only maledict player corpses." in said(ch)
    other.extract()


def test_ne_decay_corpse_leaves_a_skeleton(players, said, monkeypatch):
    ch = players("Nedecay", guild="necromancer")
    ne_teach(monkeypatch, ch, "decay corpse")
    corpse = ne_corpse(ch.in_room, NE_CORPSE_NPC, "a fido", level=20)
    inside = spawn_item(NE_SWORD, corpse)
    ne_target(monkeypatch, "corpse")
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("decay corpse", ch, None)
    assert "You decay the flesh off the corpse of a fido and reduce it to a skeleton." in said(ch)
    assert corpse.instance_id not in instance.items and inside.in_room is ch.in_room
    skeleton = ch.get_item_here("skeleton")
    assert skeleton.short_descr == "the skeleton of a fido" and skeleton.level == 20
    assert skeleton.packs["kbk"].item_type == "skeleton"
    skeleton.extract()
    inside.extract()


def test_ne_preserve_slows_decay(players, said, monkeypatch):
    ch = players("Nepreserve", guild="necromancer")
    ne_teach(monkeypatch, ch, "preserve")
    head = spawn_item(NE_HEAD, ch)
    head.timer = 5
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("preserve", ch, head, kind=merc.TARGET_ITEM)
    assert "You surround" in said(ch) and head.timer == 5 + 25 and ch.wait == merc.PULSE_VIOLENCE
    ne_cast("preserve", ch, head, kind=merc.TARGET_ITEM)
    assert "It's already in very well preserved condition." in said(ch)
    head.extract()


def test_ne_lesser_golem_from_parts(players, said, ne_gone, monkeypatch):
    ch = players("Nelgolem", guild="necromancer")
    ne_gone(ch)
    parts = [spawn_item(NE_HEAD + i, ch) for i in range(3)]
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("lesser golem", ch, None)
    assert "You fashion a flesh golem to serve you!" in said(ch)
    assert all(part.instance_id not in instance.items for part in parts)
    [golem] = ne_followers(ch, NE_L_GOLEM)
    lvl = 50 - 3 + 3
    assert golem.level == lvl and golem.max_hit == lvl * lvl // 2 + lvl and golem.affected_by & AffectFlag.CHARM
    ne_cast("lesser golem", ch, None)
    assert "You aren't up to fashioning another golem yet." in said(ch)


def test_ne_lesser_golem_needs_two_parts(players, said):
    ch = players("Nelgolemn", guild="necromancer")
    ne_cast("lesser golem", ch, None)
    assert "You don't have any body parts to animate." in said(ch)
    head = spawn_item(NE_HEAD, ch)
    ne_cast("lesser golem", ch, None)
    assert "You don't have enough parts to build a flesh golem." in said(ch)
    head.extract()


def test_ne_greater_golem(players, said, ne_gone):
    ch = players("Neggolem", guild="necromancer")
    ne_gone(ch)
    ne_cast("greater golem", ch, None)
    [golem] = ne_followers(ch, NE_G_GOLEM)
    assert golem.level == 50 and golem.max_hit == 2500 and golem.damroll == 5 + 100 // 3
    assert "You fashion an iron golem to serve you!" in said(ch)


def test_ne_mummify(players, said, ne_gone, monkeypatch):
    ch = players("Nemummy", guild="necromancer")
    ne_gone(ch)
    ne_teach(monkeypatch, ch, "mummify")
    ne_corpse(ch.in_room, NE_CORPSE_NPC, "a fido", level=30)
    ne_target(monkeypatch, "corpse")
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("mummify", ch, None)
    assert "You invoke the powers of death and the corpse of a fido slowly rises to it's feet." in said(ch)
    [mummy] = ne_followers(ch, NE_MUMMY)
    assert mummy.short_descr == "the mummy of a fido" and mummy.level == 30
    assert mummy.is_affected("animate dead") and mummy.affected_by & AffectFlag.CHARM
    ne_cast("mummify", ch, None)
    assert "You have not yet regained your powers to over the dead." in said(ch)


def test_ne_animate_skeleton(players, said, ne_gone, monkeypatch):
    ch = players("Neskel", guild="necromancer")
    ne_gone(ch)
    ne_teach(monkeypatch, ch, "animate skeleton")
    bones = spawn_item(NE_SKELETON_OBJ, ch.in_room)
    bones.short_descr, bones.level = "the skeleton of a fido", 30
    bones.packs["kbk"].item_type = "skeleton"
    ne_target(monkeypatch, "skeleton")
    pin_range(monkeypatch, lambda low, high: low)
    ne_cast("animate skeleton", ch, None)
    [skeleton] = ne_followers(ch, NE_SKELETON_MOB)
    assert skeleton.short_descr == "the skeleton of a fido" and skeleton.level == 24
    assert ch.is_affected("animate skeleton") and skeleton.affected_by & AffectFlag.CHARM
    assert "slowly rises to it's feet." in said(ch)


def test_ne_undead_control_counts(players, ne_mobs):
    ch = players("Necontrol", level=29)
    for _ in range(2):
        ne_mobs(NE_ZOMBIE, ch.in_room, master=ch)
    helpers = ne_lib("classes_helpers")
    control, skeletons = helpers.undead_control(ch)
    assert (control, skeletons) == (16, 0) and helpers.too_many_undead(ch, control)


# --- necro.c commands, and the corpse's class --------------------------------------------------


def test_ne_corpse_knows_the_class(players):
    ch = players("Necorpsec", guild="necromancer")
    corpse = object_creator.create_item(instance.item_templates[NE_CORPSE_PC], 0)
    hooks.corpse_made(ch, corpse)
    assert corpse.packs["kbk"].owner_class == "necromancer"
    corpse.extract()


def test_ne_ritual_of_abominations(players, said, monkeypatch):
    ch = players("Neritual", guild="necromancer")
    corpse = ne_corpse(ch.in_room, NE_CORPSE_PC, "Someone")
    corpse.packs["kbk"].owner_class = "necromancer"
    pin_range(monkeypatch, lambda low, high: 95)
    out = run(ch, "ritual corpse")
    assert "A phylactery formed from the corpse of Someone's own energy" in out
    assert ch.mana == 700 and corpse.packs["kbk"].no_phylactery
    assert corpse.description == "A corpse is charred and blackened beyond recognition here."
    stone = [instance.items[n] for n in ch.inventory if instance.items[n].vnum == 2975]
    assert stone, "a diamond phylactery"
    paf = state_checks.affect_find(ch.affected, "ritual of abominations")
    assert paf.duration == 80 and not ne_lib("state").affect(paf).dispel_at_death
    assert "You cannot perform the Ritual of Abominations on that." in run(ch, "ritual corpse")
    stone[0].extract()
    corpse.extract()


def test_ne_ritual_refusals(players):
    ch = players("Neritualr")
    ch.mana = 100
    assert "You don't have the 300 mana required" in run(ch, "ritual corpse")
    ch.mana = 1000
    assert "Which corpse do you wish to perform it on?" in run(ch, "ritual")
    assert "That corpse is not here." in run(ch, "ritual corpse")


def test_ne_phylactery_by_class():
    pick = registry.module_of("kbk/commands/classes_necro.py").phylactery_vnum
    assert pick("assassin", 95) == 2970 and pick("assassin", 94) == 2985 and pick("assassin", 10) == 2994
    assert pick("bard", 99) == 2994


def test_ne_lich(players, said):
    imm = players("Nelichimm", level=merc.MAX_LEVEL)
    victim = players("Nelichv")
    out = run(imm, "lich Nelichv")
    assert "Nelichv is now a Lich." in out
    assert "Your mortal body begins to decompose as you gain unholy power!" in said(victim)
    assert victim.race.name == "lich" and victim.learned["minion tactics"] == 1
    assert victim.perm_stat[merc.STAT_STR] == const.pc_race_table[imm.race.name].max_stats[merc.STAT_STR]
    assert "They are lich already." in run(imm, "lich Nelichv")


def test_ne_lich_refusals(players):
    mortal = players("Nelichm", level=50)
    mortal.trust = merc.MAX_LEVEL  # past the command's level, KBK's own test remains
    assert "Huh?" in run(mortal, "lich Nelichm")
    imm = players("Nelichi", level=merc.MAX_LEVEL)
    assert "Syntax: lich <char>" in run(imm, "lich")
    assert "They aren't playing." in run(imm, "lich Nobodyatall")


# ==================== assassin ====================


AS_CITYGUARD, AS_SWORD = 3060, 3022


def as_module():
    return api.pack_module("kbk/commands/classes_assassin.py")


def as_state():
    return api.pack_module("kbk/lib/state.py")


@pytest.fixture
def as_mob():
    """A cityguard by a player, with much life and no flags of its own."""
    made = []

    def make(ch, level=10):
        guard = spawn_mob(AS_CITYGUARD, ch.in_room, level=level)
        guard.hit = guard.max_hit = 100000
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        guard.act &= ~(ActFlag.AGGRESSIVE | ActFlag.WARRIOR)
        made.append(guard)
        return guard

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def as_engaged(ch, victim):
    fight.set_fighting(ch, victim)
    fight.set_fighting(victim, ch)


def as_percents(monkeypatch, *rolls):
    """number_percent gives ``rolls`` in turn, then 1; every other draw its
    lowest value."""
    left = list(rolls)

    def roll(a, b):
        if (a, b) == (1, 100):
            return left.pop(0) if left else 1
        return a

    pin_range(monkeypatch, roll)


def as_assassin(players, name, skill, level=50):
    ch = players(name, guild="assassin", level=level)
    ch.learned = {skill: 100}
    return ch


# --- crescent kick, axe kick, scissor kick --------------------------------------------------


def test_crescent_kick_sends_the_weapon_flying(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Ascres", "crescent kick")
    victim = as_mob(ch)
    sword = spawn_item(AS_SWORD, victim)
    victim.equip(sword, True, False, False, "main_hand")
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    out = run(ch, "crescentkick")
    assert "You begin the fluid motions of the crescent kick." in out
    assert "You strike" in out and "weapon with your heel and send it flying!" in out
    assert victim.hit < victim.max_hit
    assert victim.wait >= 3 * merc.PULSE_VIOLENCE  # the mob stoops for it
    assert ch.wait >= 2 * merc.PULSE_VIOLENCE


def test_crescent_kick_needs_the_skill_and_a_fight(players, as_mob):
    ch = players("Ascres2", guild="assassin")
    ch.learned = {}
    assert run(ch, "crescentkick") == "Huh?\n"
    ch.learned = {"crescent kick": 100}
    as_mob(ch)
    assert run(ch, "crescentkick guard") == "But you aren't engaged in combat with them.\n"


def test_axe_kick_shatters_the_shoulder(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asaxe", "axe kick")
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    out = run(ch, "axekick")
    assert "You raise your leg high above" in out
    assert "as you shatter" in out and "shoulder blade." in out
    malady = [paf for paf in victim.affected if paf.type == "axe kick"]
    assert sorted(paf.location for paf in malady) == sorted([merc.APPLY_STR, merc.APPLY_DEX])
    assert all(paf.modifier == -(50 // 6) and paf.duration == 50 // 8 for paf in malady)
    assert as_state().affect(malady[0]).aftype == as_state().AFT_MALADY


def test_scissor_kick_brings_the_foe_down(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asscis", "scissor kick")
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    out = run(ch, "scissorkick")
    assert "You leap towards" in out and "you bring" in out and "to the ground!" in out
    assert victim.wait >= 2 * merc.PULSE_VIOLENCE
    assert ch.wait >= 2 * merc.PULSE_VIOLENCE


def test_scissor_kick_misses_on_a_high_roll(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asscis2", "scissor kick")
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch, 100)
    out = run(ch, "scissorkick")
    assert "You leap towards" not in out
    assert victim.hit == victim.max_hit


# --- tigerclaw ------------------------------------------------------------------------------


def test_tigerclaw_closes_the_throat(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Astiger", "tigerclaw")
    victim = as_mob(ch)
    as_percents(monkeypatch)
    out = run(ch, "tigerclaw guard")
    assert "You tighten your fist with a knuckle extruding" in out
    assert "temporarily closing" in out and "vocal passage!" in out
    assert victim.is_affected("tigerclaw")
    assert run(ch, "tigerclaw guard") == "Their throat is already constricted.\n"


def test_tigerclaw_needs_an_open_hand(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Astiger2", "tigerclaw")
    as_mob(ch)
    monkeypatch.setattr(as_state(), "count_hands", lambda one: 2)
    assert run(ch, "tigerclaw guard") == "You cannot tigerclaw without an open hand.\n"


# --- bind wounds ----------------------------------------------------------------------------


def test_bindwounds_heals_and_cures_blindness(players, monkeypatch):
    ch = as_assassin(players, "Asbind", "bindwounds", level=40)
    ch.hit = 100
    ch.affect_add(
        handler_game.AFFECT_DATA(type="blindness", duration=5, bitvector=AffectFlag.BLIND, where=merc.TO_AFFECTS)
    )
    as_percents(monkeypatch)
    out = run(ch, "bindwounds")
    assert "You focus on your injuries and bind your wounds.\nYou feel better.\n" in out
    assert "Your vision returns!" in out
    assert ch.hit == 200 and ch.mana == 1000 - 40
    assert not ch.is_affected("blindness")
    assert ch.is_affected("bindwounds")
    assert run(ch, "bindwounds") == "You can't apply more aid yet.\n"


def test_bindwounds_can_fail(players, monkeypatch):
    ch = as_assassin(players, "Asbind2", "bindwounds", level=40)
    ch.learned["bindwounds"] = 50
    as_percents(monkeypatch, 90)
    assert run(ch, "bindwounds").startswith("You fail to focus on your injuries.\n")
    assert ch.mana == 1000 - 12


# --- vanish ---------------------------------------------------------------------------------


def test_vanish_moves_to_another_room_of_the_area(players, monkeypatch):
    ch = as_assassin(players, "Asvan", "vanish")
    here = ch.in_room
    monkeypatch.setattr(here.in_area.packs["kbk"], "explore", False)
    there = next(
        room
        for room in instance.rooms.values()
        if room.in_area is here.in_area
        and room is not here
        and room.vnum != 1212
        and not room.room_flags & (RoomFlag.PRIVATE | RoomFlag.SOLITARY)
        and ch.can_see_room(room)
    )
    pin_range(monkeypatch, lambda a, b: there.vnum if (a, b) == (0, 30000) else a)
    out = run(ch, "vanish")
    assert "You slip into the shadows and vanish!" in out
    assert ch.in_room is there
    assert ch.is_affected("vanish") and ch.mana == 1000 - 20
    assert run(ch, "vanish") == "You cannot vanish again so soon.\n"


def test_vanish_fails_in_a_no_vanish_area(players, monkeypatch):
    ch = as_assassin(players, "Asvan2", "vanish")
    monkeypatch.setattr(ch.in_room.in_area, "file_name", "masters.are")
    as_percents(monkeypatch)
    here = ch.in_room
    out = run(ch, "vanish")
    assert out == "You attempt to vanish without trace but fail.\n"
    assert ch.in_room is here and ch.mana == 1000 - 10


# --- endure, heightened awareness -----------------------------------------------------------


def test_endure_helps_against_spells(players, monkeypatch):
    ch = as_assassin(players, "Asend", "endure")
    saves = ch.saving_throw
    as_percents(monkeypatch)
    assert run(ch, "endure") == "You prepare yourself for magical encounters.\n"
    assert ch.saving_throw == saves - 50 // 4
    assert ch.mana == 1000 - 30
    assert run(ch, "endure") == "You are already prepared for magical encounters.\n"


def test_heightened_awareness_sees_the_invisible(players, monkeypatch):
    ch = as_assassin(players, "Asheight", "heightened awareness")
    as_percents(monkeypatch)
    assert run(ch, "heightenedawareness") == "You feel more aware of your surroundings.\n"
    assert ch.affected_by & AffectFlag.DETECT_INVIS and ch.affected_by & AffectFlag.INFRARED
    messages = {as_state().affect(paf).affect_list_msg for paf in ch.affected if paf.type == "heightened awareness"}
    assert messages == {"grants the ability to detect the invisible", "grants dark vision"}


# --- owaza ----------------------------------------------------------------------------------


def test_owaza_goes_off_at_the_next_round(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asowaza", "owaza")
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    assert "You prepare yourself for a complex manuever." in run(ch, "owaza")
    paf = next(paf for paf in ch.affected if paf.type == "owaza")
    assert as_state().affect(paf).wait == 3 and as_state().affect(paf).owner_name == "Asowaza"
    ch.captured.clear()
    as_module().prelag_skills("violence")
    out = "".join(ch.captured)
    assert "you deliver a powerful shuto strike" in out
    assert "you perform a sukuinage on" in out
    assert "you execute a seiken strike!" in out
    assert "In a swift motion, you throw" in out
    assert not ch.is_affected("owaza")
    assert victim.hit < victim.max_hit


def test_owaza_stops_when_the_foe_turns_away(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asowaza2", "owaza")
    victim, other = as_mob(ch), as_mob(ch)
    victim.fighting = other
    as_percents(monkeypatch)
    ch.captured.clear()
    as_module().check_owaza(ch, victim)
    assert "is not fighting you anymore, and you cannot complete your manuever." in "".join(ch.captured)


# --- assassinate ----------------------------------------------------------------------------


def test_assassinate_kills_at_a_stroke(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asass", "assassinate")
    victim = as_mob(ch)
    as_percents(monkeypatch)
    out = run(ch, "assassinate guard")
    assert "You +++ ASSASSINATE +++" in out
    assert victim.instance_id not in instance.characters or victim.in_room is None


def test_assassinate_wounds_when_the_stroke_fails(players, as_mob, monkeypatch):
    ch = as_assassin(players, "Asass2", "assassinate")
    ch.damroll = 10
    victim = as_mob(ch)
    as_percents(monkeypatch, 1, 99)
    run(ch, "assassinate guard")
    bleed = [paf for paf in victim.affected if paf.type == "assassinate"]
    assert len(bleed) == 2
    assert {paf.location for paf in bleed} == {merc.APPLY_CON, 0}
    assert any(as_state().affect(paf).affect_list_msg == "bleeding profusely" for paf in bleed)
    assert victim.max_hit - 20 <= victim.hit < victim.max_hit  # 20, less what armor takes
    assert victim.fighting is ch


def test_assassinate_needs_a_still_target(players, as_mob):
    ch = as_assassin(players, "Asass3", "assassinate")
    victim = as_mob(ch)
    assert run(ch, "assassinate") == "Attempt to assassinate who?\n"
    victim.hit = victim.max_hit - 500
    assert run(ch, "assassinate guard") == "They have too much blood on them right now to locate their strike point.\n"


# --- ranger: serpent strike, clear brush, dragsnare -----------------------------------------


def test_serpent_strike_poisons_and_strengthens_its_venom(players, as_mob, monkeypatch):
    ch = players("Asserp", guild="ranger", level=50)
    ch.learned = {"serpent strike": 100}
    victim = as_mob(ch)
    as_engaged(ch, victim)
    as_percents(monkeypatch)
    out = run(ch, "serpentstrike")
    assert "With the speed of an Anaconda, you penetrate" in out
    assert "You release poison into" in out
    venom = next(paf for paf in victim.affected if paf.type == "poison")
    assert as_state().affect(venom).name == "anaconda venom"
    assert (venom.level, venom.duration, venom.modifier) == (50, 3, -1)
    run(ch, "serpentstrike")
    venom = next(paf for paf in victim.affected if paf.type == "poison")
    assert (venom.level, venom.duration, venom.modifier, venom.location) == (52, 6, -2, merc.APPLY_STR)
    assert victim.affected_by & AffectFlag.POISON


def test_serpent_strike_needs_the_skill(players):
    ch = players("Asserp2", guild="ranger", level=50)
    ch.learned = {}
    assert run(ch, "serpentstrike") == "You don't know how to move with the speed of a serpent.\n"


def as_doors(room):
    open_door = next(door for door in range(4) if room.exit[door])
    closed = next((door for door in range(4) if not room.exit[door]), None)
    return open_door, closed


AS_DIRS = ("north", "east", "south", "west")


def test_clearbrush_checks_its_way(players, monkeypatch):
    ch = players("Asbrush", guild="ranger", level=51)
    ch.learned = {"clear brush": 100}
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_INSIDE)
    assert run(ch, "clearbrush north") == "You must be in the wilderness to clear brush.\n"
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    assert run(ch, "clearbrush up") == "Invalid direction.\n"
    open_door, _closed = as_doors(ch.in_room)
    assert run(ch, "clearbrush " + AS_DIRS[open_door]) == "That way is already clear!\n"


def test_clearbrush_cuts_a_way_to_a_new_clearing(players, said):
    """KBK ranger.c do_clearbrush 38-143: a room made in play (vnum + 10000,
    named and described as room 1299, a forest), with a hidden way each
    way, and the ranger in it. Both rooms are marked for good, and the
    ranger rests for a twelfth of its level."""
    from rom24.flags import ExitFlag

    ch = players("Asbrusher", guild="ranger", level=51)
    ch.learned = {"clear brush": 100}
    ch.packs["kbk"].newbie = False
    room, door = next(
        (room, door)
        for room in sorted(instance.rooms.values(), key=lambda room: room.vnum)
        if room.sector_type == merc.SECT_FOREST and not room.room_flags
        for door in range(4)
        if not room.exit[door]
    )
    ch.in_room.get(ch)
    room.put(ch)
    watcher = players("Asbrushwatch")
    watcher.in_room.get(watcher)
    room.put(watcher)
    said(watcher)
    try:
        assert run(ch, "clearbrush " + AS_DIRS[door]).startswith(
            "You clear the brush away to the %s and step into the clearing.\n" % AS_DIRS[door]
        )
        assert "Asbrusher rustles the trees to the %s, then disappears." % AS_DIRS[door] in said(watcher)
        made = ch.in_room
        assert made is not room and made.instance_id in instance.rooms and made.in_area is room.in_area
        assert (made.vnum, made.name, made.sector_type, made.room_flags) == (
            room.vnum + 10000,
            "A Clearing in the Wilderness",
            merc.SECT_FOREST,
            0,
        )
        assert made.description == instance.room_templates[1299].description
        back = merc.rev_dir[door]
        assert room.exit[door].to_room == made.instance_id and made.exit[back].to_room == room.instance_id
        assert room.exit[door].exit_info & ExitFlag(1 << 13) and made.exit[back].exit_info & ExitFlag(1 << 13)
        assert [paf.duration for paf in ch.affected if paf.type == "clear brush"] == [51 // 12]
        assert [paf.duration for paf in room.affected + made.affected if paf.type == "clear brush"] == [-1, -1]
        run(ch, AS_DIRS[back])
        assert ch.in_room is room
        run(ch, AS_DIRS[door])
        assert ch.in_room is made
        assert run(ch, "clearbrush north") == "You don't have the energy to clear more brush right now.\n"
        ch.affect_strip("clear brush")
        assert run(ch, "clearbrush north") == "The brush here is too thin to clear.\n"
    finally:
        made = instance.rooms.get(room.exit[door].to_room) if room.exit[door] else None
        room.exit[door] = None
        if made is not None:
            for number in made.people[:]:
                one = instance.characters[number]
                made.get(one)
                room.put(one)
            made.instance_destructor()
