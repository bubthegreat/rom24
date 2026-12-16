"""KBK magic.c spells and commands of part spells_magicA, in a running game."""

import pytest
from helpers import _room, pin_range, run, spawn_item, spawn_mob

from rom24 import (
    api,
    const,
    fight,
    flags,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, ImmFlag, PlrFlag, RoomFlag

CITYGUARD = 3060
MOB_VNUM_DECOY = 2916
SWORD = 3022  # a sword of level 45: glow, bless; 7d6
MOB_VNUM_WEAPON = 2918
MOB_VNUM_SLAYER = 2920
LIGHT = 13004  # a light of level 50
NEAR = 3001  # nothing there stops a venueport
WATER = 31026  # water_swim
ELEMENTALS = (2902, 2903, 2904, 2905)
RABBIT = 26101  # a small cotton-tail rabbit: level 17, no special, no shop, not aggressive


def cast_at(spell, caster, target, level=50, kind=merc.TARGET_CHAR):
    """Run a spell's function as do_cast would."""
    const.skill_table[spell].spell_fun(spell, level, caster, target, kind)


@pytest.fixture
def mage(players):
    ch = players("Magea", guild="channeler")
    ch.learned = {}
    return ch


@pytest.fixture
def no_saves(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)


# --- absorb, trace, soulbind, the room spells; cast, detect and laying ----------------------------


def test_absorb(mage, said):
    cast_at("absorb", mage, mage)
    assert said(mage) == "A shimmering force field crackles around you.\n"
    af = mage.affected[0]
    assert (af.type, af.duration, af.packs["kbk"].affect_list_msg) == ("absorb", 13, "grants a chance to absorb spells")
    cast_at("absorb", mage, mage)
    assert said(mage) == "You are already absorbing spells.\n"


def test_absorb_takes_an_offensive_spell(mage, players, said, monkeypatch):
    foe = players("Foea", guild="channeler")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    assert not kbk_fight.check_absorb(foe, mage, "magic missile")  # no shield yet: no draw
    cast_at("absorb", mage, mage)
    mage.learned["absorb"] = 100
    said(mage)
    pin_range(monkeypatch, lambda low, high: 41)  # under 50 * 2 + 100 / 2, and past 40
    assert not kbk_fight.check_absorb(foe, mage, "armor")  # not an offensive spell
    assert not kbk_fight.check_absorb(mage, mage, "magic missile")  # one's own
    assert kbk_fight.check_absorb(foe, mage, "magic missile")
    assert said(mage) == "The air about you shimmers as it absorbs Foea's spell.\nYou feel mana surge through you!\n"
    assert mage.mana == 1000 + 15  # magic missile's min_mana: a level 3 spell costs no more at 50
    pin_range(monkeypatch, lambda low, high: 40)
    assert not kbk_fight.check_absorb(foe, mage, "magic missile")


def test_trace(mage, said, monkeypatch):
    handler_magic.target_name = ""
    cast_at("trace", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "Attempt to trace which criminal?\n"
    handler_magic.target_name = "nobody"
    cast_at("trace", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "The enforcer patrols can't trace that person anywhere.\n"
    guard = spawn_mob(CITYGUARD, mage.in_room)
    handler_magic.target_name = "cityguard"
    cast_at("trace", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "That person is not wanted and has not been reported by enforcer patrols.\n"
    guard.extract(True)
    temple = _room(merc.ROOM_VNUM_TEMPLE)
    decoy = spawn_mob(MOB_VNUM_DECOY, temple)
    home = mage.in_room
    handler_magic.target_name = decoy.name.split()[0]
    cast_at("trace", mage, None, kind=merc.TARGET_NONE)
    assert temple.name in said(mage)
    assert mage.in_room is home and mage.instance_id in home.people and mage.instance_id not in temple.people
    decoy.extract(True)


def test_soulbind_does_nothing(mage, said):
    cast_at("soulbind", mage, mage)
    assert said(mage) == "" and mage.affected == []


# --- the commands -------------------------------------------------------------------


def test_detect(players, said, monkeypatch):
    thief = players("Thiefa", guild="thief")
    assert run(thief, "detect") == "Huh?\n"
    thief.learned = {"detect hidden": 80}
    pin_range(monkeypatch, lambda low, high: 81)
    assert run(thief, "detect") == "You peer into the shadows but your vision stays the same.\n"
    pin_range(monkeypatch, lambda low, high: 80)
    assert run(thief, "detect") == "Your awareness improves.\n"
    af = thief.affected[0]
    assert (af.type, af.duration, af.bitvector) == ("detect hidden", 50, AffectFlag.DETECT_HIDDEN)
    assert af.packs["kbk"].affect_list_msg == "grants the ability to detect the hidden"
    assert run(thief, "detect") == "You are already as alert as you can be. \n"


def test_laying_hands(players, said, monkeypatch):
    paladin = players("Paladina", guild="paladin")
    hurt = players("Hurta")
    assert run(paladin, "laying hurta") == "You do not have the ability to divinely heal.\n"
    paladin.learned = {"laying hands": 100}
    assert run(paladin, "laying") == "Give your divine touch to whom?\n"
    assert run(paladin, "laying nobody") == "They aren't here.\n"
    assert run(paladin, "laying paladina") == "That wouldn't be very selfless.\n"
    hurt.alignment = -1
    assert run(paladin, "laying hurta") == "Your deity would not approve of that.\n"
    hurt.alignment = 0
    hurt.hit = 100
    hurt.affect_add(handler_game.AFFECT_DATA(type="weaken", level=50, duration=5, location=merc.APPLY_STR, modifier=-2))
    pin_range(monkeypatch, lambda low, high: 100)  # cleansed: 100 // 1 is the chance, and 100 is not past it
    assert (
        run(paladin, "laying hurta") == "Hurta looks stronger.\nYou lay hands upon Hurta and its wounds seem to heal.\n"
    )
    assert hurt.hit == 100 + 300 and not hurt.is_affected("weaken")
    assert "You feel stronger.\n" in said(hurt)
    assert paladin.mana == 1000 - 35 and paladin.wait == 36
    assert run(paladin, "laying hurta") == "The gods have not granted you divine touch yet.\n"


def test_cast_by_one_who_is_no_caster(players):
    paladin = players("Paladinb", guild="paladin")
    assert run(paladin, "cast armor") == "You must ask your deity for prayers instead of pulling it from the world.\n"


def test_cast(mage, said, monkeypatch):
    assert run(mage, "cast") == "Cast which what where?\n"
    assert run(mage, "cast 'magic missile'") == "You don't know any spells of that name.\n"
    mage.learned = {"magic missile": 100, "absorb": 90}
    assert run(mage, "cast 'magic missile'") == "Cast the spell on whom?\n"
    pin_range(monkeypatch, lambda low, high: high)
    assert run(mage, "cast absorb") == "You lost your concentration.\n"
    assert mage.mana == 1000 - 50  # half of 100
    pin_range(monkeypatch, lambda low, high: low)
    mage.perm_stat[merc.STAT_INT] = 25
    mage.mana = 1000
    assert run(mage, "cast absorb").startswith("A shimmering force field crackles around you.\n")
    assert mage.stat(merc.STAT_INT) == 23  # a human's most
    assert mage.mana == 1000 - 90 and mage.wait == 12  # 45 * 100 / 50 at 23 intelligence


def test_cast_at_a_mob_starts_the_fight(mage, said, monkeypatch):
    mage.learned = {"magic missile": 100}
    guard = spawn_mob(CITYGUARD, mage.in_room)
    guard.hit = guard.max_hit = 30000
    pin_range(monkeypatch, lambda low, high: low)
    run(mage, "cast 'magic missile' cityguard")
    assert guard.hit < 30000 and guard.fighting is mage
    fight.stop_fighting(mage, True)
    guard.extract(True)


# --- acid needles to team spirit ------------------------------------------------------------------


@pytest.fixture
def mobs_led(mage):
    """mobs_led(vnum, level=None): each is gone after the test."""
    made = []

    def make(vnum=CITYGUARD, level=None):
        mob = spawn_mob(vnum, mage.in_room, level=level)
        mob.hit = mob.max_hit = 30000
        made.append(mob)
        return mob

    yield make
    for mob in made + [m for m in instance.npcs.values() if m.master == mage.instance_id]:
        if mob.instance_id in instance.characters:
            fight.stop_fighting(mob, True)
            mob.extract(True)
    fight.stop_fighting(mage, True)


@pytest.fixture
def casts(monkeypatch):
    """The other spells that a spell of this part casts (curse, blindness...):
    their names and levels, instead of their work."""
    module = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    seen = []
    monkeypatch.setattr(module, "cast_spell", lambda name, level, ch, victim, target=0: seen.append((name, level)))
    return seen


def never_saves(monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)


def test_acid_needles_burn_weakened_muscles(mage, mobs_led, said, monkeypatch):
    guard = mobs_led()
    guard.sex = merc.SEX_MALE  # a cityguard's sex is drawn when it is made
    guard.affect_add(
        handler_game.AFFECT_DATA(type="weaken", level=10, duration=5, location=merc.APPLY_STR, modifier=-2)
    )
    pin_range(monkeypatch, lambda low, high: low)
    never_saves(monkeypatch)
    cast_at("acid needles", mage, guard)
    told = said(mage)
    assert "The acid needles sizzle and burn the cityguard's weakened muscles as they pierce his flesh!" in told
    assert guard.hit < 30000 and mage.wait == merc.PULSE_VIOLENCE
    assert guard.affected[0].modifier == -3  # 1 < 75: the weakness grows


def test_deathspell_kills_the_weak(mage, mobs_led, said, monkeypatch):
    guard = mobs_led(level=10)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda level, victim, kind: victim is mage)
    cast_at("deathspell", mage, None, kind=merc.TARGET_NONE)
    assert "You utter a word of power and negative energy explodes into the room!\n" in said(mage)
    assert guard.instance_id not in instance.characters


def test_animate_object(mage, mobs_led, said, monkeypatch):
    sword = spawn_item(SWORD, mage)
    mage.learned["animate object"] = 100
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("animate object", mage, sword, kind=merc.TARGET_ITEM)
    assert "now follows you." in said(mage)
    mob = next(m for m in instance.npcs.values() if m.master == mage.instance_id)
    assert mob.vnum == MOB_VNUM_WEAPON and mob.short_descr == "a polished steel longsword"
    assert (mob.level, mob.max_hit, mob.damroll, mob.material) == (45, 45 * 25, 45, "sword")
    assert mob.affected_by & AffectFlag.CHARM and sword.instance_id not in instance.items
    other = spawn_item(SWORD, mage)
    cast_at("animate object", mage, other, kind=merc.TARGET_ITEM)
    assert said(mage) == "You already have an animated object following you.\n"
    other.extract()


def test_lifebane(mage, mobs_led, said, casts, monkeypatch):
    guard = mobs_led()
    never_saves(monkeypatch)
    cast_at("lifebane", mage, None, kind=merc.TARGET_NONE)
    assert guard.hit < 30000
    assert ("poison", 45) in casts and ("weaken", 45) in casts and ("curse", 42) in casts


def test_call_slaves(mage, mobs_led, said):
    mage.gold = 1000
    cast_at("call slaves", mage, None, level=40, kind=merc.TARGET_NONE)
    assert said(mage) == "You pay the slaves for their services.\n"
    slaves = [m for m in instance.npcs.values() if m.master == mage.instance_id and m.vnum == MOB_VNUM_SLAYER]
    assert len(slaves) == 2 and all(s.max_hit == 600 and s.armor[3] == -120 for s in slaves)
    assert mage.gold == 500 and mage.is_affected("call slaves")
    cast_at("call slaves", mage, None, level=40, kind=merc.TARGET_NONE)
    assert said(mage) == "You cannot call more slaves yet!\n"


def test_firestream(mage, mobs_led, said, monkeypatch):
    guard = mobs_led()
    pin_range(monkeypatch, lambda low, high: high)
    never_saves(monkeypatch)
    cast_at("firestream", mage, guard)
    assert "You gesture at the cityguard and release a stream of searing fire!" in said(mage)
    assert guard.hit < 30000


def test_fireshield_and_iceshield(mage, said):
    cast_at("fireshield", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "You are surrounded in a flaming halo of heat.\n"
    assert mage.affected[0].type == "fireshield" and mage.affected[0].duration == 8
    cast_at("fireshield", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "You are already wreathed in a flaming halo.\n"
    cast_at("iceshield", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "Your fireshield vaporises in a steaming explosion!\n" and mage.affected == []
    cast_at("iceshield", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "You are surrounded by an aura of freezing air.\n"


def test_concatenate(mage, mobs_led, said, casts, monkeypatch):
    guard = mobs_led()
    monkeypatch.setattr(game_utils, "number_bits", lambda width: 0)
    never_saves(monkeypatch)
    cast_at("concatenate", mage, guard)
    told = said(mage)
    assert "You concatenate the magical energies around you and channel them at the cityguard." in told
    assert told.endswith("You stop channeling the energy and the beam of light dissipates.\n")
    assert guard.hit < 30000 and casts == [("blindness", 37)]


def test_heavenly_wrath(mage, said):
    mage.alignment = 0
    cast_at("heavenly wrath", mage, mage)
    assert said(mage) == "Your sceptre hums softly but nothing seems to happen.\n"
    mage.alignment = 1000
    cast_at("heavenly wrath", mage, mage)
    assert said(mage) == "Your sceptre glows white and you feel a surge of righteous anger!\n"
    assert sorted((af.location, af.modifier) for af in mage.affected) == sorted(
        [(merc.APPLY_HITROLL, 7), (merc.APPLY_DAMROLL, 7)]
    )


def test_heavenly_fire(mage, mobs_led, said, monkeypatch):
    cast_at("heavenly fire", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "Your sceptre hums softly but nothing seems to happen.\n" and mage.wait == 12
    guard = mobs_led()
    mage.fighting = guard
    pin_range(monkeypatch, lambda low, high: low)
    never_saves(monkeypatch)
    cast_at("heavenly fire", mage, None, kind=merc.TARGET_NONE)
    assert guard.hit < 30000
    assert mage.is_affected("heavenly fire")


def test_wrath_and_dark_wrath(mage, mobs_led, said, casts, monkeypatch):
    guard = mobs_led()
    guard.alignment = 0
    cast_at("wrath", mage, guard)
    assert said(mage) == "The Gods do not enhance your wrath and frown on your actions\n"
    guard.alignment = -1000
    pin_range(monkeypatch, lambda low, high: low)
    never_saves(monkeypatch)
    cast_at("wrath", mage, guard)
    assert "You call down the wrath of god upon the cityguard." in said(mage) and guard.hit < 30000
    assert casts == [("curse", 50)]
    cast_at("dark wrath", mage, guard)
    assert said(mage) == "The cityguard is unaffected by your dark wrath.\n"
    guard.alignment = 1000
    hit = guard.hit
    cast_at("dark wrath", mage, guard)
    assert guard.hit < hit and casts == [("curse", 50), ("curse", 50)]


def test_power_word_stun(mage, mobs_led, said, monkeypatch):
    guard = mobs_led()
    never_saves(monkeypatch)
    cast_at("power word stun", mage, guard)
    assert "The cityguard is crushed to the floor by your word of power!" in said(mage)
    assert sorted((af.location, af.modifier) for af in guard.affected) == sorted(
        [(merc.APPLY_HITROLL, -4), (merc.APPLY_DEX, -3)]
    )
    assert guard.position == merc.POS_RESTING and mage.wait == 3 * merc.PULSE_VIOLENCE
    cast_at("power word stun", mage, guard)
    assert said(mage) == "They are already stunned from another word of power.\n"


def test_turn_undead_hurts_the_unholy(mage, mobs_led, said, monkeypatch):
    guard = mobs_led()
    guard.act |= ActFlag.UNDEAD
    mage.alignment = 1000
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("turn undead", mage, None, kind=merc.TARGET_NONE)
    assert "You raise your hands and call upon the gods to destroy the unholy." in said(mage)
    assert guard.hit < 30000


def test_turn_undead_by_the_evil_controls(mage, mobs_led, said, monkeypatch):
    guard = mobs_led(level=10)
    guard.act |= ActFlag.UNDEAD
    mage.alignment = -1000
    never_saves(monkeypatch)
    cast_at("turn undead", mage, None, kind=merc.TARGET_NONE)
    told = said(mage)
    assert "You turn your unholy influence upon those in the room.\n" in told and "now follows you." in told
    assert guard.master == mage.instance_id and guard.affected_by & AffectFlag.CHARM


def test_undead_drain_does_nothing(mage, mobs_led, said):
    guard = mobs_led()
    cast_at("undead drain", mage, guard)
    assert said(mage) == "" and guard.hit == 30000


def test_team_spirit(mage, players, said, monkeypatch):
    other = players("Magethree")
    other.mana = 0
    mage.packs["kbk"].newbie = False  # KBK is_safe: a newbie is safe from its own harm
    cast_at("team spirit", mage, other)
    assert said(mage) == "You can only team up with Cabal Arcana members.\n"
    other.packs["kbk"].cabal = "arcana"
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("team spirit", mage, other)
    assert other.mana == 50 and mage.hit < 1000  # dice(50, 2) of ones
    assert "You feel energy surge through you!\n" in said(other)


# --- curse weapon, bless weapon, brew, venueport, the elementals ----------------------------------


def draws(monkeypatch, *rolls):
    """Pin each draw, in order: number_range, number_percent and dice."""
    left = list(rolls)
    pin_range(monkeypatch, lambda low, high: left.pop(0))
    return left


def percents(monkeypatch, *rolls):
    """Pin each number_percent, in order; every other draw is its lowest."""
    left = list(rolls)
    pin_range(monkeypatch, lambda low, high: left.pop(0) if (low, high) == (1, 100) else low)
    return left


def upper(text):
    return text[0].upper() + text[1:]


@pytest.fixture
def mage_with_spells(players):
    ch = players("Magec", guild="channeler")
    ch.learned = dict.fromkeys(
        (
            "curse weapon",
            "bless weapon",
            "brew",
            "venueport",
            "summon fire elemental",
            "summon earth elemental",
            "summon air elemental",
            "summon water elemental",
        ),
        100,
    )
    yield ch
    for mob in list(instance.npcs.values()):
        if mob.vnum in ELEMENTALS:
            mob.fighting = None
            mob.extract(True)
    ch.fighting = None


def test_curse_weapon(mage_with_spells, said, monkeypatch):
    sword = spawn_item(SWORD, mage_with_spells)
    # fail 40, result 90 (a success at level 50), strength, the affect taken, hum and glow kept
    left = draws(monkeypatch, 40, 90, 0, 10, 50, 50)
    cast_at("curse weapon", mage_with_spells, sword, kind=merc.TARGET_ITEM)
    assert left == []
    assert said(mage_with_spells) == "%s glows with a sickly green aura.\n" % upper(sword.short_descr)
    mine = {(af.location, af.modifier, af.where) for af in sword.affected if af.type == "curse weapon"}
    assert mine == {
        (merc.APPLY_STR, -1, merc.TO_OBJECT),
        (merc.APPLY_DAMROLL, 2, merc.TO_OBJECT),
        (merc.APPLY_HITROLL, 2, merc.TO_AFFECTS),
    }
    assert sword.enchanted
    # A second curse adds to them; this one is exceptional and cannot be removed.
    draws(monkeypatch, 40, 99, 6, 10, 50, 50)
    cast_at("curse weapon", mage_with_spells, sword, kind=merc.TARGET_ITEM)
    assert said(mage_with_spells) == "%s burns a fierce red!\n" % upper(sword.short_descr)
    mine = {(af.location, af.modifier) for af in sword.affected if af.type == "curse weapon"}
    assert (merc.APPLY_DAMROLL, 6) in mine and (merc.APPLY_HITROLL, 6) in mine and (merc.APPLY_MANA, -10) in mine
    # fail 40, result 5: the weapon explodes.
    draws(monkeypatch, 40, 5)
    cast_at("curse weapon", mage_with_spells, sword, kind=merc.TARGET_ITEM)
    assert "shivers violently and explodes!" in said(mage_with_spells)
    assert sword.instance_id not in instance.items


def test_curse_weapon_refuses(mage_with_spells, said):
    light = spawn_item(LIGHT, mage_with_spells)
    cast_at("curse weapon", mage_with_spells, light, kind=merc.TARGET_ITEM)
    assert said(mage_with_spells) == "That isn't a weapon.\n"
    light.extract()


def test_bless_weapon(mage_with_spells, said, monkeypatch):
    sword = spawn_item(SWORD, mage_with_spells)
    left = draws(monkeypatch, 50, 0)  # a success, then Peacekeeper
    cast_at("bless weapon", mage_with_spells, sword, kind=merc.TARGET_ITEM)
    assert left == []
    assert "flares blindingly and a divine power seems to flow into it!" in said(mage_with_spells)
    assert sword.instance_id not in instance.items
    avenger = next(instance.items[i] for i in mage_with_spells.inventory if instance.items[i].vnum == 2906)
    assert avenger.short_descr == "a longsword named 'Peacekeeper'" and avenger.owner == "Magec"
    assert (avenger.value[1], avenger.value[2]) == (6, 9)
    assert {(af.location, af.modifier) for af in avenger.affected} == {
        (merc.APPLY_HITROLL, 6),
        (merc.APPLY_DAMROLL, 6),
        (merc.APPLY_AC, -20),
    }
    avenger.extract()


def test_bless_weapon_only_a_sword(mage_with_spells, said):
    light = spawn_item(LIGHT, mage_with_spells)
    cast_at("bless weapon", mage_with_spells, light, kind=merc.TARGET_ITEM)
    assert said(mage_with_spells) == "You can only bless a sword for divine empowerment.\n"
    light.extract()


def test_brew(mage_with_spells, said, monkeypatch):
    light = spawn_item(LIGHT, mage_with_spells)
    mage_with_spells.perm_stat[merc.STAT_INT] = 20
    draws(monkeypatch, 100)  # result 100 - 25: a potion of three detections
    cast_at("brew", mage_with_spells, light, kind=merc.TARGET_ITEM)
    assert said(mage_with_spells) == "You have created a potion.\n"
    assert light.instance_id not in instance.items
    potion = next(instance.items[i] for i in mage_with_spells.inventory if instance.items[i].vnum == 2920)
    assert potion.value == [50, "detect evil", "detect good", "detect magic", ""] and potion.level == 50
    af = mage_with_spells.affected[0]
    assert (af.type, af.duration, af.packs["kbk"].aftype) == ("brew", 8, 2)  # AFT_POWER
    other = spawn_item(LIGHT, mage_with_spells)
    cast_at("brew", mage_with_spells, other, kind=merc.TARGET_ITEM)
    assert said(mage_with_spells) == "You cannot brew another item so soon.\n"
    potion.extract()
    other.extract()


def test_brew_explodes(mage_with_spells, said, monkeypatch):
    light = spawn_item(LIGHT, mage_with_spells)
    draws(monkeypatch, 1)
    cast_at("brew", mage_with_spells, light, kind=merc.TARGET_ITEM)
    assert said(mage_with_spells) == "Your alchemy process causes a small explosion!\n"
    assert light.instance_id not in instance.items and mage_with_spells.affected == []


def test_venueport(mage_with_spells, players, said, monkeypatch):
    friend = players("Friendc")
    friend.leader = mage_with_spells.instance_id
    home = mage_with_spells.in_room
    there = _room(NEAR)
    guard = spawn_mob(CITYGUARD, there, level=20)
    guard.name = "venuetarget"
    guard.imm_flags = ImmFlag(0)  # a cityguard is immune to summoning
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    monkeypatch.setattr(handler_magic, "target_name", "venuetarget")
    cast_at("venueport", mage_with_spells, None, kind=merc.TARGET_NONE)
    assert mage_with_spells.in_room is there and friend.in_room is there and home is not there
    told = said(mage_with_spells)
    assert told.startswith(
        "You feel space and time rupture around you as everything shifts.\n"
        "With a blinding flash of light you find yourself somewhere else!\n"
    )
    assert "You feel space and time rupture" in said(friend)
    monkeypatch.setattr(handler_magic, "target_name", "nobodyatall")
    cast_at("venueport", mage_with_spells, None, kind=merc.TARGET_NONE)
    assert said(mage_with_spells) == "You failed.\n"
    guard.extract(True)


def test_venueport_to_one_who_is_not_to_be_summoned(mage_with_spells, players, said, monkeypatch):
    """KBK magic.c 1946: one who set nosummon is reached only by those who
    can_pk (handler.c 1089), and no one can_pk a short ghost (ch->ghost)."""
    ch, target = mage_with_spells, players("Venuefar")
    for one in (ch, target):
        one.packs["kbk"].newbie = False
    target.act |= PlrFlag.NOSUMMON
    home, there = ch.in_room, _room(NEAR)
    target.in_room.get(target)
    there.put(target)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    monkeypatch.setattr(handler_magic, "target_name", "venuefar")
    target.packs["kbk"].ghost_timer = 5
    cast_at("venueport", ch, None, kind=merc.TARGET_NONE)
    assert said(ch) == "You failed.\n" and ch.in_room is home
    target.packs["kbk"].ghost_timer = 0
    cast_at("venueport", ch, None, kind=merc.TARGET_NONE)
    assert ch.in_room is there


def test_summon_fire_elemental(mage_with_spells, said, monkeypatch):
    monkeypatch.setattr(handler_game.weather_info, "sky", merc.SKY_CLOUDLESS)
    percents(monkeypatch, 50)
    cast_at("summon fire elemental", mage_with_spells, None, kind=merc.TARGET_NONE)
    fire = next(mob for mob in instance.npcs.values() if mob.vnum == 2902)
    assert said(mage_with_spells).startswith("%s arrives in a column of searing flames.\n" % upper(fire.short_descr))
    assert fire.level == 51 and fire.hit == fire.max_hit == 0  # the mage_with_spells's 1000, less 1000
    assert fire.master == fire.leader == mage_with_spells.instance_id and fire.affected_by & AffectFlag.CHARM
    af = mage_with_spells.affected[0]
    assert (af.type, af.duration, af.packs["kbk"].affect_list_msg) == (
        "summon fire elemental",
        15,
        "restricts the summoning of a fire elemental",
    )
    cast_at("summon fire elemental", mage_with_spells, None, kind=merc.TARGET_NONE)
    assert said(mage_with_spells) == "You can't call upon a fire elemental yet.\n"


def test_an_elemental_may_rebel(mage_with_spells, said, monkeypatch):
    mage_with_spells.learned["summon earth elemental"] = 50
    percents(monkeypatch, 99, *([1] * 200))
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: True)
    cast_at("summon earth elemental", mage_with_spells, None, kind=merc.TARGET_NONE)
    told = said(mage_with_spells)
    assert "The earth rumbles and" in told and "You dare to call upon me!?!" in told
    earth = next(mob for mob in instance.npcs.values() if mob.vnum == 2905)
    assert not earth.affected_by & AffectFlag.CHARM and earth.max_hit == mage_with_spells.max_hit + 2000


def test_summon_air_elemental(mage_with_spells, said, monkeypatch):
    percents(monkeypatch, 50)  # dice(50, 10) of ones, then it obeys
    cast_at("summon air elemental", mage_with_spells, None, kind=merc.TARGET_NONE)
    air = next(mob for mob in instance.npcs.values() if mob.vnum == 2904)
    assert "forms before you in a violent vortex of wind." in said(mage_with_spells)
    assert air.max_hit == mage_with_spells.max_hit + 50 and air.affected_by & AffectFlag.CHARM


def test_summon_water_elemental(mage_with_spells, said, monkeypatch):
    cast_at("summon water elemental", mage_with_spells, None, kind=merc.TARGET_NONE)
    assert said(mage_with_spells) == "There is not enough water here to summon a water elemental.\n"
    mage_with_spells.in_room.get(mage_with_spells)
    _room(WATER).put(mage_with_spells)
    percents(monkeypatch, 50)
    cast_at("summon water elemental", mage_with_spells, None, kind=merc.TARGET_NONE)
    assert "Water surges around you as" in said(mage_with_spells)
    water = next(mob for mob in instance.npcs.values() if mob.vnum == 2903)
    assert water.max_hit == mage_with_spells.max_hit + 50 and water.leader == mage_with_spells.instance_id


def test_too_many_elementals(mage_with_spells, said, monkeypatch):
    mage_with_spells.level = 25
    percents(monkeypatch, 50)
    cast_at("summon air elemental", mage_with_spells, None, kind=merc.TARGET_NONE)
    said(mage_with_spells)
    cast_at("summon earth elemental", mage_with_spells, None, kind=merc.TARGET_NONE)
    assert said(mage_with_spells) == "You already control as many elementals as you can.\n"


# --- tsunami to wrath of purity -------------------------------------------------------------------


@pytest.fixture
def mobs_in(booted_world):
    made = []

    def make(room, vnum=CITYGUARD, level=None):
        mob = spawn_mob(vnum, room, level=level)
        mob.hit = mob.max_hit = 30000
        made.append(mob)
        return mob

    yield make
    for mob in made:
        if mob.instance_id in instance.characters:
            fight.stop_fighting(mob, True)
            mob.extract(True)


@pytest.fixture
def saves(monkeypatch):
    """saves(True or False): every saving throw comes out so."""

    def pin(result):
        monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: result)

    return pin


def test_tsunami_needs_water_and_drowns_foes(mage, mobs_in, said, monkeypatch, saves):
    assert cast_at("tsunami", mage, None, kind=merc.TARGET_NONE) is None
    assert said(mage) == "You need to be on water to do that.\n"
    monkeypatch.setattr(mage.in_room, "sector_type", merc.SECT_WATER_SWIM)
    guard = mobs_in(mage.in_room)
    pin_range(monkeypatch, lambda low, high: high)
    saves(True)
    cast_at("tsunami", mage, None, kind=merc.TARGET_NONE)
    text = said(mage)
    assert text.startswith("You call upon the water around you to surge at your foes.\n")
    assert text.endswith("Your tsunami washes past and subsides.\n")
    assert guard.hit < 30000 and mage.hit == 1000  # one's own group is spared


def test_earthmaw_crushes_one_who_fails_to_save(mage, mobs_in, said, monkeypatch, saves):
    guard = mobs_in(mage.in_room)
    pin_range(monkeypatch, lambda low, high: low)
    saves(False)
    cast_at("earthmaw", mage, guard)
    assert said(mage).startswith("You sunder the ground beneath the cityguard.\n")
    assert guard.hit < 30000 and mage.wait == 0
    saves(True)
    cast_at("earthmaw", mage, guard)
    assert mage.wait == 2 * merc.PULSE_VIOLENCE
    monkeypatch.setattr(mage.in_room, "sector_type", merc.SECT_AIR)
    cast_at("earthmaw", mage, guard)
    assert said(mage).endswith("You can't do that in this environment.\n")


def test_windwall_blinds_and_throws_down(mage, mobs_in, said, monkeypatch, saves):
    plain = mobs_in(mage.in_room)
    knight = mobs_in(mage.in_room)
    knight.packs["kbk"].cabal = "knight"
    pin_range(monkeypatch, lambda low, high: low if high <= 1 else high)  # number_range(0, 1) is 0; percent 100
    saves(False)
    cast_at("windwall", mage, None, kind=merc.TARGET_NONE)
    assert said(mage).startswith("You raise a violent wall of wind to strike your foes.\n")
    # KBK's is_same_cabal: one in no cabal spares all others in none.
    assert plain.hit == 30000 and not plain.affected
    assert knight.hit < 30000 and knight.wait == merc.PULSE_VIOLENCE
    af = knight.affected[0]
    assert (af.type, af.location, af.modifier, af.bitvector) == ("windwall", merc.APPLY_HITROLL, -3, AffectFlag.BLIND)


def test_drain_turns_magic_into_mana(mage, said, monkeypatch):
    mage.learned = {"drain": 75}
    mage.mana, mage.max_mana = 100, 1000
    sword = spawn_item(SWORD, mage)
    assert cast_at("drain", mage, sword, kind=merc.TARGET_ITEM) is None
    assert said(mage) == "That item is not magical.\n"
    sword.extra_flags |= ExtraFlag.MAGIC
    sword.level = 20
    sword.value[1], sword.value[2] = 3, 6
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("drain", mage, sword, kind=merc.TARGET_ITEM)
    assert said(mage) == "A sword vaporises in a flash of light and you feel the energy surge through you.\n".replace(
        "A sword", sword.short_descr[0].upper() + sword.short_descr[1:]
    )
    assert sword.instance_id not in instance.items
    assert mage.mana == 100 + 3 * 3 * 10  # (3 + 6) / 3, times dice(3, 3) of ones, times level / 2


def test_disenchant_weapon_and_armor(mage, said, monkeypatch):
    mage.learned = {"disenchant weapon": 75, "disenchant armor": 75}
    sword = spawn_item(SWORD, mage)
    assert cast_at("disenchant armor", mage, sword, kind=merc.TARGET_ITEM) is None
    assert said(mage) == "But that item is not a piece of armor.\n"
    sword.extra_flags |= ExtraFlag.MAGIC | ExtraFlag.GLOW
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("disenchant weapon", mage, sword, kind=merc.TARGET_ITEM)
    assert "glows brightly and then fades to a dull lustre.\n" in said(mage)
    assert not sword.extra_flags & (ExtraFlag.MAGIC | ExtraFlag.GLOW) and sword.affected == []
    pin_range(monkeypatch, lambda low, high: high)
    cast_at("disenchant weapon", mage, sword, kind=merc.TARGET_ITEM)
    assert "shudders and explodes!\n" in said(mage) and sword.instance_id not in instance.items
    armor = next(vnum for vnum, item in instance.item_templates.items() if item.item_type == merc.ITEM_ARMOR)
    plate = spawn_item(armor, mage)
    plate.enchanted = True
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("disenchant armor", mage, plate, kind=merc.TARGET_ITEM)
    assert "glows brightly" in said(mage) and plate.enchanted is False
    plate.extract()


def test_cone_of_cold(mage, mobs_in, said, monkeypatch, saves):
    guard = mobs_in(mage.in_room)
    pin_range(monkeypatch, lambda low, high: low)
    saves(False)
    cast_at("cone of cold", mage, None, level=60, kind=merc.TARGET_NONE)  # past the table: its last row, 172
    assert said(mage).startswith("You draw heat from the room to create a blast of freezing air!\n")
    assert guard.hit < 30000 and mage.hit == 1000


def test_protective_shield(mage, said):
    cast_at("protective shield", mage, mage)
    assert said(mage) == "You are surrounded by a protective shield.\n"
    af = mage.affected[0]
    assert (af.type, af.duration, af.packs["kbk"].affect_list_msg) == (
        "protective shield",
        8,
        "grants immunity to most bashing attempts",
    )
    assert af.packs["kbk"].aftype == 0  # a channeler casts: AFT_SPELL
    cast_at("protective shield", mage, mage)
    assert said(mage) == "You are already protected by a protective shield.\n"


def test_timestop_freezes_the_room(mage, mobs_in, said, saves):
    guard = mobs_in(mage.in_room)
    saves(False)
    cast_at("timestop", mage, None, kind=merc.TARGET_NONE)
    assert said(mage).startswith("You draw upon the essence of time, causing a temporal break!\n")
    assert [(af.type, af.duration) for af in mage.affected] == [("timestop spell", 24)]
    assert [(af.type, af.duration, af.packs["kbk"].affect_list_msg) for af in guard.affected] == [
        ("timestop", 1, "restricts all movement"),
    ]
    cast_at("timestop", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "The Gods prevent you from rupturing the fabric of time in such periodic bursts.\n"


def test_consecrate(mage, said, monkeypatch):
    mage.learned = {"consecrate": 100}
    room = mage.in_room
    monkeypatch.setattr(room, "room_flags", room.room_flags & ~RoomFlag.NO_RECALL)
    cast_at("consecrate", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "This room is not in need of holy blessing.\n"
    room.room_flags |= RoomFlag.NO_RECALL
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("consecrate", mage, None, kind=merc.TARGET_NONE)
    assert said(mage).endswith("You succeed in consecrating the ground for a brief period!\n")
    assert room.room_flags & flags.lookup(RoomFlag, "consecrated")
    af = mage.affected[0]
    assert (af.type, af.duration, af.modifier, af.packs["kbk"].aftype) == ("consecrate", 12, room.vnum, 4)
    cast_at("consecrate", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "You do not feel up to purging a room yet.\n"


def test_wither(mage, mobs_in, said, monkeypatch, saves):
    guard = mobs_in(mage.in_room)
    pin_range(monkeypatch, lambda low, high: high)
    saves(False)
    cast_at("wither", mage, guard)
    assert said(mage).startswith("You wither the flesh of the cityguard!\n")
    af = guard.affected[0]
    assert (af.type, af.location, af.modifier, af.duration) == ("wither", merc.APPLY_STR, -5, 12)
    assert af.packs["kbk"].owner_name == mage.name and guard.hit < 30000
    cast_at("wither", mage, guard)
    assert said(mage) == "Their flesh is already withered.\n"


def test_shadowstrike(mage, mobs_in, said, saves):
    guard = mobs_in(mage.in_room)
    saves(True)
    cast_at("shadowstrike", mage, guard)
    assert guard.affected == []
    assert "fail to constrict him" in said(mage)
    saves(False)
    cast_at("shadowstrike", mage, guard)
    assert said(mage).endswith("embrace him.\nThey have been trapped by shadowy arms.\n")
    assert sorted((af.location, af.modifier, af.packs["kbk"].affect_list_msg) for af in guard.affected) == [
        (0, 0, "restricts motion"),
        (merc.APPLY_DEX, -2, ""),
    ]
    cast_at("shadowstrike", mage, guard)
    assert said(mage) == "They are already held by shadowy arms.\n"


def test_shadowself(mage, said):
    cast_at("shadowself", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "You sever your shadow and give it substance.\n"
    shadow = next(mob for mob in instance.npcs.values() if mob.vnum == 2914)
    assert (shadow.name, shadow.short_descr, shadow.hit, shadow.master) == (mage.name, mage.name, 1, mage.instance_id)
    assert shadow.in_room is mage.in_room
    cast_at("shadowself", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "Your shadow is already seperated from you.\n"
    shadow.extract(True)


def test_nightwalk(mage, said, monkeypatch):
    pin_range(monkeypatch, lambda low, high: high)
    cast_at("nightwalk", mage, None, level=50, kind=merc.TARGET_NONE)
    assert said(mage) == "You fail to enter the planes of night.\n"
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("nightwalk", mage, None, kind=merc.TARGET_NONE)
    assert said(mage).startswith("You overcome your ties to the material plane and step into the shadow world.\n")
    assert mage.in_room.vnum == 2900


def test_lightshield(mage, said):
    mage.alignment = 0
    cast_at("lightshield", mage, mage)
    assert said(mage) == "You are not pure enough to receive the gift of light.\n"
    mage.alignment = 1
    cast_at("lightshield", mage, mage)
    assert said(mage) == "You are surrounded by a glowing afflatus of purity.\n"
    assert sorted((af.location, af.modifier, af.bitvector) for af in mage.affected) == [
        (merc.APPLY_AC, -150, 0),
        (merc.APPLY_SAVING_SPELL, -5, AffectFlag.INFRARED),
    ]
    cast_at("lightshield", mage, mage)
    assert said(mage) == "You are already protected.\n"


def test_wrath_of_purity_strikes_the_evil(mage, mobs_in, said, monkeypatch, saves):
    evil = mobs_in(mage.in_room)
    evil.alignment = -1
    good = mobs_in(mage.in_room)
    good.alignment = 1
    saves(False)
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("wrath of purity", mage, None, kind=merc.TARGET_NONE)
    assert evil.hit < 30000 and good.hit == 30000
    assert mage.wait == 3 * merc.PULSE_VIOLENCE


# --- KBK's acid blast to curse --------------------------------------------------------------------


@pytest.fixture
def mobs_at(booted_world):
    made = []

    def make(vnum, room, level=None):
        mob = spawn_mob(vnum, room, level)
        made.append(mob)
        return mob

    yield make
    for mob in made:
        if mob.instance_id in instance.characters:
            mob.fighting = None
            mob.extract(True)


@pytest.fixture
def hits(booted_world, monkeypatch):
    """What KBK's damage was asked to do: (victim, dam, dt, dam_type). Nothing is dealt."""
    seen = []

    def damage(ch, victim, dam, dt, dam_type, show=True):
        seen.append((victim, dam, dt, dam_type))
        return True

    monkeypatch.setattr(api.pack_module("kbk/lib/fight.py"), "damage", damage)
    return seen


@pytest.fixture
def high(monkeypatch):
    pin_range(monkeypatch, lambda low, high: high)


def aftype(af):
    return af.packs["kbk"].aftype


# --- damage --------------------------------------------------------------------------


def test_acid_blast(mage, mobs_at, hits, no_saves, high):
    guard = mobs_at(CITYGUARD, mage.in_room)
    cast_at("acid blast", mage, guard)
    assert hits == [(guard, 50 * 8, "acid blast", merc.DAM_ACID)]  # dice(level, 8.5) rolls d8s


def test_burning_hands_keeps_to_its_table(mage, mobs_at, hits, no_saves, high):
    guard = mobs_at(CITYGUARD, mage.in_room)
    cast_at("burning hands", mage, guard, level=60)
    assert hits == [(guard, 48 * 2, "burning hands", merc.DAM_FIRE)]


def test_the_causes(mage, mobs_at, hits, high):
    guard = mobs_at(CITYGUARD, mage.in_room)
    for spell in ("cause light", "cause serious", "cause critical"):
        cast_at(spell, mage, guard)
    assert [dam for _v, dam, _dt, _t in hits] == [8 + 16, 16 + 25, 24 + 44]
    assert {dam_type for _v, _d, _dt, dam_type in hits} == {merc.DAM_HARM}


def test_call_lightning(mage, mobs_at, hits, no_saves, high, said, monkeypatch):
    guard = mobs_at(CITYGUARD, mage.in_room)
    monkeypatch.setattr(state_checks, "IS_OUTSIDE", lambda ch: False)
    cast_at("call lightning", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "You must be out of doors.\n"
    monkeypatch.setattr(state_checks, "IS_OUTSIDE", lambda ch: True)
    monkeypatch.setattr(handler_game.weather_info, "sky", merc.SKY_CLOUDLESS)
    cast_at("call lightning", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "You need bad weather.\n"
    monkeypatch.setattr(handler_game.weather_info, "sky", merc.SKY_LIGHTNING)
    cast_at("call lightning", mage, None, kind=merc.TARGET_NONE)
    assert said(mage).startswith("Lightning from above strikes your foes!\n")
    assert (guard, 25 * 8, "call lightning", merc.DAM_LIGHTNING) in hits
    assert all(victim.is_npc() for victim, _d, _dt, _t in hits)  # a player's lightning strikes mobs


def test_chain_lightning(mage, mobs_at, hits, no_saves, high, said):
    guard = mobs_at(CITYGUARD, mage.in_room)
    cast_at("chain lightning", mage, guard)
    assert said(mage).startswith("A lightning bolt leaps from your hand and arcs to the cityguard.\n")
    assert hits[0] == (guard, 50 * 6, "chain lightning", merc.DAM_LIGHTNING)
    assert mage.wait >= 2 * merc.PULSE_VIOLENCE
    assert all(victim is not mage for victim, _d, _dt, _t in hits)
    mage.affect_add(handler_game.AFFECT_DATA(type="grounding", duration=5))
    hits.clear()
    cast_at("chain lightning", mage, guard)
    assert said(mage) == "The electricity fizzles at your feet.\n" and hits == []


def test_chill_touch(mage, mobs_at, hits, no_saves, high):
    guard = mobs_at(CITYGUARD, mage.in_room)
    cast_at("chill touch", mage, guard)
    assert hits == [(guard, 27 * 2 * 2, "chill touch", merc.DAM_COLD)]
    cast_at("chill touch", mage, guard)
    chill = [af for af in guard.affected if af.type == "chill touch"]
    assert [(af.location, af.modifier, af.duration) for af in chill] == [(merc.APPLY_STR, -2, 12)]  # joined


def test_colour_spray_blinds(mage, mobs_at, hits, no_saves, high):
    guard = mobs_at(CITYGUARD, mage.in_room)
    cast_at("colour spray", mage, guard)
    assert hits == [(guard, 79 * 2, "colour spray", merc.DAM_LIGHT)]
    blind = next(af for af in guard.affected if af.type == "blindness")
    assert blind.level == 25 and blind.duration == 8 and guard.is_affected(AffectFlag.BLIND)


# --- affects -------------------------------------------------------------------------


def test_armor(mage, said, players):
    cast_at("armor", mage, mage)
    assert said(mage) == "You feel someone protecting you.\n"
    af = mage.affected[0]
    assert (af.location, af.modifier, af.duration, aftype(af)) == (merc.APPLY_AC, -75, 24, 0)
    cast_at("armor", mage, mage)
    assert said(mage) == "You are already armored.\n"
    healer = players("Healera", guild="healer")
    cast_at("armor", healer, healer)
    assert aftype(healer.affected[0]) == 4  # a communer's: AFT_COMMUNE


def test_bless(mage, said, players):
    other = players("Blessa")
    cast_at("bless", mage, other)
    assert said(mage) == "You grant Blessa the favor of your god.\n"
    assert said(other) == "You feel righteous.\n"
    assert sorted((af.location, af.modifier, af.duration, aftype(af)) for af in other.affected) == sorted(
        [(merc.APPLY_HITROLL, 6, 56, 4), (merc.APPLY_SAVING_SPELL, -6, 56, 4)]
    )
    cast_at("bless", mage, other)
    assert said(mage) == "Blessa already has divine favor.\n"
    sword = spawn_item(SWORD, mage)
    cast_at("bless", mage, sword, kind=merc.TARGET_ITEM)
    assert said(mage) == "Uh, what are you thinking?\n"
    sword.extract()


def test_blindness(mage, said, players, no_saves):
    other = players("Blinda")
    cast_at("blindness", mage, other)
    assert said(other) == "You are blinded!\n"
    af = other.affected[0]
    assert (af.location, af.modifier, af.duration, af.bitvector) == (merc.APPLY_HITROLL, -4, 9, AffectFlag.BLIND)
    cast_at("blindness", mage, other)
    assert said(mage) == "Blinda appears to be blinded.\nBut it is already blind!\n"  # $E: a new player has sex 0
    lich = players("Licha")
    lich.race = const.race_table["lich"]
    cast_at("blindness", mage, lich)
    assert said(mage) == "You failed to blind Licha.\n" and lich.affected == []


def test_calm(mage, mobs_at, said, monkeypatch):
    guard = mobs_at(CITYGUARD, mage.in_room)
    guard.fighting, guard.position = mage, merc.POS_FIGHTING
    pin_range(monkeypatch, lambda low, high: high)  # number_range(0, chance): the most
    cast_at("calm", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "A wave of calmness passes over you.\n"
    assert guard.fighting is None and guard.is_affected(AffectFlag.CALM)
    assert sorted((af.location, af.modifier, af.duration) for af in guard.affected) == [
        (merc.APPLY_HITROLL, -5, 12),
        (merc.APPLY_DAMROLL, -5, 12),
    ]
    # A player's calm lasts 2 hours, and takes a tenth of the level.
    assert {(af.modifier, af.duration) for af in mage.affected} == {(-5, 2)}


def test_calm_fails_on_a_big_fight(mage, mobs_at, said, monkeypatch):
    guard = mobs_at(CITYGUARD, mage.in_room)
    guard.fighting, guard.position = mage, merc.POS_FIGHTING
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("calm", mage, None, kind=merc.TARGET_NONE)
    assert said(mage) == "" and not guard.is_affected(AffectFlag.CALM)


def test_cancellation(mage, said, players, monkeypatch):
    other = players("Othera")
    cast_at("cancellation", mage, other)
    assert said(mage) == "You can only cast cancel on followers.\n"
    cast_at("armor", mage, mage)
    said(mage)
    pin_range(monkeypatch, lambda low, high: high)  # saves_dispel's roll: 100, no save
    cast_at("cancellation", mage, mage)
    assert said(mage) == "The magic of your armor spell unravels.\nOk.\n" and mage.affected == []
    cast_at("cancellation", mage, mage)
    assert said(mage) == "Spell failed.\n"


def test_change_sex(mage, said, players, no_saves, monkeypatch):
    other = players("Changa")
    other.sex = 1
    rolls = iter([1, 2])  # the first gives no change, so KBK rolls again
    pin_range(monkeypatch, lambda low, high: next(rolls))
    cast_at("change sex", mage, other)
    assert said(other) == "You feel different.\n"
    af = other.affected[0]
    assert (af.location, af.modifier, af.duration) == (merc.APPLY_SEX, 1, 100)
    assert af.packs["kbk"].affect_list_msg == "modifies anatomy"
    cast_at("change sex", mage, other)
    # $s is the caster's: KBK's words.
    assert said(mage) == "Changa doesn't look like herself anymore...\nChanga has already had its(?) sex changed.\n"


def test_charm_person(mage, mobs_at, said, players, no_saves, monkeypatch):
    other = players("Charma")
    cast_at("charm person", mage, other)
    assert said(mage) == "You can only charm mobiles.\n"
    guard = mobs_at(CITYGUARD, mage.in_room)
    cast_at("charm person", mage, guard)
    assert said(mage) == "He completely ignores your charming spell.\n"  # a mob with a special
    rabbit = mobs_at(RABBIT, mage.in_room)
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("charm person", mage, rabbit)
    assert (
        said(mage)
        == "A small cotton-tail rabbit now follows you.\nA small cotton-tail rabbit looks at you with adoring eyes.\n"
    )
    assert rabbit.master == rabbit.leader == mage.instance_id and rabbit.is_affected(AffectFlag.CHARM)
    assert rabbit.affected[0].packs["kbk"].affect_list_msg == "under Magea's command"
    second = mobs_at(RABBIT, mage.in_room)
    cast_at("charm person", mage, second)
    assert said(mage) == "You already control as many charmies as you can.\n"


def test_curse(mage, said, players, no_saves):
    other = players("Cursa")
    cast_at("curse", mage, other)
    assert said(other) == "You feel unclean.\n"
    assert sorted((af.location, af.modifier, af.duration) for af in other.affected) == sorted(
        [(merc.APPLY_HITROLL, -6, 12), (merc.APPLY_SAVING_SPELL, 6, 12), (merc.APPLY_NONE, 0, 12)]
    )
    assert [af.packs["kbk"].affect_list_msg for af in other.affected] == ["unable to recall", "", ""]
    cast_at("curse", mage, other)
    assert said(mage) == "Cursa looks very uncomfortable.\nCursa is already cursed.\n"


def test_curse_an_object(mage, said):
    sword = spawn_item(SWORD, mage)
    sword.extra_flags = ExtraFlag(0)
    cast_at("curse", mage, sword, kind=merc.TARGET_ITEM)
    assert said(mage).endswith("glows with a malevolent aura.\n")
    assert sword.extra_flags & ExtraFlag.EVIL
    assert [(af.location, af.modifier, af.duration) for af in sword.affected] == [(merc.APPLY_SAVES, 5, 100)]
    sword.extract()


# --- cures and light ---------------------------------------------------------------------


def test_cure_disease(mage, said, monkeypatch):
    cast_at("cure disease", mage, mage)
    assert said(mage) == "You aren't ill.\n"
    mage.affect_add(handler_game.AFFECT_DATA(type="plague", level=40, duration=5))
    pin_range(monkeypatch, lambda low, high: high)
    cast_at("cure disease", mage, mage)
    # check_dispel tells the plague's msg_off, and the spell its own words.
    assert said(mage) == "Your sores vanish.\nYour sores vanish.\n" and not mage.is_affected("plague")


def test_cure_poison(mage, said, monkeypatch):
    cast_at("cure poison", mage, mage)
    assert said(mage) == "You aren't poisoned.\n"
    mage.affect_add(handler_game.AFFECT_DATA(type="poison", level=40, duration=5))
    pin_range(monkeypatch, lambda low, high: low)  # 1: the poison holds
    cast_at("cure poison", mage, mage)
    assert said(mage) == "Spell failed.\n" and mage.is_affected("poison")
    pin_range(monkeypatch, lambda low, high: high)
    cast_at("cure poison", mage, mage)
    assert said(mage) == "You feel less sick.\nA warm feeling runs through your body.\n"
    assert not mage.is_affected("poison")


def test_continual_light(mage, said, monkeypatch):
    monkeypatch.setattr(handler_magic, "target_name", "")
    before = set(mage.in_room.items)
    cast_at("continual light", mage, None, kind=merc.TARGET_NONE)
    made = [instance.items[number] for number in set(mage.in_room.items) - before]
    assert [item.vnum for item in made] == [merc.OBJ_VNUM_LIGHT_BALL]
    assert said(mage).startswith("You twiddle your thumbs and ")
    made[0].extract()
    sword = spawn_item(SWORD, mage)
    sword.extra_flags = ExtraFlag(0)
    monkeypatch.setattr(handler_magic, "target_name", sword.name.split()[0])
    cast_at("continual light", mage, None, kind=merc.TARGET_NONE)
    assert sword.extra_flags & ExtraFlag.GLOW and said(mage).endswith("glows with a white light.\n")
    cast_at("continual light", mage, None, kind=merc.TARGET_NONE)
    assert said(mage).endswith("is already glowing.\n")
    sword.extract()


# --- KBK's demonfire to flamestrike ---------------------------------------------------------------


@pytest.fixture
def guard(mage):
    mob = spawn_mob(CITYGUARD, mage.in_room)
    mob.hit = mob.max_hit = 30000
    yield mob
    fight.stop_fighting(mage, True)
    if mob.instance_id in instance.characters:
        fight.stop_fighting(mob, True)
        mob.extract(True)


def _carried(ch, kind):
    """A new object of that item type, with no affects of its own, carried by ``ch``."""
    template = next(
        t for t in instance.item_templates.values() if t.item_type == kind and not t.affected and not t.extra_flags
    )
    obj = object_creator.create_item(template, 10)
    ch.put(obj)
    return obj


def test_demonfire(mage, guard, said, no_saves, monkeypatch):
    cursed = []
    module = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    monkeypatch.setattr(
        module, "cast_spell", lambda name, level, ch, victim, target=0: cursed.append((name, level, victim))
    )
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("demonfire", mage, guard)
    assert "You conjure forth the demons of hell!\n" in said(mage)
    assert guard.hit < 30000
    assert cursed == [("curse", 37, guard)]


@pytest.mark.parametrize(
    "spell, flag, msg",
    [
        ("detect evil", AffectFlag.DETECT_EVIL, "allows you to distinguish evil hearts"),
        ("detect good", AffectFlag.DETECT_GOOD, "allows you to distinguish light-hearts"),
        ("detect invis", AffectFlag.DETECT_INVIS, "grants the ability to detect the invisible"),
        ("detect magic", AffectFlag.DETECT_MAGIC, "grants the ability to detect magical auras"),
    ],
)
def test_detects(mage, said, spell, flag, msg):
    cast_at(spell, mage, mage, level=40)
    assert said(mage) == "Your eyes tingle.\n"
    af = mage.affected[0]
    assert (af.type, af.duration, af.bitvector, af.packs["kbk"].affect_list_msg) == (spell, 40, flag, msg)
    # detect evil is always a supplication's; the others a spell's for a channeler.
    assert af.packs["kbk"].aftype == (4 if spell == "detect evil" else 0)
    cast_at(spell, mage, mage)
    assert said(mage).startswith("You can already")


def test_dispel_evil(mage, guard, said, no_saves, monkeypatch):
    pin_range(monkeypatch, lambda low, high: low)
    mage.alignment, guard.alignment = 500, -500
    cast_at("dispel evil", mage, guard)
    assert guard.hit < 30000
    guard.alignment = 0
    cast_at("dispel evil", mage, guard)
    assert "does not seem to be affected.\n" in said(mage)
    guard.alignment = 1  # KBK: any alignment past 0 is good, and protected
    hit = guard.hit
    cast_at("dispel evil", mage, guard)
    assert guard.hit == hit and said(mage) == ""  # the room hears it, not the caster


def test_dispel_good_turns_on_a_good_caster(mage, guard, said, no_saves, monkeypatch):
    pin_range(monkeypatch, lambda low, high: low)
    mage.alignment, guard.alignment = 300, -300
    mage.packs["kbk"].newbie = False  # KBK is_safe: a newbie is safe from its own harm
    hit = mage.hit
    cast_at("dispel good", mage, guard)
    assert mage.hit < hit and guard.hit == 30000


def test_dispel_magic(mage, guard, said, monkeypatch):
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    guard.affect_add(handler.init_affect("armor", 30, 10, merc.APPLY_AC, -20, aftype=state.AFT_SPELL))
    guard.affect_add(handler.init_affect("bless", 30, 10, aftype=state.AFT_COMMUNE))
    pin_range(monkeypatch, lambda low, high: high)  # no save
    cast_at("dispel magic", mage, guard)
    assert "armor spell unravels.\n" in said(mage)
    # A channeler's dispel leaves a supplication alone.
    assert [af.type for af in guard.affected] == ["bless"]


def test_earthquake(mage, guard, said, monkeypatch):
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("earthquake", mage, None, kind=merc.TARGET_NONE)
    assert said(mage).startswith("The earth trembles beneath your feet!\n")
    assert guard.hit < 30000
    hit = guard.hit
    guard.affected_by |= AffectFlag.FLYING
    cast_at("earthquake", mage, None, kind=merc.TARGET_NONE)
    assert guard.hit == hit


def test_enchant_armor(mage, said, monkeypatch):
    armor = _carried(mage, merc.ITEM_ARMOR)
    pin_range(monkeypatch, lambda low, high: 80)  # fail 5; 80 is a success at level 50, no hum nor glow
    cast_at("enchant armor", mage, armor, kind=merc.TARGET_ITEM)
    assert "shimmers with a gold aura.\n" in said(mage)
    assert [(af.location, af.modifier) for af in armor.affected] == [(merc.APPLY_AC, -1)]
    assert armor.extra_flags == ExtraFlag.MAGIC
    pin_range(monkeypatch, lambda low, high: 90)  # past 80: exceptional, a third of -75
    cast_at("enchant armor", mage, armor, kind=merc.TARGET_ITEM)
    assert "glows a brillant gold!\n" in said(mage)
    assert armor.affected[0].modifier == -26


def test_enchant_armor_gone_wrong(mage, said, monkeypatch):
    armor = _carried(mage, merc.ITEM_ARMOR)
    armor.extra_flags |= ExtraFlag.NO_DROP | ExtraFlag.BLESS
    armor.affected.append(api.pack_module("kbk/lib/sys_handler.py").init_affect("x", 1, -1, merc.APPLY_STR, 1))
    pin_range(monkeypatch, lambda low, high: 6)  # fail 25 + 20 - 1 - 15: 29; 6 is from 29/5 to below 29/3
    cast_at("enchant armor", mage, armor, level=1, kind=merc.TARGET_ITEM)
    assert "glows brightly, then fades...oops.\n" in said(mage)
    assert armor.affected == [] and armor.extra_flags == ExtraFlag.BLESS  # KBK keeps the blessing


def test_enchant_weapon(mage, said, monkeypatch):
    handler = api.pack_module("kbk/lib/sys_handler.py")
    weapon = _carried(mage, merc.ITEM_WEAPON)
    pin_range(monkeypatch, lambda low, high: 90)
    cast_at("enchant weapon", mage, weapon, kind=merc.TARGET_ITEM)
    assert "glows blue.\n" in said(mage)
    assert sorted((af.location, af.modifier) for af in weapon.affected) == [
        (merc.APPLY_HITROLL, 1),
        (merc.APPLY_DAMROLL, 1),
    ]
    weapon.affect_add(handler.init_affect("unholy bless", 50, 10))
    cast_at("enchant weapon", mage, weapon, kind=merc.TARGET_ITEM)
    assert said(mage) == "The unholy aura surrounding that prevents you.\n"


def test_energy_drain(mage, guard, said, no_saves, monkeypatch):
    pin_range(monkeypatch, lambda low, high: low)  # the drain of life: 50 of each
    mage.hit = 500
    cast_at("energy drain", mage, guard)
    assert "vitality with vampiric magic.\n" in said(mage)
    assert mage.hit == 500 + 16
    assert sorted((af.location, af.modifier) for af in guard.affected) == [(merc.APPLY_STR, -2), (merc.APPLY_CON, -3)]
    assert guard.hit < 30000
    cast_at("energy drain", mage, mage)
    assert said(mage) == "You can't drain your own life force.\n"


def test_faerie_fire(mage, guard, said, no_saves):
    guard.affected_by |= AffectFlag.INVISIBLE | AffectFlag.HIDE
    cast_at("faerie fire", mage, guard)
    assert not guard.affected_by & (AffectFlag.INVISIBLE | AffectFlag.HIDE)
    af = guard.affected[0]
    assert (af.location, af.modifier, af.duration, af.bitvector) == (merc.APPLY_AC, 375, 5, AffectFlag.FAERIE_FIRE)
    said(mage)
    cast_at("faerie fire", mage, guard)
    assert "is already glowing.\n" in said(mage)


def test_faerie_fog(mage, guard, said, no_saves):
    guard.affected_by |= AffectFlag.HIDE | AffectFlag.SNEAK
    cast_at("faerie fog", mage, None, level=40, kind=merc.TARGET_NONE)
    text = said(mage)
    assert text.startswith("You conjure a cloud of purple smoke.\n") and "is revealed!\n" in text
    assert not guard.affected_by & (AffectFlag.HIDE | AffectFlag.SNEAK)
    af = guard.affected[0]
    assert (af.type, af.duration, af.packs["kbk"].affect_list_msg) == ("faerie fog", 9, "unable to conceal yourself")
    assert mage.affected == []


def test_fireball(mage, guard, said, no_saves, monkeypatch):
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("fireball", mage, None, kind=merc.TARGET_NONE)
    assert said(mage).startswith("You conjure a fireball into the room!\n")
    assert guard.hit < 30000 and mage.hit == 1000


def test_fireproof(mage, said, monkeypatch):
    armor = _carried(mage, merc.ITEM_ARMOR)
    monkeypatch.setattr("rom24.game_utils.number_bits", lambda width: 1)
    cast_at("fireproof", mage, armor, kind=merc.TARGET_ITEM)
    assert "You protect" in said(mage)
    assert armor.extra_flags & ExtraFlag.BURN_PROOF and armor.affected[0].duration == 12
    cast_at("fireproof", mage, armor, kind=merc.TARGET_ITEM)
    assert "is already protected from burning.\n" in said(mage)


def test_flamestrike(mage, guard, said, no_saves, monkeypatch):
    pin_range(monkeypatch, lambda low, high: low)
    cast_at("flamestrike", mage, guard)
    assert guard.hit < 30000
