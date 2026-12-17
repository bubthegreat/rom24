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
from rom24.flags import AffectFlag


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
    _add_affect(pc, "sneak", merc.APPLY_NONE, 0, 30, bitvector=AffectFlag.SNEAK)

    out = run(pc, "affects")

    # Stock handler.c affect_to_char 1109-1110 puts the newest affect at
    # the head of ch->affected, so sneak (added last) is listed first.
    assert out == (
        "You are affected by the following spells:\n"
        "Spell: %-15s: modifies none by 0 for 30 hours\n"
        "Spell: %-15s: modifies armor class by -20 for 24 hours\n"
    ) % ("sneak", "armor")
    assert discord.drain() == []


def test_affects_hides_details_below_level_20(booted_world, discord):
    """Below level 20, stock shows only the spell name, no details."""
    pc = make_pc(name="Novicesensor", level=15, room_vnum=3001)
    _add_affect(pc, "armor", merc.APPLY_AC, -20, 24)

    out = run(pc, "affects")

    assert out == "You are affected by the following spells:\nSpell: %-15s\n" % "armor"
    assert discord.drain() == []


def test_affects_same_type_pair_at_level_20_shows_22_spaces(booted_world, discord):
    """Task 10 brief item 2: stock's `paf_last` check collapses a second
    affect of the same type onto its own line, replacing "Spell: %-15s"
    (22 characters: 7 + a 15-wide field) with 22 literal spaces, so the
    detail columns still line up."""
    pc = make_pc(name="Doubleaffected20", level=30, room_vnum=3001)
    _add_affect(pc, "armor", merc.APPLY_AC, -20, 24)
    _add_affect(pc, "armor", merc.APPLY_AC, -5, 12)

    out = run(pc, "affects")

    # Newest first (handler.c affect_to_char 1109-1110): the -5 affect
    # was added last.
    assert out == (
        "You are affected by the following spells:\n"
        "Spell: %-15s: modifies armor class by -5 for 12 hours\n"
        "%s: modifies armor class by -20 for 24 hours\n"
    ) % ("armor", " " * 22)
    assert discord.drain() == []


def test_affects_same_type_pair_below_level_20_is_skipped(booted_world, discord):
    """Task 10 brief item 2: below level 20, stock `continue`s instead,
    so a second affect of the same type prints nothing at all -- not even
    a blank line."""
    pc = make_pc(name="Doubleaffected15", level=15, room_vnum=3001)
    _add_affect(pc, "armor", merc.APPLY_AC, -20, 24)
    _add_affect(pc, "armor", merc.APPLY_AC, -5, 12)

    out = run(pc, "affects")

    assert out == "You are affected by the following spells:\nSpell: %-15s\n" % "armor"
    assert discord.drain() == []


def test_affects_with_no_spells(booted_world, discord):
    pc = make_pc(name="Unaffected", level=10, room_vnum=3001)

    out = run(pc, "affects")

    assert out == "You are not affected by any spells.\n"
    assert discord.drain() == []
