"""Command dispatch behavior (the front door: interpret -> cmd_table -> ctx)."""

from helpers import make_pc, run

from rom24 import merc
from rom24.flags import AffectFlag


def test_unknown_command_says_huh(booted_world):
    pc = make_pc()
    out = run(pc, "notarealcommandxyz")
    assert "Huh?" in out, "unknown command produced no Huh?: %r" % out


def test_known_command_dispatches(booted_world):
    pc = make_pc()
    out = run(pc, "score")
    assert "Str:" in out or "hit" in out.lower(), "score produced no output: %r" % out


def test_quote_shortcut_says_the_text(booted_world):
    pc = make_pc()
    out = run(pc, "'hello there")
    assert "You say 'hello there'" in out, "quote shortcut mangled text: %r" % out


def test_comma_shortcut_emotes_the_text(booted_world):
    pc = make_pc()
    out = run(pc, ",smiles")
    assert "smiles" in out, "comma shortcut mangled text: %r" % out


def test_abbreviation_g_resolves_to_get_not_goto(booted_world):
    """Stock cmd_table order ranks 'get' ahead of 'goto', 'gain', etc. for a
    'g' prefix. A level 10 mortal can't use goto (L8) anyway, but the port's
    old pack-load order let a seeded 'goto' entry win the prefix match
    first and abort the whole search instead of moving on to 'get'."""
    pc = make_pc(name="Abbrev1", level=10)
    out = run(pc, "g sword")
    assert "Huh" not in out, "abbreviation 'g' produced Huh?: %r" % out
    assert "no such location" not in out.lower(), "abbreviation 'g' resolved to goto: %r" % out
    assert "sword" in out.lower(), "abbreviation 'g' did not dispatch to get: %r" % out


def test_pack_only_command_resolves_by_full_name_and_abbreviation(booted_world):
    """Task 10 brief item 3: a non-stock (pack-only) command is not in
    interp.command_order, so find_command ranks it after every stock
    command, in cmd_table's own (pack load) order. "mfind" is one such
    command (not in stock ROM's cmd_table at all); no stock or other
    pack command starts with "mf", so it must still resolve both by its
    full name and by that unambiguous abbreviation."""
    imm = make_pc(name="Packabbrev", level=60)

    full = run(imm, "mfind cityguard")
    assert "Huh" not in full, "pack-only command's full name did not resolve: %r" % full
    assert "No mobiles by that name." not in full or "[[" in full

    out = run(imm, "mf cityguard")
    assert "Huh" not in out, "pack-only command's abbreviation did not resolve: %r" % out
    assert out == full, "abbreviation 'mf' did not resolve to the same command as 'mfind'"


def test_abbreviation_l_resolves_to_look(booted_world):
    pc = make_pc(name="Abbrev2")
    out = run(pc, "l")
    assert "Huh" not in out, "'l' produced Huh?: %r" % out
    assert "Entrance to Mud School" in out, "'l' did not resolve to look: %r" % out


def test_abbreviation_pu_is_not_purge_for_mortal(booted_world):
    """'put' (level 0) ranks ahead of 'purge' (L4) in stock order, so a
    mortal's 'pu' should resolve to 'put', never to the immortal purge
    command."""
    pc = make_pc(name="Abbrev4", level=10)
    out = run(pc, "pu")
    assert "Ok" not in out and "Ho ho ho" not in out, "'pu' resolved to purge for a mortal: %r" % out
    assert "Put what in what?" in out, "'pu' did not resolve to put: %r" % out


def test_mortal_cannot_run_flag_or_freset(booted_world):
    pc = make_pc(name="Mortal1", level=10)
    out = run(pc, "flag")
    assert "Huh" in out, "mortal ran immortal-only 'flag': %r" % out

    out = run(pc, "freset")
    assert "Huh" in out, "mortal ran immortal-only 'freset': %r" % out


def test_immortal_at_room_look_works(booted_world):
    imm = make_pc(name="Immortal1", level=60)
    out = run(imm, "at %d look" % merc.ROOM_VNUM_SCHOOL)
    assert "Huh" not in out, "immortal 'at' command not recognized: %r" % out
    assert "No such location" not in out, "immortal 'at' command failed: %r" % out


def test_pc_interpret_empty_argument_is_silent_noop(booted_world):
    pc = make_pc(name="Empty1")
    out = run(pc, "   ")
    assert out == "", "whitespace-only input produced output: %r" % out


def test_force_with_whitespace_only_argument_does_not_raise(booted_world):
    """'force <name>   ' used to IndexError on argument[0] in Pc.interpret.
    Stock one_argument skips the spaces after the name, so do_force sees an
    empty command and answers "Force whom to do what?" without forcing."""
    immortal = make_pc(name="Forcer1", level=60)
    target = make_pc(name="Target1", level=10)
    out = run(immortal, "force %s   " % target.name)
    assert "Force whom to do what?" in out, "force did not stop cleanly: %r" % out


def test_blank_line_does_not_remove_hide(booted_world):
    """Stock interp.c (~378-380) returns on a blank argument BEFORE
    REMOVE_BIT(ch->affected_by, AFF_HIDE). A hidden player sending a blank
    line keeps hide; a real command still removes it."""
    pc = make_pc(name="Hider1")
    pc.affected_by |= AffectFlag.HIDE
    run(pc, "   ")
    assert pc.affected_by & AffectFlag.HIDE, "blank line removed AFF_HIDE"

    run(pc, "look")
    assert not pc.affected_by & AffectFlag.HIDE, "'look' did not remove AFF_HIDE"
