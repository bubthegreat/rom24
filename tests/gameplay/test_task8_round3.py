"""Task 8 fix round 3: bugs found and ruled in during round 2.

Item 1: Room.put ran spread_plague before it set the carrier's environment.
When a bystander caught the plague, act("$n shivers...") asked the carrier
can_see, which read carrier.in_room (still None) and crashed the move.
Stock char_to_room (handler.c:1376) links the character into the room first
and spreads the plague last.

Items 2-3: fight.death_cry (stock fight.c:1552).
- Case 1 has no ``break`` of its own: when ``ch->material`` is set, it falls
  through into case 2 (guts). ``material`` is a char pointer. new_char()
  leaves it NULL for players, and create_mobile always sets it, so only a
  player gets "splatters blood" and a mob falls through.
- Stock always obj_to_room()s the body part. Only the poison/trash change is
  limited to ITEM_FOOD.
"""
import random

from helpers import _room, make_pc, run, spawn_mob
from rom24 import fight, handler_game, handler_magic, instance, merc

CITYGUARD = 3068


def _gone(ch):
    if ch.instance_id in instance.characters:
        ch.extract(True)


# --- 1. plague carrier entering a room ----------------------------------------


def test_plague_carrier_walks_in_and_infects_a_bystander(
    monkeypatch, discord, booted_world
):
    host = make_pc(name="Plaguewalker31", room_vnum=3001, level=10)
    host.affect_add(
        handler_game.AFFECT_DATA(
            where=merc.TO_AFFECTS,
            type="plague",
            level=10,
            duration=10,
            location=merc.APPLY_STR,
            modifier=-5,
            bitvector=merc.AFF_PLAGUE,
        )
    )
    host.move = 100
    destination = instance.rooms[host.in_room.exit[merc.DIR_SOUTH].to_room]
    bystander = make_pc(name="Plaguebystander31", room_vnum=destination.vnum, level=10)
    monkeypatch.setattr(handler_magic, "saves_spell", lambda *a, **k: False)
    monkeypatch.setattr(random, "getrandbits", lambda bits: 0)  # number_bits(6) == 0
    try:
        run(host, "south")

        assert discord.drain() == []
        assert host.in_room is destination
        assert host.instance_id in destination.people
        caught = next(a for a in bystander.affected if a.type == "plague")
        assert caught.level == 9  # af->level - 1
        assert "You feel hot and feverish." in "".join(bystander.captured)
        assert "Plaguebystander31 shivers and looks very ill." in "".join(host.captured)
    finally:
        _gone(host)
        _gone(bystander)


# --- 2-3. death_cry --------------------------------------------------------------


def _death_cry(monkeypatch, victim, bits):
    """Run death_cry with number_bits(4) pinned to `bits`. Return what an
    observer in the room saw and the items it left in the room."""
    room = victim.in_room
    observer = make_pc(name="Deathcrywitness3%d" % bits, room_vnum=room.vnum)
    before = set(room.items)
    monkeypatch.setattr(random, "getrandbits", lambda n: bits)
    try:
        fight.death_cry(victim)
        left = [instance.items[i] for i in room.items if i not in before]
        return "".join(observer.captured), left
    finally:
        _gone(observer)


def test_death_cry_case_one_mob_falls_through_to_guts(monkeypatch, booted_world):
    mob = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_LIMBO), level=10)
    assert mob.parts.is_set(merc.PART_GUTS)
    left = []
    try:
        out, left = _death_cry(monkeypatch, mob, 1)

        assert "guts all over the floor" in out
        assert "splatters blood" not in out
        assert [item.vnum for item in left] == [merc.OBJ_VNUM_GUTS]
    finally:
        for item in left:
            item.extract()
        _gone(mob)


def test_death_cry_case_one_player_splatters_blood(monkeypatch, booted_world):
    pc = make_pc(name="Bleeder32", room_vnum=merc.ROOM_VNUM_LIMBO, level=10)
    try:
        out, left = _death_cry(monkeypatch, pc, 1)

        assert "Bleeder32 splatters blood on your armor." in out
        assert left == []
    finally:
        _gone(pc)


def test_death_cry_puts_a_non_food_part_in_the_room(monkeypatch, booted_world):
    """Case 3: the severed head (OBJ_VNUM_SEVERED_HEAD) is ITEM_TRASH."""
    mob = spawn_mob(CITYGUARD, _room(merc.ROOM_VNUM_LIMBO), level=10)
    assert mob.parts.is_set(merc.PART_HEAD)
    left = []
    try:
        out, left = _death_cry(monkeypatch, mob, 3)

        assert "severed head plops on the ground" in out
        assert [item.vnum for item in left] == [merc.OBJ_VNUM_SEVERED_HEAD]
        head = left[0]
        assert head.item_type == merc.ITEM_TRASH
        assert head.short_descr == "the head of %s" % mob.short_descr
        assert 4 <= head.timer <= 7
    finally:
        for item in left:
            item.extract()
        _gone(mob)
