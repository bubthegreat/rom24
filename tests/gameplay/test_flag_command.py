"""Task 5: `flag` command completeness.

Stock reference: flags.c do_flag. Two bugs:

1. The `=` branch iterated ``victim.<field>.flags`` (a dict keyed by flag
   name -> flag_type) as if the keys themselves were flag_type objects,
   then read ``old_flag.bit`` off the (string) key. That raised
   AttributeError for every field, the moment the field already had any
   flag set.
2. Field matching used ``arg3.startswith("resist")`` -- requiring the
   FULL field name to be typed -- instead of stock's
   ``str_prefix(arg3, "resist")`` direction, where the typed word must be
   a PREFIX of the field name. That broke abbreviations like "res"/"imm".
"""
from helpers import make_pc, spawn_mob, run

from rom24 import merc


def test_flag_plr_equals_sets_flag_without_crashing(booted_world):
    """flag char <pc> plr = holylight must not raise AttributeError, and
    must set exactly the typed flag (plus whatever non-settable/sticky
    bits -- eg. the default PLR_NOSUMMON -- were already set, per stock's
    preserve rule for non-settable flags)."""
    target = make_pc(name="Flagtarget5a")
    wizard = make_pc(name="Flagwizard5a", level=merc.L4)

    before = target.act.bits
    assert not target.act.is_set(merc.PLR_HOLYLIGHT)

    out = run(wizard, "flag char flagtarget5a plr = holylight")

    assert target.act.is_set(merc.PLR_HOLYLIGHT), out
    assert target.act.bits == before | merc.PLR_HOLYLIGHT


def test_flag_mob_resist_abbreviation_adds(booted_world):
    """flag mob <mob> res + fire: "res" must prefix-match the "resist"
    field (stock str_prefix(arg3, "resist")), not the reverse."""
    wizard = make_pc(name="Flagwizard5b", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    # Unique name: the default room is shared across the whole test
    # session, so a generic keyword like "cityguard" would match a
    # leftover mob from an earlier test instead of this one.
    mob.name = "cityguard5b"

    assert not mob.res_flags.is_set(merc.IMM_FIRE)

    out = run(wizard, "flag mob cityguard5b res + fire")

    assert mob.res_flags.is_set(merc.IMM_FIRE), out


def test_flag_act_equals_does_not_crash_with_existing_flags(booted_world):
    """flag mob <mob> act = aggressive: the `=` branch iterated
    ``victim.act.flags`` (a dict of name -> flag_type) as if the dict
    KEYS were flag_type objects, then read ``old_flag.bit`` off the
    (string) key -- AttributeError, as soon as any act flag was already
    set."""
    wizard = make_pc(name="Flagwizard5d", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    mob.name = "cityguard5d"

    run(wizard, "flag mob cityguard5d act +sentinel")
    assert mob.act.is_set(merc.ACT_SENTINEL)

    out = run(wizard, "flag mob cityguard5d act = aggressive")

    assert mob.act.is_set(merc.ACT_AGGRESSIVE), out
    assert not mob.act.is_set(merc.ACT_SENTINEL), out


def test_flag_mob_immunity_abbreviation_removes(booted_world):
    """flag mob <mob> imm - poison: "imm" must prefix-match the
    "immunity" field."""
    wizard = make_pc(name="Flagwizard5c", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    mob.name = "cityguard5c"

    mob.imm_flags.set_bit(merc.IMM_POISON)
    assert mob.imm_flags.is_set(merc.IMM_POISON)

    out = run(wizard, "flag mob cityguard5c imm - poison")

    assert not mob.imm_flags.is_set(merc.IMM_POISON), out
