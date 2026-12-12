"""Stock list order: rooms, carried items and containers are newest-first.

Stock char_to_room, obj_to_room, obj_to_char and obj_to_obj (handler.c) all
PREPEND to their list. Every "first match" lookup (get_char_room,
get_obj_list, get_obj_carry) therefore picks the NEWEST arrival, and look,
inventory and look in list the newest first. The trainer loops in do_train
(act_move.c) and do_practice (act_info.c) break at the first trainer in
ch->in_room->people, which is the newest one.

Stock save.c fwrite_obj recurses on next_content BEFORE it writes the
object, so the oldest is written first; fread_obj then obj_to_char's each one
in file order, and the prepends rebuild the list newest-first. A pfile round
trip keeps the order exactly.
"""
import json
import os

from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import handler_pc, instance, merc, object_creator, settings
from rom24.flags import ActFlag, ExtraFlag

ROOM = merc.ROOM_VNUM_LIMBO
GUARD = 3060  # "cityguard guard"
SMALL_SWORD = 3021  # "sword small", a small sword
LONG_SWORD = 3022  # "sword long", a long sword
DAGGER = 3020
CLUB = 3023
TORCH = 3030
BAG = 3032


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


def _item(vnum):
    """A new item that is not anywhere yet."""
    return object_creator.create_item(instance.item_templates[vnum], 0)


# --- rooms: get_char_room and its callers ----------------------------------------


def test_get_char_room_picks_the_newest_of_two_same_name_mobs(booted_world, discord):
    pc = make_pc("Orderone", room_vnum=ROOM)
    first = spawn_mob(GUARD, pc.in_room)
    second = spawn_mob(GUARD, pc.in_room)
    try:
        assert pc.get_char_room("guard") is second
        assert pc.get_char_room("2.guard") is first
        assert discord.drain() == []
    finally:
        for ch in (first, second, pc):
            _gone(ch)


def test_kill_with_two_same_name_mobs_attacks_the_newest(booted_world, discord):
    pc = make_pc("Orderkill", room_vnum=ROOM, level=50)
    first = spawn_mob(GUARD, pc.in_room, level=1)
    second = spawn_mob(GUARD, pc.in_room, level=1)
    try:
        run(pc, "kill guard")
        assert pc.fighting is second
        assert discord.drain() == []
    finally:
        for ch in (first, second, pc):
            _gone(ch)


def test_look_2_dot_name_looks_at_the_older_of_two_mobs(booted_world, discord):
    pc = make_pc("Orderlook", room_vnum=ROOM)
    first = spawn_mob(GUARD, pc.in_room)
    second = spawn_mob(GUARD, pc.in_room)
    first.description = "Orderlook older guard.\n"
    second.description = "Orderlook newer guard.\n"
    try:
        assert "Orderlook newer guard." in run(pc, "look guard")
        assert "Orderlook older guard." in run(pc, "look 2.guard")
        assert discord.drain() == []
    finally:
        for ch in (first, second, pc):
            _gone(ch)


def test_room_people_list_the_newest_arrival_first(booted_world, discord):
    pc = make_pc("Orderpeople", room_vnum=ROOM)
    first = spawn_mob(GUARD, pc.in_room)
    second = spawn_mob(3062, pc.in_room)  # the beastly fido
    try:
        people = list(pc.in_room.people)
        assert people.index(second.instance_id) < people.index(first.instance_id)
        assert people.index(first.instance_id) < people.index(pc.instance_id)
        out = run(pc, "look")
        assert out.index(second.long_descr.strip()) < out.index(first.long_descr.strip())
        assert discord.drain() == []
    finally:
        for ch in (first, second, pc):
            _gone(ch)


# --- rooms: objects on the floor ---------------------------------------------------


def test_look_lists_the_newest_object_in_the_room_first(booted_world, discord):
    pc = make_pc("Orderfloor", room_vnum=ROOM)
    older = spawn_item(DAGGER, pc.in_room)
    newer = spawn_item(CLUB, pc.in_room)
    try:
        out = run(pc, "look")
        assert out.index(newer.description) < out.index(older.description)
        assert discord.drain() == []
    finally:
        for obj in (older, newer):
            if obj.instance_id in instance.items:
                obj.extract()
        _gone(pc)


def test_get_with_two_matching_objects_on_the_floor_takes_the_newest(booted_world, discord):
    pc = make_pc("Orderget", room_vnum=ROOM)
    older = spawn_item(SMALL_SWORD, pc.in_room)
    newer = spawn_item(LONG_SWORD, pc.in_room)
    try:
        run(pc, "get sword")
        assert newer.instance_id in pc.inventory
        assert older.instance_id in pc.in_room.items
        assert discord.drain() == []
    finally:
        for obj in (older, newer):
            if obj.instance_id in instance.items:
                obj.extract()
        _gone(pc)


# --- carried items ------------------------------------------------------------------


def test_inventory_lists_newest_first(booted_world, discord):
    pc = make_pc("Ordertwo", room_vnum=ROOM)
    a = spawn_item(DAGGER, pc)
    b = spawn_item(CLUB, pc)
    try:
        assert pc.inventory == [b.instance_id, a.instance_id]
        out = run(pc, "inventory")
        assert out.index(b.short_descr) < out.index(a.short_descr)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_drop_with_two_matching_carried_objects_drops_the_newest(booted_world, discord):
    pc = make_pc("Orderdrop", room_vnum=ROOM)
    older = spawn_item(SMALL_SWORD, pc)
    newer = spawn_item(LONG_SWORD, pc)
    try:
        run(pc, "drop sword")
        assert newer.instance_id in pc.in_room.items
        assert older.instance_id in pc.inventory
        assert discord.drain() == []
    finally:
        if newer.instance_id in instance.items:
            newer.extract()
        _gone(pc)


# --- containers ---------------------------------------------------------------------


def test_look_in_a_container_lists_the_newest_first(booted_world, discord):
    pc = make_pc("Orderbag", room_vnum=ROOM)
    bag = spawn_item(BAG, pc)
    older = spawn_item(DAGGER, bag)
    newer = spawn_item(CLUB, bag)
    try:
        assert bag.inventory == [newer.instance_id, older.instance_id]
        out = run(pc, "look in bag")
        assert out.index(newer.short_descr) < out.index(older.short_descr)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_container_lookup_finds_the_newest_match(booted_world, discord):
    """Stock get_obj_list walks obj->contains from its head. (The port's
    `get <obj> <container>` itself is broken - see the task 2 report - so
    this checks the lookup that command uses.)"""
    pc = make_pc("Orderbagget", room_vnum=ROOM)
    bag = spawn_item(BAG, pc)
    older = spawn_item(SMALL_SWORD, bag)
    newer = spawn_item(LONG_SWORD, bag)
    try:
        assert pc.get_item_list("sword", bag.inventory) is newer
        assert pc.get_item_list("2.sword", bag.inventory) is older
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_get_all_from_a_container_takes_the_newest_first(booted_world, discord):
    """Stock do_get walks container->contains newest-first and obj_to_char
    prepends each one, so the item taken last (the older) ends up first."""
    pc = make_pc("Orderbagall", room_vnum=ROOM)
    bag = spawn_item(BAG, pc)
    older = spawn_item(SMALL_SWORD, bag)
    newer = spawn_item(LONG_SWORD, bag)
    try:
        out = run(pc, "get all.sword bag")
        assert out.index(newer.short_descr) < out.index(older.short_descr)
        assert pc.inventory == [older.instance_id, newer.instance_id, bag.instance_id]
        assert bag.inventory == []
        assert discord.drain() == []
    finally:
        _gone(pc)


# --- trainers: stock breaks at the first (newest) trainer in the room ---------------


def _trainer_pair(pc, flag):
    """Two trainers with `flag`. The second arrived last, so stock's people
    loop meets it first and stops there."""
    older = spawn_mob(3020, pc.in_room)
    older.act |= flag
    newer = spawn_mob(3020, pc.in_room)
    newer.act |= flag
    return older, newer


def _spy_flag_checks(monkeypatch, mob, flag):
    """Record each time a command asks whether `mob` has `flag`."""
    seen = []
    real = mob.act

    class SpiedAct:
        def __and__(self, bits):
            if bits == flag:
                seen.append(mob.instance_id)
            return real & bits

    monkeypatch.setattr(mob, "act", SpiedAct())
    return seen


def test_train_uses_the_first_trainer_in_the_room(booted_world, discord, monkeypatch):
    pc = make_pc("Ordertrain", room_vnum=ROOM)
    pc.train = 1
    older, newer = _trainer_pair(pc, ActFlag.TRAIN)
    try:
        newer_seen = _spy_flag_checks(monkeypatch, newer, ActFlag.TRAIN)
        older_seen = _spy_flag_checks(monkeypatch, older, ActFlag.TRAIN)
        out = run(pc, "train hp")
        assert "Your durability increases!" in out
        assert newer_seen == [newer.instance_id]
        assert older_seen == []  # stock breaks before it reaches the older one
        assert discord.drain() == []
    finally:
        for ch in (older, newer, pc):
            _gone(ch)


def test_practice_uses_the_first_trainer_in_the_room(booted_world, discord, monkeypatch):
    pc = make_pc("Orderpractice", room_vnum=ROOM)
    older, newer = _trainer_pair(pc, ActFlag.PRACTICE)
    try:
        newer_seen = _spy_flag_checks(monkeypatch, newer, ActFlag.PRACTICE)
        older_seen = _spy_flag_checks(monkeypatch, older, ActFlag.PRACTICE)
        pc.practice = 0
        out = run(pc, "practice dodge")
        assert out == "You have no practice sessions left.\n"
        assert newer_seen == [newer.instance_id]
        assert older_seen == []  # stock breaks before it reaches the older one
        assert discord.drain() == []
    finally:
        for ch in (older, newer, pc):
            _gone(ch)


# --- pfile round trip (Review Focus 1) ----------------------------------------------


def _packed_pc(name):
    """Three carried items, a bag holding two, and worn gear."""
    pc = make_pc(name, room_vnum=ROOM, level=20)
    gear = {"dagger": spawn_item(DAGGER, pc), "bag": _item(BAG)}
    gear["small"] = spawn_item(SMALL_SWORD, gear["bag"])
    gear["long"] = spawn_item(LONG_SWORD, gear["bag"])
    pc.put(gear["bag"])
    gear["club"] = spawn_item(CLUB, pc)
    gear["torch"] = spawn_item(TORCH, pc)
    gear["sword"] = spawn_item(merc.OBJ_VNUM_SCHOOL_SWORD, pc)
    gear["vest"] = spawn_item(merc.OBJ_VNUM_SCHOOL_VEST, pc)
    pc.equip(gear["sword"], to_loc="main_hand")
    pc.equip(gear["vest"], to_loc="body")
    return pc, gear


def _ids(gear, *names):
    return [gear[n].instance_id for n in names]


def _load(pc):
    """Pc.load the saved pfile and set it up the way nanny and make_pc do."""
    loaded = handler_pc.Pc.load(pc.name)
    _room(ROOM).put(loaded)  # as nanny does after the load
    loaded.captured = []
    loaded.send = lambda text: loaded.captured.append(text)
    loaded.desc = pc.desc
    loaded.desc.character = loaded
    loaded.desc._sink = lambda text: loaded.captured.append(text)
    loaded.lines = 0
    return loaded


def _in_order(out, *texts):
    return [out.index(t) for t in texts] == sorted(out.index(t) for t in texts)


def test_pfile_round_trip_keeps_carried_container_and_worn_order(booted_world, discord):
    """Three carried items, a bag holding two, and worn gear, saved in the
    current (Wave 2) pfile format and loaded back through Pc.load. Every
    list comes back exactly as it was, so the stock order survives."""
    pc, gear = _packed_pc("Orderpfile")
    inventory = _ids(gear, "vest", "sword", "torch", "club", "bag", "dagger")
    assert pc.inventory == inventory
    assert gear["bag"].inventory == _ids(gear, "long", "small")
    worn = {slot: item_id for slot, item_id in pc.equipped.items() if item_id}
    assert worn == {"main_hand": gear["sword"].instance_id, "body": gear["vest"].instance_id}
    weight, number = pc.carry_weight, pc.carry_number

    pc.save(force=True)
    pc.extract(True)
    loaded = _load(pc)
    try:
        assert loaded.inventory == inventory
        bag = instance.items[gear["bag"].instance_id]
        assert bag.inventory == _ids(gear, "long", "small")
        assert {s: i for s, i in loaded.equipped.items() if i} == worn
        assert (loaded.carry_weight, loaded.carry_number) == (weight, number)

        out = run(loaded, "inventory")
        assert _in_order(out, *(gear[n].short_descr for n in ("torch", "club", "bag", "dagger")))
        assert gear["sword"].short_descr not in out
        assert gear["vest"].short_descr not in out

        out = run(loaded, "look in bag")
        assert _in_order(out, gear["long"].short_descr, gear["small"].short_descr)

        # It still plays: a dropped item is picked up again to the front.
        run(loaded, "drop dagger")
        assert gear["dagger"].instance_id in loaded.in_room.items
        run(loaded, "get dagger")
        assert loaded.inventory[0] == gear["dagger"].instance_id
        assert discord.drain() == []
    finally:
        _gone(loaded)


def _player_json(name):
    return os.path.join(settings.PLAYER_DIR, name[0].lower(), name, "player.json")


def _item_json(name, item):
    return os.path.join(
        settings.PLAYER_DIR, name[0].lower(), name, "inventory", "%d-item.json" % item.instance_id
    )


def test_a_saved_pfile_carries_the_newest_first_marker(booted_world, discord):
    pc, _ = _packed_pc("Ordermarker")
    try:
        pc.save(force=True)
        with open(_player_json("Ordermarker")) as fp:
            raw = json.load(fp)
        assert raw["__class__/rom24.handler_pc.Pc"]["list_order"] == "newest_first"
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_pre_task_2_pfile_is_reversed_once_into_stock_order(booted_world, discord):
    """Code before Task 2 appended, so the pfiles it wrote list the carried
    items and every container's contents oldest-first, with no list_order
    marker. Load reverses each of those lists once into stock's newest-first
    order and leaves every worn slot alone. The next save writes the marker,
    so a second load does not reverse again."""
    name = "Orderoldpfile"
    pc, gear = _packed_pc(name)
    bag = gear["bag"]
    gear["box"] = spawn_item(3033, bag)  # a box inside the bag
    gear["bread"] = spawn_item(3011, gear["box"])
    gear["roll"] = spawn_item(3012, gear["box"])
    inventory = _ids(gear, "vest", "sword", "torch", "club", "bag", "dagger")
    bag_order = _ids(gear, "box", "long", "small")
    box_order = _ids(gear, "roll", "bread")
    assert (pc.inventory, bag.inventory, gear["box"].inventory) == (
        inventory, bag_order, box_order
    )
    worn = {"main_hand": gear["sword"].instance_id, "body": gear["vest"].instance_id}
    pc.save(force=True)
    pc.extract(True)
    # What pre-Task-2 code wrote: oldest-first lists and no marker.
    _rewrite(_player_json(name), "rom24.handler_pc.Pc", inventory[::-1], drop="list_order")
    _rewrite(_item_json(name, bag), "rom24.handler_item.Items", bag_order[::-1])
    _rewrite(_item_json(name, gear["box"]), "rom24.handler_item.Items", box_order[::-1])

    loaded = _load(pc)
    try:
        assert loaded.inventory == inventory
        assert instance.items[bag.instance_id].inventory == bag_order
        assert instance.items[gear["box"].instance_id].inventory == box_order
        assert {s: i for s, i in loaded.equipped.items() if i} == worn
        out = run(loaded, "inventory")
        assert _in_order(out, *(gear[n].short_descr for n in ("torch", "club", "bag", "dagger")))
        out = run(loaded, "look in bag")
        assert _in_order(out, *(gear[n].short_descr for n in ("box", "long", "small")))

        # Save, load again: the marker is written and nothing flips back.
        loaded.save(force=True)
        with open(_player_json(name)) as fp:
            raw = json.load(fp)
        assert raw["__class__/rom24.handler_pc.Pc"]["list_order"] == "newest_first"
        loaded.extract(True)
        reloaded = _load(pc)
        try:
            assert reloaded.inventory == inventory
            assert instance.items[bag.instance_id].inventory == bag_order
            assert instance.items[gear["box"].instance_id].inventory == box_order
            assert {s: i for s, i in reloaded.equipped.items() if i} == worn
        finally:
            _gone(reloaded)
        assert discord.drain() == []
    finally:
        _gone(loaded)


def _rewrite(path, cls, inventory, drop=None):
    with open(path) as fp:
        raw = json.load(fp)
    raw["__class__/" + cls]["inventory"] = inventory
    if drop is not None:
        raw["__class__/" + cls].pop(drop, None)
    with open(path, "w") as fp:
        json.dump(raw, fp)


# --- worn items: stock get_obj_wear walks ch->carrying -----------------------------

RING = 3043  # "ring protection"; fits either finger


def _two_worn_rings(name):
    """The older ring sits in left_finger, the first finger slot in the
    port's equipped dict, so a slot-order walk would find it first."""
    pc = make_pc(name, room_vnum=ROOM, level=20)
    older = spawn_item(RING, pc)
    newer = spawn_item(RING, pc)
    pc.equip(older, to_loc="left_finger")
    pc.equip(newer, to_loc="right_finger")
    assert pc.inventory == [newer.instance_id, older.instance_id]
    return pc, older, newer


def test_remove_with_two_worn_same_name_rings_removes_the_newest(booted_world, discord):
    pc, older, newer = _two_worn_rings("Orderring")
    try:
        assert pc.get_item_wear("ring") is newer
        run(pc, "remove ring")
        assert pc.equipped["right_finger"] is None
        assert pc.equipped["left_finger"] == older.instance_id
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_remove_2_dot_ring_removes_the_older_worn_ring(booted_world, discord):
    pc, older, newer = _two_worn_rings("Orderringtwo")
    try:
        assert pc.get_item_wear("2.ring") is older
        run(pc, "remove 2.ring")
        assert pc.equipped["left_finger"] is None
        assert pc.equipped["right_finger"] == newer.instance_id
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_get_item_wear_skips_carried_unseen_and_bad_numbers(booted_world, discord):
    """Stock get_obj_wear counts only worn (wear_loc != WEAR_NONE), visible,
    name-matching items; 0.x never matches."""
    pc, older, newer = _two_worn_rings("Orderringskip")
    carried = spawn_item(RING, pc)  # newest of all, but not worn
    try:
        assert pc.inventory[0] == carried.instance_id
        assert pc.get_item_wear("ring") is newer
        assert pc.get_item_wear("3.ring") is None
        assert pc.get_item_wear("0.ring") is None
        newer.extra_flags |= ExtraFlag.VIS_DEATH  # can_see_obj fails on a VIS_DEATH item
        assert not pc.can_see_item(newer)
        assert pc.get_item_wear("ring") is older
        assert pc.get_item_wear("2.ring") is None
        assert discord.drain() == []
    finally:
        _gone(pc)
