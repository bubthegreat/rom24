"""Wave 3, Task 18: odd-input fuzz over the commands of skills.c, healer.c,
scan.c, flags.c, interp.c and alias.c, and over interpret() and the comm.c
input path with odd raw lines.

Each command runs at level 1 and level 60 with the audit protocol's
arguments, plus forms of its own. A trainer (ACT_GAIN) and a healer
(ACT_IS_HEALER) stand in the room, so gain and heal reach their deeper
branches, and "flag" names only characters the test made. A mob runs the
same lines too, so the NPC paths (IS_NPC returns, socials, logging) run.

Then odd raw lines go to interpret() directly and through a real
TelnetClient (comm.process_input, read_from_buffer, the pager and
substitute_alias): an empty line, spaces only, a lone "'", "!" repeats,
very long input, backspaces and control characters.

Every line goes through the same boundary.guard("command") the live comm
loop uses, so a crash anywhere reaches discord. The test asserts discord
stays empty, and that no character the test did not make moved, lost
gold, silver or hit points, or changed its act, comm or affect flags.
"""

import pytest
from helpers import _room, make_pc, spawn_mob

from rom24 import boundary, comm, instance, merc, nanny, settings
from rom24.flags import ActFlag
from rom24.miniboa.telnet import TelnetClient

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068

COMMANDS = [
    "gain",
    "groups",
    "info",
    "skills",
    "spells",
    "heal",
    "scan",
    "flag",
    "alias",
    "alia",
    "unalias",
    "commands",
    "wizhelp",
    "socials",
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
EXTRA = {
    "gain": [
        "list",
        "convert",
        "points",
        "rom basics",
        "attack",
        "bash",
        "magic missile",
        "enhanced damage",
        "l",
        "c",
        "p",
        "'second attack'",
    ],
    "groups": ["attack", "rom basics", "ALL", "weaponsmaster", "z"],
    "skills": ["1 51", "51 1", "+5", "-5 10", "0 0", "1 x", "²", "all 5"],
    "spells": ["1 51", "51 1", "+5", "-5 10", "0 0", "1 x", "²", "all 5"],
    "heal": [
        "light",
        "serious",
        "critic",
        "heal",
        "blind",
        "disease",
        "poison",
        "uncurse",
        "curse",
        "refresh",
        "moves",
        "mana",
        "energize",
        "l",
    ],
    "scan": ["n", "north", "e", "s", "w", "u", "d", "down", "no", "dow"],
    "flag": [
        "mob",
        "char",
        "mob fuzzmob",
        "mob fuzzmob act",
        "mob fuzzmob act sentinel",
        "mob fuzzmob act + sentinel",
        "mob fuzzmob act - sentinel",
        "mob fuzzmob act = aggressive",
        "mob fuzzmob act +sentinel",
        "mob fuzzmob aff + sanctuary",
        "mob fuzzmob imm + fire",
        "mob fuzzmob res - fire",
        "mob fuzzmob vuln = cold",
        "mob fuzzmob form + animal",
        "mob fuzzmob parts - head",
        "mob fuzzmob comm + quiet",
        "mob fuzzmob plr + holylight",
        "mob fuzzmob nosuchfield x",
        "mob fuzzmob act + nosuchflag",
        "char self plr + permit",
        "char self plr - permit",
        "char self comm + quiet",
        "char self comm - quiet",
        "char self act + sentinel",
        "char self form + animal",
        "char self parts + head",
        "char fuzzmob act x",
        "char nosuchperson act x",
        "x y z w",
    ],
    "alias": [
        "x say hi",
        "x",
        "y say ~tilde~",
        "una x",
        "alias x",
        "z delete",
        "z prefix",
        "z del",
        "'a b' say q",
        "w " + "b" * 300,
        "x say again",
    ],
    "unalias": ["x", "y", "z", "w", "'a b'"],
}
SOCIAL_LINES = [
    "smile",
    "smile self",
    "smile x",
    "smile fuzzmob",
    "smile 2.fuzzmob",
    "sm",
    "kiss all.x",
    "snore",
    "bounce '",
    "gack -1.x",
]
RAW_LINES = [
    "",
    "   ",
    "'",
    "' hello",
    "!",
    "!!",
    "!!!!!!!!",
    "!look",
    ".",
    ",",
    ";",
    ":",
    "a" * 5000,
    " " * 400 + "look",
    "\x00",
    "\x01\x02\x03",
    "\x1b[A",
    "\t\tlook",
    "look\x7f",
    "\b\b\b",
    "say éè☃",
    "�",
    "%s %d $n $N",
    "~",
    "''''",
    '"""',
    "'" * 300,
]


def _guarded(ch, line):
    with boundary.guard("command", ch=ch, cmd=line[:40], room=ROOM, trips=False):
        ch.interpret(line)


def _lines():
    lines = []
    for cmd in COMMANDS:
        for arg in ARGS + EXTRA.get(cmd, []):
            lines.append(("%s %s" % (cmd, arg)).strip())
    return lines + SOCIAL_LINES + RAW_LINES


def _world():
    """{id: state} for every character alive now."""
    return {
        cid: (
            ch.in_room.instance_id if ch.in_room is not None else None,
            ch.gold,
            ch.silver,
            ch.hit,
            int(ch.comm),
            int(ch.act),
            int(ch.affected_by),
        )
        for cid, ch in instance.characters.items()
    }


def _changed(before):
    now = _world()
    return sorted(cid for cid, state in before.items() if now.get(cid) != state)


def _gone(*chars):
    for ch in chars:
        if ch is not None and ch.instance_id in instance.characters:
            ch.fighting = None
            ch.extract(True)


def _reset(ch):
    ch.position = merc.POS_STANDING
    ch.wait = 0
    ch.fighting = None


@pytest.mark.parametrize("level", [1, 60])
def test_interp_module_commands_survive_odd_input(discord, booted_world, monkeypatch, level):
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "LOGALL", True)  # the log path runs too
    room = _room(ROOM)
    before = _world()
    pc = make_pc(name="Fuzzinterp%d" % level, room_vnum=ROOM, level=level)
    pc.gold = 100
    pc.train = 20
    pc.practice = 20
    trainer = spawn_mob(CITYGUARD, room)
    trainer.act |= ActFlag.GAIN
    trainer.name = "fuzztrainer"
    healer = spawn_mob(CITYGUARD, room)
    healer.act |= ActFlag.HEALER
    healer.name = "fuzzhealer"
    target = spawn_mob(CITYGUARD, room)
    target.name = "fuzzmob x a b"
    made = (pc, trainer, healer, target)
    try:
        for line in _lines():
            for ch in made:
                _reset(ch)
            _guarded(pc, line)
        assert discord.drain() == []
        made_ids = {ch.instance_id for ch in made}
        assert [cid for cid in _changed(before) if cid not in made_ids] == []
    finally:
        _gone(*made)


def test_interp_module_commands_survive_as_a_mob(discord, booted_world, monkeypatch):
    """The same lines with an NPC actor (force, order, switch): the IS_NPC
    returns, socials and logging run for a mob."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    room = _room(ROOM)
    before = _world()
    mob = spawn_mob(CITYGUARD, room)
    mob.name = "fuzzactor"
    mob.trust = 60
    target = spawn_mob(CITYGUARD, room)
    target.name = "fuzzmob x a b"
    try:
        for line in _lines():
            _reset(mob)
            _reset(target)
            _guarded(mob, line)
        assert discord.drain() == []
        made = {mob.instance_id, target.instance_id}
        assert [cid for cid in _changed(before) if cid not in made] == []
    finally:
        _gone(mob, target)


class _FakeSock:
    def __init__(self, fileno):
        self.sent = []
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


def test_odd_raw_lines_survive_the_input_path(discord, booted_world, monkeypatch):
    """Odd lines through comm.process_input: read_from_buffer, "!" repeats,
    the pager (scroll 10 and a long help), a prefix, and the snooper's
    copy of the output."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    before = _world()
    pc = make_pc(name="Fuzzraw", room_vnum=ROOM, level=60)
    imm = make_pc(name="Fuzzsnoop", room_vnum=3001, level=60)
    ds = []
    for i, ch in enumerate((pc, imm), 1):
        d = TelnetClient(_FakeSock(i), ("127.0.0.1", 4000 + i))
        comm.init_descriptor(d)
        d.character = ch
        ch.desc = d
        ch.send = d.send
        d.set_connected(nanny.con_playing)
        ds.append(d)
    d, d_imm = ds
    d.snoop_by = d_imm
    pc.lines = 8
    lines = (
        RAW_LINES
        + ["help", "", "", "q", "help", "!", "", "x"]
        + ["say first", "!", "!!", "!x", "", "!"]
        + ["prefix say", "", "!", "hello", "prefix", "prefix"]
        + ["say x"] * 30
        + ["\b" * 50 + "look", "lo\bok", "a" * 253, "a" * 254, "a" * 255]
    )
    try:
        for line in lines:
            pc.position = merc.POS_STANDING
            pc.wait = 0
            d.command_list.append(line)
            d.cmd_ready = True
            comm.process_input()
            for desc in ds:
                desc.socket_send()
        assert discord.drain() == []
        made = {pc.instance_id, imm.instance_id}
        assert [cid for cid in _changed(before) if cid not in made] == []
    finally:
        d.snoop_by = None
        for desc in ds:
            comm.close_socket(desc)
        _gone(pc, imm)
