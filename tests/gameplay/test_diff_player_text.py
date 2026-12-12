"""Divergences the player-text differential sweep found (parity wave 5,
Task 9; docs/superpowers/audits/2026-10-13-diff-player_text.md).

Stock ROM 2.4b6 copies a name or a description into its output as it is.
The port's colour pass reads "[[" and "]]" as one bracket each, so text
that `string` (or a player) set must go in through terminal.as_typed.
"""

from rom24 import comm, merc, settings
from rom24.miniboa import terminal

from tests.gameplay.helpers import make_pc, spawn_mob
from tests.gameplay.wire import on_the_wire
from rom24.flags import CommFlag

TEXT = "a ]]b[[ c"
RABBIT = 3709  # school.are "the rabbit"


def _sent(d):
    """What reached d's socket, "\\r\\n" as "\\n"."""
    text = b"".join(d.sock.sent).decode("cp1252").replace("\r\n", "\n")
    d.sock.sent.clear()
    return text


def test_the_battle_prompt_names_a_strung_mob_as_typed(booted_world, monkeypatch):
    """comm.c process_output 1233-1263 (the battle prompt): sprintf("%s %s
    \\n\\r", IS_NPC(victim) ? victim->short_descr : victim->name, wound)
    copies the short description as it is. The sweep's step "Harnessimp:
    kill monster" showed "A ]b[ c has quite a few wounds." on the port and
    "A ]]b[[ c has quite a few wounds." on stock."""
    monkeypatch.setattr(settings, "COLOR_CODES", False)
    pc = make_pc(name="Promptfight", level=10)
    mob = spawn_mob(RABBIT, pc.in_room)
    mob.short_descr = TEXT
    with on_the_wire(monkeypatch, pc, first_fileno=81) as (d,):
        pc.prompt = "<P> "
        pc.comm |= CommFlag.PROMPT
        try:
            pc.fighting = mob
            pc.position = merc.POS_FIGHTING
            d.fcommand = True
            comm.process_output(d)
            out = _sent(d)
        finally:
            pc.fighting = None
            pc.position = merc.POS_STANDING
            mob.extract(True)
    assert "A ]]b[[ c is in excellent condition. \n" in out, repr(out)


def test_colour_codes_on_the_battle_prompt_is_left_as_it_is(booted_world, monkeypatch):
    """With colour codes on, as_typed returns the text as it is."""
    monkeypatch.setattr(settings, "COLOR_CODES", True)
    pc = make_pc(name="Promptfight", level=10)
    mob = spawn_mob(RABBIT, pc.in_room)
    mob.short_descr = TEXT
    with on_the_wire(monkeypatch, pc, first_fileno=81) as (d,):
        pc.prompt = "<P> "
        pc.comm |= CommFlag.PROMPT
        try:
            pc.fighting = mob
            pc.position = merc.POS_FIGHTING
            d.fcommand = True
            comm.process_output(d)
            out = _sent(d)
        finally:
            pc.fighting = None
            pc.position = merc.POS_STANDING
            mob.extract(True)
    expected = terminal.color_convert("A ]]b[[ c is in excellent condition. ", "pyom", "ansi")
    assert expected + "\n" in out, repr(out)


def test_the_log_line_names_a_strung_mob_as_typed(booted_world, monkeypatch):
    """interp.c 442: sprintf(log_buf, "Log %s: %s", ch->name, logline).
    A mob's name is what `string mob <name> name` set. The sweep's step
    "Harnessimp: snoop typer" (the imp switched into the monster) showed
    the mob's name in the wiznet line; with a bracket in that name the
    port lost it."""
    monkeypatch.setattr(settings, "COLOR_CODES", False)
    monkeypatch.setattr(settings, "LOGALL", True)
    wiz = make_pc(name="Logwiz", level=60)
    mob = spawn_mob(RABBIT, wiz.in_room)
    mob.name = "wiremob ]]n[["
    with on_the_wire(monkeypatch, wiz, first_fileno=82) as (d,):
        wiz.interpret("wiznet on")
        wiz.interpret("wiznet secure")
        d.send_buffer = ""
        try:
            mob.interpret("say hello")
        finally:
            mob.extract(True)
        out = d.send_buffer
    assert "Log wiremob ]]n[[: say hello\r\n" in out, repr(out)
