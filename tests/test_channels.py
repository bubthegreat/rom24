"""Talk (rom24.channels): the hooks speech, hears, talk_line and spoke in each
of stock's commands, and the registry of channels (api.channel)."""

import sys

import pytest
from helpers import _room, make_pc, run, spawn_mob

from rom24 import channels, hooks, instance, interp, merc, nanny, registry, reload
from rom24.flags import CommFlag

CITYGUARD, TEMPLE = 3060, 3001
HEAD = "from rom24 import api\ntold = []\n"


class _Playing:
    """A descriptor that plays: the channels walk descriptor_list."""

    def __init__(self, ch):
        self.character, self.original = ch, None
        self.snoop_by = self.showstr_point = None
        self._ch = ch

    def is_connected(self, state):
        return state is nanny.con_playing

    def send(self, text):
        self._ch.captured.append(text)

    def __bool__(self):
        return True


@pytest.fixture
def pack(booted_world, tmp_path):
    """pack(text, source): load a pack file. Gives back its `told` list."""
    sources = []

    def load(text, source="a/one.py"):
        path = tmp_path / source.replace("/", "_")
        path.write_text(HEAD + text)
        registry.load(str(path), source)
        if source not in sources:
            sources.append(source)
        return sys.modules[registry._module_name(source)].told

    yield load
    registry.change([], gone=sources)


@pytest.fixture
def two(booted_world, monkeypatch):
    two = [make_pc(name=name, level=50) for name in ("Talkone", "Talktwo")]
    monkeypatch.setattr(merc, "descriptor_list", [])
    for ch in two:
        ch.desc = _Playing(ch)
        merc.descriptor_list.append(ch.desc)
    yield two
    for ch in two:
        if ch.instance_id in instance.characters:
            ch.extract(True)


def said(ch):
    text = "".join(ch.captured)
    ch.captured.clear()
    return text


# Each way to talk: the command, its channel, what the speaker and the other read.
TALK = [
    ("say hi", "say", "You say 'hi'\n", "Talkone says 'hi'\n"),
    ("emote hi", "emote", "Talkone hi\n", "Talkone hi\n"),
    ("pmote hi", "pmote", "Talkone hi\n", "Talkone hi\n"),
    ("tell talktwo hi", "tell", "You tell Talktwo 'hi'\n", "Talkone tells you 'hi'\n"),
    ("reply hi", "reply", "You tell Talktwo 'hi'\n", "Talkone tells you 'hi'\n"),
    ("yell hi", "yell", "You yell 'hi'\n", "Talkone yells 'hi'\n"),
    ("shout hi", "shout", "You shout 'hi'\n", "Talkone shouts 'hi'\n"),
    ("gtell hi", "gtell", "", "Talkone tells the group 'hi'\n"),
    ("gossip hi", "gossip", "You gossip 'hi'\n", "Talkone gossips 'hi'\n"),
    ("auction hi", "auction", "You auction 'hi'\n", "Talkone auctions 'hi'\n"),
    ("music hi", "music", "You MUSIC: 'hi'\n", "Talkone MUSIC: 'hi'\n"),
    ("question hi", "question", "You question 'hi'\n", "Talkone questions 'hi'\n"),
    ("answer hi", "answer", "You answer 'hi'\n", "Talkone answers 'hi'\n"),
    ("quote hi", "quote", "You quote 'hi'\n", "Talkone quotes 'hi'\n"),
    ("grats hi", "grats", "You grats 'hi'\n", "Talkone grats 'hi'\n"),
    ("clan hi", "clan", "You clan 'hi'\n", "Talkone clans 'hi'\n"),
    ("immtalk hi", "immtalk", "Talkone: hi\n", "Talkone: hi\n"),
]
TALKS = pytest.mark.parametrize("command, channel, own, heard", TALK, ids=[row[1] for row in TALK])


@pytest.fixture
def ready(two):
    """The two are of one group and clan, immortals, and have just talked."""
    from rom24 import tables

    ch, other = two
    ch.reply, other.leader = other, ch.instance_id
    for one in two:
        one.level = one.trust = merc.MAX_LEVEL
        one.clan = next(name for name, clan in tables.clan_table.items() if name and not clan.independent)
    return two


@TALKS
def test_speech_hears_talk_line_and_spoke(pack, ready, command, channel, own, heard):
    ch, other = ready
    run(ch, command)
    assert (said(ch), said(other)) == (own, heard)
    told = pack(
        "@api.hook(api.hooks.speech)\ndef speech(ch, text, channel):\n    return text.upper()\n"
        "@api.hook(api.hooks.spoke)\ndef spoke(ch, text, channel):\n    told.append((ch.name, text, channel))\n"
    )
    run(ch, command)
    assert (said(ch), said(other)) == (
        own.replace("'hi'", "'HI'").replace(" hi\n", " HI\n"),
        heard.replace("'hi'", "'HI'").replace(" hi\n", " HI\n"),
    )
    assert told == [("Talkone", "HI", channel)]
    registry.unload("a/one.py")
    told = pack(
        "@api.hook(api.hooks.talk_line)\ndef line(ch, listener, line, channel):\n    told.append((channel, listener.name))\n"
        "    return line.replace('$n', 'A voice')\n"
    )
    run(ch, command)
    assert said(other) == heard.replace("Talkone", "A voice") and set(told) == {(channel, "Talktwo")}
    said(ch)
    asked = pack(
        "@api.hook(api.hooks.hears)\ndef hears(ch, listener, channel):\n    told.append((channel, listener.name))\n    return False\n",
        "b/two.py",
    )
    run(ch, command)
    assert said(other) == "" and asked == [(channel, "Talktwo")]
    assert said(ch) == ("It can't hear you.\n" if channel in ("tell", "reply") else own)


@TALKS
def test_speech_may_stop_the_words(pack, ready, command, channel, own, heard):
    ch, other = ready
    ch.comm |= CommFlag.NOGOSSIP
    pack("@api.hook(api.hooks.speech)\ndef speech(ch, text, channel):\n    ch.send('Mmf.\\n')\n    return ''\n")
    run(ch, command)
    assert (said(ch), said(other)) == ("Mmf.\n", "") and ch.comm & CommFlag.NOGOSSIP


def test_a_mob_hears_what_was_said_and_spoke_comes_after_it(pack, two):
    ch, _other = two
    guard = spawn_mob(CITYGUARD, ch.in_room)
    told = pack(
        "@api.on_speech(%d, 'hi')\ndef heard(ctx):\n    told.append(ctx.arg)\n"
        "@api.hook(api.hooks.spoke)\ndef spoke(ch, text, channel):\n    told.append('spoke')\n"
        "@api.hook(api.hooks.speech)\ndef speech(ch, text, channel):\n    return text + '!'\n" % CITYGUARD
    )
    run(ch, "say hi")
    assert told == ["hi!", "spoke"]
    guard.extract(True)


def test_a_reply_with_no_words_is_no_stopped_speech(ready):
    ch, other = ready
    run(ch, "reply")
    assert said(other) == "Talkone tells you ''\n"


# --- the registry ----------------------------------------------------------------------


STOCK = (
    "   channel     status\n---------------------\ngossip         ON\nauction        ON\nmusic          ON\n"
    "Q/A            ON\nQuote          ON\ngrats          ON\nshouts         ON\ntells          ON\nquiet mode     OFF\n"
)


def test_stocks_channels(two):
    ch, _other = two
    assert list(channels.CHANNELS.table) == ["gossip", "auction", "music", "question", "answer", "quote", "grats"]
    ch.prompt, ch.lines = "", merc.PAGELEN
    run(ch, "channels")
    assert said(ch) == STOCK
    for name, title, flag in (
        ("gossip", "Gossip", CommFlag.NOGOSSIP),
        ("auction", "Auction", CommFlag.NOAUCTION),
        ("music", "Music", CommFlag.NOMUSIC),
        ("question", "Q/A", CommFlag.NOQUESTION),
        ("answer", "Q/A", CommFlag.NOQUESTION),
        ("quote", "Quote", CommFlag.NOQUOTE),
        ("grats", "Grats", CommFlag.NOGRATS),
    ):
        run(ch, name)
        assert said(ch) == "%s channel is now OFF.\n" % title and ch.comm & flag
        run(ch, name)
        assert said(ch) == "%s channel is now ON.\n" % title and not ch.comm & flag


def test_who_hears_a_stock_channel(two):
    ch, other = two
    other.in_room.get(other)
    _room(TEMPLE).put(other)
    for position, channel, heard in (
        (merc.POS_STUNNED, "gossip", ""),
        (merc.POS_STUNNED, "auction", "Talkone auctions 'x'\n"),
        (merc.POS_SLEEPING, "gossip", "Talkone gossips 'x'\n"),
    ):
        other.position = position
        run(ch, channel + " x")
        assert said(other) == heard
    other.position = merc.POS_STANDING
    for flag in (CommFlag.QUIET, CommFlag.NOGOSSIP):
        other.comm |= flag
        run(ch, "gossip x")
        assert said(other) == ""
        other.comm &= ~flag
    said(ch)
    ch.comm |= CommFlag.QUIET
    run(ch, "gossip x")
    assert said(ch) == "You must turn off quiet mode first.\n"
    ch.comm = (ch.comm | CommFlag.NOCHANNELS) & ~CommFlag.QUIET
    run(ch, "gossip x")
    assert said(ch) == "The gods have revoked your channel priviliges.\n" and said(other) == ""


NEWBIE = "api.channel('newbie', off=api.CommFlag.NOCLAN, to_others=\"[[NEWBIE]] $n: $t\", scope=%s)\n"


def test_a_pack_adds_a_channel(pack, two):
    ch, other = two
    pack(NEWBIE % "None")
    run(ch, "newbie hi")
    assert (said(ch), said(other)) == ("You newbie 'hi'\n", "[[NEWBIE]] Talkone: hi\n")
    run(other, "newbie")
    assert said(other) == "Newbie channel is now OFF.\n"
    run(ch, "newbie hi")
    assert said(other) == ""
    run(other, "channels")
    assert "grats          ON\nnewbie         OFF\nshouts" in said(other)
    pack(NEWBIE % "api.same_area")  # a new version of the file: its row goes in the old one's place
    said(ch), run(other, "newbie"), said(other)
    run(ch, "newbie near")
    assert said(other) == "[[NEWBIE]] Talkone: near\n"
    other.in_room.get(other)
    _room(TEMPLE).put(other)
    run(ch, "newbie far")
    assert said(other) == ""
    registry.unload("a/one.py")
    said(ch)
    run(ch, "newbie hi")
    assert said(ch) == "Huh?\n" and "newbie" not in channels.CHANNELS.table


def test_a_pack_takes_a_stock_channels_place_and_gives_it_back(pack, two):
    ch, other = two
    with pytest.raises(registry.CollisionError):
        pack("api.channel('gossip', off=api.CommFlag.NOGOSSIP)\n", "b/clash.py")
    pack(
        'api.channel(\'gossip\', off=api.CommFlag.NOGOSSIP, to_self="You chat: $t", to_others="$n chats: $t", level=45, override=True)\n'
    )
    run(ch, "gossip $t hi")
    assert (said(ch), said(other)) == ("You chat: $t hi\n", "Talkone chats: $t hi\n")
    run(ch, ". hi")  # an alias of stock's stays stock's
    assert said(other) == "Talkone gossips 'hi'\n"
    assert list(channels.CHANNELS.table)[0] == "gossip"
    said(ch)
    ch.level = ch.trust = 10
    run(ch, "channels")
    assert "gossip" not in said(ch)  # nobody is shown a channel it may not use
    registry.unload("a/one.py")
    run(ch, "gossip hi")
    assert said(ch) == "You gossip 'hi'\n"


def test_a_pack_drops_a_channel(pack, two):
    ch, _other = two
    ch.level = ch.trust = merc.MAX_LEVEL
    ch.prompt, ch.lines = "", merc.PAGELEN
    assert interp.find_command("musi", ch.trust).name == "music"
    pack("api.drop_command('music')\napi.drop_command('grats')\n")
    run(ch, "music la la")
    assert said(ch) == "Huh?\n" and interp.find_command("musi", ch.trust) is None
    run(ch, "channels")
    assert said(ch) == STOCK.replace("music          ON\n", "").replace("grats          ON\n", "god channel    ON\n")
    registry.unload("a/one.py")
    run(ch, "music la")
    assert said(ch) == "You MUSIC: 'la'\n"


def test_a_live_reload_keeps_the_channels(two):
    ch, other = two
    before = list(channels.CHANNELS.table)
    old = channels.CHANNELS.table["gossip"]
    reload.reload("core")
    assert list(channels.CHANNELS.table) == before and channels.CHANNELS.table["gossip"] is not old
    run(ch, "gossip hi")
    assert said(other) == "Talkone gossips 'hi'\n"
    assert hooks.hears(ch, other, "gossip")


# --- what the review of these points found ------------------------------------------------


@pytest.mark.parametrize("command", ["tell talktwo hi", "reply hi"])
@pytest.mark.parametrize("away", ["afk", "no link"])
def test_a_tell_that_waits_is_speech_too(pack, two, command, away):
    """One who is away gets it from `replay`: a pack's words count there too
    (channel "kept tell"), and no words keep nothing."""
    ch, victim = two
    ch.reply = victim
    told = pack(
        "@api.hook(api.hooks.speech)\ndef gag(ch, text, channel):\n    told.append(channel)\n"
        "    if text == 'hi':\n        ch.send('Mmf.\\n')\n        return ''\n    return text.upper()\n"
    )
    if away == "afk":
        victim.comm |= CommFlag.AFK
    else:
        victim.desc = None
    ch.captured.clear()
    run(ch, command)
    assert "".join(ch.captured) == "Mmf.\n" and victim.buffer.string == ""
    run(ch, command.replace("hi", "hello"))
    assert "Talkone tells you 'HELLO'" in victim.buffer.string
    assert told == ["kept tell"] * 2


def test_a_channel_may_take_the_place_of_a_plain_command(pack, two):
    """Stock's clan and shout are commands, not rows of the registry."""
    ch, other = two
    pack("api.channel('shout', off=api.CommFlag.NOGOSSIP, to_others='$n bellows: $t', override=True)\n")
    run(ch, "shout hello")
    assert "Talkone bellows: hello\n" in "".join(other.captured)
