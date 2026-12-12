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
from rom24.flags import ActFlag, AffectFlag, ImmFlag, PlrFlag


def test_flag_plr_equals_sets_flag_without_crashing(booted_world):
    """flag char <pc> plr = holylight must not raise AttributeError, and
    must set exactly the typed flag (plus whatever non-settable/sticky
    bits -- eg. the default PLR_NOSUMMON -- were already set, per stock's
    preserve rule for non-settable flags)."""
    target = make_pc(name="Flagtarget5a")
    wizard = make_pc(name="Flagwizard5a", level=merc.L4)

    before = target.act
    assert not target.act & PlrFlag.HOLYLIGHT

    out = run(wizard, "flag char flagtarget5a plr = holylight")

    assert target.act & PlrFlag.HOLYLIGHT, out
    assert target.act == before | PlrFlag.HOLYLIGHT


def test_flag_mob_resist_abbreviation_adds(booted_world):
    """flag mob <mob> res + fire: "res" must prefix-match the "resist"
    field (stock str_prefix(arg3, "resist")), not the reverse."""
    wizard = make_pc(name="Flagwizard5b", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    # Unique name: the default room is shared across the whole test
    # session, so a generic keyword like "cityguard" would match a
    # leftover mob from an earlier test instead of this one.
    mob.name = "cityguard5b"

    assert not mob.res_flags & ImmFlag.FIRE

    out = run(wizard, "flag mob cityguard5b res + fire")

    assert mob.res_flags & ImmFlag.FIRE, out


def test_flag_act_equals_does_not_crash_with_existing_flags(booted_world):
    """flag mob <mob> act = aggressive: the `=` branch iterated
    ``victim.act.flags`` (a dict of name -> flag_type) as if the dict
    KEYS were flag_type objects, then read ``old_flag.bit`` off the
    (string) key -- AttributeError, as soon as any act flag was already
    set."""
    wizard = make_pc(name="Flagwizard5d", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    mob.name = "cityguard5d"

    run(wizard, "flag mob cityguard5d act + sentinel")
    assert mob.act & ActFlag.SENTINEL

    out = run(wizard, "flag mob cityguard5d act = aggressive")

    assert mob.act & ActFlag.AGGRESSIVE, out
    assert not mob.act & ActFlag.SENTINEL, out


def test_flag_act_on_a_pc_is_refused_with_stock_message(booted_world):
    """Task 10 carry-in 3: flags.c do_flag's act branch refuses a PC with
    "Use plr for PCs.\\n" (flags.c ~105) and never touches the flags."""
    wizard = make_pc(name="Flagwizard10a", level=merc.L4)
    target = make_pc(name="Flagtarget10a")
    before = target.act

    out = run(wizard, "flag char flagtarget10a act + sentinel")

    assert "Use plr for PCs." in out, out
    assert target.act == before


def test_flag_plr_on_an_npc_is_refused_with_stock_message(booted_world):
    """flags.c ~117: the plr branch refuses an NPC with "Use act for
    NPCs.\\n"."""
    wizard = make_pc(name="Flagwizard10b", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    mob.name = "cityguard10b"
    before = mob.act

    out = run(wizard, "flag mob cityguard10b plr + holylight")

    assert "Use act for NPCs." in out, out
    assert mob.act == before


def test_flag_form_on_a_pc_is_refused_with_stock_message(booted_world):
    """flags.c ~153: form can't be set on a PC."""
    wizard = make_pc(name="Flagwizard10c", level=merc.L4)
    target = make_pc(name="Flagtarget10c")

    out = run(wizard, "flag char flagtarget10c form + animal")

    assert "Form can't be set on PCs." in out, out


def test_flag_parts_on_a_pc_is_refused_with_stock_message(booted_world):
    """flags.c ~165: parts can't be set on a PC."""
    wizard = make_pc(name="Flagwizard10d", level=merc.L4)
    target = make_pc(name="Flagtarget10d")

    out = run(wizard, "flag char flagtarget10d parts + head")

    assert "Parts can't be set on PCs." in out, out


def test_flag_comm_on_an_npc_is_refused_with_stock_message(booted_world):
    """flags.c ~177: comm can't be set on an NPC."""
    wizard = make_pc(name="Flagwizard10e", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    mob.name = "cityguard10e"

    out = run(wizard, "flag mob cityguard10e comm + quiet")

    assert "Comm can't be set on NPCs." in out, out


def test_flag_unknown_flag_name_aborts_with_stock_message(booted_world):
    """flags.c ~206: an unrecognized flag word aborts the whole command
    with "That flag doesn't exist!\\n", changing nothing."""
    wizard = make_pc(name="Flagwizard10f", level=merc.L4)
    target = make_pc(name="Flagtarget10f")
    before = target.act

    out = run(wizard, "flag char flagtarget10f plr + nosuchflagexists")

    assert "That flag doesn't exist!" in out, out
    assert target.act == before


def test_flag_bare_toggle_flips_the_named_flag(booted_world):
    """flags.c ~228-234: with no +/-/= operator, each marked flag toggles:
    off becomes on, on becomes off. "permit" is the only plr flag stock
    marks settable=TRUE (tables.c plr_flags); every other one (eg.
    holylight) is sticky once on (flags.c's `!settable && IS_SET(old,...)`
    guard keeps it set), so toggling it back off is not a valid probe."""
    wizard = make_pc(name="Flagwizard10g", level=merc.L4)
    target = make_pc(name="Flagtarget10g")
    assert not target.act & PlrFlag.PERMIT

    run(wizard, "flag char flagtarget10g plr permit")
    assert target.act & PlrFlag.PERMIT

    run(wizard, "flag char flagtarget10g plr permit")
    assert not target.act & PlrFlag.PERMIT


def test_flag_mob_immunity_abbreviation_removes(booted_world):
    """flag mob <mob> imm - poison: "imm" must prefix-match the
    "immunity" field."""
    wizard = make_pc(name="Flagwizard5c", level=merc.L4)
    mob = spawn_mob(3068, wizard.in_room)
    mob.name = "cityguard5c"

    mob.imm_flags |= ImmFlag.POISON
    assert mob.imm_flags & ImmFlag.POISON

    out = run(wizard, "flag mob cityguard5c imm - poison")

    assert not mob.imm_flags & ImmFlag.POISON, out


def test_flag_does_not_know_the_omni_flag(booted_world):
    """Omni is the port's own flag (the omni command toggles it), and stock's
    plr_flags has no such name."""
    target = make_pc(name="Flagtarget5omni")
    wizard = make_pc(name="Flagwizard5omni", level=merc.L4)
    before = target.act

    out = run(wizard, "flag char flagtarget5omni plr + omni")

    assert "That flag doesn't exist!" in out
    assert target.act == before


def test_changing_a_mobs_flags_leaves_its_template_and_its_kin_alone(booted_world):
    from rom24 import instance

    wizard = make_pc(name="Flagwizard5kin", level=merc.L4)
    mob, kin = (spawn_mob(3020, wizard.in_room) for _ in range(2))
    template = instance.npc_templates[3020]
    before = int(template.affected_by)
    try:
        kin.affected_by |= AffectFlag.PLAGUE
        assert not mob.affected_by & AffectFlag.PLAGUE
        assert template.affected_by == before
    finally:
        mob.extract(True)
        kin.extract(True)


def test_a_rooms_flags_take_and_show_any_number(booted_world):
    """act_wiz.c do_rset stores the number as typed, and do_rstat prints it
    with %d."""
    wizard = make_pc(name="Flagwizard5room", level=merc.MAX_LEVEL)
    room = wizard.in_room
    before = room.room_flags
    try:
        run(wizard, "set room %d flags -1" % room.vnum)
        assert room.room_flags == -1
        assert "Room flags: -1." in run(wizard, "rstat")
    finally:
        room.room_flags = before
