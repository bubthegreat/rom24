"""Parity wave 4, Task 13 (the spell and skill sweeps): differences the
lockstep sweeps found in the port's spells and skills.

Each test fails on the port code before its fix, for the reason its
docstring gives, and cites the stock line.
"""
import pytest

from helpers import _room, make_pc, run, spawn_item, spawn_mob
from rom24 import game_utils, instance, merc

ROOM = 3008  # The Defunct Reception: empty, lit, indoors, not safe
FAR_ROOM = 3005  # The Temple Square
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
BAG = 3032  # midgaard "a bag", a container


def _gone(*things):
    for thing in things:
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            if thing.instance_id in instance.items:
                thing.extract()
            continue
        if thing.instance_id in instance.characters:
            thing.fighting = None
            thing.extract(True)


def _caster(name, level=30, guild="mage", room_vnum=ROOM, spells=()):
    pc = make_pc(name=name, guild=guild, level=level, room_vnum=room_vnum)
    pc.mana = pc.max_mana = 5000
    pc.hit = pc.max_hit = 500
    for spell in spells:
        pc.learned[spell] = 100
    return pc


def _pin_percent(monkeypatch, value):
    real = game_utils.number_range

    def fake(a, b):
        if (a, b) == (1, 100):
            return value
        return real(a, b)

    monkeypatch.setattr(game_utils, "number_range", fake)


# --- spells_10: locate object, an object an unseen character carries -----------
#
# Stock obj->in_room is set only by obj_to_room (handler.c 1773-1781);
# obj_to_char (1463) and obj_to_obj (1793) set it to NULL. So when
# spell_locate_object (magic.c 3612-3626) cannot see the carrier, the
# "else" line reads in_obj->in_room == NULL and prints "one is in
# somewhere". The port's item.in_room walks up through the carrier to
# its room, so it named the carrier's room (spells_10 step 642: "One is
# in Along a Windy Trail on the Rim of the Valley").


@pytest.mark.parametrize("bagged", [False, True])
def test_locate_object_carried_by_an_unseen_character_is_somewhere(monkeypatch, discord, booted_world, bagged):
    """magic.c 3612-3626: carried, and the carrier unseen: "One is in somewhere"."""
    _pin_percent(monkeypatch, 1)
    pc = _caster("Locunseen", spells=["locate object"])
    mob = spawn_mob(CITYGUARD, _room(FAR_ROOM))
    mob.affected_by.set_bit(merc.AFF_INVISIBLE)
    bag = spawn_item(BAG, mob) if bagged else None
    thing = spawn_item(SWORD, bag if bagged else mob)
    thing.name = "zzunseenthing"
    try:
        out = run(pc, "cast 'locate object' zzunseenthing")
        assert out == "One is in somewhere\n", out
        assert discord.drain() == []
    finally:
        _gone(thing, bag, mob, pc)


def test_locate_object_in_a_container_on_the_floor_names_the_room(monkeypatch, discord, booted_world):
    """magic.c 3609-3625: the outermost container lies in a room, so its
    in_room names that room."""
    _pin_percent(monkeypatch, 1)
    pc = _caster("Locbagged", spells=["locate object"])
    bag = spawn_item(BAG, _room(FAR_ROOM))
    thing = spawn_item(SWORD, bag)
    thing.name = "zzbaggedthing"
    try:
        out = run(pc, "cast 'locate object' zzbaggedthing")
        assert out == "One is in %s\n" % _room(FAR_ROOM).name, out
        assert discord.drain() == []
    finally:
        _gone(thing, bag, pc)
