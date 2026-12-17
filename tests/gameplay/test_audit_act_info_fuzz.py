"""Wave 3, Task 9: odd-input fuzz over every act_info.c command.

Each command runs at level 1 and level 60 with the audit protocol's
arguments, plus odd targets for look, read and examine and odd help
topics. A switched immortal (the command runs as an NPC with a
descriptor) runs the same set. Every line goes through the same
boundary.guard("command") the live comm loop uses, so a crash anywhere
reaches discord. The test asserts discord stays empty.
"""

import pytest
from helpers import _room, make_pc, run, spawn_item, spawn_mob

from rom24 import boundary, instance, merc
from rom24.flags import AffectFlag

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
GUILD = 3019  # the guildmaster (ACT_PRACTICE)
CITYGUARD = 3068

COMMANDS = [
    "scroll",
    "socials",
    "motd",
    "imotd",
    "rules",
    "story",
    "wizlist",
    "autolist",
    "autoassist",
    "autoexit",
    "autogold",
    "autoloot",
    "autosac",
    "autosplit",
    "brief",
    "compact",
    "show",
    "prompt",
    "combine",
    "noloot",
    "nofollow",
    "nosummon",
    "look",
    "read",
    "examine",
    "exits",
    "worth",
    "score",
    "affects",
    "time",
    "weather",
    "help",
    "whois",
    "who",
    "count",
    "inventory",
    "equipment",
    "compare",
    "credits",
    "where",
    "consider",
    "title",
    "description",
    "report",
    "practice",
    "wimpy",
    "password",
]
ARGS = [
    "",
    "x",
    "nosuchthing",
    "0",
    "-1",
    "99999",
    "all",
    "all.x",
    "2.x",
    "'a b'",
    "a" * 300,
]
LOOK_TARGETS = [
    "auto",
    "in",
    "on",
    "i",
    "in x",
    "in sword",
    "in bag",
    "in beer",
    "in fuzzmoney",
    "in 2.bag",
    "sword",
    "bag",
    "beer",
    "fuzzmoney",
    "fuzzjuke",
    "guard",
    "self",
    "n",
    "north",
    "d",
    "down",
    "nor",
    "up",
    ".",
    "1.",
    "2.",
    "0.sword",
    "-1.sword",
    "2.sword",
    "3.bag",
    "letter",
    "'big bag'",
    '"bag"',
    "~",
    "%s",
]
HELP_TOPICS = [
    "'",
    '"',
    "a b c",
    "imotd",
    "summary",
    "%s",
    "~",
    "-",
    "1",
    "'' ''",
    "motd motd",
    "all",
]


def _guarded(ch, line):
    with boundary.guard("command", ch=ch, cmd=line[:40], room=ROOM, trips=False):
        ch.interpret(line)


def _lines():
    lines = []
    for cmd in COMMANDS:
        for arg in ARGS:
            lines.append(("%s %s" % (cmd, arg)).strip())
    for cmd in ("look", "read", "examine"):
        for target in LOOK_TARGETS:
            lines.append("%s %s" % (cmd, target))
    for topic in HELP_TOPICS:
        lines.append("help %s" % topic)
    for arg in ("+ x", "-", "+", "- x", "+" + "y" * 300):
        lines.append("description %s" % arg)
    for arg in ("sword bag", "sword sword", "bag 2.bag", "x y"):
        lines.append("compare %s" % arg)
    for arg in ("10 20 30", "+5 -5", "c", "e", "lon", "clan", "imm", "mag 1"):
        lines.append("who %s" % arg)
    return lines


def _stock(pc):
    """Give the pc something to look at, compare and examine, and every
    detect affect format_obj_to_char reads."""
    for aff in (
        AffectFlag.DETECT_EVIL,
        AffectFlag.DETECT_GOOD,
        AffectFlag.DETECT_MAGIC,
        AffectFlag.DETECT_INVIS,
    ):
        pc.affected_by |= aff
    for vnum in (3022, 3032, 3000):  # a long sword, a bag, a beer
        spawn_item(vnum, pc)
    money = spawn_item(3032, pc)
    money.item_type = merc.ITEM_MONEY
    money.name = "fuzzmoney"
    money.value = [0, 3, 0, 0, 0]
    juke = spawn_item(3032, _room(ROOM))
    juke.item_type = merc.ITEM_JUKEBOX
    juke.name = "fuzzjuke"
    juke.value = [-1, -1, -1, -1, -1]
    return juke


def _playing(monkeypatch, *descs):
    """A descriptor list of these descriptors, each in CON_PLAYING, so the
    descriptor loops of who, whois, where and count run. count keeps the
    most players seen in a module global (stock's static max_on); put it
    back afterwards, or a later count test sees this test's players."""
    from rom24 import interp, nanny

    for d in descs:
        monkeypatch.setattr(d, "is_connected", lambda state: state is nanny.con_playing, raising=False)
    monkeypatch.setattr(merc, "descriptor_list", list(descs))
    shim = interp.cmd_table["count"].do_fun
    shim.__closure__[shim.__code__.co_freevars.index("func")].cell_contents
    monkeypatch.setattr(merc, "max_on", merc.max_on)


def _onlookers(room, tag):
    """Another player, and an immortal switched into a mob, both playing.
    Returns (player, immortal, mob)."""
    other = make_pc(name="Fuzzother" + tag, room_vnum=ROOM, level=10)
    watcher = make_pc(name="Fuzzwatch" + tag, room_vnum=ROOM, level=60)
    puppet = spawn_mob(CITYGUARD, room)
    puppet.name = "zzpuppet" + tag
    assert run(watcher, "switch zzpuppet" + tag) == "Ok.\n"
    return other, watcher, puppet


def _gone_all(room, chars, items):
    for ch in chars:
        if ch.desc is not None and getattr(ch.desc, "original", None) is not None:
            ch.interpret("return")
    for item in items:
        if item.instance_id in instance.items:
            item.extract()
    for ch in chars:
        if ch.instance_id in instance.characters:
            ch.extract(True)


def _reset(pc):
    pc.position = merc.POS_STANDING
    pc.wait = 0
    pc.hit = pc.max_hit = 100
    pc.practice = 5


@pytest.mark.parametrize("level", [1, 60])
def test_act_info_commands_survive_odd_input(discord, booted_world, monkeypatch, level):
    room = _room(ROOM)
    pc = make_pc(name="Fuzzinfo%d" % level, room_vnum=ROOM, level=level)
    mob = spawn_mob(CITYGUARD, room)
    juke = _stock(pc)
    other, watcher, puppet = _onlookers(room, str(level))
    _playing(monkeypatch, pc.desc, other.desc, puppet.desc)
    try:
        assert "Fuzzother%d" % level in run(pc, "who")
        for line in _lines():
            _reset(pc)
            _guarded(pc, line)
        # practice with a practice mob in the room
        room.get(pc)
        _room(GUILD).put(pc)
        for arg in ARGS + ["d", "dirt", "magic missile", "'"]:
            _reset(pc)
            _guarded(pc, ("practice " + arg).strip())
        assert discord.drain() == []
    finally:
        if pc.in_room is not None:
            pc.in_room.get(pc)
        room.put(pc)
        _gone_all(room, (puppet, watcher, other, mob, pc), (juke,))


def test_act_info_commands_survive_as_a_switched_mob(discord, booted_world, monkeypatch):
    """Stock runs these commands for an NPC with a descriptor (a switched
    immortal); several port commands assumed a Pc. The description lines
    run too: do_description edits a switched mob's own text."""
    room = _room(ROOM)
    imm = make_pc(name="Fuzzinfosw", room_vnum=ROOM, level=60)
    mob = spawn_mob(CITYGUARD, room)
    mob.name = "zzfuzzmob"
    jukes = (_stock(imm), _stock(mob))
    other, watcher, puppet = _onlookers(room, "sw")
    try:
        assert run(imm, "switch zzfuzzmob") == "Ok.\n"
        _playing(monkeypatch, mob.desc, other.desc, puppet.desc)
        start = len(imm.captured)
        mob.interpret("who")
        assert "Fuzzothersw" in "".join(imm.captured[start:])
        for line in _lines():
            if line.startswith("password"):
                continue
            mob.position = merc.POS_STANDING
            mob.wait = 0
            _guarded(mob, line)
        assert discord.drain() == []
    finally:
        _gone_all(room, (mob, puppet, watcher, other, imm), jukes)
