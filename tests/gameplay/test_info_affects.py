"""do_affects: stock act_info.c:do_affects.

Task 1 made every affect's ``type`` the spell/skill name string (e.g.
"armor", "sneak") instead of a skill-table object. The port's do_affects
still read ``paf.type.name``, which crashes for every affect now that
``type`` is a plain string.

Stock also gates the "modifies LOC by MOD for N hours" detail behind
``ch->level >= 20`` -- including the duration, which the port printed
unconditionally.
"""
from helpers import make_pc, run
from rom24 import handler_game, merc


def _add_affect(pc, sn, location, modifier, duration, bitvector=0):
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = pc.level
    af.duration = duration
    af.location = location
    af.modifier = modifier
    af.bitvector = bitvector
    pc.affect_add(af)


def test_affects_lists_spells_with_details_at_level_20(booted_world, discord):
    """At level >= 20, stock shows location/modifier/duration for each affect."""
    pc = make_pc(name="Affectseer", level=30, room_vnum=3001)
    _add_affect(pc, "armor", merc.APPLY_AC, -20, 24)
    _add_affect(pc, "sneak", merc.APPLY_NONE, 0, 30, bitvector=merc.AFF_SNEAK)

    out = run(pc, "affects")

    assert out == (
        "You are affected by the following spells:\n"
        "Spell: %-15s: modifies armor class by -20 for 24 hours\n"
        "Spell: %-15s: modifies none by 0 for 30 hours\n"
    ) % ("armor", "sneak")
    assert discord.drain() == []


def test_affects_hides_details_below_level_20(booted_world, discord):
    """Below level 20, stock shows only the spell name, no details."""
    pc = make_pc(name="Novicesensor", level=15, room_vnum=3001)
    _add_affect(pc, "armor", merc.APPLY_AC, -20, 24)

    out = run(pc, "affects")

    assert out == "You are affected by the following spells:\nSpell: %-15s\n" % "armor"
    assert discord.drain() == []


def test_affects_with_no_spells(booted_world, discord):
    pc = make_pc(name="Unaffected", level=10, room_vnum=3001)

    out = run(pc, "affects")

    assert out == "You are not affected by any spells.\n"
    assert discord.drain() == []
