"""KBK's slice in a running game."""

import json
import os
import re

import pytest
from helpers import _room, corpse_in_room, make_pc, pin_range, run, spawn_item, spawn_mob

from rom24 import (
    const,
    fight,
    flags,
    handler_magic,
    handler_pc,
    hooks,
    instance,
    loading,
    merc,
    prog_triggers,
)
from rom24.flags import AffectFlag, ExtraFlag, ImmFlag

INFINITY = 28025
CITYGUARD = 3060
ZOMBIE = 2901


@pytest.fixture
def ch(booted_world):
    ch = make_pc(name="Kbktest", guild="necromancer", level=50)
    ch.hit = ch.max_hit = ch.mana = ch.max_mana = 1000
    ch.learned = dict.fromkeys(("vampiric touch", "animate dead"), 100)
    yield ch
    ch.extract(True)


@pytest.fixture
def lich(ch):
    ch.race = const.race_table["lich"]
    return ch


def text(ch):
    said = "".join(ch.captured)
    ch.captured.clear()
    return said


# --- the world --------------------------------------------------------------------


def test_the_world_is_kbks(booted_world):
    # All of KBK's areas (its area.lst but helps and socials, and the ten that
    # tools/area_fixes.json adds), as convert_areas.py --check counts them,
    # and the pack's own proving grounds (areas/proving: 14 rooms, 12 mobs).
    assert len(instance.area_templates) == 97 + 1
    assert {"limbo.are", "midgaard.are", "obsidian.are", "school.are", "skills.are", "air.are", "moria.are"} <= {
        area.file_name for area in instance.area_templates.values()
    }
    assert len(instance.room_templates) == 8500 + 14
    assert len(instance.npc_templates) == 2050 + 12 and len(instance.item_templates) == 3268
    assert instance.area_templates["In the Air"].min_vnum == 1000 and 1017 in instance.room_templates
    assert loading.report.failed == {}
    prince = instance.npc_templates[28011]
    assert prince.packs["kbk"].dam_mod == 20  # its part came with it (DMOD: the area file's damage_percent)


def test_the_report_tells_what_is_not_written_yet(booted_world):
    hooks.boot_finished(4000, 5, 1.0)
    missing = loading.report.missing
    assert not any("spec_" in line for lines in missing.values() for line in lines)  # all of KBK's specials are written
    assert missing.get("kbk progs", []) == []  # and every prog that KBK's rows name


def test_every_race_of_the_mobs_is_there(booted_world):
    told = [line for lines in loading.report.missing.values() for line in lines]
    assert not any("has race" in line for line in told)
    assert {mob.race.name for mob in instance.npc_templates.values()} >= {
        "cloud",
        "storm",
        "lich",
        "fire",
        "fish",
        "nymph",
    }


def test_the_spells_of_objects_that_are_not_written_yet(booted_world):
    told = [line for lines in loading.report.missing.values() for line in lines if "has spell" in line]
    assert all(re.search(r"has spell '[^']+' \(objects [\d, ]+\)", line) for line in told), told
    assert not any("'power word kill'" in line for line in told), told  # written: spells/skills_fight_spells.py


@pytest.mark.parametrize("target", ["kbk", "obsidian"])
def test_a_reload_in_the_game(lich, target):
    lich.trust = lich.level = merc.MAX_LEVEL
    sword = spawn_item(INFINITY, lich)
    run(lich, "reload %s" % target)
    said = text(lich)
    assert "%s" % target in said and "keeps" not in said and "rror" not in said, said
    assert lich.race is const.race_table["lich"] and type(lich.race).__name__ == "Lich"
    assert lich.guild.name == "necromancer" and hooks.exp_change_at_death(lich) == 0
    assert ("object sacrifice", INFINITY) in prog_triggers.PROGS.table
    assert not any("sac_prog_sword_infinity" in line for line in loading.report.missing["kbk progs"])
    sword.extract()


# --- the class and the race -------------------------------------------------------


def test_a_new_necromancer(new_player):
    d, type_in = new_player()
    for line in ("Kbknew", "y", "secret1"):
        type_in(line)
    races = type_in("secret1")
    assert "elf" in races and "lich" not in races
    assert "That is not a valid race." in type_in("lich")
    type_in("human")
    assert "necromancer" in type_in("m")
    type_in("necromancer")
    told = type_in("")  # KBK's necromancer is evil (const.c 649): not asked
    assert "Which alignment" not in told
    assert "You must be of evil alignment." in type_in("")
    for line in ("n", "none", "midgaard", "", ""):  # the ethos, the cabal, the hometown, the motd's two pages
        type_in(line)
    ch = d.character
    assert (
        ch.guild.name == "necromancer" and ch.level == 1 and ch.in_room.vnum == merc.ROOM_VNUM_SCHOOL
    )  # stock's start (hooks/creation.py)
    assert ch.alignment == -1000
    assert {"chill touch", "animate dead", "vampiric touch"} <= set(ch.learned)
    assert ch.title.strip() == "the %s" % ch.guild.titles[1][0]
    for spell, level in (
        ("chill touch", 3),
        ("plague", 25),
        ("vampiric touch", 35),
        ("animate dead", 45),
        ("fireball", 53),
    ):
        assert ch.guild.level_of(const.skill_table[spell]) == level
    ch.extract(True)


def test_a_lich_is_saved_and_loads(lich):
    lich.packs["kbk"].death_count = 3
    lich.save(force=True)
    with open(os.path.join(handler_pc.pfile_dir("Kbktest"), "player.json")) as fp:
        held = json.load(fp)
    assert held["race"] == "lich" and held["guild"] == "necromancer" and held["packs"] == {"kbk": {"death_count": 3}}


def test_a_lich_shrugs_off_poison_and_blindness(lich, monkeypatch):
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    for spell, told in (("poison", "You ignore the poison completely.\n"), ("blindness", "")):
        const.skill_table[spell].spell_fun(spell, 50, lich, lich, merc.TARGET_CHAR)
        assert lich.affected == [] and told in text(lich)


# --- the two spells ----------------------------------------------------------------


def test_vampiric_touch(ch, monkeypatch):
    guard = spawn_mob(CITYGUARD, ch.in_room)
    guard.hit = guard.max_hit = 30000
    pin_range(monkeypatch, lambda low, high: high)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: False)
    touch = const.skill_table["vampiric touch"].spell_fun
    touch("vampiric touch", 50, ch, guard, merc.TARGET_CHAR)
    assert (ch.hit, ch.mana) == (1000 + 2 * 300, 1000)
    assert "You strengthen your life force at" in text(ch) and guard.hit < 30000
    ch.race = const.race_table["lich"]
    touch("vampiric touch", 50, ch, guard, merc.TARGET_CHAR)
    assert (ch.hit, ch.mana) == (1600 + 300, 1300)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a: True)
    guard.imm_flags = ImmFlag.NEGATIVE
    touch("vampiric touch", 50, ch, guard, merc.TARGET_CHAR)
    assert (ch.hit, ch.mana) == (1900, 1300)
    fight.stop_fighting(ch, True)
    guard.extract(True)


def _corpse(ch, level=30, vnum=CITYGUARD):
    mob = spawn_mob(vnum, ch.in_room, level=level)
    sword = spawn_item(3022, mob)
    mob.gold = mob.silver = 0
    fight.make_corpse(mob)
    mob.extract(True)
    return corpse_in_room(ch.in_room), sword


def _animate(ch, name="corpse"):
    handler_magic.target_name = name
    const.skill_table["animate dead"].spell_fun("animate dead", ch.level, ch, None, merc.TARGET_NONE)
    return text(ch)


def test_animate_dead(ch, monkeypatch):
    corpse, sword = _corpse(ch)
    pin_range(monkeypatch, lambda low, high: low)
    assert "You call upon the powers of the dark to give life to the corpse of the cityguard.\n" in _animate(ch)
    zombie = next(mob for mob in instance.npcs.values() if mob.vnum == ZOMBIE)
    assert zombie.level == 27 and zombie.hit == zombie.max_hit == 27 + 27 * 20  # dice(27, 15) of ones
    assert zombie.short_descr == "the zombie of the cityguard"
    assert zombie.master == zombie.leader == ch.instance_id and zombie.affected_by & AffectFlag.CHARM
    assert sword.in_room is ch.in_room and corpse.instance_id not in instance.items
    # 12 hours until the next.
    assert [(af.type, af.duration) for af in ch.affected] == [("animate dead", 12)]
    assert ch.affected[0].packs["kbk"].affect_list_msg == "unable to attempt animating the dead"  # KBK necro.c
    assert _animate(ch) == "You have not yet regained your powers over the dead.\n"
    zombie.extract(True)
    sword.extract()


def test_what_cannot_be_animated(ch, monkeypatch):
    assert _animate(ch, "") == "Animate which corpse?\n"
    assert _animate(ch, "nothing") == "You can't animate that.\n"
    sword = spawn_item(3022, ch.in_room)
    assert _animate(ch, "sword") == "You can't animate that.\n"
    corpse, other = _corpse(ch)
    corpse.extra_flags |= flags.names(ExtraFlag)["corpse_no_animate"]
    assert _animate(ch) == "That corpse can not sustain further life beyond the grave.\n" and ch.affected == []
    corpse.extra_flags = ExtraFlag(0)
    pin_range(monkeypatch, lambda low, high: high)  # 100 is over 90
    assert _animate(ch).startswith("You fail and destroy the corpse of ") and corpse.instance_id not in instance.items
    sword.extract()
    other.extract()


@pytest.mark.parametrize("level, most", [(29, 2), (34, 3), (39, 4), (51, 5), (52, 6)])
def test_how_many_undead(ch, level, most):
    """necro.c 996: 6 for each zombie and 4 for the next, against 12, 18, 24,
    30 and, past the heroes, 35."""
    ch.level = level
    zombies = []
    while "You already control" not in _animate(ch, "nothing"):
        zombies.append(spawn_mob(ZOMBIE, ch.in_room))
        zombies[-1].master = ch.instance_id
    assert len(zombies) == most
    for zombie in zombies:
        zombie.master = None
        zombie.extract(True)


# --- experience and death ---------------------------------------------------------


@pytest.mark.parametrize(
    "levels, align, victims, want",
    [
        ((50, 50), 0, 0, 58),  # 88 * 2 / 3; mult 1
        ((50, 54), 0, 0, 110),
        ((50, 60), 0, 0, 170),  # 165 + 15 * 6
        ((50, 40), 0, 0, 0),
        ((50, 50), 500, -500, 78),  # a third more
        ((50, 50), 500, 500, -20),
        ((50, 50), -500, -500, 29),  # half
        ((50, 50), -500, 500, 78),
    ],
)
def test_the_experience_of_a_kill(ch, monkeypatch, levels, align, victims, want):
    """fight.c 4524-4680, the lowest roll."""
    pin_range(monkeypatch, lambda low, high: low)
    ch.level, ch.alignment = levels[0], align
    guard = spawn_mob(CITYGUARD, ch.in_room, level=levels[1])
    guard.alignment, guard.act = victims, flags.ActFlag.NPC
    assert hooks.exp_for_kill(ch, guard, 0, 0) == want
    guard.act |= flags.ActFlag.NOALIGN
    assert hooks.exp_for_kill(ch, guard, 0, 0) == hooks.exp_for_kill(ch, guard, 9, 9) >= 0
    guard.extract(True)


def test_the_experience_of_a_group(ch, monkeypatch):
    pin_range(monkeypatch, lambda low, high: low)
    ch.alignment = 0
    guard = spawn_mob(CITYGUARD, ch.in_room, level=50)
    others = [make_pc(name="Kbkgroup%s" % letter, level=50) for letter in "abc"]
    got = []
    for other in others:
        other.leader = ch.instance_id
        got.append(hooks.exp_for_kill(ch, guard, 0, 0))
    assert got == [58 * 5 // 3, 58 * 7 // 3, 58 // 2]
    pet = spawn_mob(ZOMBIE, ch.in_room, level=50)  # counts double: 250 levels in 6, for 4 players
    pet.leader = ch.instance_id
    mult = (50 / 300 * 4) ** 2
    assert hooks.exp_for_kill(ch, guard, 0, 0) == int(58 * mult) // 2
    for one in (*others, pet, guard):
        one.extract(True)


def test_a_death_takes_constitution_and_no_experience(ch):
    guard = spawn_mob(CITYGUARD, ch.in_room)
    ch.exp = 900000
    for death in range(1, 5):
        ch.packs["kbk"].ghost_timer = 0  # the short ghost of the last death is over
        ch.hit = 10
        ch.position = merc.POS_STANDING
        fight.damage(guard, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
        assert ch.exp == 900000
        assert ch.perm_stat[merc.STAT_CON] == (18 if death < 4 else 17)
    assert "With this death you feel your vitality draining away from you.\n" in text(ch)
    # A lich's zombie kills for the lich.
    lich = make_pc(name="Kbkmaster")
    lich.race = const.race_table["lich"]
    guard.master, guard.affected_by = lich.instance_id, guard.affected_by | AffectFlag.CHARM
    hooks.character_died(ch, guard)
    lich.extract(True)
    assert ch.perm_stat[merc.STAT_CON] == 16 and ch.packs["kbk"].death_count == 0
    guard.extract(True)


# --- the holy sword Infinity -------------------------------------------------------


@pytest.fixture
def infinity(ch):
    ch.alignment = 1000
    ch.perm_stat[merc.STAT_STR] = 25
    sword = spawn_item(INFINITY, ch)
    sword.level = 1
    yield sword
    if sword.instance_id in instance.items:
        sword.extract()


def test_infinity_is_worn(ch, infinity):
    run(ch, "wield infinity")
    assert infinity.equipped_to
    assert "as the memories of those who have fought evil for centuries surge through you!" in text(ch)


def test_infinity_rejects_the_impure(ch, infinity):
    ch.get(infinity)
    ch.in_room.put(infinity)
    ch.alignment = 0
    ch.hit = ch.max_hit = 20000
    ch.packs["kbk"].newbie = False  # KBK is_safe: a newbie is safe from its own harm
    run(ch, "get infinity")
    said = text(ch)
    assert "Sensing your impurity, a holy sword named 'Infinity' rejects you!" in said and "heavenly wrath" in said
    assert ch.hit < 20000 and infinity.in_room is ch.in_room


def test_infinity_is_not_sacrificed(ch, infinity):
    ch.get(infinity)
    ch.in_room.put(infinity)
    ch.hit = ch.max_hit = 20000
    ch.packs["kbk"].newbie = False  # KBK is_safe: a newbie is safe from its own harm
    run(ch, "sacrifice infinity")
    assert "YOU DARE?!?!?!" in text(ch)
    assert ch.hit < 20000 and infinity.in_room is ch.in_room


def test_infinity_saves_its_bearer_once(ch, infinity):
    run(ch, "wield infinity")
    other = make_pc(name="Kbkother")
    guard = spawn_mob(CITYGUARD, ch.in_room)
    ch.max_hit, ch.exp = 900, 900000
    fight.damage(guard, ch, 30000, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
    assert ch.in_room.vnum == merc.ROOM_VNUM_TEMPLE and ch.hit == 300 and ch.position == merc.POS_STANDING
    # KBK's act does not reach a character that is dead, so only the room reads it.
    assert "Kbktest vanishes in a blinding flash of light, leaving only the ashes of" in text(other)
    other.extract(True)
    assert infinity.instance_id not in instance.items and corpse_in_room(_room(merc.ROOM_VNUM_SCHOOL)) is None
    guard.extract(True)


def test_infinity_hears_its_word(ch, infinity):
    run(ch, "say Take me to the home of my ancestors!")
    assert ch.in_room.vnum == merc.ROOM_VNUM_SCHOOL  # it is not worn
    run(ch, "wield infinity")
    run(ch, "say take me to the home of my ancestors!")
    assert ch.in_room.vnum == 110 and (ch.hit, ch.mana) == (500, 100) and ch.wait > 0


def test_infinitys_progs_are_all_there(booted_world):
    assert {trigger for trigger, vnum in prog_triggers.PROGS.table if vnum == INFINITY} == {
        "object wear",
        "object remove",
        "object get",
        "object sacrifice",
        "object death",
        "object speech",
        "object fight",
        "object pulse",
        "object entry",
    }
