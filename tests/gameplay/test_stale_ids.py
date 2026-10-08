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
import logging
import os

from helpers import _room, make_pc, spawn_item
from rom24 import handler_pc, instance, settings

LONGSWORD = 3022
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
