"""Two-handed weapons and shields match stock ROM 2.4b6.

Stock has one wield slot (WEAR_WIELD, the port's ``main_hand``) and one
shield slot (WEAR_SHIELD, the port's ``off_hand``). A two-handed weapon is
worn in the wield slot only. The two-hand rule is a check in act_obj.c
wear_obj, and nowhere else:

- a character below SIZE_LARGE wielding a two-hander can't wear a shield
  (no IS_NPC test on this side);
- a PC below SIZE_LARGE wearing a shield can't wield a two-hander.

handler.c equip_char (E resets) never checks it, so a reset mob can wear
both. Stock references: act_obj.c wear_obj; handler.c equip_char,
get_eq_char, reset_char; act_wiz.c do_clone, recursive_clone; db.c
reset_area.
"""
import json
import logging
from types import SimpleNamespace

import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import db, handler_pc, instance, merc, settings
from rom24.flags import WeaponFlag

CLAYMORE = 630  # two-handed; damroll +5, hitroll -2; weight 160
SHIELD = merc.OBJ_VNUM_SCHOOL_SHIELD
FIDO = 3062
ROOM = 3001


@pytest.fixture
def player_dir(tmp_path, monkeypatch):
    """Save tests write pfiles to tmp_path, never src/data/players."""
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))
    return tmp_path


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


def _worn(ch):
    return {slot: item_id for slot, item_id in ch.equipped.items() if item_id}


def _worn_vnums(ch):
    return {slot: instance.items[i].vnum for slot, i in _worn(ch).items()}


def _gear(ch, tag):
    """A claymore and a shield in ch's inventory, with unique keywords."""
    claymore = spawn_item(CLAYMORE, ch)
    claymore.name = "%sblade claymore" % tag
    shield = spawn_item(SHIELD, ch)
    shield.name = "%sguard shield" % tag
    assert claymore.weapon_flags & WeaponFlag.TWO_HANDED
    return claymore, shield


# --- E reset: equip_char never checks the two-hand rule ---------------------------


def _unused_mob_vnum():
    """A plain mob below SIZE_LARGE (wear_obj's size rule would bite) with no
    live instance."""
    return next(
        vnum for vnum, tpl in instance.npc_templates.items()
        if not instance.instances_by_npc.get(vnum) and not tpl.pShop
        and tpl.size < merc.SIZE_LARGE
    )


def _reset(command, arg1, arg2=0, arg3=0, arg4=0):
    return SimpleNamespace(command=command, arg1=arg1, arg2=arg2, arg3=arg3, arg4=arg4)


def test_e_reset_puts_a_two_hander_and_a_shield_on_a_mob(booted_world, discord, caplog):
    mob_vnum = _unused_mob_vnum()
    area = SimpleNamespace(
        reset_list=[
            _reset("M", mob_vnum, 1, ROOM, 1),
            _reset("E", CLAYMORE, -1, merc.WEAR_WIELD),
            _reset("E", SHIELD, -1, merc.WEAR_SHIELD),
        ],
        player_count=0,
    )
    try:
        with caplog.at_level(logging.WARNING, logger="rom24.db"):
            db.reset_area(area)

        [mob] = [instance.npcs[i] for i in instance.instances_by_npc[mob_vnum]]
        assert _worn_vnums(mob) == {"main_hand": CLAYMORE, "off_hand": SHIELD}
        assert sorted(mob.inventory) == sorted(_worn(mob).values())
        assert "already equipped" not in caplog.text
        assert discord.drain() == []
    finally:
        for i in list(instance.instances_by_npc.get(mob_vnum, [])):
            _gone(instance.npcs[i])


# --- wear_obj: the PC size rule, with stock's messages -----------------------------


def test_medium_pc_wielding_a_two_hander_cannot_wear_a_shield(booted_world, discord):
    pc = make_pc(name="Twohmedwield", room_vnum=ROOM, level=20)
    pc.size = merc.SIZE_MEDIUM
    claymore, shield = _gear(pc, "twohmw")
    try:
        out = run(pc, "wield twohmwblade")
        assert "You wield" in out
        assert _worn(pc) == {"main_hand": claymore.instance_id}

        out = run(pc, "wear twohmwguard")

        assert "Your hands are tied up with your weapon!" in out
        assert _worn(pc) == {"main_hand": claymore.instance_id}
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_medium_pc_wearing_a_shield_cannot_wield_a_two_hander(booted_world, discord):
    pc = make_pc(name="Twohmedshield", room_vnum=ROOM, level=20)
    pc.size = merc.SIZE_MEDIUM
    claymore, shield = _gear(pc, "twohms")
    try:
        run(pc, "wear twohmsguard")
        assert _worn(pc) == {"off_hand": shield.instance_id}

        out = run(pc, "wield twohmsblade")

        assert "You need two hands free for that weapon." in out
        assert _worn(pc) == {"off_hand": shield.instance_id}
        assert discord.drain() == []
    finally:
        _gone(pc)


@pytest.mark.parametrize("first", ["blade", "guard"])
def test_large_pc_wields_a_two_hander_and_wears_a_shield(booted_world, discord, first):
    pc = make_pc(name="Twohlarge" + first, room_vnum=ROOM, level=20)
    pc.size = merc.SIZE_LARGE
    claymore, shield = _gear(pc, "twohl" + first)
    second = "guard" if first == "blade" else "blade"
    try:
        run(pc, "wear twohl%s%s" % (first, first))
        run(pc, "wear twohl%s%s" % (first, second))

        assert _worn(pc) == {
            "main_hand": claymore.instance_id,
            "off_hand": shield.instance_id,
        }
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_medium_npc_wielding_a_two_hander_cannot_wear_a_shield(booted_world, discord):
    """wear_obj's shield side has no IS_NPC test (its wield side does).

    Level 25, not FIDO's usual 5: wear_obj's level gate (Task 17) has no
    IS_NPC exception either, and the claymore requires level 19."""
    mob = spawn_mob(FIDO, _room(ROOM), level=25)
    mob.size = merc.SIZE_MEDIUM
    claymore, shield = _gear(mob, "twohnpcw")
    try:
        mob.interpret("wield twohnpcwblade")
        assert _worn(mob) == {"main_hand": claymore.instance_id}

        mob.interpret("wear twohnpcwguard")

        assert _worn(mob) == {"main_hand": claymore.instance_id}
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_medium_npc_wearing_a_shield_can_wield_a_two_hander(booted_world, discord):
    # Level 25: the claymore requires level 19, and wear_obj's level gate
    # (Task 17) applies to NPCs too.
    mob = spawn_mob(FIDO, _room(ROOM), level=25)
    mob.size = merc.SIZE_MEDIUM
    claymore, shield = _gear(mob, "twohnpcs")
    try:
        mob.interpret("wear twohnpcsguard")
        mob.interpret("wield twohnpcsblade")

        assert _worn(mob) == {
            "main_hand": claymore.instance_id,
            "off_hand": shield.instance_id,
        }
        assert discord.drain() == []
    finally:
        _gone(mob)


def test_equipment_and_look_list_a_two_hander_once_beside_a_shield(booted_world, discord):
    """act_info.c do_equipment / show_char_to_char_1 list get_eq_char per slot."""
    # "twohshow" also prefixes the viewer's own name. Stock get_char_room
    # takes the newest match, so the viewer arrives first.
    viewer = make_pc(name="Twohshowviewer", room_vnum=ROOM, level=20)
    pc = make_pc(name="Twohshow", room_vnum=ROOM, level=20)
    pc.size = merc.SIZE_LARGE
    claymore, shield = _gear(pc, "twohs")
    try:
        run(pc, "wield twohsblade")
        run(pc, "wear twohsguard")

        for out in (run(pc, "equipment"), run(viewer, "look twohshow")):
            assert out.count(claymore.short_descr) == 1
            assert out.count(shield.short_descr) == 1
            assert "<wielded>" in out
            assert "<worn as shield>" in out
        assert discord.drain() == []
    finally:
        _gone(viewer)
        _gone(pc)


# --- reset_char: one wear location per object, counted once ------------------------


def test_login_reset_counts_a_two_hander_once(booted_world, discord):
    pc = make_pc(name="Twohreset", room_vnum=ROOM, level=20)
    pc.size = merc.SIZE_LARGE
    claymore, shield = _gear(pc, "twohr")
    try:
        run(pc, "wield twohrblade")
        assert (pc.hitroll, pc.damroll) == (-2, 5)

        pc.reset()  # nanny runs this at every login

        assert (pc.hitroll, pc.damroll) == (-2, 5)
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- do_clone: each object keeps its one wear location -----------------------------


def test_clone_of_a_mob_with_a_two_hander_wields_one_copy(booted_world, discord):
    imm = make_pc(name="Twohclonegod", room_vnum=ROOM, level=merc.MAX_LEVEL)
    mob = spawn_mob(FIDO, imm.in_room, level=5)
    mob.name = "twohclonee"
    claymore = spawn_item(CLAYMORE, mob)
    mob.raw_equip(claymore, "main_hand")  # as an E reset does
    before = set(imm.in_room.people)
    try:
        run(imm, "clone twohclonee")

        [clone_id] = set(imm.in_room.people) - before
        clone = instance.characters[clone_id]
        try:
            assert _worn_vnums(mob) == {"main_hand": CLAYMORE}
            assert _worn_vnums(clone) == _worn_vnums(mob)
            assert clone.inventory == [clone.equipped["main_hand"]]
        finally:
            _gone(clone)
        assert discord.drain() == []
    finally:
        _gone(mob)
        _gone(imm)


# --- pfile load: an old two-hander in both slots keeps only the wield slot ----------


def test_old_pfile_with_a_two_hander_in_both_slots_loads_wielded_once(
    booted_world, player_dir, discord
):
    pc = make_pc(name="Twohpfile", room_vnum=ROOM, level=20)
    pc.size = merc.SIZE_LARGE
    claymore = spawn_item(CLAYMORE, pc)
    claymore.name = "twohpblade claymore"
    run(pc, "wield twohpblade")
    pc.save(force=True)
    pc.extract(True)
    pfile = player_dir / "t" / "Twohpfile" / "player.json"
    with open(pfile) as fp:
        raw = json.load(fp)
    # What the old raw_equip saved: the two-hander's id in the shield slot too.
    slots = raw["__class__/rom24.handler_pc.Pc"]["slots"]
    pairs = slots["__class__/rom24.equipment.Equipped"]["equipped"]["__type__/OrderedDict"]
    for pair in pairs:
        if pair[0] in ("main_hand", "off_hand"):
            pair[1] = claymore.instance_id
    with open(pfile, "w") as fp:
        json.dump(raw, fp)

    loaded = handler_pc.Pc.load("Twohpfile")
    try:
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert _worn(loaded) == {"main_hand": claymore.instance_id}
        assert loaded.inventory == [claymore.instance_id]
        loaded.reset()  # nanny's login reset
        assert (loaded.hitroll, loaded.damroll) == (-2, 5)
        assert discord.drain() == []
    finally:
        _gone(loaded)


# --- do_remove: unequipping the two-hander leaves the shield untouched -------


def test_removing_a_two_hander_keeps_a_large_pcs_shield_worn_once(booted_world, discord):
    """A two-hander occupies only main_hand (Task 4). Removing it must not
    touch off_hand: the shield stays worn, with its AC and affects applied
    exactly once (not doubled, not dropped)."""
    pc = make_pc(name="Twohremove", room_vnum=ROOM, level=20)
    pc.size = merc.SIZE_LARGE
    claymore, shield = _gear(pc, "twohrm")
    baseline_armor = list(pc.armor)
    try:
        run(pc, "wield twohrmblade")
        run(pc, "wear twohrmguard")
        shield_delta = [shield.apply_ac(i) for i in range(4)]
        assert any(shield_delta)  # the shield actually grants AC
        assert _worn(pc) == {
            "main_hand": claymore.instance_id,
            "off_hand": shield.instance_id,
        }

        out = run(pc, "remove twohrmblade")

        assert "stop using" in out
        assert _worn(pc) == {"off_hand": shield.instance_id}
        assert claymore.instance_id in pc.inventory
        # The shield's AC is still applied exactly once: unwielding the
        # claymore (which carries no AC of its own) must not change it.
        assert pc.armor == [baseline_armor[i] - shield_delta[i] for i in range(4)]
        assert discord.drain() == []
    finally:
        _gone(pc)
