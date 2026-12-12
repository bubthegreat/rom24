"""Furniture: sit/rest/sleep/stand on objects (act_move.c: do_stand, do_rest,
do_sit, do_sleep; act_info.c: show_char_to_char_0; update.c: hit_gain).

``ch.on`` holds an instance id (int) or None, the same choice made for
master/leader/pet in Task 5: the save path (instance.to_json) round-trips
ints as plain ints, while an OBJ_DATA-shaped value would get fully inlined
into the player file and every existing reader (handler_ch.show_char_to_char_0,
handler_item.count_users, do_sacrifice, do_doat) already expects an id.

``do_sit``/``do_rest`` had their stock ``else obj = ch->on;`` (used when no
argument is given) misattached to the inner "object not found" branch, so it
clobbered the just-found object with whatever ``ch.on`` already was. ``do_sit``/
``do_rest``/``do_sleep``/``do_stand`` also stored the found OBJ_DATA directly
into ``ch.on`` instead of its id, and compared ``ch.on`` (an id) against the
object itself, so the "already on this object" / occupancy checks never
matched and ``look`` (which indexes ``instance.items[victim.on]``) raised
KeyError for everyone in the room. ``update.hit_gain``/``mana_gain``/
``move_gain`` read ``ch.on.value[...]`` directly, which is always wrong once
``ch.on`` is an id.
"""
from rom24 import handler_game, instance, merc, update  # noqa: F401 (handler_game
# import order avoids rom24's known update<->environment circular-import quirk)

from helpers import make_pc, run, spawn_item, _room
from rom24.flags import FurnitureFlag, WearFlag


def _furniture(room, name, flags, max_users=1, hit_pct=100, mana_pct=100):
    """A standalone furniture object (reuses a basic item template's shape,
    like tests/gameplay/test_decay.py does for corpses)."""
    item = spawn_item(3011, room)  # bread's template; we overwrite the type
    item.item_type = merc.ITEM_FURNITURE
    item.name = name
    item.short_descr = name
    item.value = [max_users, 0, flags, hit_pct, mana_pct]
    item.wear_flags &= ~WearFlag.TAKE  # real furniture isn't pickupable
    return item


def test_sleep_on_furniture_sets_position_and_on_id(booted_world, discord):
    room = _room(merc.ROOM_VNUM_ALTAR)
    pc = make_pc(name="Sleeper1", room_vnum=merc.ROOM_VNUM_ALTAR)
    bed = _furniture(room, "sleepbedF6", FurnitureFlag.SLEEP_ON)

    out = run(pc, "sleep sleepbedF6")

    assert "go to sleep on" in out
    assert pc.position == merc.POS_SLEEPING
    # ch.on must be the furniture's instance id, not the object itself.
    assert pc.on == bed.instance_id
    assert isinstance(pc.on, int)
    assert discord.drain() == []


def test_look_shows_is_sleeping_on_for_another_player(booted_world, discord):
    room = _room(merc.ROOM_VNUM_ALTAR)
    sleeper = make_pc(name="Sleeper2", room_vnum=merc.ROOM_VNUM_ALTAR)
    looker = make_pc(name="Looker2", room_vnum=merc.ROOM_VNUM_ALTAR)
    bed = _furniture(room, "sleepbedF7", FurnitureFlag.SLEEP_ON)

    run(sleeper, "sleep sleepbedF7")
    out = run(looker, "look")

    # Must not KeyError (handler_ch.show_char_to_char_0 indexes
    # instance.items[victim.on]); must show the stock "is sleeping on" text.
    assert "is sleeping on" in out
    assert discord.drain() == []


def test_hit_gain_includes_furniture_heal_bonus(booted_world, discord):
    room = _room(merc.ROOM_VNUM_ALTAR)
    pc = make_pc(name="Healer1", room_vnum=merc.ROOM_VNUM_ALTAR)
    pc.position = merc.POS_RESTING
    pc.hit = 1
    pc.max_hit = 1000
    bed = _furniture(room, "healbedF8", FurnitureFlag.REST_ON, hit_pct=200)

    pc.on = None
    baseline = update.hit_gain(pc)

    pc.on = bed.instance_id
    boosted = update.hit_gain(pc)

    assert baseline > 0
    assert boosted == baseline * 2
    assert discord.drain() == []


def test_sit_and_bare_rest_use_the_named_object(booted_world, discord):
    room = _room(merc.ROOM_VNUM_ALTAR)
    pc = make_pc(name="Sitter1", room_vnum=merc.ROOM_VNUM_ALTAR)
    chair = _furniture(room, "chairF9", FurnitureFlag.SIT_ON | FurnitureFlag.REST_ON)

    out = run(pc, "sit chairF9")
    assert "sit on" in out
    assert pc.position == merc.POS_SITTING
    assert pc.on == chair.instance_id

    # Bare "rest" (no argument) must reuse ch.on, not clobber it with the
    # object it just found (the "else on the wrong if" bug).
    out = run(pc, "rest")
    assert "rest on" in out
    assert pc.position == merc.POS_RESTING
    assert pc.on == chair.instance_id
    assert discord.drain() == []


def test_extract_occupied_furniture_clears_bystanders_on(booted_world, discord):
    """Stock obj_from_room (handler.c ~1731-1737) walks every character in
    the room and clears ch->on for anyone sitting on the object being
    removed. Room.get() only cleared the departing instance's own .on, never
    a bystander's, so purging/extracting occupied furniture left a seated
    PC's ch.on pointing at a deleted id and the next look KeyError'd."""
    room = _room(merc.ROOM_VNUM_ALTAR)
    sitter = make_pc(name="Sitter2", room_vnum=merc.ROOM_VNUM_ALTAR)
    looker = make_pc(name="Looker3", room_vnum=merc.ROOM_VNUM_ALTAR)
    chair = _furniture(room, "chairF11", FurnitureFlag.SIT_ON)

    run(sitter, "sit chairF11")
    assert sitter.on == chair.instance_id

    chair.extract()

    assert sitter.on is None
    out = run(looker, "look")
    assert "sitting here" in out
    assert discord.drain() == []


def test_stand_clears_on(booted_world, discord):
    room = _room(merc.ROOM_VNUM_ALTAR)
    pc = make_pc(name="Stander1", room_vnum=merc.ROOM_VNUM_ALTAR)
    chair = _furniture(room, "chairF10", FurnitureFlag.SIT_ON)

    run(pc, "sit chairF10")
    assert pc.on == chair.instance_id

    out = run(pc, "stand")
    assert pc.position == merc.POS_STANDING
    assert pc.on is None
    assert discord.drain() == []
