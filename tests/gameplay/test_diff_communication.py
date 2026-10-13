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

import pytest

from rom24 import comm, instance, nanny, settings
from rom24.miniboa import terminal
from rom24.miniboa.telnet import TelnetClient

from tests.gameplay.helpers import make_pc


class _FakeSock:
    def __init__(self, fileno=-1):
        self.sent = []
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


def _on_the_wire(pc, fileno):
    d = TelnetClient(_FakeSock(fileno), ("127.0.0.1", 4000 + fileno))
    comm.init_descriptor(d)
    d.send_buffer = ""
    d.character = pc
    pc.desc = d
    pc.send = d.send
    d.set_connected(nanny.con_playing)
    return d


@pytest.fixture
def talker_and_hearer(booted_world):
    talker = make_pc(name="Wiretalker", level=10)
    hearer = make_pc(name="Wirehearer", level=10)
    d_talker = _on_the_wire(talker, fileno=41)
    d_hearer = _on_the_wire(hearer, fileno=42)
    try:
        yield talker, d_talker, hearer, d_hearer
    finally:
        for pc in (talker, hearer):
            pc.desc = None
            if pc.instance_id in instance.characters:
                pc.extract(True)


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
