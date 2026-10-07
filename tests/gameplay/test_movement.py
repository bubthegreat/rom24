"""Tier 1: movement — a direction moves you; a closed door blocks you.

Smoke only proves 'north' does not raise. These assert the player actually
changes rooms, and that a closed exit stops the move instead of silently
teleporting through it.
"""
from helpers import make_pc, spawn_mob, run
from rom24 import handler_room, merc, settings


def test_move_changes_room(booted_world):
    """Walking a valid exit moves the player into the target room."""
    pc = make_pc(name="Walker", room_vnum=3001)   # Temple of Mota
    before = pc.in_room.instance_id
    run(pc, "south")
    assert pc.in_room.instance_id != before, "south did not change rooms"


def test_closed_door_blocks_movement(booted_world):
    """A closed exit refuses the move and leaves the player in place."""
    pc = make_pc(name="Doortester", room_vnum=3001)
    room = pc.in_room
    pexit = room.exit[merc.DIR_SOUTH]
    pexit.exit_info.set_bit(merc.EX_CLOSED)
    try:
        before = pc.in_room.instance_id
        out = run(pc, "south")
        assert pc.in_room.instance_id == before, "moved through a closed door"
        assert "closed" in out.lower(), "no 'closed' message: %r" % out
    finally:
        pexit.exit_info.rem_bit(merc.EX_CLOSED)


def test_flee_moves_pc_stops_fighting_and_loses_exp(booted_world, discord, monkeypatch, tmp_path):
    """Stock fight.c do_flee: a fighting PC flees through a valid exit, ends
    up in a different room, is no longer fighting, and loses 10 exp.

    ``ch.in_environment = ...`` is a no-op (there is no such attribute), so
    this used to announce "has fled" in the new room instead of the old one;
    fix it to use ``ch.environment`` (stock temporarily moves ch->in_room)."""
    monkeypatch.setattr(settings, "PLAYER_DIR", str(tmp_path))  # gain_exp may autosave
    pc = make_pc(name="Fleer", room_vnum=3001, level=10)  # Temple of Mota
    victim = spawn_mob(3068, pc.in_room, level=1)
    pc.fighting = victim
    victim.fighting = pc
    pc.position = merc.POS_FIGHTING
    victim.position = merc.POS_FIGHTING
    exp_before = pc.exp = 2000  # above the level floor, well below the next level-up
    before_room = pc.in_room.instance_id
    # Force a known, open exit (south, matching test_move_changes_room).
    monkeypatch.setattr(handler_room, "number_door", lambda *a, **k: merc.DIR_SOUTH)

    out = run(pc, "flee")

    assert discord.drain() == []
    assert pc.in_room.instance_id != before_room, "flee did not move the pc"
    assert pc.fighting is None, "flee did not stop fighting"
    assert "you flee from combat" in out.lower(), "no flee message: %r" % out
    assert pc.exp == exp_before - 10, "flee did not deduct the stock 10 exp"


def test_flee_announces_in_the_room_fled_from(booted_world, discord, monkeypatch):
    """Stock do_flee temporarily points ch->in_room at the old room so
    "$n has fled!" is announced there, then restores it. ``ch.in_environment
    = ...`` is a no-op, so the message used to land in the new room instead
    (ch had already moved by the time it fired)."""
    pc = make_pc(name="Fleeannouncer", room_vnum=3001, level=10)
    witness_old = make_pc(name="Leftbehind", room_vnum=3001)
    witness_new = make_pc(name="Metatdoor", room_vnum=3005)  # south of 3001
    victim = spawn_mob(3068, pc.in_room, level=1)
    pc.fighting = victim
    victim.fighting = pc
    pc.position = merc.POS_FIGHTING
    victim.position = merc.POS_FIGHTING
    monkeypatch.setattr(handler_room, "number_door", lambda *a, **k: merc.DIR_SOUTH)

    run(pc, "flee")

    assert discord.drain() == []
    assert "has fled" in "".join(witness_old.captured).lower(), (
        "the room fled FROM should see the flee announcement"
    )
    assert "has fled" not in "".join(witness_new.captured).lower(), (
        "the room fled TO should not see the flee announcement"
    )
