"""Wave 3, Task 12: odd-input fuzz over the act_wiz.c commands of Part 1.

Part 1 is do_wiznet and every command from do_advance to do_mwhere. Each
command runs at level 1 and level 60 with the audit protocol's arguments,
and with a player target, a mob target and object targets (one on the
floor, one a mob carries). A mob with an immortal's trust runs them too,
so the code paths for an NPC actor (IS_NPC(ch)) run as well.

At level 1 every command here is out of reach, so each line must give the
stock refusal ("Huh?"). Every line goes through the same
boundary.guard("command") the live comm loop uses, so a crash anywhere
reaches discord. The test asserts discord stays empty.

Every target is a test-made character or object; the destructive commands
(deny, force, freeze, advance, mset) only ever name those. The world is
booted once per session, so each test also checks that it left the world
alone, as the magic.c and act_obj.c fuzzes do: no character it did not make
moved, vanished, or changed its gold or silver, and every object that was
in the test rooms before the test is still there. "log all" flips a global
flag, so the test puts it back.
"""

import pytest
from helpers import _room, make_pc, spawn_item, spawn_mob

from rom24 import boundary, fight, instance, merc, settings
from rom24.flags import PlrFlag

ROOM = 3008  # The Defunct Reception: lit, not safe; a notice and a letter
TEMPLE = 3001  # The Temple Of Mota: north leads to 3054
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
BAG = 3032

COMMANDS = [
    "wiznet",
    "advance",
    "at",
    "poofin",
    "poofout",
    "clone",
    "deny",
    "disconnect",
    "gecho",
    "force",
    "freeze",
    "goto",
    "guild",
    "holylight",
    "incognito",
    "invis",
    "wizinvis",
    "load",
    "log",
    "mfind",
    "mload",
    "mset",
    "mstat",
    "mwhere",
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
TARGETS = ["fuzztarget", "fuzzmob", "fuzzsword", "fuzzcarried", "self"]
EXTRA = {
    "wiznet": ["on", "off", "status", "show", "prefix", "secure", "ticks", "o", "s"],
    "advance": [
        "fuzztarget 5",
        "fuzztarget 1",
        "fuzztarget 60",
        "fuzztarget 61",
        "fuzztarget -1",
        "fuzztarget +3",
        "fuzztarget x",
        "fuzzmob 5",
        "nosuchthing 5",
        "self 60",
    ],
    "at": [
        "%d look" % TEMPLE,
        "%d north" % TEMPLE,
        "+%d look" % TEMPLE,
        "-1 look",
        "99999 look",
        "fuzztarget say hi",
        "fuzzmob look",
        "fuzzsword look",
        "fuzzcarried look",
        "%d at 3054 look" % TEMPLE,
        "%d goto %d" % (TEMPLE, ROOM),
        "x look",
    ],
    "poofin": ["Fuzzwiz60 arrives", "Fuzzwiz60 ~tilde~", "nameless"],
    "poofout": ["Fuzzwiz60 leaves", "Fuzzwiz60 ~tilde~", "nameless"],
    "clone": [
        "fuzzsword",
        "object fuzzsword",
        "obj fuzzbag",
        "mobile fuzzmob",
        "mob fuzzmob",
        "character fuzzmob",
        "fuzzmob",
        "fuzztarget",
        "character fuzztarget",
        "object",
        "mobile",
        "object x",
        "mobile x",
        "notice",
        "letter",
    ],
    "deny": ["fuzztarget", "fuzzmob", "self"],
    "disconnect": ["fuzztarget", "fuzzmob", "self", "+5", "1"],
    "gecho": ["hello world", "$n $N $t"],
    "force": [
        "fuzzmob say hi",
        "fuzztarget say hi",
        "fuzztarget delete",
        "fuzztarget emote waves",
        "all emote waves",
        "players emote waves",
        "gods emote waves",
        "self look",
        "nosuchthing look",
        "fuzzmob 'a b'",
        "fuzztarget quit",
    ],
    "freeze": ["fuzztarget", "fuzztarget", "fuzzmob", "self"],
    "goto": [
        "fuzztarget",
        "fuzzmob",
        "fuzzsword",
        "fuzzcarried",
        "%d" % TEMPLE,
        "+%d" % TEMPLE,
        "self",
    ],
    "guild": [
        "fuzztarget rom",
        "fuzztarget loner",
        "fuzztarget none",
        "fuzztarget nosuchclan",
        "fuzzmob rom",
        "fuzzmob none",
        "nosuchthing rom",
        "self none",
    ],
    "holylight": ["x"],
    "incognito": ["5", "5abc", "+7", "61", "2", "1"],
    "invis": ["5", "5abc", "+7", "61", "2", "1"],
    "wizinvis": ["5", "61"],
    "load": [
        "mob %d" % CITYGUARD,
        "mob +%d" % CITYGUARD,
        "mob -1",
        "mob x",
        "char %d" % CITYGUARD,
        "obj %d" % SWORD,
        "obj %d 5" % SWORD,
        "obj x",
        "obj",
        "mob",
        "nosuch 5",
    ],
    "log": ["fuzztarget", "fuzztarget", "fuzzmob", "self", "all", "all"],
    "mfind": ["cityguard", "cityguard oldstyle", "grocer"],
    "mload": ["%d" % CITYGUARD, "+%d" % CITYGUARD, "-1"],
    "mset": [
        "fuzztarget str 18",
        "fuzztarget str 99",
        "fuzztarget int x",
        "fuzztarget wis 3",
        "fuzztarget dex -1",
        "fuzztarget con 25",
        "fuzztarget sex 2",
        "fuzztarget sex 5",
        "fuzztarget class mage",
        "fuzztarget class x",
        "fuzztarget level 5",
        "fuzzmob level 5",
        "fuzzmob level 99",
        "fuzztarget gold 5",
        "fuzztarget silver -1",
        "fuzztarget hp 100",
        "fuzztarget hp -11",
        "fuzztarget mana 50",
        "fuzztarget move 50",
        "fuzztarget practice 5",
        "fuzztarget train 5",
        "fuzztarget align -500",
        "fuzztarget thirst 10",
        "fuzztarget drunk 10",
        "fuzztarget full 10",
        "fuzztarget hunger 10",
        "fuzzmob thirst 10",
        "fuzztarget race elf",
        "fuzztarget race bat",
        "fuzztarget race unique",
        "fuzztarget race x",
        "fuzzmob race bat",
        "fuzzmob group 5",
        "fuzztarget group 5",
        "fuzztarget nosuchfield 5",
        "fuzztarget str",
        "fuzztarget gold 5 6",
        "fuzztarget gold ~5",
    ],
    "mstat": ["fuzztarget", "fuzzmob", "self", "fuzztarget nosuch", "cityguard"],
    "mwhere": ["fuzztarget", "fuzzmob", "cityguard"],
}


def _gone(ch):
    if ch is not None and ch.instance_id in instance.characters:
        fight.stop_fighting(ch, True)
        ch.extract(True)


def _move(ch, room):
    if ch.in_room is not room:
        if ch.in_room is not None:
            ch.in_room.get(ch)
        room.put(ch)


def _reset(actor, room):
    fight.stop_fighting(actor, True)
    _move(actor, room)
    actor.position = merc.POS_STANDING
    actor.wait = actor.daze = 0
    actor.invis_level = actor.incog_level = 0
    if not actor.is_npc():
        actor.act &= ~PlrFlag.FREEZE


def _world():
    """{id: (room id, gold, silver)} for every character alive now (the
    boot mobs, and anything earlier tests left)."""
    return {
        cid: (
            ch.in_room.instance_id if ch.in_room is not None else None,
            ch.gold,
            ch.silver,
        )
        for cid, ch in instance.characters.items()
    }


def _world_changes(before):
    changed = []
    for cid, (room_id, gold, silver) in before.items():
        ch = instance.characters.get(cid)
        if ch is None:
            changed.append(cid)
            continue
        now = ch.in_room.instance_id if ch.in_room is not None else None
        if (now, ch.gold, ch.silver) != (room_id, gold, silver):
            changed.append(cid)
    return sorted(changed)


def _restore_world(before):
    for cid, (room_id, gold, silver) in before.items():
        ch = instance.characters.get(cid)
        if ch is None:
            continue
        ch.gold, ch.silver = gold, silver
        if room_id is None:
            continue
        if ch.in_room is not None and ch.in_room.instance_id == room_id:
            continue
        fight.stop_fighting(ch, True)
        if ch.in_room is not None:
            ch.in_room.get(ch)
        instance.global_instances[room_id].put(ch)


def _objects(rooms):
    return {room.instance_id: set(room.inventory) & set(instance.items) for room in rooms}


def _lost_objects(before):
    lost = []
    for holder_id, item_ids in before.items():
        holder = instance.global_instances[holder_id]
        lost += sorted(item_ids - set(holder.inventory))
    return lost


def _lines(command):
    return [("%s %s" % (command, arg)).strip() for arg in ARGS + TARGETS + EXTRA.get(command, [])]


class _Targets:
    """The test-made targets, remade when a command removed one."""

    def __init__(self, room):
        self.room = room
        self.pc = self.mob = self.sword = self.bag = self.carried = None

    def ensure(self):
        if self.pc is None or self.pc.instance_id not in instance.characters:
            self.pc = make_pc(name="Fuzztarget", level=5, room_vnum=ROOM)
        _move(self.pc, self.room)
        self.pc.act &= ~PlrFlag.FREEZE
        self.pc.position = merc.POS_STANDING
        if self.mob is None or self.mob.instance_id not in instance.characters:
            self.mob = spawn_mob(CITYGUARD, self.room, level=5)
            self.mob.name = "fuzzmob"
        _move(self.mob, self.room)
        fight.stop_fighting(self.mob, True)
        self.mob.position = merc.POS_STANDING
        if self.carried is None or self.carried.instance_id not in instance.items:
            self.carried = spawn_item(SWORD, self.mob)
            self.carried.name = "fuzzcarried"
        if self.sword is None or self.sword.instance_id not in instance.items:
            self.sword = spawn_item(SWORD, self.room)
            self.sword.name = "fuzzsword"
        if self.bag is None or self.bag.instance_id not in instance.items:
            self.bag = spawn_item(BAG, self.room)
            self.bag.name = "fuzzbag"
            inner = spawn_item(SWORD, self.bag)
            inner.name = "fuzzinner"

    def remove(self):
        _gone(self.pc)
        _gone(self.mob)
        for item in (self.sword, self.bag, self.carried):
            if item is not None and item.instance_id in instance.items:
                item.extract()


def _run_all(actor, targets, room):
    for command in COMMANDS:
        for line in _lines(command):
            targets.ensure()
            _reset(actor, room)
            with boundary.guard("command", ch=actor, cmd=line[:40], room=actor.in_room.vnum, trips=False):
                actor.interpret(line)


def _new_chars(before_ids):
    return [instance.characters[c] for c in set(instance.characters) - before_ids]


@pytest.mark.parametrize("level", [1, 60])
def test_act_wiz_part1_commands_survive_odd_input(discord, booted_world, level, monkeypatch):
    monkeypatch.setattr(settings, "LOGALL", settings.LOGALL)
    room = _room(ROOM)
    before = _world()
    objects_before = _objects([room, _room(TEMPLE)])
    pc = make_pc(name="Fuzzwiz%d" % level, level=level, room_vnum=ROOM)
    targets = _Targets(room)
    try:
        _run_all(pc, targets, room)
        if level == 1:
            # Every command here is beyond a level 1 player: stock "Huh?".
            # The port's DETAILED_INVALID_COMMANDS setting (an interp.c
            # matter, not act_wiz.c) words that line its own way.
            monkeypatch.setattr(settings, "DETAILED_INVALID_COMMANDS", False)
            pc.captured = []
            for command in COMMANDS:
                pc.interpret("%s fuzztarget" % command)
            assert pc.captured == ["Huh?\n"] * len(COMMANDS)
        _reset(pc, room)
        assert discord.drain() == []
        assert _world_changes(before) == []
        assert _lost_objects(objects_before) == []
    finally:
        _restore_world(before)
        for ch in _new_chars(set(before)):
            _gone(ch)
        targets.remove()
        _gone(pc)


def test_act_wiz_part1_commands_survive_an_npc_actor(discord, booted_world, monkeypatch):
    """A mob with an immortal's trust (stock get_trust reads ch->trust
    first) runs every line, so each IS_NPC(ch) path runs."""
    monkeypatch.setattr(settings, "LOGALL", settings.LOGALL)
    room = _room(ROOM)
    before = _world()
    objects_before = _objects([room, _room(TEMPLE)])
    actor = spawn_mob(CITYGUARD, room)
    actor.name = "fuzzwizmob"
    actor.trust = merc.MAX_LEVEL
    actor.captured = []
    actor.send = lambda text: actor.captured.append(text)
    targets = _Targets(room)
    try:
        _run_all(actor, targets, room)
        _reset(actor, room)
        assert discord.drain() == []
        assert _world_changes(before) == []
        assert _lost_objects(objects_before) == []
    finally:
        _restore_world(before)
        for ch in _new_chars(set(before)):
            _gone(ch)
        targets.remove()
        _gone(actor)
