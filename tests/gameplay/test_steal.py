"""Task 7: `x = x.rem_bit(...)` corrupts state.

``Bit.rem_bit``/``Bit.set_bit`` mutate the bit field in place and return
``None`` (see ``rom24.bit.Bit.rem_bit``). Several commands assigned that
``None`` back onto the character's flag attribute (``ch.affected_by = ...``),
permanently replacing a working bit field with ``None``. The next access to
that attribute (an ``is_set`` check, a save) then crashes the character.

do_steal failed a steal and corrupted ``ch.affected_by``; do_pardon and
do_log did the same to ``ch.act``. The fix is to call ``rem_bit``/``set_bit``
for their side effect only, never assign the (``None``) result back.
"""
from helpers import make_pc, run, spawn_mob
from rom24 import merc

CITYGUARD = 3068  # midgaard "cityguard guard" -- killable, non-hostile mob


def test_failed_steal_leaves_affected_by_a_working_bit_field(booted_world, discord):
    """A failed steal must not replace ch.affected_by with None.

    Stealing from a PC with no clan is blocked by fight.is_safe before the
    percent roll even happens, so the victim here is an NPC: a non-clan PC
    thief still always fails against it (stock requires clan membership to
    steal from anyone), guaranteeing the failure branch without an RNG patch.
    """
    thief = make_pc(name="Taskstealthief", level=10)
    guard = spawn_mob(CITYGUARD, thief.in_room, level=1)  # weak retaliation hit
    thief.affected_by.set_bit(merc.AFF_SNEAK)
    assert thief.affected_by.is_set(merc.AFF_SNEAK)

    out = run(thief, "steal dagger guard")

    assert "Oops." in out, out
    assert thief.affected_by is not None, "affected_by was replaced with None"
    assert not thief.affected_by.is_set(merc.AFF_SNEAK), "AFF_SNEAK still set after a failed steal"
    # A working bit field answers is_set for anything, not just AFF_SNEAK.
    assert thief.affected_by.is_set(merc.AFF_CHARM) == 0
    assert discord.drain() == []


def test_pardon_killer_clears_flag_and_leaves_act_intact(booted_world):
    """pardon <pc> killer clears PLR_KILLER without corrupting ch.act."""
    victim = make_pc(name="Taskpardonee", level=10)
    god = make_pc(name="Taskpardoner", level=60, room_vnum=victim.in_room.vnum)
    victim.act.set_bit(merc.PLR_KILLER)
    assert victim.act.is_set(merc.PLR_KILLER)

    out = run(god, "pardon taskpardonee killer")

    assert "Killer flag removed." in out, out
    assert victim.act is not None, "act was replaced with None"
    assert not victim.act.is_set(merc.PLR_KILLER)
    # act is still a working bit field for other flags too.
    assert victim.act.is_set(merc.PLR_THIEF) == 0


def test_pardon_thief_clears_flag_and_leaves_act_intact(booted_world):
    """pardon <pc> thief clears PLR_THIEF without corrupting ch.act."""
    victim = make_pc(name="Taskpardonthief", level=10)
    god = make_pc(name="Taskpardonerthief", level=60, room_vnum=victim.in_room.vnum)
    victim.act.set_bit(merc.PLR_THIEF)
    assert victim.act.is_set(merc.PLR_THIEF)

    out = run(god, "pardon taskpardonthief thief")

    assert "Thief flag removed." in out, out
    assert victim.act is not None, "act was replaced with None"
    assert not victim.act.is_set(merc.PLR_THIEF)


def test_log_toggles_without_corrupting_act(booted_world):
    """log <pc> toggles PLR_LOG on then off, never leaving ch.act as None."""
    god = make_pc(name="Tasklogger", level=60)
    victim = make_pc(name="Taskwatched", level=10, room_vnum=god.in_room.vnum)

    out_on = run(god, "log taskwatched")
    assert "LOG set." in out_on, out_on
    assert victim.act is not None
    assert victim.act.is_set(merc.PLR_LOG)

    out_off = run(god, "log taskwatched")
    assert "LOG removed." in out_off, out_off
    assert victim.act is not None, "act was replaced with None"
    assert not victim.act.is_set(merc.PLR_LOG)


def test_quote_off_leaves_comm_intact(booted_world):
    """do_quote also assigned rem_bit's None result, onto a typo'd ch.commm.

    Fixing the assignment also removes the stray ``ch.commm`` attribute
    bug: there is now exactly one attribute, ``ch.comm``, and it stays a
    working bit field.
    """
    pc = make_pc(name="Taskquoter", level=10)
    pc.comm.set_bit(merc.COMM_NOQUOTE)

    out = run(pc, "quote hello")

    assert "Quote channel is now ON." not in out  # argument form, not toggle form
    assert pc.comm is not None, "comm was replaced with None"
    assert not pc.comm.is_set(merc.COMM_NOQUOTE)
    assert not hasattr(pc, "commm"), "stray typo'd ch.commm attribute present"
