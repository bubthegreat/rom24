"""KBK's talk in stock's commands (hooks/speech.py): KBK act_comm.c."""

import pytest
from helpers import pin_range, run, spawn_mob
from test_cmds_info_comm import affect, online  # noqa: F401 the fixture `online`

from rom24 import api, interp, merc
from rom24.flags import CommFlag

CITYGUARD = 3060
THROAT = "Your throat constricts too painfully.\n"
MUFFLED = "You find difficultly talking.\n"
NO_WORDS = "You cannot find the words within you.\n"


def test_these_commands_are_stocks(players):
    for name in (
        "say",
        "'",
        "reply",
        "yell",
        "emote",
        ",",
        "pmote",
        "gtell",
        ";",
        "look",
        "read",
        "inventory",
        "equipment",
    ):
        source = interp.COMMANDS.source(name)
        assert source.startswith("core/") or source == "kbk/commands/stock_rows.py", (name, source)


def test_the_channels_are_kbks(players, said):
    """KBK's interp.c has no gossip, music, quote or grats (nor gossip's ".")."""
    ch = players("Spnogossip", level=merc.MAX_LEVEL)
    for line in ("gossip hi", ". hi", "music hi", "quote hi", "grats hi", "goss hi"):
        run(ch, line)
        assert said(ch) == "Huh?\n", line
    run(ch, "commands")
    assert not {"gossip", "music", "quote", "grats"} & set(said(ch).split())


def test_stock_commands_that_kbk_has_not(players, said):
    """KBK's interp.c has no shout, clan, noloot, tap or play: it has yell, its
    cabals' cb, and sacrifice and junk."""
    ch = players("Spnoshout", level=merc.MAX_LEVEL)
    for line in ("shout hi", "clan hi", "noloot", "play list"):
        run(ch, line)
        assert said(ch) == "Huh?\n", line
    run(ch, "tap")  # KBK's social "taps"
    assert said(ch) == "You tap your foot impatiently.\n"
    run(ch, "commands")
    shown = set(said(ch).split())
    assert not {"shout", "clan", "noloot", "tap", "play"} & shown
    assert {"yell", "cb", "sacrifice", "junk"} <= set(interp.cmd_table)


def test_the_short_names_of_kbk(booted_world):
    """KBK interp.c 309, 363: bj is blackjack, td throwdown."""
    table = interp.cmd_table
    for short, name in (("bj", "blackjack"), ("td", "throwdown")):
        assert (table[short].do_fun, table[short].position, table[short].show) == (
            table[name].do_fun,
            table[name].position,
            table[name].show,
        )


def test_what_stops_each_way_to_talk(players, said, online):  # noqa: F811
    ch, other = players("Spstop"), players("Spother")
    online(ch, other)
    ch.reply = other
    lines = {
        "tigerclaw": {
            "say x": THROAT,
            "reply x": THROAT,
            "yell x": THROAT,
            "whisper x": THROAT,
            "question x": THROAT,
            "globaltalk x": THROAT,
        },
        "silence": {
            "say x": NO_WORDS,
            "yell x": NO_WORDS,
            "gtell x": NO_WORDS,
            "auction x": NO_WORDS,
            "tell spother x": NO_WORDS,
        },
        "gag": {
            "say x": MUFFLED,
            "reply x": MUFFLED,
            "yell": MUFFLED,
            "emote": MUFFLED,
            ", x": MUFFLED,
            "pmote x": MUFFLED,
            "gtell": MUFFLED,
            "answer x": MUFFLED,
            "globaltalk x": "That won't work with a gag in your mouth.\n",
            "say": "Say what?\n",
        },
    }
    for name, told in lines.items():
        affect(ch, name)
        for line, reason in told.items():
            run(ch, line)
            assert (said(ch), said(other)) == (reason, ""), (name, line)
        ch.affect_strip(name)
    affect(ch, "silence")
    for line, heard in (
        ("emote waves.", "Spstop waves.\n"),
        ("reply yes", "Spstop tells you 'yes'\n"),
        ("question why", "Spstop questions 'why'\n"),
    ):
        run(ch, line)  # KBK's silence does not stop these
        assert said(other) == heard, line


def test_the_order_of_refusals(players, said):
    """KBK interp.c: timestop before the command runs, then the position;
    do_reply 1202 and do_emote 1418 ask NOTELL and NOEMOTE before the gag."""
    ch = players("Sporder")
    affect(ch, "gag")
    for flag, line, told in (
        (CommFlag.NOTELL, "reply x", "Your message didn't get through.\n"),
        (CommFlag.NOEMOTE, "emote x", "You can't show your emotions.\n"),
        (CommFlag.NOEMOTE, "pmote x", "You can't show your emotions.\n"),
        (CommFlag.NOSHOUT, "yell x", MUFFLED),
        (CommFlag.NOTELL, "gtell x", MUFFLED),
    ):
        ch.comm |= flag
        run(ch, line)
        assert said(ch) == told, line
        ch.comm &= ~flag
    ch.position = merc.POS_SLEEPING
    for line in ("yell x", "reply x", "emote x"):
        run(ch, line)
        assert said(ch) == "In your dreams, or what?\n"
    ch.position = merc.POS_STANDING
    affect(ch, "timestop")
    run(ch, "yell x")
    assert said(ch).startswith("Time has frozen for you")


def test_a_gagged_mob_that_the_code_makes_yell_is_stopped(players, said, online):  # noqa: F811
    ch = players("Sphearer")
    online(ch)
    guard = spawn_mob(CITYGUARD, ch.in_room)
    guard.comm = CommFlag(0)
    guard.do_yell("Halt!")
    assert said(ch) == "The cityguard yells 'Halt!'\n"
    affect(guard, "gag")
    guard.do_yell("Halt!"), guard.do_say("Halt!"), guard.do_emote("screams!")
    assert said(ch) == ""
    guard.extract(True)


def test_a_deafened_one_yells_what_it_says(players, said, online):  # noqa: F811
    ch, near, shocked = players("Spdeaf"), players("Spnear"), players("Spshock")
    online(ch, near, shocked)
    near.reply, ch.leader = ch, near.instance_id
    affect(ch, "deafen")
    affect(shocked, "shock sphere")
    for line in ("say what?", "whisper what?"):
        run(ch, line)
        assert said(ch) == "You yell 'WHAT?'\n" and said(near) == "Spdeaf yells 'WHAT?'\n" and said(shocked) == ""
    run(ch, "gtell what?")
    assert said(ch) == "You tell the group 'WHAT?'\n" and said(near) == "Spdeaf tells the group 'WHAT?'\n"
    run(ch, "tell spnear what?")
    assert said(near) == "Spdeaf tells you 'WHAT?'\n"
    run(ch, "emote nods.")
    assert said(near) == "Spdeaf nods.\n"
    run(near, "reply hello")
    assert said(near) == "It can't hear you.\n"


def test_who_hears_a_shocked_ones_neighbour(players, said):
    ch, shocked, god = players("Sptalk"), players("Spsphere"), players("Spgod", level=60)
    affect(shocked, "shock sphere")
    run(ch, "say hi")
    assert said(shocked) == "Sptalk says something you can't quite hear.\n" and said(god) == "Sptalk says 'hi'\n"
    affect(god, "deafen")
    run(ch, "whisper hi")
    assert said(god) == "Sptalk says something you can't quite hear.\n"


@pytest.mark.parametrize("verb", ["say", "yell", "whisper"])
def test_a_god_hears_who_is_in_the_cloak(players, said, online, verb):  # noqa: F811
    ch, god, other = players("Spcloak"), players("Spseer", level=60), players("Spblind")
    online(ch, god, other)
    api.pack_module("kbk/lib/state.py").cloak(ch)
    run(ch, verb + " hush")
    assert (
        said(god) == "A cloaked figure [[Spcloak]] %ss 'hush'\n" % verb
        and said(other) == "A cloaked figure %ss 'hush'\n" % verb
    )


def test_tell_and_reply_name_the_true_ones_to_gods(players, said):
    """KBK act_comm.c do_tell 1183-1192, do_reply 1284-1292: $F and $f."""
    ch, god = players("Sptrue"), players("Spnamer", level=60)
    api.pack_module("kbk/lib/state.py").cloak(ch)
    run(god, "tell sptrue hello")
    assert said(god) == "You tell Sptrue 'hello'\n" and said(ch) == "Spnamer tells you 'hello'\n"
    run(ch, "reply hello")
    assert said(ch) == "You tell Spnamer 'hello'\n" and said(god) == "Sptrue tells you 'hello'\n"


def test_garble_in_each_way_to_talk(players, said, online, monkeypatch):  # noqa: F811
    ch, other = players("Spgarble"), players("Spgheard")
    online(ch, other)
    ch.reply, ch.leader = other, other.instance_id
    affect(ch, "garble")
    pin_range(monkeypatch, lambda low, high: low)
    for line, heard in (
        ("say Hi", "Spgarble says 'Aa'"),
        ("emote Hi", "Spgarble Aa"),
        ("pmote Hi", "Spgarble Aa"),
        ("tell spgheard Hi", "Spgarble tells you 'Aa'"),
        ("reply Hi", "Spgarble tells you 'Aa'"),
        ("yell Hi", "Spgarble yells 'Aa'"),
        ("gtell Hi", "Spgarble tells the group 'Aa'"),
        ("auction Hi", "Spgarble auctions 'Aa'"),
        ("globaltalk Hi", "(GLOBAL) Spgarble: Aa"),
    ):
        run(ch, line)
        assert said(other) == heard + "\n", line
