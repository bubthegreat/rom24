"""KBK's fight skills of fight.c 6211-7344 (commands/skills_fight_b.py) and its
spells evil eye and power word kill (spells/skills_fight_spells.py)."""

import pytest
from helpers import pin_range, run, spawn_item, spawn_mob

from rom24 import const, instance, merc
from rom24.flags import ImmFlag

CITYGUARD, SWORD, DAGGER = 3060, 3022, 3021


@pytest.fixture
def mobs():
    made = []

    def make(room, hit=5000):
        mob = spawn_mob(CITYGUARD, room)
        mob.hit = mob.max_hit = hit
        mob.imm_flags = mob.res_flags = mob.vuln_flags = ImmFlag(0)
        made.append(mob)
        return mob

    yield make
    for mob in made:
        mob.fighting = None
        if mob.instance_id in instance.characters:
            mob.extract(True)


def wield(ch, vnum, kind):
    weapon = spawn_item(vnum, ch)
    weapon.value[0] = kind
    ch.equip(weapon, True, False, False, "main_hand")
    assert ch.get_eq("main_hand") is weapon
    return weapon


def low(monkeypatch):
    """Every roll at its lowest: number_percent() is 1."""
    pin_range(monkeypatch, lambda a, b: a)


def high(monkeypatch):
    """Every roll at its highest: number_percent() is 100."""
    pin_range(monkeypatch, lambda a, b: b)


# --- circle -----------------------------------------------------------------------------------


def test_circle_needs_the_skill(players):
    ch = players("Sfbcircw", guild="warrior")
    assert run(ch, "circle") == "Circling? What's that?\n"


def test_circle_stabs_the_one_fought(players, mobs, monkeypatch):
    ch = players("Sfbcirc", guild="thief", level=30)
    ch.learned = {"circle stab": 100}
    wield(ch, DAGGER, "dagger")
    mob = mobs(ch.in_room)
    assert run(ch, "circle") == "But you aren't fighting anyone.\n"
    ch.fighting = mob
    low(monkeypatch)
    out = run(ch, "circle")
    assert "You circle around" in out and "to land a critical strike." in out
    assert mob.hit < mob.max_hit
    assert ch.wait >= const.skill_table["circle stab"].beats
    mob.fighting = ch
    assert run(ch, "circle") == "Not while you're defending yourself!\n"


# --- lunge ------------------------------------------------------------------------------------


def test_lunge_needs_a_long_blade(players, mobs):
    ch = players("Sfblungw", guild="warrior")
    ch.learned = {"lunge": 100}
    mobs(ch.in_room)
    assert run(ch, "lunge guard") == "You must be wielding a sword, spear or polearm to lunge.\n"


def test_lunge_impales(players, mobs, monkeypatch):
    ch = players("Sfblung", guild="warrior")
    ch.learned = {"lunge": 100}
    wield(ch, SWORD, "sword")
    mob = mobs(ch.in_room)
    low(monkeypatch)
    out = run(ch, "lunge guard")
    assert "You attempt to impale" in out and "with a quick lunge!" in out
    assert mob.hit < mob.max_hit
    assert ch.fighting is mob


# --- bandage, herb ----------------------------------------------------------------------------


def test_bandage_heals_and_waits(players, monkeypatch):
    ch = players("Sfbband", level=20)
    ch.learned = {"bandage": 100}
    ch.hit = 100
    low(monkeypatch)
    out = run(ch, "bandage")
    assert "You apply battle dressing to yourself." in out and "You feel better." in out
    assert ch.hit == 100 + 9 * 20 and ch.mana == 1000 - 50
    assert ch.is_affected("bandage")
    assert run(ch, "bandage") == "You can't apply more aid yet.\n"


def test_herb_only_in_the_wild(players, monkeypatch):
    ch = players("Sfbherb", guild="ranger", level=20)
    ch.learned = {"herb": 100}
    ch.hit = 100
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_INSIDE)
    assert run(ch, "herb") == "You can't find any herbs here.\n"
    monkeypatch.setattr(ch.in_room, "sector_type", merc.SECT_FOREST)
    low(monkeypatch)
    out = run(ch, "herb")
    assert "You find herbs and apply them to yourself." in out
    assert ch.hit == 100 + 4 * 20 and ch.is_affected("herb")
    assert run(ch, "herb") == "You can't find any more herbs.\n"


# --- cleave, deathstrike ----------------------------------------------------------------------


def test_cleave_cuts_in_half(players, mobs, monkeypatch):
    ch = players("Sfbcleav", guild="anti-paladin", level=40)
    ch.learned = {"cleave": 100}
    wield(ch, SWORD, "sword")
    mob = mobs(ch.in_room)
    low(monkeypatch)
    out = run(ch, "cleave guard")
    assert "You make a brutal swing at" in out
    assert "Your cleave slices" in out
    assert mob.instance_id not in instance.characters


def test_cleave_misses_and_hurts(players, mobs, monkeypatch):
    ch = players("Sfbcleam", guild="anti-paladin", level=40)
    ch.learned = {"cleave": 100}
    wield(ch, SWORD, "sword")
    mob = mobs(ch.in_room)
    high(monkeypatch)
    out = run(ch, "cleave guard")
    assert "Your cleave slices" not in out
    assert mob.hit < mob.max_hit and ch.wait >= 3 * merc.PULSE_VIOLENCE
    ch.fighting, ch.position = None, merc.POS_STANDING
    assert run(ch, "cleave guard") == "They are moving too much to cleave.\n"


def test_deathstrike_kills_or_wounds(players, mobs, monkeypatch):
    ch = players("Sfbdeath")
    ch.learned = {"deathstrike": 100}
    assert run(ch, "deathstrike") == "Attempt to destroy who's skull?\n"
    mob = mobs(ch.in_room)
    high(monkeypatch)
    out = run(ch, "deathstrike guard")
    assert "You strike out at" in out and "smashes" in out and "fails to kill." in out
    assert mob.hit < mob.max_hit and mob.fighting is ch
    mob.fighting = None
    mob.extract(True)
    other = mobs(ch.in_room)
    ch.fighting, ch.position = None, merc.POS_STANDING
    low(monkeypatch)
    out = run(ch, "deathstrike guard")
    assert "Your blow shatters" in out and "skull into bloody fragments!" in out
    assert other.instance_id not in instance.characters


# --- crush, tail ------------------------------------------------------------------------------


def test_crush_slams_to_the_ground(players, mobs, monkeypatch):
    ch = players("Sfbcrush")
    ch.learned = {"crush": 100}
    assert run(ch, "crush") == "You aren't fighting anyone.\n"
    mob = mobs(ch.in_room)
    ch.fighting = mob
    low(monkeypatch)
    out = run(ch, "crush")
    assert "You grab" in out and "to the ground with bone crushing force!" in out
    assert mob.hit < mob.max_hit
    assert mob.wait >= 2 * merc.PULSE_VIOLENCE


def test_tail_lashes_and_knocks_down(players, mobs, monkeypatch, said):
    ch = players("Sfbtail")
    assert run(ch, "tail") == "You don't have a tail to strike with like that.\n"
    ch.learned = {"tail": 100}
    mob = mobs(ch.in_room)
    ch.fighting = mob
    low(monkeypatch)
    out = run(ch, "tail")
    assert "You violently lash out with your tail!" in out
    assert "is sent crashing to the ground by the force of the blow!" in out
    assert mob.hit < mob.max_hit and mob.wait >= 3 * merc.PULSE_VIOLENCE // 2


# --- spellbane --------------------------------------------------------------------------------


def test_spellbane_turns_spells(players, monkeypatch):
    ch = players("Sfbbane")
    ch.learned = {"spellbane": 100}
    low(monkeypatch)
    out = run(ch, "spellbane")
    assert "You surround yourself with your hatred of magic." in out
    banes = [af for af in ch.affected if af.type == "spellbane"]
    assert sorted((af.location, af.modifier) for af in banes) == sorted(
        [(merc.APPLY_SAVES, -5 - 50 // 4), (merc.APPLY_NONE, 0)]
    )
    assert ch.mana == 1000 - 50
    assert run(ch, "spellbane") == "You are already turning spells.\n"


# --- evil eye, power word kill ----------------------------------------------------------------


def cast(ch, name, victim):
    const.skill_table[name].spell_fun(name, ch.level, ch, victim, merc.TARGET_CHAR)


def test_evil_eye_burns(players, mobs, monkeypatch, said):
    ch = players("Sfbeye", guild="necromancer")
    mob = mobs(ch.in_room)
    high(monkeypatch)
    cast(ch, "evil eye", mob)
    out = said(ch)
    assert "Your eyes turn pitch-black and a stream of pure negative energy streams out at" in out
    assert mob.hit < mob.max_hit


def test_power_word_kill_bursts_the_heart(players, mobs, monkeypatch, said):
    ch = players("Sfbpwk", guild="necromancer")
    mob = mobs(ch.in_room)
    high(monkeypatch)  # every save fails
    cast(ch, "power word kill", mob)
    out = said(ch)
    assert "You intone a word of unholy power." in out
    assert "Your word of power vaporises" in out and "heart, killing" in out
    assert mob.instance_id not in instance.characters


def test_power_word_kill_saved_wounds(players, mobs, monkeypatch, said):
    ch = players("Sfbpwks", guild="necromancer")
    mob = mobs(ch.in_room)
    low(monkeypatch)  # every save made
    cast(ch, "power word kill", mob)
    assert "vaporises" not in said(ch)
    assert mob.instance_id in instance.characters and mob.hit < mob.max_hit
