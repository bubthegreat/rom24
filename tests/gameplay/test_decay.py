"""Object decay (update.c: obj_update).

Stock decrements a timer and, on expiry, picks a message by item type,
spills contained items (to the room, the carrier, or the containing
object -- but only for a PC corpse or a floating disc; an NPC corpse's
unlooted contents are destroyed with it), and extracts the object.

update.item_update previously had ``if timer <= 0 or timer > 0: continue``,
a tautology (every int is either <= 0 or > 0) that skipped decay for every
item, forever. The decay code that ran after that line (once reachable) had
further bugs: it indexed ``instance.characters``/``instance.items`` with
objects that are already resolved (``item.in_living``, ``item.in_item`` are
properties returning objects, not ids), and it called ``.put()``/``.get()``
backwards (on the item being moved instead of on its destination
container).
"""

from helpers import _room, make_pc, room_items, spawn_item

from rom24 import handler_game, instance, merc, update


def test_timer_zero_item_is_never_extracted(booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    item = spawn_item(3011, room)  # bread; timer 0 means "does not decay"
    assert item.timer == 0

    update.item_update()

    assert item.instance_id in instance.items
    assert item.instance_id in room.items


def test_food_in_inventory_decays_with_carrier_message(booted_world):
    pc = make_pc(room_vnum=merc.ROOM_VNUM_SCHOOL)
    food = spawn_item(3011, pc)  # bread
    food.timer = 1
    start = len(pc.captured)

    update.item_update()

    assert food.instance_id not in instance.items
    assert food.instance_id not in pc.inventory
    out = "".join(pc.captured[start:])
    assert "decomposes" in out


def test_npc_corpse_decay_destroys_unlooted_contents(booted_world):
    """Stock: only ITEM_CORPSE_PC (or a floating disc) spills contents on
    decay. An ITEM_CORPSE_NPC's contents are destroyed along with it
    (update.c: obj_update's spill-contents clause tests item_type ==
    ITEM_CORPSE_PC, not CORPSE_NPC)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(room_vnum=merc.ROOM_VNUM_SCHOOL)
    corpse = spawn_item(3010, room)  # reuse the pit's container shape
    corpse.item_type = merc.ITEM_CORPSE_NPC
    corpse.timer = 1
    loot = spawn_item(3032, corpse)  # bag, stashed inside the corpse
    start = len(pc.captured)

    update.item_update()

    assert corpse.instance_id not in instance.items
    assert loot.instance_id not in instance.items
    out = "".join(pc.captured[start:])
    assert "decays into dust" in out


def test_pc_corpse_decay_spills_contents_to_the_room(booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    make_pc(room_vnum=merc.ROOM_VNUM_SCHOOL)
    corpse = spawn_item(3010, room)
    corpse.item_type = merc.ITEM_CORPSE_PC
    corpse.timer = 1
    loot = spawn_item(3032, corpse)

    update.item_update()

    assert corpse.instance_id not in instance.items
    assert loot.instance_id in instance.items
    assert loot in room_items(room)


def test_item_affect_with_string_type_wears_off_without_crash(booted_world):
    """Today ``paf.type > 0`` raises TypeError once paf.type is a spell
    name string (int vs str comparison). Also checks the wear-off message
    fires when no other affect of the same type remains (the inverted
    ``multi`` check)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(room_vnum=merc.ROOM_VNUM_SCHOOL)
    item = spawn_item(3011, room)
    paf = handler_game.AFFECT_DATA(
        where=merc.TO_OBJECT,
        type="bless",
        level=10,
        duration=0,
        location=0,
        modifier=0,
        bitvector=0,
    )
    item.affected.append(paf)
    start = len(pc.captured)

    update.item_update()  # must not raise TypeError

    assert paf not in item.affected
    out = "".join(pc.captured[start:])
    assert "holy aura fades" in out


def test_item_affect_message_follows_the_next_affect_in_the_list(booted_world):
    """Stock sends msg_obj when ``paf_next == NULL || paf_next->type !=
    paf->type || paf_next->duration > 0`` (update.c 876-878). It reads only
    the NEXT affect in the list. Here the next one is the same type and
    still running (duration > 0), so stock DOES send the message. It stays
    quiet only when the next one is the same type and also ends (or is
    permanent): see test_audit_update.py's paf_next cases (Task 15)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(room_vnum=merc.ROOM_VNUM_SCHOOL)
    item = spawn_item(3011, room)
    expiring = handler_game.AFFECT_DATA(
        where=merc.TO_OBJECT,
        type="bless",
        level=10,
        duration=0,
        location=0,
        modifier=0,
        bitvector=0,
    )
    still_active = handler_game.AFFECT_DATA(
        where=merc.TO_OBJECT,
        type="bless",
        level=10,
        duration=5,
        location=0,
        modifier=0,
        bitvector=0,
    )
    item.affected.append(expiring)
    item.affected.append(still_active)
    start = len(pc.captured)

    update.item_update()

    assert expiring not in item.affected
    assert still_active in item.affected
    out = "".join(pc.captured[start:])
    assert out.count("holy aura fades") == 1


def test_item_affect_ticks_down_without_removal(booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    item = spawn_item(3011, room)
    paf = handler_game.AFFECT_DATA(
        where=merc.TO_OBJECT,
        type="bless",
        level=10,
        duration=1,
        location=0,
        modifier=0,
        bitvector=0,
    )
    item.affected.append(paf)

    update.item_update()

    assert paf in item.affected
    assert paf.duration == 0


def test_nested_item_in_bag_in_room_decays_silently(booted_world):
    """Stock's obj_to_obj clears carried_by and in_room, so a nested
    object takes neither messaging branch in obj_update: it decays and
    extracts with nobody told (update.c's spill/message block only looks
    at obj->carried_by / obj->in_room, both NULL for a nested object)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(room_vnum=merc.ROOM_VNUM_SCHOOL)
    bag = spawn_item(3032, room)
    bread = spawn_item(3011, bag)
    bread.timer = 1
    start = len(pc.captured)

    update.item_update()

    assert bread.instance_id not in instance.items
    out = "".join(pc.captured[start:])
    assert "decomposes" not in out


def test_nested_item_in_bag_in_inventory_decays_silently(booted_world):
    pc = make_pc(room_vnum=merc.ROOM_VNUM_SCHOOL)
    bag = spawn_item(3032, pc)
    bread = spawn_item(3011, bag)
    bread.timer = 1
    start = len(pc.captured)

    update.item_update()

    assert bread.instance_id not in instance.items
    out = "".join(pc.captured[start:])
    assert "decomposes" not in out


def test_nested_item_affect_wears_off_silently(booted_world):
    room = _room(merc.ROOM_VNUM_SCHOOL)
    pc = make_pc(room_vnum=merc.ROOM_VNUM_SCHOOL)
    bag = spawn_item(3032, room)
    nested = spawn_item(3011, bag)
    paf = handler_game.AFFECT_DATA(
        where=merc.TO_OBJECT,
        type="bless",
        level=10,
        duration=0,
        location=0,
        modifier=0,
        bitvector=0,
    )
    nested.affected.append(paf)
    start = len(pc.captured)

    update.item_update()  # must not raise TypeError

    assert paf not in nested.affected
    out = "".join(pc.captured[start:])
    assert "holy aura fades" not in out


def test_a_decaying_npc_corpse_does_not_stop_the_walk(booted_world):
    """Global Constraints, "obj_update use-after-free not copied" (Task 14
    ruling). Stock obj_update walks object_list newest first and saves
    obj_next before it handles obj (update.c 855-858). When an NPC corpse
    decays, extract_obj frees its contents too (handler.c 1882-1886). If
    the corpse's first content is obj_next, that pointer now points at a
    freed object, whose next is the free list (recycle.c 290-291), so
    stock skips every older object's timer for that hour. That is
    undefined behavior. The port walks the real list, so an older object's
    timer still counts down that hour (wave 4 parked minor 3)."""
    room = _room(merc.ROOM_VNUM_SCHOOL)
    older = spawn_item(3011, room)  # bread, older than both
    older.timer = 5
    loot = spawn_item(3032, room)  # made just before the corpse ...
    corpse = spawn_item(3010, room)
    corpse.item_type = merc.ITEM_CORPSE_NPC
    corpse.timer = 1
    room.get(loot)
    corpse.put(loot)  # ... so the corpse's first content is obj_next
    walk = list(reversed(list(instance.items)))  # object_list, newest first
    at = walk.index(corpse.instance_id)
    assert walk[at + 1] == loot.instance_id
    assert corpse.inventory[0] == loot.instance_id
    assert walk.index(older.instance_id) > at + 1
    try:
        update.item_update()

        assert corpse.instance_id not in instance.items
        assert loot.instance_id not in instance.items
        assert older.timer == 4
    finally:
        for item in (loot, corpse, older):
            if item.instance_id in instance.items:
                item.extract()
