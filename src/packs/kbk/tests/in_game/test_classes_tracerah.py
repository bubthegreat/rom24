"""KBK's class commands of tracerah.c (commands/classes_tracerah.py)."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import api, fight, handler_game, instance, interp, merc
from rom24.flags import AffectFlag, ImmFlag

TR_CITYGUARD, TR_SWORD, TR_SHIELD = 3060, 3022, 3097


def tr_low(a, b):
    return a


def tr_state():
    return api.pack_module("kbk/lib/state.py")


def tr_teach(monkeypatch, ch, *names):
    """``ch`` has learned each skill at 100%, and may use it from level 1."""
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


def test_tripwire_waits_for_room_affects(players, monkeypatch):
    ch = players("Trwire")
    tr_teach(monkeypatch, ch, "tripwire")
    assert "do not work here yet" in run(ch, "tripwire low")
    assert not ch.affected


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
        "crescent", "dent", "weapontrip", "chop", "garrotte", "kotegaeshi", "blackjack", "impale", "risingphoenixkick",
        "doublespinkick", "entwine", "tripwire", "charge", "throwdown", "darkshout", "barkskin", "cranial", "legsweep",
        "pummel", "intercept", "jinx",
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
