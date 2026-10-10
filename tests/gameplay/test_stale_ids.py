"""Load/extract robustness for ids that no longer resolve to a live object.

Both bugs here are products of this port's persistence model: items are
addressed by instance id across a JSON save/load boundary, so an id in
inventory or an old pfile can outlive the item it once pointed to (hand
deleted, pruned from the world, or never written because a save was cut
short). Stock ROM has no equivalent: a live CHAR_DATA's carrying list and a
pfile's worn slots always point at a real OBJ_DATA, since the load step
(save.c fread_obj) either builds that object or, on a bad vnum, bugs a
warning and substitutes a blank one (never crashing the whole load). The
port's fix degrades the same way: skip the id, log a warning, and keep going.

- ``Living.extract`` used to index ``instance.global_instances[item_id]``
  with no guard, so a stale id in inventory raised ``KeyError`` instead of
  extracting cleanly.
- Loading a pfile used to let ``Items.load`` raise ``ValueError`` straight
  out of ``Pc.__init__`` when a worn or carried item's save file was gone,
  which crashed the whole login instead of leaving that slot empty.
"""
import json
import logging
import os

from helpers import _room, make_pc, spawn_item
from rom24 import handler_pc, instance, merc, settings

LONGSWORD = 3022
DAGGER = merc.OBJ_VNUM_SCHOOL_DAGGER
BAG = 3032  # a container ("bag")
ROOM = 3001


def _stale_id():
    """An id guaranteed not to resolve to any live object."""
    candidate = 99_999_999
    while candidate in instance.global_instances:
        candidate += 1
    return candidate


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


def test_extract_skips_a_stale_inventory_id(booted_world, discord, caplog):
    pc = make_pc(name="Staleinv", room_vnum=ROOM, level=10)
    spawn_item(LONGSWORD, pc)
    stale_id = _stale_id()
    pc.inventory.append(stale_id)

    with caplog.at_level(logging.WARNING, logger="rom24.living"):
        pc.extract(True)

    assert pc.instance_id not in instance.characters
    assert str(stale_id) in caplog.text
    assert discord.drain() == []


def test_pfile_with_a_missing_worn_item_file_loads_with_an_empty_slot(
    booted_world, discord, caplog
):
    pc = make_pc(name="Staleslot", room_vnum=ROOM, level=10)
    sword = spawn_item(LONGSWORD, pc)
    pc.equip(sword, True)
    slot = next(s for s, i in pc.equipped.items() if i == sword.instance_id)
    sword_id = sword.instance_id
    pc.save(force=True)
    _gone(pc)

    item_file = os.path.join(
        settings.PLAYER_DIR, "s", "Staleslot", "inventory", "%d-item.json" % sword_id
    )
    assert os.path.isfile(item_file)
    os.remove(item_file)

    with caplog.at_level(logging.WARNING, logger="rom24.handler_pc"):
        loaded = handler_pc.Pc.load("Staleslot")

    try:
        assert loaded is not None
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert loaded.equipped[slot] is None
        assert sword_id not in loaded.inventory
        assert str(sword_id) in caplog.text
        assert discord.drain() == []
    finally:
        _gone(loaded)


# --- Fix round 1 --------------------------------------------------------------


def test_pfile_with_a_missing_item_inside_a_container_drops_only_that_item(
    booted_world, discord, caplog
):
    """A stale id nested inside a container must not drop the whole
    container. ``Items.load_inventory`` used to let the nested
    ``Items.load`` call raise straight out, which ``Pc.__init__``'s
    inventory loop caught - but that loop only knows the container's id,
    so it dropped the (loadable) bag and blamed the wrong id in the log."""
    pc = make_pc(name="Stalebag", room_vnum=ROOM, level=10)
    bag = spawn_item(BAG, pc)
    sword = spawn_item(LONGSWORD, bag)
    dagger = spawn_item(DAGGER, bag)
    bag_id = bag.instance_id
    sword_id = sword.instance_id
    dagger_id = dagger.instance_id
    pc.save(force=True)
    _gone(pc)

    sword_file = os.path.join(
        settings.PLAYER_DIR, "s", "Stalebag", "inventory", "%d-item.json" % sword_id
    )
    assert os.path.isfile(sword_file)
    os.remove(sword_file)

    with caplog.at_level(logging.WARNING, logger="rom24.handler_item"):
        loaded = handler_pc.Pc.load("Stalebag")

    try:
        assert loaded is not None
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert loaded.inventory == [bag_id]
        loaded_bag = instance.items[bag_id]
        assert loaded_bag.inventory == [dagger_id]
        assert str(sword_id) in caplog.text
        assert discord.drain() == []
    finally:
        _gone(loaded)


def test_pfile_with_stale_ids_at_every_level_of_nesting_drops_only_them(
    booted_world, discord, caplog
):
    """Task 10 carry-in 4: a bag holding a pouch holding a sword, with a
    stale (deleted-file) or missing (never-existed) id injected at EVERY
    level -- the top-level inventory, the bag, and the pouch -- must still
    load the whole real chain intact and drop only the three bad ids.
    ``Items.load`` recurses into ``load_inventory`` for every container it
    loads, and ``load_inventory`` already catches ``ValueError`` per id
    (Fix round 1), so this proves that recursion holds at depth, not just
    one level."""
    pc = make_pc(name="Stalenest", room_vnum=ROOM, level=10)
    bag = spawn_item(BAG, pc)
    pouch = spawn_item(BAG, bag)  # a second container, nested one deeper
    sword = spawn_item(LONGSWORD, pouch)
    bag_id, pouch_id, sword_id = bag.instance_id, pouch.instance_id, sword.instance_id

    # A stale (deleted-file) id inside the bag, alongside the real pouch.
    stale_in_bag = spawn_item(DAGGER, bag)
    stale_in_bag_id = stale_in_bag.instance_id
    missing_in_pouch = _stale_id()
    missing_at_top = _stale_id() + 1

    pc.save(force=True)
    _gone(pc)

    # A save writes only live objects (Task 17: stock fwrite_obj writes
    # the objects themselves), so corrupt the SAVED files by hand.
    pfile = os.path.join(settings.PLAYER_DIR, "s", "Stalenest")
    # A missing (never-existed) id inside the pouch, alongside the real sword.
    _append_saved_id(os.path.join(pfile, "inventory", "%d-item.json" % pouch_id), missing_in_pouch)
    # A missing (never-existed) id at the top level, alongside the real bag.
    _append_saved_id(os.path.join(pfile, "player.json"), missing_at_top)

    stale_in_bag_file = os.path.join(pfile, "inventory", "%d-item.json" % stale_in_bag_id)
    assert os.path.isfile(stale_in_bag_file)
    os.remove(stale_in_bag_file)

    with caplog.at_level(logging.WARNING):
        loaded = handler_pc.Pc.load("Stalenest")

    try:
        assert loaded is not None, "load crashed instead of dropping the stale ids"
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert loaded.inventory == [bag_id]
        loaded_bag = instance.items[bag_id]
        assert loaded_bag.inventory == [pouch_id]
        loaded_pouch = instance.items[pouch_id]
        assert loaded_pouch.inventory == [sword_id]
        for bad_id in (stale_in_bag_id, missing_in_pouch, missing_at_top):
            assert str(bad_id) in caplog.text
        assert discord.drain() == []
    finally:
        _gone(loaded)


def _append_saved_id(path, missing_id):
    """Add an id to the end of a saved object's or player's inventory list
    (stock prepends, so the end of the list is the oldest)."""
    with open(path) as fp:
        data = json.load(fp)
    fields = next(iter(data.values()))
    fields["inventory"].append(missing_id)
    with open(path, "w") as fp:
        json.dump(data, fp)


def test_pfile_with_a_deleted_equipped_item_loads_with_carry_totals_at_zero(
    booted_world, discord
):
    pc = make_pc(name="Carryzero", room_vnum=ROOM, level=10)
    sword = spawn_item(LONGSWORD, pc)
    pc.equip(sword, True)
    sword_id = sword.instance_id
    pc.save(force=True)
    _gone(pc)

    item_file = os.path.join(
        settings.PLAYER_DIR, "c", "Carryzero", "inventory", "%d-item.json" % sword_id
    )
    assert os.path.isfile(item_file)
    os.remove(item_file)

    loaded = handler_pc.Pc.load("Carryzero")
    try:
        assert loaded is not None
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert loaded.inventory == []
        assert (loaded.carry_number, loaded.carry_weight) == (0, 0)
        assert discord.drain() == []
    finally:
        _gone(loaded)


def test_pfile_with_intact_items_loads_with_the_same_carry_totals_it_saved(
    booted_world, discord
):
    pc = make_pc(name="Carryintact", room_vnum=ROOM, level=10)
    spawn_item(DAGGER, pc)
    sword = spawn_item(LONGSWORD, pc)
    pc.equip(sword, True)
    pc.save(force=True)
    saved_number, saved_weight = pc.carry_number, pc.carry_weight
    _gone(pc)

    loaded = handler_pc.Pc.load("Carryintact")
    try:
        assert loaded is not None
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert (loaded.carry_number, loaded.carry_weight) == (
            saved_number,
            saved_weight,
        )
        assert discord.drain() == []
    finally:
        _gone(loaded)


def test_old_pfile_shape_with_a_missing_equipped_only_item_clears_the_slot(
    booted_world, discord, caplog
):
    """The pre-Wave-1 pfile shape: a worn item's id lived only in the slot,
    never duplicated into inventory. If that item's save file is gone too,
    login must still succeed with the slot cleared (Wave 1's "append an
    orphaned worn id to inventory" loop is the one that hits this id)."""
    pc = make_pc(name="Oldstale", room_vnum=ROOM, level=10)
    sword = spawn_item(LONGSWORD, pc)
    pc.equip(sword, True)
    slot = next(s for s, i in pc.equipped.items() if i == sword.instance_id)
    sword_id = sword.instance_id
    pc.save(force=True)
    _gone(pc)

    pdir = os.path.join(settings.PLAYER_DIR, "o", "Oldstale")
    pfile = os.path.join(pdir, "player.json")
    with open(pfile) as fp:
        raw = json.load(fp)
    raw["__class__/rom24.handler_pc.Pc"]["inventory"] = []
    with open(pfile, "w") as fp:
        json.dump(raw, fp)
    item_file = os.path.join(pdir, "inventory", "%d-item.json" % sword_id)
    assert os.path.isfile(item_file)
    os.remove(item_file)

    with caplog.at_level(logging.WARNING, logger="rom24.handler_pc"):
        loaded = handler_pc.Pc.load("Oldstale")

    try:
        assert loaded is not None
        _room(ROOM).put(loaded)  # as nanny does after the load
        assert loaded.equipped[slot] is None
        assert sword_id not in loaded.inventory
        assert (loaded.carry_number, loaded.carry_weight) == (0, 0)
        assert str(sword_id) in caplog.text
        assert discord.drain() == []
    finally:
        _gone(loaded)
