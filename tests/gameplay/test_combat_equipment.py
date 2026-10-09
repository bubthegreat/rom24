"""Task 21: combat/equipment follow-ups found during Task 20.

Each test reproduces one stock-parity bug and pins it against the C
reference: fight.c disarm/make_corpse, handler.c apply_ac, act_wiz.c
do_mstat/do_clone/recursive_clone, act_obj.c do_steal, magic.c
spell_heat_metal, and the pfile load path in this port's handler_pc.Pc.

Equipment model (Task 20): a worn item lives in ``ch.inventory`` exactly
once; a slot in ``ch.equipped`` holding its id marks it worn.
``item.equipped_to`` reads the slot back from the character. Unequipping
only clears the slot.
"""
import logging
import random

import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import (
    fight,
    handler_magic,
    handler_pc,
    instance,
    merc,
    settings,
)

SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
SHIELD = merc.OBJ_VNUM_SCHOOL_SHIELD
STONE = 5230  # thalos "a pale blue stone": equips to float only, never worn here
FIDO = 3062


@pytest.fixture
def player_dir(tmp_path, monkeypatch):
    """Save/quit tests write pfiles to tmp_path, never src/data/players."""
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    return tmp_path


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


# --- 1. fight.disarm: no duplication, NODROP/INVENTORY kept with the victim ------


@pytest.mark.parametrize("no_drop, expect_in_room", [(False, True), (True, False)])
def test_disarm_moves_the_weapon_exactly_once(booted_world, discord, no_drop, expect_in_room):
    attacker = make_pc(name="Disarmer", room_vnum=3001, level=20)
    victim = make_pc(name="Disarmvictim", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, victim)
    victim.equip(sword, to_loc="main_hand")
    sword.flags.no_drop = no_drop
    try:
        fight.disarm(attacker, victim)

        in_victim = sword.instance_id in victim.inventory
        in_room = sword.instance_id in victim.in_room.items
        in_attacker = sword.instance_id in attacker.inventory
        assert sum([in_victim, in_room, in_attacker]) == 1
        assert victim.equipped["main_hand"] is None
        assert in_room == expect_in_room
        assert in_victim == (not expect_in_room)
        assert discord.drain() == []
    finally:
        _gone(attacker)
        _gone(victim)
        if sword.instance_id in instance.items:
            instance.items[sword.instance_id].extract()


# --- 2. Items.apply_ac: 3x body, no raise on an unequipped item ------------------


def test_armor_worn_on_the_body_applies_3x_ac(booted_world, discord):
    pc = make_pc(name="Acwearer", room_vnum=3001, level=20)
    vest = spawn_item(VEST, pc)
    before = pc.armor[0]
    try:
        run(pc, "wear vest")

        assert pc.armor[0] == before - 3 * vest.value[0]
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_apply_ac_does_not_raise_when_unequipped(booted_world, discord):
    """Controller ruling (Task 23 extra item): stock handler.c apply_ac
    returns 0 for any wear location outside its explicit armor-slot cases
    (light, fingers, wield, float), and an unworn item resolves to none of
    them (equipped_to is None), so it must also return 0 - not 1x value."""
    pc = make_pc(name="Acunequipped", room_vnum=3001, level=20)
    vest = spawn_item(VEST, pc)
    try:
        assert vest.apply_ac(0) == 0
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- 3. do_mstat Killed: shows the template's count, not the dead instance's ----


def test_mstat_killed_shows_the_template_count(booted_world, discord):
    imm = make_pc(name="Mstatkiller", room_vnum=3001, level=merc.MAX_LEVEL)
    mob = spawn_mob(FIDO, imm.in_room, level=5)
    try:
        instance.npc_templates[FIDO].killed += 1

        out = run(imm, "mstat %s" % mob.name.split()[0])

        assert "Killed: %d" % instance.npc_templates[FIDO].killed in out
        assert discord.drain() == []
    finally:
        instance.npc_templates[FIDO].killed -= 1
        _gone(mob)
        _gone(imm)


# --- 4. fight.make_corpse: silent strip, float means the FLOAT slot, not the flag -


def test_make_corpse_does_not_message_a_no_remove_item(booted_world, discord):
    victim = make_pc(name="Corpsenoremove", room_vnum=3005, level=20)
    room = victim.in_room
    sword = spawn_item(SWORD, victim)
    sword.flags.no_remove = True
    victim.equip(sword, to_loc="main_hand")
    try:
        fight.make_corpse(victim)

        assert "You can't remove" not in "".join(victim.captured)
        corpse = instance.items[room.items[0]]
        assert sword.instance_id in corpse.inventory
        assert discord.drain() == []
    finally:
        _gone(victim)
        if room.items:
            newest = instance.items[room.items[0]]
            if newest.item_type in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
                newest.extract()


def test_make_corpse_floating_means_worn_in_the_float_slot(booted_world, discord):
    """A stone that merely equips to float, but is only carried, must go in
    the corpse like any other carried item, not fall to the floor."""
    victim = make_pc(name="Corpsefloat", room_vnum=3001, level=20)
    room = victim.in_room
    stone = spawn_item(STONE, victim)
    try:
        fight.make_corpse(victim)

        assert "falls to the floor" not in "".join(victim.captured)
        corpse = instance.items[room.items[0]]
        assert stone.instance_id in corpse.inventory
        assert stone.instance_id not in room.items
        assert discord.drain() == []
    finally:
        _gone(victim)
        if room.items:
            newest = instance.items[room.items[0]]
            if newest.item_type in (merc.ITEM_CORPSE_NPC, merc.ITEM_CORPSE_PC):
                newest.extract()


# --- 5. do_clone: put() args in the right order, cloned gear re-equipped --------


def test_do_clone_recreates_and_re_equips_gear(booted_world, discord):
    imm = make_pc(name="Clonegod", room_vnum=3001, level=merc.MAX_LEVEL)
    mob = spawn_mob(FIDO, imm.in_room, level=5)
    sword = spawn_item(SWORD, mob)
    mob.equip(sword, to_loc="main_hand")
    before = set(imm.in_room.people)
    try:
        run(imm, "clone fido")

        new_ids = set(imm.in_room.people) - before
        assert len(new_ids) == 1
        clone = instance.characters[new_ids.pop()]
        try:
            cloned_sword_id = clone.equipped["main_hand"]
            assert cloned_sword_id is not None
            assert cloned_sword_id != sword.instance_id
            assert cloned_sword_id in clone.inventory
            assert instance.items[cloned_sword_id].environment is clone
        finally:
            _gone(clone)
        assert discord.drain() == []
    finally:
        _gone(mob)
        _gone(imm)


# --- 6. Pc.load: load each item once, not twice -----------------------------------


def test_pc_load_loads_each_item_once(booted_world, player_dir, discord, caplog):
    pc = make_pc(name="Loadonce", room_vnum=3001, level=20)
    sword = spawn_item(SWORD, pc)
    run(pc, "wield sword")
    pc.save(force=True)
    pc.extract(True)

    with caplog.at_level(logging.WARNING, logger="rom24.handler_item"):
        loaded = handler_pc.Pc.load("Loadonce")
    try:
        assert "already loaded" not in caplog.text
        assert loaded.inventory == [sword.instance_id]
        assert loaded.equipped["main_hand"] == sword.instance_id
        assert discord.drain() == []
    finally:
        _room(3001).put(loaded)
        loaded.extract(True)


# --- 7. do_steal: move the item (obj_from_char + obj_to_char), don't crash -------


def test_successful_steal_moves_the_item_to_the_thief(booted_world, discord, monkeypatch):
    victim = make_pc(name="Stealvictim", room_vnum=3001, level=20)
    item = spawn_item(SWORD, victim)
    # An NPC thief skips every PC-only failure check (level gap, skill roll,
    # clan membership) in do_steal, so a pinned roll still exercises the
    # success path deterministically without reaching into skill tables.
    thief = spawn_mob(FIDO, victim.in_room, level=20)
    thief.captured = []
    thief.send = lambda text: thief.captured.append(text)
    monkeypatch.setattr(random, "randint", lambda a, b: a)
    try:
        run(thief, "steal sword stealvictim")

        assert item.instance_id in thief.inventory
        assert item.instance_id not in victim.inventory
        assert item.environment is thief
        assert discord.drain() == []
    finally:
        _gone(thief)
        _gone(victim)
        if item.instance_id in instance.items:
            instance.items[item.instance_id].extract()


# --- 8. spell_heat_metal: iterate carried objects, no None in the item list ------


def test_heat_metal_does_not_crash_on_an_empty_equipment_slot(booted_world, discord, monkeypatch):
    caster = make_pc(name="Heatcaster", room_vnum=3001, level=30)
    caster.learned["heat metal"] = 100
    caster.mana = 100
    # An NPC victim, not a PC: the spell's offensive-target check (is_safe_spell)
    # requires clan membership between two PCs, which is irrelevant to this bug.
    victim = spawn_mob(FIDO, caster.in_room, level=20)
    sword = spawn_item(SWORD, victim)
    victim.equip(sword, to_loc="main_hand")
    # Every other equipment slot is left empty (None in ch.equipped), which
    # is exactly what crashed instance.items[None] before the fix. Force the
    # victim to fail every save so the vulnerable loop actually runs.
    assert any(v is None for v in victim.equipped.values())
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    try:
        run(caster, "cast 'heat metal' fido")

        assert discord.drain() == []
    finally:
        _gone(caster)
        _gone(victim)


# --- 9. Task 17: check_parry / check_shield_block audited against fight.c -------


def test_check_shield_block_uses_the_victims_shield_not_the_attackers(
    booted_world, discord, monkeypatch
):
    """fight.c check_shield_block: get_eq_char(victim, WEAR_SHIELD). The
    port read ch (the attacker)'s shield instead."""
    attacker = spawn_mob(FIDO, _room(3001), level=20)
    victim = spawn_mob(FIDO, _room(3001), level=20)
    shield = spawn_item(SHIELD, attacker)
    attacker.equip(shield, to_loc="off_hand")
    monkeypatch.setattr(fight.random, "randint", lambda a, b: 1)
    try:
        assert fight.check_shield_block(attacker, victim) is False
        assert discord.drain() == []
    finally:
        _gone(attacker)
        _gone(victim)


def test_check_shield_block_blocks_when_the_victim_has_a_shield(
    booted_world, discord, monkeypatch
):
    attacker = spawn_mob(FIDO, _room(3001), level=20)
    victim = spawn_mob(FIDO, _room(3001), level=20)
    shield = spawn_item(SHIELD, victim)
    victim.equip(shield, to_loc="off_hand")
    monkeypatch.setattr(fight.random, "randint", lambda a, b: 1)
    try:
        assert fight.check_shield_block(attacker, victim) is True
        assert discord.drain() == []
    finally:
        _gone(attacker)
        _gone(victim)


def test_check_parry_requires_an_awake_victim(booted_world, discord, monkeypatch):
    """fight.c check_parry: `if (!IS_AWAKE(victim)) return FALSE;`. The port
    had this inverted, so an awake victim could never parry and a sleeping
    one always could."""
    attacker = spawn_mob(FIDO, _room(3001), level=1)
    victim = spawn_mob(FIDO, _room(3001), level=50)
    sword = spawn_item(SWORD, victim)
    victim.equip(sword, to_loc="main_hand")
    victim.position = merc.POS_SLEEPING
    monkeypatch.setattr(fight.random, "randint", lambda a, b: 1)
    try:
        assert fight.check_parry(attacker, victim) is False
        assert discord.drain() == []
    finally:
        _gone(attacker)
        _gone(victim)


def test_check_parry_allows_an_awake_victim_to_parry(booted_world, discord, monkeypatch):
    attacker = spawn_mob(FIDO, _room(3001), level=1)
    victim = spawn_mob(FIDO, _room(3001), level=50)
    sword = spawn_item(SWORD, victim)
    victim.equip(sword, to_loc="main_hand")
    monkeypatch.setattr(fight.random, "randint", lambda a, b: 1)
    try:
        assert fight.check_parry(attacker, victim) is True
        assert discord.drain() == []
    finally:
        _gone(attacker)
        _gone(victim)


def test_check_parry_checks_the_victims_weapon_not_the_attackers(
    booted_world, discord, monkeypatch
):
    """fight.c check_parry: get_eq_char(victim, WEAR_WIELD). The port read
    ch (the attacker)'s weapon instead."""
    attacker = spawn_mob(FIDO, _room(3001), level=1)
    sword = spawn_item(SWORD, attacker)
    attacker.equip(sword, to_loc="main_hand")
    victim = make_pc(name="Parryvictim", room_vnum=3001, level=50)
    monkeypatch.setattr(fight.random, "randint", lambda a, b: 1)
    try:
        assert fight.check_parry(attacker, victim) is False
        assert discord.drain() == []
    finally:
        _gone(attacker)
        _gone(victim)
