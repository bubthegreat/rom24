"""Wave 3, Task 11: odd-input fuzz over every act_comm.c, act_move.c and
act_enter.c command.

Each command runs at level 1 and level 60 with the audit protocol's
arguments, plus odd forms of its own:
- every direction, with a closed door, a locked door, a keyless door to
  nowhere, an open exit and no exit at all (the fuzz room's exits are
  swapped for test exits and put back afterward), and the real doors of
  the Cityguard Head Quarters (3110) and the store room trapdoor (6526);
- every channel with odd text ($ codes, % codes, tildes, quotes, 300
  characters), heard by connected listeners: a player here, a player in
  another room, and a switched immortal;
- follow, group, order and wake with odd targets: self, a charmed pet, a
  player follower, a mob, a sleeping mob, numbered names and nobody;
- enter with odd portals: closed, to vnum 0, to a missing vnum, to its own
  room, random, -1, buggy, go-with, normal-exit and last-charge portals;
- the position commands from every position, with furniture;
- quit and delete (the player is made again when a line removes it).
A third test runs the same lines as a switched immortal's mob.

Every line goes through the same boundary.guard("command") the live comm
loop uses, so a crash anywhere reaches discord. The test asserts discord
stays empty. The world is booted once per session, so each test also
checks that it left the world alone: no character it did not make moved
or vanished, and every object that was in the rooms it used is still
there (both measured before anything is put back). Every exit it touched
is then put back as booted.
"""

import pytest
from helpers import _room, make_pc, spawn_item, spawn_mob

from rom24 import boundary, fight, instance, merc, nanny, world_classes
from rom24.flags import (
    ActFlag,
    AffectFlag,
    CommFlag,
    ContainerFlag,
    ExitFlag,
    FurnitureFlag,
    GateFlag,
    OffFlag,
)

ROOM = 3008  # The Defunct Reception: lit, not safe; a notice and a letter
SQUARE = 3005  # The Temple Square: the far room
TEMPLE = 3001  # recall lands here
HQ = 3110  # east 'door' (no key), west 'door' (key 3120)
STORE_ROOM = 6526  # down 'trapdoor' (key 0)
CITYGUARD = 3068
VEST = merc.OBJ_VNUM_SCHOOL_VEST
BAG = 3032

COMMANDS = [
    # act_comm.c
    "delet",
    "delete",
    "channels",
    "deaf",
    "quiet",
    "afk",
    "replay",
    "auction",
    "gossip",
    ".",
    "grats",
    "quote",
    "question",
    "answer",
    "music",
    "clan",
    "immtalk",
    ":",
    "say",
    "'",
    "shout",
    "tell",
    "reply",
    "yell",
    "emote",
    ",",
    "pmote",
    "pose",
    "bug",
    "typo",
    "rent",
    "qui",
    "quit",
    "save",
    "follow",
    "order",
    "group",
    "split",
    "gtell",
    ";",
    # act_move.c
    "north",
    "east",
    "south",
    "west",
    "up",
    "down",
    "open",
    "close",
    "lock",
    "unlock",
    "pick",
    "stand",
    "rest",
    "sit",
    "sleep",
    "wake",
    "sneak",
    "hide",
    "visible",
    "recall",
    "/",
    "train",
    # act_enter.c
    "enter",
    "go",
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
ODD_TEXT = [
    "$n",
    "$N $t $T $p $P $d $e $E $m $M $s $S $",
    "%s %d %% %n",
    "~",
    "'",
    '"',
    "\\",
    "{x [[ ]]",
    "a" * 300,
    "Fuzzlisten's Fuzzlisten Fuzzlisten'",
    "FuzzlistenFuzzlisten Fuzzlistens",
    "  spaced  ",
]
CHANNELS = [
    "auction",
    "gossip",
    ".",
    "grats",
    "quote",
    "question",
    "answer",
    "music",
    "clan",
    "immtalk",
    ":",
    "say",
    "'",
    "shout",
    "yell",
    "emote",
    ",",
    "pmote",
    "gtell",
    ";",
    "tell fuzzlisten",
    "tell fuzzfar",
    "tell fuzzguard",
    "reply",
    "bug",
    "typo",
]
DOOR_WORDS = [
    "north",
    "n",
    "east",
    "e",
    "south",
    "s",
    "west",
    "w",
    "up",
    "u",
    "down",
    "d",
    "fuzzdoor",
    "fuzzgate",
    "fuzzup",
    "fuz",
    "door",
    "2.fuzzdoor",
    "fuzzbag",
    "fuzzportal",
    "fuzzchair",
    "fuzzlocked",
]
PORTALS = [
    "fuzzportal",
    "fuzzclosed",
    "fuzznowhere",
    "fuzzbadvnum",
    "fuzzsame",
    "fuzzrandom",
    "fuzzminus",
    "fuzzbuggy",
    "fuzzgowith",
    "fuzznormal",
    "fuzzlast",
    "fuzzlocked",
]
EXTRA = {
    "tell": [
        "fuzzlisten hi",
        "self hi",
        "fuzzguard hi",
        "nosuchthing hi",
        "fuzzlisten",
        "fuzzfar hi",
        "fuzzlisten $n %s ~",
        "fuzzlinkdead hi",
        "fuzzafk hi",
    ],
    "reply": ["hi", "$N"],
    "follow": ["self", "fuzzguard", "fuzzlisten", "fuzzpet", "2.fuzzguard", "fuzzfollow"],
    "order": [
        "fuzzpet say hi",
        "all say hi",
        "fuzzpet delete",
        "all north",
        "fuzzguard say hi",
        "self say hi",
        "fuzzpet",
        "all quit",
        "fuzzlisten say hi",
        "fuzzpet order fuzzpet say hi",
        "all enter fuzzportal",
        "ALL say hi",
        "fuzzpet follow self",
    ],
    "group": ["self", "fuzzpet", "fuzzlisten", "fuzzguard", "fuzzfollow"],
    "split": ["5", "5 5", "-5", "0 0", "99999 99999", "5 x", "+5 -5", "5abc"],
    "wake": ["fuzzsleeper", "fuzzlisten", "self", "fuzzguard"],
    "train": ["str", "STR", "hp", "mana", "con", "foo", "str int"],
    "stand": ["fuzzchair", "fuzzbag", "2.fuzzchair", "fuzzfull"],
    "rest": ["fuzzchair", "fuzzbag", "2.fuzzchair", "fuzzfull"],
    "sit": ["fuzzchair", "fuzzbag", "2.fuzzchair", "fuzzfull"],
    "sleep": ["fuzzchair", "fuzzbag", "2.fuzzchair", "fuzzfull"],
    "pmote": ["hugs Fuzzlisten", "Fuzzlisten's hat", "Fuzzlisten'", "Fuzzlistens"],
    "enter": PORTALS + ["fuzzbag"],
    "go": PORTALS,
}
for _door_command in ("open", "close", "lock", "unlock", "pick"):
    EXTRA[_door_command] = DOOR_WORDS
POSITIONS = [merc.POS_SLEEPING, merc.POS_RESTING, merc.POS_SITTING, merc.POS_FIGHTING]
POSITION_COMMANDS = ["stand", "rest", "sit", "sleep", "wake"]


class _Conn:
    """A connected descriptor for the channel loops: is_connected,
    character and original, like a live one."""

    def __init__(self, character, original=None):
        self.character = character
        self.original = original
        self.snoop_by = None

    def is_connected(self, state):
        return state is nanny.con_playing


def _exit(keyword, to_vnum, flags=0, key=-1):
    pexit = world_classes.Exit()
    pexit.keyword = keyword
    pexit.exit_info = ExitFlag(flags)
    pexit.key = key
    pexit.to_room = _room(to_vnum).instance_id if to_vnum else None
    pexit.to_room_vnum = to_vnum if to_vnum else -1
    return pexit


def _fuzz_exits():
    """north: closed door; east: locked door with a key; south: none;
    west: open exit; up: keyless closed door to nowhere; down: as booted."""
    room = _room(ROOM)
    room.exit[merc.DIR_NORTH] = _exit("fuzzdoor door", SQUARE, ExitFlag.ISDOOR | ExitFlag.CLOSED)
    room.exit[merc.DIR_EAST] = _exit(
        "fuzzgate gate", SQUARE, ExitFlag.ISDOOR | ExitFlag.CLOSED | ExitFlag.LOCKED, key=3133
    )
    room.exit[merc.DIR_SOUTH] = None
    room.exit[merc.DIR_WEST] = _exit("", SQUARE)
    room.exit[merc.DIR_UP] = _exit("fuzzup", 0, ExitFlag.ISDOOR | ExitFlag.CLOSED)


def _real_exits():
    """Every exit of the rooms the fuzz uses, and the far side of each."""
    exits = []
    for vnum in (ROOM, HQ, STORE_ROOM):
        for pexit in _room(vnum).exit:
            if pexit is None:
                continue
            exits.append(pexit)
            far = instance.rooms.get(pexit.to_room) if pexit.to_room else None
            if far is not None:
                exits.extend(e for e in far.exit if e is not None)
    return exits


def _exit_state(exits):
    return [(e, e.exit_info, e.key) for e in exits]


def _restore_exits(state):
    for e, bits, key in state:
        e.exit_info = ExitFlag(bits)
        e.key = key


def _gone(ch):
    if ch is not None and ch.instance_id in instance.characters:
        fight.stop_fighting(ch, True)
        ch.extract(True)


def _move(ch, room):
    if ch.in_room is not room:
        if ch.in_room is not None:
            ch.in_room.get(ch)
        room.put(ch)


def _world():
    return {
        cid: (ch.in_room.instance_id if ch.in_room is not None else None) for cid, ch in instance.characters.items()
    }


def _world_changes(before):
    return sorted(
        cid
        for cid, room_id in before.items()
        if cid not in instance.characters
        or (instance.characters[cid].in_room.instance_id if instance.characters[cid].in_room is not None else None)
        != room_id
    )


def _restore_world(before):
    for cid, room_id in before.items():
        ch = instance.characters.get(cid)
        if ch is None or room_id is None:
            continue
        if ch.in_room is not None and ch.in_room.instance_id == room_id:
            continue
        fight.stop_fighting(ch, True)
        if ch.in_room is not None:
            ch.in_room.get(ch)
        instance.global_instances[room_id].put(ch)


ROOMS_USED = (ROOM, SQUARE, TEMPLE, HQ, STORE_ROOM)


def _objects():
    return {_room(v).instance_id: set(_room(v).inventory) & set(instance.items) for v in ROOMS_USED}


def _lost_objects(before):
    lost = []
    for holder_id, item_ids in before.items():
        lost += sorted(item_ids - set(instance.global_instances[holder_id].inventory))
    return lost


def _guarded(ch, line):
    room = ch.in_room.vnum if ch.in_room is not None else 0
    with boundary.guard("command", ch=ch, cmd=line[:40], room=room, trips=False):
        ch.interpret(line)


def _lines():
    lines = []
    for command in COMMANDS:
        for arg in ARGS + EXTRA.get(command, []):
            lines.append(("%s %s" % (command, arg)).strip())
    for channel in CHANNELS:
        for text in ODD_TEXT:
            lines.append("%s %s" % (channel, text))
    return lines


class _Cast:
    """The fuzz's characters and objects, made again when a line removes
    them (quit, delete, a fading portal)."""

    def __init__(self, level, switched_mob=False):
        self.level = level
        self.switched_mob = switched_mob
        self.pc = None
        self.imm = None
        self.made = []  # every character the fuzz made
        self.items = []  # every object the fuzz made
        self.values = []  # their values as made
        self.listen = make_pc(name="Fuzzlisten", room_vnum=ROOM)
        self.far = make_pc(name="Fuzzfar", room_vnum=SQUARE)
        self.linkdead = make_pc(name="Fuzzlinkdead", room_vnum=ROOM)
        self.linkdead.desc = None
        self.afk = make_pc(name="Fuzzafk", room_vnum=ROOM)
        self.afk.comm |= CommFlag.AFK
        self.follower = make_pc(name="Fuzzfollow", room_vnum=ROOM)
        self.made += [self.listen, self.far, self.linkdead, self.afk, self.follower]
        self.guard = None
        self.pet = None
        self.sleeper = None
        self.trainer = None

    def ensure(self):
        room = _room(ROOM)
        if self.pc is None or self.pc.instance_id not in instance.characters:
            if self.switched_mob:
                self.pc = self._switch()
            else:
                self.pc = make_pc(
                    name="Fuzzmove%d" % self.level,
                    guild="thief",
                    room_vnum=ROOM,
                    level=self.level,
                )
                self.pc.learned = {"pick lock": 100, "sneak": 100, "hide": 100, "recall": 100}
                self.made.append(self.pc)
        for attr, name in (
            ("guard", "fuzzguard"),
            ("pet", "fuzzpet"),
            ("sleeper", "fuzzsleeper"),
            ("trainer", "fuzztrainer"),
        ):
            mob = getattr(self, attr)
            if mob is None or mob.instance_id not in instance.characters:
                mob = spawn_mob(CITYGUARD, room, level=5)
                mob.name = name + " " + mob.name
                mob.hit = mob.max_hit = 100000
                mob.off_flags = OffFlag(0)
                setattr(self, attr, mob)
                self.made.append(mob)
        self.trainer.act |= ActFlag.TRAIN
        self.pet.affected_by |= AffectFlag.CHARM
        for ch in (self.pc, self.listen, self.far, self.guard, self.sleeper, self.trainer):
            ch.master = ch.leader = None
        self.pet.master = self.pc.instance_id
        self.follower.master = self.pc.instance_id
        self.pet.leader = self.follower.leader = self.pc.instance_id
        self.pc.reply = self.listen
        self.listen.reply = self.pc
        return self.pc

    def _switch(self):
        self.imm = make_pc(name="Fuzzswitcher", room_vnum=ROOM, level=60)
        self.made.append(self.imm)
        mob = spawn_mob(CITYGUARD, _room(ROOM), level=5)
        mob.name = "zzfuzzbody"
        self.made.append(mob)
        self.imm.interpret("switch zzfuzzbody")
        assert mob.desc is not None
        return mob

    def reset(self):
        """Back to the fuzz room, standing, rested, not fighting."""
        pc = self.ensure()
        room = _room(ROOM)
        everyone = [
            pc,
            self.listen,
            self.linkdead,
            self.afk,
            self.follower,
            self.guard,
            self.pet,
            self.sleeper,
            self.trainer,
        ]
        for ch in everyone:
            # stop_fighting walks every character; only the fuzz's own
            # characters ever fight here.
            if ch.fighting is not None:
                fight.stop_fighting(ch, True)
            _move(ch, room)
            ch.position = merc.POS_STANDING
            ch.wait = ch.daze = 0
            ch.on = None
        _move(self.far, _room(SQUARE))
        self.sleeper.position = merc.POS_SLEEPING
        pc.hit = pc.max_hit = 5000
        pc.move = pc.max_move = 500
        pc.silver = pc.gold = 1000
        pc.train = 3
        pc.affected_by &= ~AffectFlag.CURSE
        # deaf, quiet, afk and the channel toggles change these.
        pc.comm = CommFlag(CommFlag.COMBINE | CommFlag.PROMPT)
        if not pc.is_npc():
            pc.confirm_delete = False
        _fuzz_exits()
        self._furnish()
        return pc

    def _furnish(self):
        """The fuzz's furniture, bag and portals in the fuzz room, as made.
        Values are reset in place; a moved or removed object means all of
        them are made again."""
        room = _room(ROOM)
        if self.items and all(i.instance_id in room.items for i in self.items):
            for item, value in zip(self.items, self.values):
                item.value = list(value)
            return
        for item in self.items:
            if item.instance_id in instance.items:
                item.extract()
        self.items = []
        chair = spawn_item(VEST, room)
        chair.name = "fuzzchair"
        chair.item_type = merc.ITEM_FURNITURE
        chair.value = [
            3,
            0,
            FurnitureFlag.STAND_AT | FurnitureFlag.SIT_ON | FurnitureFlag.REST_IN | FurnitureFlag.SLEEP_ON,
            0,
            0,
        ]
        full = spawn_item(VEST, room)
        full.name = "fuzzfull"
        full.item_type = merc.ITEM_FURNITURE
        full.value = [
            0,
            0,
            FurnitureFlag.STAND_ON | FurnitureFlag.SIT_AT | FurnitureFlag.REST_AT | FurnitureFlag.SLEEP_IN,
            0,
            0,
        ]
        bag = spawn_item(BAG, room)
        bag.name = "fuzzbag " + bag.name
        bag.value[1] = ContainerFlag.CLOSEABLE | ContainerFlag.CLOSED | ContainerFlag.LOCKED
        bag.value[2] = 3133
        self.items += [chair, full, bag]
        portals = {
            "fuzzportal": ([0, 0, 0, SQUARE, 0]),
            "fuzzclosed": ([0, ExitFlag.ISDOOR | ExitFlag.CLOSED, 0, SQUARE, 0]),
            "fuzzlocked": ([0, ExitFlag.ISDOOR | ExitFlag.CLOSED | ExitFlag.LOCKED, 0, SQUARE, 3133]),
            "fuzznowhere": ([0, 0, 0, 0, 0]),
            "fuzzbadvnum": ([0, 0, 0, 99999, 0]),
            "fuzzsame": ([0, 0, 0, ROOM, 0]),
            "fuzzrandom": ([0, 0, GateFlag.RANDOM, SQUARE, 0]),
            "fuzzminus": ([0, 0, 0, -1, 0]),
            "fuzzbuggy": ([0, 0, GateFlag.BUGGY, SQUARE, 0]),
            "fuzzgowith": ([0, 0, GateFlag.GOWITH, SQUARE, 0]),
            "fuzznormal": ([0, 0, GateFlag.NORMAL_EXIT, SQUARE, 0]),
            "fuzzlast": ([1, 0, 0, SQUARE, 0]),
        }
        for name, value in portals.items():
            portal = spawn_item(merc.OBJ_VNUM_PORTAL, room)
            portal.name = name + " " + portal.name
            portal.value = list(value)
            self.items.append(portal)
        self.values = [list(item.value) for item in self.items]

    def cleanup(self):
        for item in self.items:
            if item.instance_id in instance.items:
                item.extract()
        if self.switched_mob and self.pc is not None and self.pc.desc is not None:
            self.pc.interpret("return")
        for ch in self.made:
            if ch.instance_id in instance.characters:
                ch.master = None
                ch.leader = None
        for ch in reversed(self.made):
            _gone(ch)


def _run_fuzz(cast, monkeypatch):
    conns = [_Conn(cast.listen), _Conn(cast.far), _Conn(cast.follower)]
    monkeypatch.setattr(merc, "descriptor_list", conns)
    for line in _lines():
        pc = cast.reset()
        _guarded(pc, line)
    # The position commands from every position.
    for position in POSITIONS:
        for command in POSITION_COMMANDS:
            for arg in ["", "x", "fuzzchair", "fuzzfull", "fuzzsleeper", "self"]:
                pc = cast.reset()
                pc.position = position
                if position == merc.POS_FIGHTING:
                    pc.fighting = cast.guard
                _guarded(pc, ("%s %s" % (command, arg)).strip())
    # The real doors: the HQ's keyless and keyed doors, and the trapdoor.
    for vnum, words in ((HQ, ["door", "east", "west", "2.door"]), (STORE_ROOM, ["trapdoor", "down", "trap"])):
        for word in words:
            for command in ("open", "close", "lock", "unlock", "pick", "open", "lock"):
                pc = cast.reset()
                _move(pc, _room(vnum))
                _guarded(pc, "%s %s" % (command, word))
        for direction in ("north", "east", "south", "west", "up", "down"):
            pc = cast.reset()
            _move(pc, _room(vnum))
            _guarded(pc, direction)
    # A clan member on the clan channel, then delete for real.
    if not cast.switched_mob:
        pc = cast.reset()
        pc.clan = "rom"
        cast.listen.clan = "rom"
        for text in ["", "hi"] + ODD_TEXT:
            _guarded(pc, ("clan %s" % text).strip())
        cast.listen.clan = ""
        pc = cast.reset()
        _guarded(pc, "delete")
        _guarded(pc, "delete")


@pytest.mark.parametrize("level", [1, 60])
def test_act_comm_move_enter_commands_survive_odd_input(monkeypatch, discord, booted_world, level):
    before = _world()
    objects_before = _objects()
    exits_before = _exit_state(_real_exits())
    room_exits = list(_room(ROOM).exit)
    cast = _Cast(level)
    moved = lost = None
    try:
        _run_fuzz(cast, monkeypatch)
        assert discord.drain() == []
    finally:
        cast.cleanup()
        # Measured before anything is put back, so a fuzz line that moved
        # a boot character or lost a room's object fails the test.
        moved = _world_changes(before)
        lost = _lost_objects(objects_before)
        # The door commands open, close, lock and pick doors on purpose:
        # put every exit back as booted.
        _room(ROOM).exit[:] = room_exits
        _restore_exits(exits_before)
        _restore_world(before)
    assert moved == []
    assert lost == []


def test_act_comm_move_enter_commands_survive_as_a_switched_mob(monkeypatch, discord, booted_world):
    """Stock runs these commands for an NPC with a descriptor (a switched
    immortal)."""
    before = _world()
    objects_before = _objects()
    exits_before = _exit_state(_real_exits())
    room_exits = list(_room(ROOM).exit)
    cast = _Cast(60, switched_mob=True)
    moved = lost = None
    try:
        _run_fuzz(cast, monkeypatch)
        assert discord.drain() == []
    finally:
        cast.cleanup()
        # Measured before anything is put back, so a fuzz line that moved
        # a boot character or lost a room's object fails the test.
        moved = _world_changes(before)
        lost = _lost_objects(objects_before)
        # The door commands open, close, lock and pick doors on purpose:
        # put every exit back as booted.
        _room(ROOM).exit[:] = room_exits
        _restore_exits(exits_before)
        _restore_world(before)
    assert moved == []
    assert lost == []
