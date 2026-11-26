"""`flag` cannot give a player the npc bit (wave 7, Task 15).

Stock do_flag (flags.c 215-221) keeps a bit whose table entry is not
settable when the bit is already set: `flag` cannot clear it. But a marked
non-settable bit that is not set yet still goes through the op switch
(flags.c 223-239), so `flag` can set it. merc.h says of PLR_IS_NPC
"Don't EVER set". A Pc that holds it reads as an NPC (Living.is_npc), and
the NPC branches then read attributes a Pc does not have. Stock would read
the player's NULL pIndexData.

The port refuses that one bit: the npc entry of the act and plr tables is
neither set nor cleared by `flag`. Every other non-settable plr bit (killer,
thief, holylight and the rest) keeps stock's behavior: `flag` sets it, and
cannot clear it. The imm_punish, fight_specs and imm_world sweeps type those.
"""
from helpers import make_pc, run, spawn_mob

from rom24 import merc, tables


def test_plus_npc_on_a_player_changes_nothing(booted_world):
    wizard = make_pc(name="Flagwiz15a", level=merc.L4)
    target = make_pc(name="Flagtgt15a")
    before = target.act.bits

    out = run(wizard, "flag char flagtgt15a plr + npc")

    # Stock do_flag prints nothing once it has a valid target and field
    # (flags.c 242-243 store the bits and return); the refusal prints nothing.
    assert out == ""
    assert target.captured == []
    assert not target.act.is_set(merc.PLR_IS_NPC)
    assert not target.is_npc()
    assert target.act.bits == before


def test_toggling_npc_on_a_player_changes_nothing(booted_world):
    wizard = make_pc(name="Flagwiz15b", level=merc.L4)
    target = make_pc(name="Flagtgt15b")
    before = target.act.bits

    out = run(wizard, "flag char flagtgt15b plr npc")

    assert out == ""
    assert target.captured == []
    assert not target.is_npc()
    assert target.act.bits == before


def test_equals_npc_on_a_player_keeps_only_the_sticky_bits(booted_world):
    """`=` starts from 0 and keeps each set non-settable bit (flags.c
    194-195, 217-221), as before. The marked npc bit is not set."""
    wizard = make_pc(name="Flagwiz15c", level=merc.L4)
    target = make_pc(name="Flagtgt15c")
    before = target.act.bits
    sticky = 0
    for entry in tables.plr_flags.values():
        if not entry.settable and before & entry.bit:
            sticky |= entry.bit

    out = run(wizard, "flag char flagtgt15c plr = npc")

    assert out == ""
    assert not target.is_npc()
    assert target.act.bits == sticky


def test_npc_is_refused_but_killer_is_still_set_as_stock_does(booted_world):
    """killer is not settable either (tables.c plr_flags), and stock sets it
    when it is not set yet. Only the npc bit is refused."""
    wizard = make_pc(name="Flagwiz15d", level=merc.L4)
    target = make_pc(name="Flagtgt15d")
    assert not target.act.is_set(merc.PLR_KILLER)

    run(wizard, "flag char flagtgt15d plr + npc killer")

    assert target.act.is_set(merc.PLR_KILLER)
    assert not target.is_npc()


def test_a_mob_keeps_its_npc_bit(booted_world):
    """A mob's npc bit is set, so flags.c 217-221 keeps it, as before."""
    wizard = make_pc(name="Flagwiz15e", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    mob.name = "cityguard15e"

    run(wizard, "flag mob cityguard15e act = sentinel")
    assert mob.act.is_set(merc.ACT_IS_NPC)
    assert mob.act.is_set(merc.ACT_SENTINEL)

    run(wizard, "flag mob cityguard15e act - npc")
    assert mob.act.is_set(merc.ACT_IS_NPC)
    assert mob.is_npc()

