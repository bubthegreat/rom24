"""KBK's fight skills of fight.c 9534-10993 (commands/skills_fight_e.py):
drive, binds, unbind, blitz, ambush, swordplay and lash."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import api, handler_game, instance, merc
from rom24.flags import AffectFlag, ImmFlag, WeaponFlag

CITYGUARD, SWORD = 3060, 3022


@pytest.fixture
def mob(players):
    """A cityguard by a player, with much life and no resistances."""
    made = []

    def make(ch):
        guard = spawn_mob(CITYGUARD, ch.in_room)
        guard.hit = guard.max_hit = 100000
        guard.imm_flags = guard.res_flags = guard.vuln_flags = ImmFlag(0)
        guard.affected_by = AffectFlag(0)
        guard.sex = 0
        made.append(guard)
        return guard

    yield make
    for guard in made:
        guard.fighting = None
        if guard.instance_id in instance.characters:
            guard.extract(True)


def percents(monkeypatch, rolls, other=min):
    """number_percent() gives each of ``rolls`` in turn (then 50); every other
    draw ``other`` of its two ends."""
    rolls = list(rolls)

    def roll(a, b):
        if (a, b) == (1, 100):
            return rolls.pop(0) if rolls else 50
        return other(a, b)

    pin_range(monkeypatch, roll)


def weapon(ch, kind, two_handed=False):
    item = spawn_item(SWORD, ch)
    item.value[0] = kind
    if two_handed:
        item.weapon_flags |= WeaponFlag.TWO_HANDED
    ch.equip(item, True, False, False)
    return item


# --- drive ---------------------------------------------------------------------------------


def _open_door(room):
    return next(door for door in range(6) if room.exit[door] and room.exit[door].to_room in instance.rooms)


def test_drive_drives_the_foe_out_and_follows(players, said, monkeypatch):
    ch = players("Sfedrive", guild="paladin", room_vnum=merc.ROOM_VNUM_TEMPLE)
    victim = players("Sfedriven", room_vnum=merc.ROOM_VNUM_TEMPLE)
    victim.sex = 1
    ch.learned["drive"] = 100
    ch.fighting = victim
    here = ch.in_room
    door = _open_door(here)
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "drive " + merc.dir_name[door])
    where = "%swards" % merc.dir_name[door] if door >= 4 else "to the %s" % merc.dir_name[door]
    assert "You charge at Sfedriven and drive him %s!" % where in out
    assert "Sfedrive charges at you, driving you %s!" % where in said(victim)
    assert ch.in_room is not here and victim.in_room is ch.in_room, out
    assert ch.fighting is victim
    assert victim.is_affected("drive")  # as KBK: it stays until the next tick
    assert ch.wait == 2 * merc.PULSE_VIOLENCE


def test_drive_may_fail_and_refuses_a_mob(players, mob, monkeypatch):
    ch = players("Sfedrive", guild="paladin")
    victim = players("Sfedriven")
    victim.sex = 2
    ch.learned["drive"] = 100
    ch.fighting = victim
    here = ch.in_room
    pin_range(monkeypatch, lambda a, b: b)
    assert "You charge at Sfedriven, but fail to drive her to the north!" in run(ch, "drive north")
    assert ch.in_room is here
    assert run(ch, "drive sideways") == "That is not a valid direction."
    ch.fighting = mob(ch)
    assert run(ch, "drive north") == "You cannot seem to budge them.\n"


# --- binds, unbind ----------------------------------------------------------------------------


def test_binds_a_sleeper_blind(players, mob, monkeypatch):
    ch = players("Sfebind", guild="thief")
    ch.learned["binds"] = 100
    victim = mob(ch)
    assert run(ch, "binds guard") == "They must be sleeping for you to bind them.\n"
    victim.position = merc.POS_SLEEPING
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "binds guard")
    assert "You put a sack over the cityguard's head and tie a rope around his legs tightly." in out
    assert victim.is_affected("binds") and victim.is_affected(AffectFlag.BLIND)
    paf = next(paf for paf in victim.affected if paf.type == "binds")
    assert (paf.duration, paf.location, paf.modifier) == (-1, merc.APPLY_DEX, -5)
    assert api.pack_module("kbk/lib/state.py").affect(paf).aftype == 1  # AFT_SKILL
    assert run(ch, "binds guard") == "They are already bound.\n"


def test_unbind_breaks_free_seven_times_in_ten(players, monkeypatch):
    ch = players("Sfeunbind")
    assert run(ch, "unbind") == "You are not bound.\n"
    ch.affect_add(handler_game.AFFECT_DATA(type="binds", duration=-1, bitvector=AffectFlag.BLIND))
    pin_range(monkeypatch, lambda a, b: 30)
    assert "You fail to break free" in run(ch, "unbind")
    assert ch.is_affected("binds")
    pin_range(monkeypatch, lambda a, b: 31)
    assert "You break free of the bindings on your head and legs." in run(ch, "unbind")
    assert not ch.is_affected("binds") and not ch.is_affected(AffectFlag.BLIND)


# --- blitz -------------------------------------------------------------------------------------


def test_blitz_pummels_and_may_strip_sanctuary(players, mob, said, monkeypatch):
    ch = players("Sfeblitz")
    ch.learned["blitz"] = 100
    victim = mob(ch)
    victim.affect_add(handler_game.AFFECT_DATA(type="sanctuary", level=10, duration=5, bitvector=AffectFlag.SANCTUARY))
    percents(monkeypatch, [1, 91, 1, 99])  # it lands, 1 in 10, the sanctuary is hit, and fails its save
    out = run(ch, "blitz guard")
    assert "You slam into the cityguard, pummeling it into the ground!" in out
    assert victim.hit < victim.max_hit
    assert not victim.is_affected("sanctuary")
    assert ch.wait == 2 * merc.PULSE_VIOLENCE and victim.wait == merc.PULSE_VIOLENCE * 3 // 2


def test_blitz_that_misses_eats_dirt(players, mob, monkeypatch):
    ch = players("Sfeblitz")
    ch.learned["blitz"] = 1
    victim = mob(ch)
    victim.level = 200
    pin_range(monkeypatch, lambda a, b: b)
    assert "You fall over and bite the dust!" in run(ch, "blitz guard")
    assert ch.position == merc.POS_RESTING and victim.hit == victim.max_hit


# --- ambush ---------------------------------------------------------------------------------


def test_ambush_from_cover(players, mob, monkeypatch):
    ch = players("Sfeambush", guild="ranger")
    ch.learned["ambush"] = 100
    victim = mob(ch)
    assert run(ch, "ambush guard") == "But they can still see you.\n"
    ch.affected_by |= api.pack_module("kbk/lib/state.py").flag(AffectFlag, "camouflage")
    victim.affected_by |= AffectFlag.BLIND
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "ambush guard")
    assert "Your surprise attack" in out
    assert victim.hit < victim.max_hit
    assert run(ch, "ambush guard") == "But you're still fighting!\n"


# --- swordplay ----------------------------------------------------------------------------------


def _paladin(players, mob):
    ch = players("Sfesword", guild="paladin", level=51)
    ch.learned["swordplay"] = 100
    blade = weapon(ch, "sword", two_handed=True)
    victim = mob(ch)
    ch.fighting = victim
    victim.fighting = ch
    return ch, blade, victim


def test_swordplay_needs_a_two_handed_sword(players, mob):
    ch = players("Sfesword", guild="paladin", level=51)
    ch.learned["swordplay"] = 100
    assert run(ch, "swordplay jab") == "You must be using a two-handed sword to use the paladin techniques.\n"
    weapon(ch, "sword", two_handed=True)
    assert run(ch, "swordplay jab") == "You aren't fighting anyone.\n"


def test_swordplay_slash_wounds_and_counts(players, mob, monkeypatch):
    ch, _blade, victim = _paladin(players, mob)
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "swordplay slash")
    assert "you slash the cityguard across the stomach!" in out
    assert "Your slash leaves a deep wound within the cityguard!" in out
    assert "You gain 3 combo points!" in out
    assert victim.is_affected("crossslice") and victim.hit < victim.max_hit
    counters = [paf for paf in ch.affected if paf.type == "paladin combo counter PC"]
    assert [paf.level for paf in counters] == [3]


def test_swordplay_combo_at_five_points(players, mob, said, monkeypatch):
    ch, _blade, victim = _paladin(players, mob)
    ch.affect_add(handler_game.AFFECT_DATA(type="paladin combo counter PC", level=3, duration=1))
    pin_range(monkeypatch, lambda a, b: a)
    out = run(ch, "swordplay jab")
    assert "You gain 2 combo points!" in out
    assert "Raaaagh!!" in out
    assert "glows softly." in out and "You slash the cityguard with great force!" in out
    assert not ch.is_affected("paladin combo counter PC")


def test_swordplay_botched(players, mob, monkeypatch):
    ch, _blade, victim = _paladin(players, mob)
    ch.learned["swordplay"] = 50
    pin_range(monkeypatch, lambda a, b: b)
    assert run(ch, "swordplay jab") == "You attempt to execute a swordplay maneuver, but botch it.\n"
    assert victim.hit == victim.max_hit and ch.wait == merc.PULSE_VIOLENCE


# --- lash ---------------------------------------------------------------------------------------


def test_lash_brings_the_foe_down(players, mob, monkeypatch):
    ch = players("Sfelash")
    ch.learned["lash"] = 100
    victim = mob(ch)
    assert run(ch, "lash guard") == "You aren't wielding any weapon to lash with.\n"
    weapon(ch, "whip")
    percents(monkeypatch, [1], other=max)
    out = run(ch, "lash guard")
    assert "You lash the cityguard's legs, sending it crashing to the ground." in out
    assert victim.position == merc.POS_RESTING and victim.hit < victim.max_hit
    assert run(ch, "lash guard") == "The cityguard isn't on its feet.\n"
