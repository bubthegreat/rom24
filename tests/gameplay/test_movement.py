"""Tier 1: movement — a direction moves you; a closed door blocks you.

Smoke only proves 'north' does not raise. These assert the player actually
changes rooms, and that a closed exit stops the move instead of silently
teleporting through it.
"""
from helpers import _room, make_pc, run, spawn_mob

from rom24 import game_utils, merc, settings
from rom24.flags import ExitFlag, RoomFlag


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
    pexit.exit_info |= ExitFlag.CLOSED
    try:
        before = pc.in_room.instance_id
        out = run(pc, "south")
        assert pc.in_room.instance_id == before, "moved through a closed door"
        assert "closed" in out.lower(), "no 'closed' message: %r" % out
    finally:
        pexit.exit_info &= ~ExitFlag.CLOSED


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
    monkeypatch.setattr(game_utils, "number_door", lambda: merc.DIR_SOUTH)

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
    monkeypatch.setattr(game_utils, "number_door", lambda: merc.DIR_SOUTH)

    run(pc, "flee")

    assert discord.drain() == []
    assert "has fled" in "".join(witness_old.captured).lower(), (
        "the room fled FROM should see the flee announcement"
    )
    assert "has fled" not in "".join(witness_new.captured).lower(), (
        "the room fled TO should not see the flee announcement"
    )


def test_school_room_north_exit_is_open_to_a_fresh_low_level_pc(booted_world):
    """Task 10 carry-in 5: the school entrance's north exit "reportedly
    blocks fresh PCs." Stock's own room data (area/school.are #ROOMS
    #3700, D0: `0 0 3757`) has flags 0, key 0 -- no door, nothing to
    unlock -- and the port's src/areas/mud_school/rooms.json exit[0] for
    vnum 3700 matches exactly (exit_info.bits == 0, to_room_vnum == 3757).
    The room's "You may not pass these doors once you have passed level
    5" text is flavor only; stock has no door/level/class guard enforcing
    it anywhere in db.c/comm.c, and this port adds none either. A fresh,
    level-1 PC must be able to walk north."""
    pc = make_pc(name="Schoolnorther", room_vnum=merc.ROOM_VNUM_SCHOOL, level=1)
    out = run(pc, "north")
    assert pc.in_room.vnum == 3757, "a fresh level-1 PC could not go north: %r" % out


def test_goto_announces_custom_bamfout_and_bamfin_for_a_pc(booted_world, discord):
    """Task 10 carry-in 10: do_goto tested ``ch.is_npc() and ch.bamfout``, the
    inverse of stock's ``ch->pcdata != NULL`` (act_wiz.c ~954, ~969), so a PC's
    own custom bamfout/bamfin never showed; only an NPC's would (and NPCs
    never have pcdata, so stock would never take that branch for them
    either). A PC immortal with bamfout/bamfin set must have them shown to
    witnesses in both rooms, not the generic swirling-mist text."""
    pc = make_pc(name="Gotobamfer", room_vnum=3001, level=52)
    pc.bamfout = "Gotobamfer vanishes in a puff of smoke."
    pc.bamfin = "Gotobamfer appears in a puff of smoke."
    witness_old = make_pc(name="Gotowitnessold", room_vnum=3001)
    witness_new = make_pc(name="Gotowitnessnew", room_vnum=3005)

    run(pc, "goto 3005")

    assert discord.drain() == []
    old_out = "".join(witness_old.captured)
    new_out = "".join(witness_new.captured)
    assert "vanishes in a puff of smoke" in old_out, (
        "custom bamfout not shown to the room left behind: %r" % old_out
    )
    assert "swirling mist" not in old_out
    assert "appears in a puff of smoke" in new_out, (
        "custom bamfin not shown to the room arrived in: %r" % new_out
    )
    assert "swirling mist" not in new_out


def test_violate_enters_a_private_room_with_custom_bamfout_and_bamfin(
    booted_world, discord
):
    """Fix round 1, item 5: do_violate.py referenced a nonexistent
    ``ch.pcdata`` (AttributeError-prone) and called ``ch.get()`` /
    ``ch.put(location)`` instead of ``location.put(ch.in_room.get(ch))``
    (do_goto.py's pattern). Stock act_wiz.c do_violate is otherwise
    do_goto's twin, except it REQUIRES the destination to already be
    private (refusing "That room isn't private, use goto." instead), and
    skips do_goto's own private-room guard on the way out. End to end: an
    immortal violates into a private room and the right messages and
    move land."""
    imm = make_pc(name="Violateimm", room_vnum=3001, level=60)
    imm.bamfout = "Violateimm vanishes in a puff of smoke."
    imm.bamfin = "Violateimm appears in a puff of smoke."
    witness_old = make_pc(name="Violatewitold", room_vnum=3001)
    target_room = _room(3005)
    witness_new = make_pc(name="Violatewitnew", room_vnum=3005)
    target_room.room_flags |= RoomFlag.IMP_ONLY  # always private, any headcount
    try:
        out = run(imm, "violate 3005")

        assert discord.drain() == []
        assert imm.in_room.vnum == 3005, "violate did not move the immortal: %r" % out
        old_out = "".join(witness_old.captured)
        new_out = "".join(witness_new.captured)
        assert "vanishes in a puff of smoke" in old_out, (
            "custom bamfout not shown to the room left behind: %r" % old_out
        )
        assert "swirling mist" not in old_out
        assert "appears in a puff of smoke" in new_out, (
            "custom bamfin not shown to the room arrived in: %r" % new_out
        )
        assert "swirling mist" not in new_out
    finally:
        target_room.room_flags &= ~RoomFlag.IMP_ONLY


def test_violate_refuses_a_room_that_is_not_private(booted_world, discord):
    """Stock's own guard (the opposite of do_goto's): violate refuses a
    destination that is not private."""
    imm = make_pc(name="Violaterefused", room_vnum=3001, level=60)

    out = run(imm, "violate 3005")

    assert "That room isn't private, use goto." in out, out
    assert imm.in_room.vnum == 3001, "violate moved into a non-private room"
    assert discord.drain() == []
