"""Wave 1 final-review fixes: cross-task gaps found by the whole-branch review.

Each test pins one finding from the final review brief against stock ROM
2.4b6.

Stock references: handler.c affect_remove_obj / affect_to_obj; save.c
fwrite_char (never writes ch->on); update.c hit_gain / mana_gain / move_gain;
act_info.c show_char_to_char_0; effects.c fire_effect (acts to
obj->in_room->people, the room's first occupant); magic.c
spell_enchant_weapon / spell_enchant_armor (disenchant clears extra_flags
only; ITEM_TAKE and ITEM_NO_SAC are wear flags).
"""
import json
import logging
import os
from types import SimpleNamespace

import pytest

from helpers import _room, make_pc, pin_range, run, spawn_item, spawn_mob
from rom24 import const, db, effects, handler_pc, instance, merc, settings, update
from rom24.flags import ExtraFlag, FurnitureFlag, WearFlag

SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST
SCROLL = 1362  # an old scroll: level 0, not burn-proof


# --- C1: an expiring affect on a worn item --------------------------------------


def test_expiring_affect_on_a_worn_item_leaves_item_and_wearer(
    booted_world, monkeypatch, discord
):
    """Stock affect_remove_obj takes a worn object's affect off its carrier.

    The port indexed instance.characters with the wearer object itself, so
    item_update raised KeyError every tick for a blessed, wielded weapon.
    """
    pc = make_pc(name="Finalblesser", level=30, room_vnum=3001)
    sword = spawn_item(SWORD, pc)
    const.skill_table["bless"].spell_fun("bless", 30, pc, sword, merc.TARGET_ITEM)
    assert sword.extra_flags & ExtraFlag.BLESS
    saves = pc.saving_throw
    run(pc, "wield sword")
    assert sword.equipped_to == "main_hand"
    assert pc.saving_throw == saves - 1  # equip_char applies the bless affect
    for paf in sword.affected:
        paf.duration = 0
    monkeypatch.setattr(instance, "items", {sword.instance_id: sword})
    start = len(pc.captured)

    update.item_update()

    assert discord.drain() == []
    assert sword.affected == []
    assert not sword.extra_flags & ExtraFlag.BLESS
    assert pc.saving_throw == saves  # the wearer's modifier is gone too
    assert "holy aura fades" in "".join(pc.captured[start:])


# --- C2: ch.on is never carried across a save ------------------------------------


def _chair(room, name):
    chair = spawn_item(3011, room)  # bread's template, reshaped into furniture
    chair.item_type = merc.ITEM_FURNITURE
    chair.name = chair.short_descr = name
    chair.value = [2, 0, FurnitureFlag.SIT_ON | FurnitureFlag.SLEEP_ON, 100, 100]
    chair.wear_flags &= ~WearFlag.TAKE
    return chair


def _pfile(name):
    return os.path.join(settings.PLAYER_DIR, name[0].lower(), name, "player.json")


def _login(name, room):
    loaded = handler_pc.Pc.load(name)
    loaded.captured = []
    loaded.send = lambda text: loaded.captured.append(text)
    room.put(loaded)
    return loaded


def test_a_player_saved_on_furniture_loads_on_nothing(booted_world, discord):
    """Stock never saves ch->on. A stale furniture id broke look and hit_gain."""
    room = _room(3001)
    chair = _chair(room, "finalchair")
    pc = make_pc(name="Finalsitter", level=20, room_vnum=3001)
    run(pc, "sit finalchair")
    assert pc.on == chair.instance_id
    pc.save(force=True)
    chair.extract()  # the furniture does not survive the reboot
    pc.extract(True)

    loaded = _login("Finalsitter", room)
    other = make_pc(name="Finallooker", level=20, room_vnum=3001)
    try:
        assert loaded.on is None
        out = run(other, "look")
        update.hit_gain(loaded)
        update.mana_gain(loaded)
        update.move_gain(loaded)
        assert discord.drain() == []
        assert "Finalsitter is sitting here." in out
    finally:
        loaded.extract(True)
        other.extract(True)


def test_an_old_pfile_with_inlined_furniture_loads_without_a_ghost(booted_world, discord):
    """Before ch.on held an id, a save inlined the whole furniture object.

    Decoding that JSON builds an Items instance and registers it. Loading must
    leave on None and take the ghost back out of the instance registries.
    """
    room = _room(3001)
    chair = _chair(room, "finalghostchair")
    pc = make_pc(name="Finalghost", level=20, room_vnum=3001)
    run(pc, "sit finalghostchair")
    pc.save(force=True)
    with open(_pfile("Finalghost")) as fp:
        raw = json.load(fp)
    raw["__class__/rom24.handler_pc.Pc"]["on"] = json.loads(
        json.dumps(chair, default=instance.to_json)
    )
    with open(_pfile("Finalghost"), "w") as fp:
        json.dump(raw, fp)
    ghost_id, ghost_vnum = chair.instance_id, chair.vnum
    chair.extract()
    pc.extract(True)

    loaded = _login("Finalghost", room)
    try:
        assert loaded.on is None
        assert ghost_id not in instance.items
        assert ghost_id not in instance.global_instances
        assert ghost_id not in instance.instances_by_item.get(ghost_vnum, [])
        assert discord.drain() == []
    finally:
        loaded.extract(True)


def test_a_missing_furniture_id_reads_as_no_furniture(booted_world, discord):
    """Defense in depth: every ch.on reader treats a missing id as no furniture."""
    sitter = make_pc(name="Finalstale", level=20, room_vnum=3001)
    looker = make_pc(name="Finalstalelook", level=20, room_vnum=3001)
    sitter.position = merc.POS_SITTING
    sitter.on = max(instance.global_instances) + 1000  # no such item
    try:
        out = run(looker, "look")
        update.hit_gain(sitter)
        update.mana_gain(sitter)
        update.move_gain(sitter)
        sit_out = run(sitter, "sit")
        sleep_out = run(sitter, "sleep")
        assert discord.drain() == []
        assert "Finalstale is sitting here." in out
        assert "You are already sitting down." in sit_out
        assert "You go to sleep." in sleep_out
    finally:
        sitter.extract(True)
        looker.extract(True)


# --- I1: elemental effects on floor items in an occupied room ---------------------


def _burn_everything(monkeypatch):
    # randint(0, 4) never rolls the 0 that spares an item, and the
    # randint(1, 100) chance roll always lands under the chance.
    pin_range(monkeypatch, lambda a, b: max(a, 1))


def test_fire_on_a_floor_scroll_burns_it_in_an_occupied_room(
    booted_world, monkeypatch, discord
):
    """Stock acts to obj->in_room->people; the port passed the id tuple as ch."""
    pc = make_pc(name="Finalwatcher", level=30, room_vnum=3001)
    scroll = spawn_item(SCROLL, pc.in_room)
    _burn_everything(monkeypatch)
    start = len(pc.captured)
    try:
        effects.fire_effect(pc.in_room, 50, 200, merc.TARGET_ROOM)

        assert discord.drain() == []
        assert scroll.instance_id not in instance.items
        assert "crackles and burns!" in "".join(pc.captured[start:])
    finally:
        pc.extract(True)


def test_dragon_fire_breath_over_a_floor_scroll_damages_the_player(
    booted_world, monkeypatch, discord
):
    room = _room(3001)
    dragon = spawn_mob(3068, room, level=60)
    dragon.position = merc.POS_FIGHTING
    dragon.hit = 500
    pc = make_pc(name="Finalbreathed", level=30, room_vnum=3001)
    pc.position = merc.POS_FIGHTING
    pc.hit = pc.max_hit = 300
    pc.fighting = dragon
    scroll = spawn_item(SCROLL, room)
    _burn_everything(monkeypatch)
    try:
        const.skill_table["fire breath"].spell_fun(
            "fire breath", dragon.level, dragon, pc, merc.TARGET_CHAR
        )

        assert discord.drain() == []
        assert pc.hit < 300
        assert scroll.instance_id not in instance.items
    finally:
        pc.extract(True)
        if dragon.instance_id in instance.characters:
            dragon.extract(True)


# --- I2: a disenchanted item keeps its wear flags ----------------------------------


@pytest.mark.parametrize("spell, vnum", [("enchant weapon", SWORD), ("enchant armor", VEST)])
def test_disenchant_clears_extra_flags_but_keeps_take_and_no_sac(
    booted_world, monkeypatch, discord, spell, vnum
):
    """Stock clears obj->extra_flags; the port's take/no_sac are stock wear flags."""
    keyword = "finaldis%d" % vnum
    pc = make_pc(name="Finaldis%d" % vnum, level=10, room_vnum=3001)
    item = spawn_item(vnum, pc)
    item.name = keyword
    item.enchanted = True  # judge the roll by the item's own, empty affects
    item.affected = []
    item.extra_flags |= ExtraFlag.GLOW
    item.extra_flags |= ExtraFlag.NO_DROP
    item.wear_flags |= WearFlag.NO_SAC
    assert item.wear_flags & WearFlag.TAKE
    with monkeypatch.context() as pinned:
        pin_range(pinned, lambda a, b: 4)  # the disenchant band at level 1
        const.skill_table[spell].spell_fun(spell, 1, pc, item, merc.TARGET_ITEM)

    assert "glows brightly, then fades" in "".join(pc.captured)
    assert not item.extra_flags & ExtraFlag.GLOW and not item.extra_flags & ExtraFlag.NO_DROP  # extra flags cleared
    assert item.wear_flags & WearFlag.TAKE and item.wear_flags & WearFlag.NO_SAC  # wear flags kept
    try:
        run(pc, "drop " + keyword)
        assert item.instance_id in pc.in_room.items
        run(pc, "get " + keyword)
        assert item.instance_id in pc.inventory
        assert discord.drain() == []
    finally:
        pc.extract(True)
        if item.instance_id in instance.items:
            item.extract()


# --- I3: a stale equipment/ copy of a carried item -----------------------------------


def test_a_stale_equipment_copy_never_shadows_the_carried_item(booted_world, discord):
    """The old drop-a-worn-item bug left players/<x>/<Name>/equipment/<id> copies.

    Items.load took the first os.walk match, so the stale equipment/ copy
    (lying in a room) could win over inventory/ and put the item in the room
    as well as on the player.
    """
    room = _room(3001)
    pc = make_pc(name="Finalshadow", level=20, room_vnum=3001)
    sword = spawn_item(SWORD, pc)
    run(pc, "wield sword")
    sid = sword.instance_id
    pc.save(force=True)
    pc.extract(True)
    pdir = os.path.join(settings.PLAYER_DIR, "f", "Finalshadow")
    with open(os.path.join(pdir, "inventory", "%d-item.json" % sid)) as fp:
        raw = json.load(fp)
    raw["__class__/rom24.handler_item.Items"]["_environment"] = room.instance_id
    os.makedirs(os.path.join(pdir, "equipment"))
    with open(os.path.join(pdir, "equipment", "%d-item.json" % sid), "w") as fp:
        json.dump(raw, fp)

    loaded = None
    try:
        for _cycle in range(2):
            loaded = _login("Finalshadow", room)
            loaded.save(force=True)
            loaded.extract(True)
        loaded = _login("Finalshadow", room)

        assert loaded.inventory.count(sid) == 1
        assert loaded.equipped["main_hand"] == sid
        assert instance.items[sid].environment is loaded
        assert not any(sid in r.inventory for r in instance.rooms.values())
        # the current model never writes equipment/; a save clears it
        assert not os.path.exists(os.path.join(pdir, "equipment"))
        assert discord.drain() == []
    finally:
        if loaded is not None and loaded.instance_id in instance.characters:
            loaded.extract(True)


def test_an_item_saved_only_in_equipment_survives_the_folder_removal(booted_world, discord):
    """A worn item whose only copy is in equipment/ (its slot outlived its
    inventory entry) is carried on load, re-saved to inventory/, and so is
    not lost when the save removes equipment/."""
    room = _room(3001)
    pc = make_pc(name="Finaleqonly", level=20, room_vnum=3001)
    sword = spawn_item(SWORD, pc)
    run(pc, "wield sword")
    sid = sword.instance_id
    pc.save(force=True)
    pc.extract(True)
    pdir = os.path.join(settings.PLAYER_DIR, "f", "Finaleqonly")
    with open(_pfile("Finaleqonly")) as fp:
        raw = json.load(fp)
    raw["__class__/rom24.handler_pc.Pc"]["inventory"] = []
    with open(_pfile("Finaleqonly"), "w") as fp:
        json.dump(raw, fp)
    os.makedirs(os.path.join(pdir, "equipment"))
    os.rename(
        os.path.join(pdir, "inventory", "%d-item.json" % sid),
        os.path.join(pdir, "equipment", "%d-item.json" % sid),
    )

    loaded = _login("Finaleqonly", room)
    try:
        loaded.save(force=True)
        loaded.extract(True)
        assert os.path.isfile(os.path.join(pdir, "inventory", "%d-item.json" % sid))
        assert not os.path.exists(os.path.join(pdir, "equipment"))
        loaded = _login("Finaleqonly", room)

        assert loaded.inventory == [sid]
        assert loaded.equipped["main_hand"] == sid
        assert instance.items[sid].environment is loaded
        assert discord.drain() == []
    finally:
        if loaded.instance_id in instance.characters:
            loaded.extract(True)


# --- M2: a reset into an occupied slot is a known divergence, not an error ------------


def test_an_e_reset_into_a_worn_slot_logs_a_warning(booted_world, caplog, discord):
    """Two-handed weapon plus shield mobs hit this on every reset (Wave 2)."""
    mob = spawn_mob(3062, _room(3001))
    reset = SimpleNamespace(command="E", arg1=VEST, arg2=-1, arg3=merc.WEAR_BODY, arg4=0)
    try:
        with caplog.at_level(logging.DEBUG, logger="rom24.db"):
            db.g_e_reset(reset, True, 0, mob)
            db.g_e_reset(reset, True, 0, mob)

        levels = [r.levelname for r in caplog.records if "already equipped" in r.getMessage()]
        assert levels == ["WARNING"]
        assert discord.drain() == []
    finally:
        mob.extract(True)
