"""Divergences the help_keywords differential sweep found (parity wave 4,
Task 12; docs/superpowers/audits/2026-10-12-diff-help_keywords.md).

Stock ROM 2.4b6 has no colour codes: send_to_char and page_to_char
(comm.c) write help text byte for byte. The port sends every line through
its colour pass (miniboa telnet.send -> terminal.color_convert). That
pass read "[H" in "[Hit Return to continue]" (the MOTD and IMOTD helps,
rom.are 259-275) as cursor home, and "[G" in "[God]" (the DIKU help, help.are)
as bold green, so the text lost those two characters and the player's
cursor jumped. The help sweep showed it (hunks 12.1, 265.1, 266.1 and the
motd at every login).

These tests read the bytes a real TelnetClient would put on the wire.
"""

import pytest

from rom24 import settings

from tests.gameplay.helpers import make_pc, run
from tests.gameplay.wire import on_the_wire, wire_text


@pytest.mark.parametrize("colour_codes", [False, True], ids=["stock-text", "colour-codes"])
@pytest.mark.parametrize(
    "command, stock_line",
    [
        # help.are, the DIKU help (act_info.c do_help; do_credits shows it too).
        ("help diku", "Hans Henrik Staerfeldt           [God] (bombman@freja.diku.dk)"),
        ("credits", "Hans Henrik Staerfeldt           [God] (bombman@freja.diku.dk)"),
        # rom.are, the MOTD help: its last line.
        ("help motd", "[Hit Return to continue]"),
        ("motd", "[Hit Return to continue]"),
        # rom.are, the IMOTD help (level 52): its last line.
        ("help imotd", " [Hit Return to continue]"),
    ],
)
def test_help_text_reaches_the_client_as_stock_wrote_it(
    booted_world, monkeypatch, colour_codes, command, stock_line
):
    """Stock prints help text as it is (act_info.c do_help 1787-1793 adds it
    to a buffer; page_to_char sends it). In either colour setting the port
    must send the same line, with no escape code in it."""
    monkeypatch.setattr(settings, "COLOR_CODES", colour_codes, raising=False)
    pc = make_pc(name="Helpwire", level=60)
    with on_the_wire(monkeypatch, pc, first_fileno=31) as (d,):
        text = wire_text(d, pc, command)
    assert "\x1b" not in text, repr(text)
    assert stock_line + "\r\n" in text, repr(text)


def test_colour_codes_are_off_by_default():
    """Stock ROM 2.4b6 has no colour codes. The port's colour pass is a port
    extra, so it is off unless the owner turns it on (Global Constraints:
    port extras are "off by default behind settings toggles")."""
    assert settings.COLOR_CODES is False


def test_a_help_for_a_command_that_does_not_exist_is_gone(booted_world):
    """Global Constraints, "Port-only helps" (ruled 2026-10-13): the DOAT
    help is removed. It described a "doat" command; the port's command is
    stock's "at" (interp.c 80). Stock has no DOAT help, so an implementor's
    "help doat" gets do_help's "No help on that word." (act_info.c 1803)."""
    pc = make_pc(name="Helpdoat", level=60)
    assert run(pc, "help doat") == "No help on that word.\n"


@pytest.mark.parametrize("keyword", ["DEBUG", "SSET", "OWHERE"])
def test_the_port_keeps_its_helps_for_immortal_commands(booted_world, keyword):
    """The same ruling keeps the helps the port adds for its own or stock
    immortal commands (debug and sset are port tools; owhere is stock's,
    interp.c 331)."""
    pc = make_pc(name="Helpkeep", level=60)
    assert run(pc, "help %s" % keyword.lower()).startswith(keyword + "\n")


def test_the_area_fixer_rebuilds_helps_json_as_it_is(booted_world, monkeypatch):
    """tools/stock_audit/fix_area_data.py rebuilds helps.json from the stock
    files (db.c load_helps). It must give back the file as it is now: the
    stock helps with their brackets escaped for the colour pass, then the
    port's DEBUG, OWHERE and SSET helps, and no DOAT. The stock area files
    are git-ignored; without them this test skips."""
    import json
    import os
    import sys

    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    if not os.path.isdir(os.path.join(root, ".superpowers", "ref", "rom24b6", "area")):
        pytest.skip("the stock area files are not here")
    monkeypatch.syspath_prepend(os.path.join(root, "tools", "stock_audit"))
    import audit_areas
    import fix_area_data

    stock = audit_areas.StockWorld(audit_areas.Tables())
    stock.load_all()
    with open(os.path.join(root, "src", "areas", "_global", "helps.json")) as fp:
        helps = json.load(fp)
    assert fix_area_data.fix_helps(helps, stock) == helps


def test_the_help_audit_reads_help_text_with_colour_codes_on_too(booted_world, monkeypatch):
    """tools/stock_audit/audit_areas.py compares each port help with stock's
    text as the colour pass prints it. Colour codes are off by default, so
    a raw "[G" prints as written there; with them on it is bold green. The
    audit must read the text both ways, so a help that holds a raw colour
    code is flagged (review M6)."""
    import os

    from rom24 import merc

    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    if not os.path.isdir(os.path.join(root, ".superpowers", "ref", "rom24b6", "area")):
        pytest.skip("the stock area files are not here")
    monkeypatch.syspath_prepend(os.path.join(root, "tools", "stock_audit"))
    import audit_areas

    stock = audit_areas.StockWorld(audit_areas.Tables())
    stock.load_all()
    clean = audit_areas.Report()
    audit_areas.compare(stock, clean)
    assert "help-text" not in clean.classes and "help-text-colour-codes" not in clean.classes

    diku = next(h for h in merc.help_list if h.keyword == "DIKU")
    monkeypatch.setattr(diku, "text", diku.text.replace("[[God]]", "[God]"))
    flagged = audit_areas.Report()
    audit_areas.compare(stock, flagged)
    assert "help-text" not in flagged.classes  # colour codes off: "[God]" prints as written
    assert [row[0] for row in flagged.classes.get("help-text-colour-codes", [])] == ["help 'DIKU'"]
