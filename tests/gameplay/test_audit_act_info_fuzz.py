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

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
GUILD = 3019  # the guildmaster (ACT_PRACTICE)
CITYGUARD = 3068

COMMANDS = [
    "scroll", "socials", "motd", "imotd", "rules", "story", "wizlist",
    "autolist", "autoassist", "autoexit", "autogold", "autoloot", "autosac",
    "autosplit", "brief", "compact", "show", "prompt", "combine", "noloot",
    "nofollow", "nosummon", "look", "read", "examine", "exits", "worth",
    "score", "affects", "time", "weather", "help", "whois", "who", "count",
    "inventory", "equipment", "compare", "credits", "where", "consider",
    "title", "description", "report", "practice", "wimpy", "password",
]
ARGS = [
    "", "x", "nosuchthing", "0", "-1", "99999", "all", "all.x", "2.x",
    "'a b'", "a" * 300,
]
LOOK_TARGETS = [
    "auto", "in", "on", "i", "in x", "in sword", "in bag", "in beer",
    "in fuzzmoney", "in 2.bag", "sword", "bag", "beer", "fuzzmoney",
    "fuzzjuke", "guard", "self", "n", "north", "d", "down", "nor", "up",
    ".", "1.", "2.", "0.sword", "-1.sword", "2.sword", "3.bag", "letter",
    "'big bag'", '"bag"', "~", "%s",
]
HELP_TOPICS = [
    "'", '"', "a b c", "imotd", "summary", "%s", "~", "-", "1", "'' ''",
    "motd motd", "all",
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
        merc.AFF_DETECT_EVIL,
        merc.AFF_DETECT_GOOD,
        merc.AFF_DETECT_MAGIC,
        merc.AFF_DETECT_INVIS,
    ):
        pc.affected_by.set_bit(aff)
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


def _reset(pc):
    pc.position = merc.POS_STANDING
    pc.wait = 0
    pc.hit = pc.max_hit = 100
    pc.practice = 5


@pytest.mark.parametrize("level", [1, 60])
def test_act_info_commands_survive_odd_input(discord, booted_world, level):
    room = _room(ROOM)
    pc = make_pc(name="Fuzzinfo%d" % level, room_vnum=ROOM, level=level)
    mob = spawn_mob(CITYGUARD, room)
    _stock(pc)
    try:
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
        for ch in (mob, pc):
            if ch.instance_id in instance.characters:
                ch.extract(True)


def test_act_info_commands_survive_as_a_switched_mob(discord, booted_world):
    """Stock runs these commands for an NPC with a descriptor (a switched
    immortal); several port commands assumed a Pc."""
    room = _room(ROOM)
    imm = make_pc(name="Fuzzinfosw", room_vnum=ROOM, level=60)
    mob = spawn_mob(CITYGUARD, room)
    mob.name = "zzfuzzmob"
    _stock(imm)
    _stock(mob)
    try:
        assert run(imm, "switch zzfuzzmob") == "Ok.\n"
        for line in _lines():
            if line.startswith(("password", "description")):
                continue
            mob.position = merc.POS_STANDING
            mob.wait = 0
            _guarded(mob, line)
        assert discord.drain() == []
    finally:
        if mob.desc is not None:
            mob.interpret("return")
        for ch in (mob, imm):
            if ch.instance_id in instance.characters:
                ch.extract(True)
