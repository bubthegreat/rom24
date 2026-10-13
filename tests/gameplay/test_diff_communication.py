"""Divergences the communication differential sweep found (parity wave 4,
Task 12; docs/superpowers/audits/2026-10-12-diff-communication.md).

Stock ROM 2.4b6 has no colour codes. What a player types reaches the
listeners byte for byte: do_say (act_comm.c 746-759) passes it to act as
$T, do_gossip (act_comm.c 324-377) writes it with sprintf and act $t, and
send_to_char writes the result as it is. The port's colour pass (miniboa
telnet.send -> terminal.color_convert) read "[H" as cursor home, "[*" as a
bell and "[/" as a line break, so "say [Hello]" lost "[H" and moved every
listener's cursor, and "[/" let a player start a fake line on everyone's
screen (sweep hunks 25.1-25.3 and 158.x).

The colour pass is a port extra, so it is now off unless the owner turns
it on (settings.COLOR_CODES). Off, it reads only the port's own "[[" and
"]]" escapes.

These tests read the bytes a real TelnetClient would put on the wire.
"""

import re
import time

import pytest

from rom24 import merc, settings
from rom24.miniboa import terminal

from tests.gameplay.helpers import make_pc
from tests.gameplay.wire import on_the_wire


@pytest.fixture
def talker_and_hearer(booted_world, monkeypatch):
    """Two level-10 players in mud school's entrance, each on a real
    TelnetClient, in a descriptor list of their own (tests/gameplay/wire.py)."""
    talker = make_pc(name="Wiretalker", level=10)
    hearer = make_pc(name="Wirehearer", level=10)
    with on_the_wire(monkeypatch, talker, hearer, first_fileno=41) as (d_talker, d_hearer):
        yield talker, d_talker, hearer, d_hearer


def test_the_wire_leaves_the_descriptor_list_as_it_was(booted_world):
    """comm.init_descriptor adds each client to merc.descriptor_list. The
    wire helper must leave the shared list exactly as it found it, or later
    tests see ghost players (Task 12 review, finding I3: 44 were left)."""
    real = merc.descriptor_list
    before = list(real)
    talker = make_pc(name="Wiretalker", level=10)
    hearer = make_pc(name="Wirehearer", level=10)
    with pytest.MonkeyPatch.context() as mp:
        with on_the_wire(mp, talker, hearer) as descriptors:
            # A new connection goes to the front of the list (comm.c
            # init_descriptor), so compare as a set.
            assert len(merc.descriptor_list) == 2 and set(merc.descriptor_list) == set(descriptors)
            talker.interpret("gossip Only two hear this.")
    assert merc.descriptor_list is real
    assert merc.descriptor_list == before


TYPED = "[Hello] [*bell [/break [Rred"


def test_say_reaches_the_listener_as_typed(talker_and_hearer):
    """act_comm.c do_say 754-755: act("$n says '$T'") and act("You say
    '$T'"). Stock sends the player's text as it is."""
    talker, d_talker, hearer, d_hearer = talker_and_hearer
    d_talker.send_buffer = d_hearer.send_buffer = ""
    talker.interpret("say " + TYPED)
    assert "Wiretalker says '%s'\r\n" % TYPED in d_hearer.send_buffer, repr(d_hearer.send_buffer)
    assert "You say '%s'\r\n" % TYPED in d_talker.send_buffer, repr(d_talker.send_buffer)
    for text in (d_hearer.send_buffer, d_talker.send_buffer):
        assert "\x1b" not in text and "\x07" not in text, repr(text)


def test_gossip_reaches_the_listener_as_typed(talker_and_hearer):
    """act_comm.c do_gossip 359-360 and 372-373: sprintf("You gossip
    '%s'") to the speaker and act("$n gossips '$t'") to each listener."""
    talker, d_talker, hearer, d_hearer = talker_and_hearer
    d_talker.send_buffer = d_hearer.send_buffer = ""
    talker.interpret("gossip " + TYPED)
    assert "Wiretalker gossips '%s'\r\n" % TYPED in d_hearer.send_buffer, repr(d_hearer.send_buffer)
    assert "You gossip '%s'\r\n" % TYPED in d_talker.send_buffer, repr(d_talker.send_buffer)


DOUBLED = "a ]] b [[x c [[[ ]]]"


@pytest.mark.parametrize(
    "command, own_line, heard_line",
    [
        # act_comm.c do_say 754-755: act $T.
        ("say", "You say '%s'", "Wiretalker says '%s'"),
        # do_emote 1021-1022: act $T to the room and to the speaker.
        ("emote", "Wiretalker %s", "Wiretalker %s"),
        # do_pmote 1046 and 1055: act $t (no listener name in the text).
        ("pmote", "Wiretalker %s", "Wiretalker %s"),
        # do_yell 990 and 999: act $t.
        ("yell", "You yell '%s'", "Wiretalker yells '%s'"),
        # do_shout 790 and 802: act $T and act $t.
        ("shout", "You shout '%s'", "Wiretalker shouts '%s'"),
        # do_tell 892-893: act $t to both.
        ("tell wirehearer", "You tell Wirehearer '%s'", "Wiretalker tells you '%s'"),
        # The channels: sprintf "You <verb> '%s'" to the speaker, act $t to
        # each listener (do_gossip 359/372, do_grats 414/427, do_quote
        # 469/482, do_question 524/537, do_answer 579/592, do_music 634/648,
        # do_auction 304/317).
        ("gossip", "You gossip '%s'", "Wiretalker gossips '%s'"),
        ("grats", "You grats '%s'", "Wiretalker grats '%s'"),
        ("quote", "You quote '%s'", "Wiretalker quotes '%s'"),
        ("question", "You question '%s'", "Wiretalker questions '%s'"),
        ("answer", "You answer '%s'", "Wiretalker answers '%s'"),
        ("music", "You MUSIC: '%s'", "Wiretalker MUSIC: '%s'"),
        ("auction", "You auction '%s'", "Wiretalker auctions '%s'"),
    ],
)
def test_doubled_brackets_reach_the_listener_as_typed(talker_and_hearer, command, own_line, heard_line):
    """Stock has no escapes: "]]" and "[[" a player types print as two
    brackets. The port writes its own literal brackets as "[[" and "]]",
    so with colour codes off the colour pass still reads those two; the
    player's text must come through as typed all the same."""
    talker, d_talker, hearer, d_hearer = talker_and_hearer
    d_talker.send_buffer = d_hearer.send_buffer = ""
    talker.interpret("%s %s" % (command, DOUBLED))
    assert (own_line % DOUBLED) + "\r\n" in d_talker.send_buffer, repr(d_talker.send_buffer)
    assert (heard_line % DOUBLED) + "\r\n" in d_hearer.send_buffer, repr(d_hearer.send_buffer)


def test_clan_talk_reaches_the_clan_as_typed(talker_and_hearer):
    """act_comm.c do_clantalk 689 and 700: sprintf "You clan '%s'" to the
    speaker, act("$n clans '$t'") to each clan member."""
    from rom24 import tables

    talker, d_talker, hearer, d_hearer = talker_and_hearer
    clan = next(name for name, c in tables.clan_table.items() if name and not c.independent)
    # The fixture extracts both characters after the test.
    talker.clan = clan
    hearer.clan = clan
    d_talker.send_buffer = d_hearer.send_buffer = ""
    talker.interpret("clan %s" % DOUBLED)
    assert "You clan '%s'\r\n" % DOUBLED in d_talker.send_buffer, repr(d_talker.send_buffer)
    assert "Wiretalker clans '%s'\r\n" % DOUBLED in d_hearer.send_buffer, repr(d_hearer.send_buffer)


def test_a_kept_tell_replays_as_typed(talker_and_hearer):
    """act_comm.c do_tell 886-888: a tell to an AFK player is kept with
    sprintf("%s tells you '%s'") and add_buf; do_replay (act_comm.c
    250-266) pages it out later. do_reply 958-960 keeps one the same way."""
    from rom24 import merc

    talker, d_talker, hearer, d_hearer = talker_and_hearer
    hearer.comm.set_bit(merc.COMM_AFK)
    talker.interpret("tell wirehearer %s" % DOUBLED)
    hearer.reply = talker
    talker.reply = hearer
    talker.interpret("reply %s" % DOUBLED)
    hearer.comm.rem_bit(merc.COMM_AFK)
    hearer.lines = 0
    d_hearer.send_buffer = ""
    hearer.interpret("replay")
    kept = "Wiretalker tells you '%s'\r\n" % DOUBLED
    assert d_hearer.send_buffer.endswith(kept * 2), repr(d_hearer.send_buffer)


def test_stock_text_still_reads_the_ports_own_escapes(monkeypatch):
    """The port writes a literal "[" or "]" in its own strings as "[[" or
    "]]" (do_who's "[[%2d %6s %s]]", the pager's "[[Hit Return to
    continue]]"). With colour codes off those still read as one bracket,
    left to right in one pass, as the colour map reads them."""
    monkeypatch.setattr(settings, "COLOR_CODES", False)
    assert terminal.color_convert("[[ 1 Human War]] [[AFK]]", "pyom", "ansi") == "[ 1 Human War] [AFK]"
    assert terminal.color_convert("[[[ ]]]", "pyom", "ansi") == "[[ ]]"
    assert terminal.color_convert(TYPED, "pyom", "ansi") == TYPED


def test_colour_codes_on_still_give_colour(monkeypatch):
    """settings.COLOR_CODES keeps the port extra for the owner: on, "[R"
    is bold red and "[x" resets, as before."""
    monkeypatch.setattr(settings, "COLOR_CODES", True)
    assert terminal.color_convert("[Rred[x [[x]]", "pyom", "ansi") == "\x1b[1;31mred\x1b[0m [x]"


# --- colour codes on: what a player types never moves the cursor ----------
#
# Global Constraints, "Colour codes" (ruled 2026-10-13): with
# settings.COLOR_CODES on, text a player types must never produce a line
# break or a cursor move. Stock has no codes at all, so its listeners see
# every one of these as written.

DANGEROUS = (
    "[/",  # a line break
    "[H",  # cursor home
    "[^",  # cursor up
    "[v",  # cursor down
    "[>",  # cursor right
    "[<",  # cursor left
    "[_",  # clear to the end of the line
    "[@",  # clear to the end of the screen
    "[*",  # the bell
    "[[/",
    "[[[/",
    "][/",
)
_SGR = re.compile(r"\x1b\[[0-9;]*m")  # a colour code (Select Graphic Rendition)


def _say(talker, hearer, text):
    talker.interpret("say " + text)


def _tell(talker, hearer, text):
    talker.interpret("tell wirehearer " + text)


def _emote(talker, hearer, text):
    talker.interpret("emote " + text)


def _pmote(talker, hearer, text):
    talker.interpret("pmote " + text)


def _gossip(talker, hearer, text):
    talker.interpret("gossip " + text)


def _gtell(talker, hearer, text):
    hearer.interpret("follow wiretalker")
    talker.interpret("group wirehearer")
    talker.interpret("gtell " + text)


def _title_in_who(talker, hearer, text):
    talker.interpret("title " + text)
    hearer.interpret("who")


def _title_in_the_room(talker, hearer, text):
    talker.interpret("title " + text)
    hearer.interpret("look")


def _description(talker, hearer, text):
    talker.interpret("description +" + text)
    hearer.interpret("look wiretalker")


def _note(talker, hearer, text):
    for line in ("note to all", "note subject " + text, "note + " + text, "note post"):
        talker.interpret(line)
    hearer.interpret("note read")


PATHS = {
    "say": _say,
    "tell": _tell,
    "emote": _emote,
    "pmote": _pmote,
    "gossip": _gossip,
    "gtell": _gtell,
    "title in who": _title_in_who,
    "title in the room": _title_in_the_room,
    "description": _description,
    "note read": _note,
}


def _assert_inert(out, code):
    """Every "Q1<code>Q2" reached the reader on one line, with no control
    byte: no bell, and no escape sequence but a colour code."""
    assert "Q1" in out, repr(out)
    assert "\x07" not in out, repr(out)
    assert "\x1b" not in _SGR.sub("", out), repr(out)
    for between in re.findall(r"Q1(.*?)Q2", out, re.S):
        assert "\r" not in between and "\n" not in between, repr(out)


@pytest.mark.parametrize("code", DANGEROUS)
@pytest.mark.parametrize("path", list(PATHS))
def test_colour_codes_on_typed_text_moves_no_cursor(talker_and_hearer, monkeypatch, path, code):
    talker, d_talker, hearer, d_hearer = talker_and_hearer
    monkeypatch.setattr(settings, "COLOR_CODES", True)
    # A note stamped at the clock's default 0 reads as already read
    # (notes.hide_note), so start the clock as the game loop does.
    monkeypatch.setattr(merc, "current_time", int(time.time()))
    d_hearer.send_buffer = ""
    PATHS[path](talker, hearer, "Q1%sQ2" % code)
    _assert_inert(d_hearer.send_buffer, code)


@pytest.mark.parametrize("code", DANGEROUS)
def test_colour_codes_on_a_prompt_moves_no_cursor(talker_and_hearer, monkeypatch, code):
    """The player's own prompt (comm.c bust_a_prompt) is text they typed."""
    from rom24 import comm

    talker, d_talker, hearer, d_hearer = talker_and_hearer
    monkeypatch.setattr(settings, "COLOR_CODES", True)
    talker.interpret("prompt Q1%sQ2 %%h" % code)
    d_talker.send_buffer = ""
    comm.bust_a_prompt(talker)
    _assert_inert(d_talker.send_buffer, code)


def test_colour_codes_on_every_kept_code_is_a_colour_code(monkeypatch):
    """What the active map can still send: colour codes (ESC [ ... m) and
    the two bracket escapes, nothing else."""
    from rom24.miniboa import colors

    monkeypatch.setattr(settings, "COLOR_CODES", True)
    ansi = colors.TERMINAL_TYPES.index("ansi")
    codes = colors.active_codes()
    assert set(codes) == set(colors.COLOR_MAP["pyom"]) - set(colors.PLAYER_UNSAFE_CODES)
    for key, token in codes.items():
        assert key in ("[[", "]]") or _SGR.fullmatch(token[ansi]) is not None, (key, token[ansi])
