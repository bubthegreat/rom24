"""Wave 3, Task 16: function-by-function audit of stock db.c and db2.c.

Each test pins one divergence the audit found against the stock C in
.superpowers/ref/rom24b6/src/db.c and db2.c, or against the stock area
files in .superpowers/ref/rom24b6/area (read with db2.c's loader rules by
tools/stock_audit/audit_areas.py). The audit table is
docs/superpowers/audits/2026-10-09-db-audit.md.

db.c owns three commands (areas, memory, dump); their tests drive them
through run(). The rest are unit tests of the boot, reset and creation
code, and of the area data the JSON loader reads.

RNG is pinned by monkeypatching game_utils.number_range (stock
number_range) where a test needs a roll.
"""
import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import (
    fight,
    game_utils,
    instance,
    item_flags,
    merc,
    object_creator,
)

pytestmark = pytest.mark.usefixtures("booted_world")

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
MISTY_POTION = 2384  # Mahn-Tor "a misty potion": its index has ITEM_INVENTORY
SWAMP_WRAITH = 2306  # carries the misty potion (mahntor.are 'G 1 2384')


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
        elif thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


# --- ITEM_INVENTORY has one name (db.c reset_area 1419, db2.c 403) ----------


def test_an_index_inventory_flag_is_the_flag_every_reader_checks():
    """Stock db2.c load_objects reads extra_flags into the index, and
    create_object (db.c 1853) copies them, so object 2384's ITEM_INVENTORY
    is on every copy. The area loader named it "inventory" while the
    readers checked "shop_inventory", so 2384 never counted as unlimited
    stock."""
    potion = object_creator.create_item(instance.item_templates[MISTY_POTION], 0)
    try:
        assert potion.flags.inventory
    finally:
        _gone(potion)


def test_a_dead_mobs_inventory_flagged_object_is_destroyed(monkeypatch):
    """Stock fight.c make_corpse: an ITEM_INVENTORY object the victim
    carries is extracted, not left in the corpse. The Swamp Wraith's misty
    potion (2384) dropped into its corpse."""
    monkeypatch.setattr(game_utils, "number_range", lambda a, b: a)
    room = _room(ROOM)
    wraith = spawn_mob(SWAMP_WRAITH, room)
    potion = spawn_item(MISTY_POTION, wraith)
    corpse = None
    try:
        fight.make_corpse(wraith)
        corpse = next(
            instance.items[i]
            for i in room.inventory
            if i in instance.items and instance.items[i].item_type == merc.ITEM_CORPSE_NPC
        )
        assert potion.instance_id not in corpse.inventory
        assert potion.instance_id not in instance.items
    finally:
        _gone(potion, corpse, wraith)


def test_an_object_saved_with_the_old_shop_name_reads_as_inventory():
    """The reset stored ITEM_INVENTORY as "shop_inventory" before the names
    were unified; an object saved then still loads with the flag."""
    flags = item_flags.ItemFlags(iaf_data={"shop_inventory", "glow"})
    assert flags.inventory
    assert flags._item_attributes == {"inventory", "glow"}
