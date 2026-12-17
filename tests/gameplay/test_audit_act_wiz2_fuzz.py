"""Wave 3, Task 13: odd-input fuzz over the act_wiz.c commands of Part 2.

Part 2 is every command from do_newlock to the end of act_wiz.c. Each
command word runs at level 1 and level 60 with the audit protocol's
arguments, and with player, mob and object targets the test made. A mob
with an immortal's trust runs them too, so the code paths for an NPC actor
(IS_NPC(ch)) run as well. Stock act_wiz.c functions that have no stock
command word (do_ofind, do_oload, do_oset, do_ostat, do_rstat, do_slookup,
do_sset) run through the port's own words for them, and do_rset through
"set room".

At level 1 every command here but "outfit" is out of reach, so each must
give the stock refusal ("Huh?"). Every line goes through the same
boundary.guard("command") the live comm loop uses, so a crash anywhere
reaches discord. The test asserts discord stays empty.

The destructive commands only ever touch what the test made:
- The actor stands in a scratch room the test builds, so "purge", "peace"
  and "restore room" only reach test-made characters and objects.
- Two decoy mobs stand in the scratch room, named so that the protocol's
  "x", "all", "all.x", "2.x" and "'a b'" find them before any boot mob.
- Before a line that names a character (purge, transfer, restore, trust,
  switch, the channel penalties, ...), the test looks the name up the way
  the command will. A line whose name would reach a character the test did
  not make is skipped. With the decoys, no player line is skipped, and the
  mob actor skips only "purge self" (it would remove the actor).
- "reboot" and "shutdown" run with comm.done, comm.close_socket and the
  descriptor list patched, so they cannot end the process; the descriptor
  list holds only the test's players.
- wizlock and newlock are put back.

The world is booted once per session, so each test also checks that it
left the world alone, as the earlier audit fuzzes do: no character it did
not make moved, vanished, or changed its gold, silver, hit points or comm
flags; every object that was in the rooms it touches is still there; and
no room's flags or sector changed, except the scratch room's.
"""

import pytest
from helpers import _room, make_pc, spawn_item, spawn_mob

from rom24 import (
    boundary,
    comm,
    fight,
    game_utils,
    instance,
    merc,
    nanny,
    object_creator,
    settings,
)
from rom24.flags import PlrFlag

ROOM = 3008  # The Defunct Reception: the scratch room copies it
TEMPLE = 3001  # The Temple Of Mota
TEMPLE_NORTH = 3054
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
BAG = 3032
POTION = 105
DRINK = 303

COMMANDS = [
    "newlock",
    "nochannels",
    "noemote",
    "noshout",
    "notell",
    "ofind",
    "oload",
    "oset",
    "ostat",
    "outfit",
    "owhere",
    "pardon",
    "peace",
    "pecho",
    "prefi",
    "prefix",
    "protect",
    "purge",
    "reboo",
    "reboot",
    "echo",
    "restore",
    "return",
    "rstat",
    "set",
    "shutdow",
    "shutdown",
    "slookup",
    "smote",
    "snoop",
    "sockets",
    "sset",
    "stat",
    "string",
    "switch",
    "transfer",
    "teleport",
    "trust",
    "violate",
    "vnum",
    "wizlock",
    "zecho",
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
# Two test mobs whose names catch the protocol's "x", "all", "all.x", "2.x"
# and "'a b'", so no line names a boot character.
DECOY_NAMES = ["fuzzdecoy x all a b", "fuzzdecoytwo x"]
EXTRA = {
    "nochannels": ["fuzztarget", "fuzzmob", "fuzztarget"],
    "noemote": ["fuzztarget", "fuzzmob", "fuzztarget"],
    "noshout": ["fuzztarget", "fuzzmob", "fuzztarget"],
    "notell": ["fuzztarget", "fuzzmob", "fuzztarget"],
    "ofind": ["sword", "school sword", "fuzzsword"],
    "oload": [
        "%d" % SWORD,
        "+%d" % SWORD,
        "%d 5" % SWORD,
        "%d -1" % SWORD,
        "%d 61" % SWORD,
        "%d x" % SWORD,
        "%d +3" % SWORD,
        "%d" % BAG,
    ],
    "oset": [
        "fuzzsword v0 2",
        "fuzzsword v0 99",
        "fuzzsword v1 abc",
        "fuzzsword v3 9999",
        "fuzzsword v4 1",
        "fuzzsword extra 1",
        "fuzzsword wear 0",
        "fuzzsword wear 8193",
        "fuzzsword level -1",
        "fuzzsword weight 5",
        "fuzzsword cost x",
        "fuzzsword timer 3",
        "fuzzsword nosuch 1",
        "fuzzsword v0",
        "fuzzbag v1 31",
        "fuzzbag v4 50",
        "fuzzpotion v1 9999",
        "fuzzpotion v2 -5",
        "fuzzpotion v3 2",
        "fuzzdrink v2 999",
        "fuzzdrink v2 3",
        "fuzzsword ~v1 5",
        "nosuchthing v1 1",
    ],
    "ostat": [
        "fuzzbag",
        "fuzzinner",
        "fuzzpotion",
        "fuzzdrink",
        "2.fuzzsword",
        "fuzzsword sword",
        "notice",
    ],
    "owhere": ["fuzzsword", "fuzzinner", "fuzzcarried", "sword"],
    "pardon": [
        "fuzztarget killer",
        "fuzztarget thief",
        "fuzztarget x",
        "fuzzmob killer",
        "nosuchthing killer",
    ],
    "pecho": ["fuzztarget hello", "fuzzmob hi", "self hi", "nosuchthing hi"],
    "prefix": ["abc", "", "xyz", ""],
    "protect": ["fuzztarget", "fuzztarget", "fuzzmob"],
    "purge": ["fuzzmob", "fuzztarget", "fuzzsword", ""],
    "echo": ["hello $n $N"],
    "restore": ["fuzztarget", "fuzzmob", "room", "all"],
    "rstat": ["%d" % TEMPLE, "+%d" % TEMPLE, "fuzztarget", "fuzzsword", "fuzzcarried"],
    "set": [
        "obj fuzzsword v0 2",
        "obj fuzzsword extra 3",
        "object fuzzbag v1 1",
        "skill fuzztarget dagger 50",
        "spell fuzztarget all 3",
        "skill fuzztarget dagger -1",
        "skill fuzztarget nosuch 5",
        "skill fuzzmob dagger 5",
        "skill fuzztarget dagger x",
        "room self sector 2",
        "room self flags 4",
        "room fuzztarget nosuch 1",
        "room 99999 flags 1",
        "room self flags x",
        "room self",
        "mob fuzzmob level 5",
        "char fuzztarget gold 5",
        "nosuch",
    ],
    "slookup": ["armor", "zzz", "'cure light'"],
    "smote": [
        "{me} waves",
        "{me} pokes Fuzztarget's nose",
        "Fuzztarget is poked by {me}",
        "{me} Fuzztarget Fuzztargets Fuzztarget' Fuzztar",
        "nameless",
    ],
    "snoop": ["fuzztarget", "fuzztarget", "self", "fuzzmob"],
    "sockets": ["fuzztarget", "{me}"],
    "sset": [
        "fuzztarget dagger 50",
        "fuzztarget dagger -1",
        "fuzztarget dagger +5",
        "fuzztarget all 3",
        "fuzztarget x 5",
        "fuzzmob dagger 5",
        "fuzztarget dagger x",
        "fuzztarget dagger 101",
    ],
    "stat": [
        "obj fuzzsword",
        "mob fuzzmob",
        "char fuzztarget",
        "room %d" % TEMPLE,
        "room",
        "obj",
        "%d" % TEMPLE,
        "fuzzbag",
    ],
    "string": [
        "obj fuzzsword name fuzzsword renamed",
        "obj fuzzsword short a ~tilde~",
        "obj fuzzsword long it lies here",
        "obj fuzzsword ed rune a rune",
        "obj fuzzsword extended mark",
        "obj fuzzsword nosuch x",
        "mob fuzzmob name fuzzmob other",
        "mob fuzzmob short x",
        "mob fuzzmob long x",
        "mob fuzzmob desc x",
        "mob fuzzmob title x",
        "mob fuzzmob spec spec_cast_mage",
        "mob fuzzmob spec nosuch",
        "char fuzztarget title the tester",
        "char fuzztarget name x",
        "char fuzztarget spec x",
        "obj nosuchthing name x",
        "x y z w",
    ],
    "switch": ["fuzzmob", "fuzztarget", "fuzzsword"],
    "transfer": [
        "fuzztarget",
        "fuzzmob",
        "fuzztarget %d" % TEMPLE,
        "fuzzmob %d" % TEMPLE_NORTH,
        "self %d" % TEMPLE,
        "all %d" % TEMPLE,
        "fuzztarget 99999",
        "fuzztarget x",
    ],
    "teleport": ["fuzztarget %d" % TEMPLE, "all"],
    "trust": [
        "fuzztarget 5",
        "fuzztarget -1",
        "fuzztarget 61",
        "fuzztarget +3",
        "fuzzmob 5",
        "fuzztarget x",
        "self 60",
        "fuzztarget 0",
    ],
    "violate": ["%d" % TEMPLE, "fuzztarget", "+%d" % TEMPLE],
    "vnum": [
        "obj sword",
        "mob guard",
        "char guard",
        "skill armor",
        "spell armor",
        "sword",
        "obj",
        "skill zzz",
    ],
    "wizlock": ["", ""],
    "newlock": ["", ""],
    "zecho": ["hello $n"],
}

# Commands that act on a character named by their first word (or, for
# "protect", by the whole argument). The test checks the name first.
_CHAR_TARGET = {
    "nochannels": "first",
    "noemote": "first",
    "noshout": "first",
    "notell": "first",
    "pardon": "first",
    "pecho": "first",
    "protect": "whole",
    "purge": "first",
    "restore": "first",
    "snoop": "first",
    "switch": "first",
    "transfer": "first",
    "teleport": "first",
    "trust": "first",
}
# Words these commands take as a mode rather than a name.
_MODE_WORDS = {
    "restore": ("all", "room"),
    "transfer": ("all",),
    "teleport": ("all",),
}


class _FuzzDesc:
    """A CON_PLAYING descriptor for one of the test's players, for the
    commands that walk descriptor_list (echo, zecho, sockets, reboot,
    shutdown, "transfer all", "restore all")."""

    def __init__(self, character, fileno):
        self.character = character
        self.original = None
        self.snoop_by = None
        self.fileno = fileno
        self.host = "fuzz.invalid"
        self.connected = nanny.con_playing

    def is_connected(self, state):
        return state is nanny.con_playing

    def send(self, text):
        captured = getattr(self.character, "captured", None)
        if captured is not None:
            captured.append(text)


def _gone(ch):
    if ch is not None and ch.instance_id in instance.characters:
        fight.stop_fighting(ch, True)
        ch.extract(True)


def _move(ch, room):
    if ch.in_room is not room:
        if ch.in_room is not None:
            ch.in_room.get(ch)
        room.put(ch)


def _scratch_room():
    """A room of the test's own: a copy of 3008 in the same area."""
    room = object_creator.create_room(instance.room_templates[ROOM])
    room.environment = _room(ROOM)._environment
    return room


def _remove_room(room):
    for oid in list(room.inventory):
        thing = instance.characters.get(oid) or instance.items.get(oid)
        if thing is None:
            continue
        if getattr(thing, "is_item", False):
            thing.extract()
        else:
            _gone(thing)
    if room.instance_id in instance.rooms:
        room.instance_destructor()


def _world():
    """{id: state} for every character alive now (the boot mobs, and
    anything earlier tests left)."""
    return {
        cid: (
            ch.in_room.instance_id if ch.in_room is not None else None,
            ch.gold,
            ch.silver,
            ch.hit,
            int(ch.comm),
        )
        for cid, ch in instance.characters.items()
    }


def _world_changes(before):
    changed = []
    for cid, state in before.items():
        ch = instance.characters.get(cid)
        if ch is None:
            changed.append(cid)
            continue
        now = (
            ch.in_room.instance_id if ch.in_room is not None else None,
            ch.gold,
            ch.silver,
            ch.hit,
            int(ch.comm),
        )
        if now != state:
            changed.append(cid)
    return sorted(changed)


def _restore_world(before):
    for cid, (room_id, gold, silver, hit, _comm) in before.items():
        ch = instance.characters.get(cid)
        if ch is None:
            continue
        ch.gold, ch.silver, ch.hit = gold, silver, hit
        if room_id is None:
            continue
        if ch.in_room is not None and ch.in_room.instance_id == room_id:
            continue
        fight.stop_fighting(ch, True)
        if ch.in_room is not None:
            ch.in_room.get(ch)
        instance.global_instances[room_id].put(ch)


def _rooms():
    return {rid: (room.room_flags, room.sector_type) for rid, room in instance.rooms.items()}


def _room_changes(before, scratch):
    return sorted(
        rid
        for rid, state in before.items()
        if rid in instance.rooms
        and rid != scratch.instance_id
        and (instance.rooms[rid].room_flags, instance.rooms[rid].sector_type) != state
    )


def _objects(rooms):
    return {room.instance_id: set(room.inventory) & set(instance.items) for room in rooms}


def _lost_objects(before):
    lost = []
    for holder_id, item_ids in before.items():
        holder = instance.global_instances[holder_id]
        lost += sorted(item_ids - set(holder.inventory))
    return lost


class _Targets:
    """The test-made targets, remade when a command removed one."""

    def __init__(self, room):
        self.room = room
        self.pc = self.mob = None
        self.decoys = [None, None]
        self.sword = self.bag = self.inner = self.carried = None
        self.potion = self.drink = None

    def _item(self, item, vnum, dest, name):
        if item is None or item.instance_id not in instance.items:
            item = spawn_item(vnum, dest)
        item.name = name
        return item

    def _decoy(self, mob, name):
        if mob is None or mob.instance_id not in instance.characters:
            mob = spawn_mob(CITYGUARD, self.room, level=5)
        _move(mob, self.room)
        mob.name = name
        fight.stop_fighting(mob, True)
        mob.position = merc.POS_STANDING
        return mob

    def ensure(self):
        # The decoys stand in the actor's room, so get_char_world (which
        # looks in the room first) finds them for "x", "all", "all.x",
        # "2.x" and "'a b'" before any boot mob.
        self.decoys = [
            self._decoy(self.decoys[0], DECOY_NAMES[0]),
            self._decoy(self.decoys[1], DECOY_NAMES[1]),
        ]
        if self.pc is None or self.pc.instance_id not in instance.characters:
            self.pc = make_pc(name="Fuzztarget", level=5, room_vnum=ROOM)
        _move(self.pc, self.room)
        self.pc.name = "Fuzztarget"
        self.pc.act &= ~PlrFlag.FREEZE
        self.pc.position = merc.POS_STANDING
        self.pc.trust = 5
        if self.pc.desc is not None:
            self.pc.desc.snoop_by = None
        if self.mob is None or self.mob.instance_id not in instance.characters:
            self.mob = spawn_mob(CITYGUARD, self.room, level=5)
        _move(self.mob, self.room)
        self.mob.name = "fuzzmob"
        fight.stop_fighting(self.mob, True)
        self.mob.position = merc.POS_STANDING
        self.carried = self._item(self.carried, SWORD, self.mob, "fuzzcarried")
        self.sword = self._item(self.sword, SWORD, self.room, "fuzzsword")
        self.bag = self._item(self.bag, BAG, self.room, "fuzzbag")
        self.inner = self._item(self.inner, SWORD, self.bag, "fuzzinner")
        self.potion = self._item(self.potion, POTION, self.room, "fuzzpotion")
        self.drink = self._item(self.drink, DRINK, self.room, "fuzzdrink")

    def ids(self):
        return {thing.instance_id for thing in [self.pc, self.mob] + self.decoys if thing is not None}

    def remove(self):
        _gone(self.pc)
        _gone(self.mob)
        for decoy in self.decoys:
            _gone(decoy)
        for item in (self.sword, self.inner, self.bag, self.carried, self.potion, self.drink):
            if item is not None and item.instance_id in instance.items:
                item.extract()


def _lines(command, actor):
    extra = [line.replace("{me}", actor.name) for line in EXTRA.get(command, [])]
    return [("%s %s" % (command, arg)).strip() for arg in ARGS + TARGETS + extra]


def _reaches_world(actor, line, test_ids):
    """True when the line names a character the test did not make (or, for
    an NPC actor, would purge the actor itself)."""
    command, _, rest = line.partition(" ")
    how = _CHAR_TARGET.get(command)
    if how is None:
        return False
    if how == "first":
        _, name = game_utils.read_word(rest)
    else:
        name = rest
    if not name or name in _MODE_WORDS.get(command, ()):
        return False
    victim = actor.get_char_world(name)
    if victim is None:
        return False
    if victim is actor:
        return command == "purge" and actor.is_npc()
    return victim.instance_id not in test_ids


def _reset(actor, room, targets):
    # A switched actor returns first: its body holds the descriptor.
    for ch in list(instance.characters.values()):
        if ch.desc is not None and getattr(ch.desc, "original", None) is actor:
            ch.do_return("")
    fight.stop_fighting(actor, True)
    _move(actor, room)
    actor.position = merc.POS_STANDING
    actor.wait = actor.daze = 0
    actor.invis_level = actor.incog_level = 0
    if not actor.is_npc():
        actor.act &= ~PlrFlag.FREEZE
        actor.prefix = ""
    targets.ensure()
    merc.descriptor_list[:] = [
        _FuzzDesc(ch, number) for number, ch in enumerate((actor, targets.pc), start=1) if not ch.is_npc()
    ]


def _run_all(actor, targets, room):
    skipped = []
    for command in COMMANDS:
        for line in _lines(command, actor):
            _reset(actor, room, targets)
            if _reaches_world(actor, line, targets.ids() | {actor.instance_id}):
                skipped.append(line)
                continue
            with boundary.guard("command", ch=actor, cmd=line[:40], room=actor.in_room.vnum, trips=False):
                actor.interpret(line)
    _reset(actor, room, targets)
    return skipped


def _new_chars(before_ids):
    return [instance.characters[c] for c in set(instance.characters) - before_ids]


@pytest.fixture
def _no_shutdown(monkeypatch):
    """reboot and shutdown must not end anything: patch the flag they set,
    the socket close, and the descriptor list; put the locks back."""
    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    monkeypatch.setattr(comm, "close_socket", lambda d: None)
    monkeypatch.setattr(merc, "descriptor_list", [])
    monkeypatch.setattr(settings, "WIZLOCK", settings.WIZLOCK)
    monkeypatch.setattr(settings, "NEWLOCK", settings.NEWLOCK)
    monkeypatch.setattr(settings, "LOGALL", settings.LOGALL)


def _check_and_clean(discord, before, objects_before, rooms_before, scratch, targets, actor):
    try:
        assert discord.drain() == []
        assert _world_changes(before) == []
        assert _lost_objects(objects_before) == []
        assert _room_changes(rooms_before, scratch) == []
    finally:
        _restore_world(before)
        for ch in _new_chars(set(before)):
            _gone(ch)
        targets.remove()
        _gone(actor)
        _remove_room(scratch)


@pytest.mark.parametrize("level", [1, 60])
def test_act_wiz_part2_commands_survive_odd_input(discord, booted_world, level, monkeypatch, _no_shutdown):
    before = _world()
    objects_before = _objects([_room(ROOM), _room(TEMPLE), _room(TEMPLE_NORTH)])
    rooms_before = _rooms()
    scratch = _scratch_room()
    pc = make_pc(name="Fuzzwiz%d" % level, level=level, room_vnum=ROOM)
    targets = _Targets(scratch)
    try:
        # The decoys catch every protocol argument: nothing is skipped.
        assert _run_all(pc, targets, scratch) == []
        if level == 1:
            # Every command here but "outfit" (level 0) is beyond a level 1
            # player: stock "Huh?". The port's DETAILED_INVALID_COMMANDS
            # setting (an interp.c matter, not act_wiz.c) words that line
            # its own way.
            monkeypatch.setattr(settings, "DETAILED_INVALID_COMMANDS", False)
            pc.captured = []
            refused = [command for command in COMMANDS if command != "outfit"]
            for command in refused:
                pc.interpret("%s fuzztarget" % command)
            assert pc.captured == ["Huh?\n"] * len(refused)
    finally:
        _check_and_clean(discord, before, objects_before, rooms_before, scratch, targets, pc)


def test_act_wiz_part2_commands_survive_an_npc_actor(discord, booted_world, monkeypatch, _no_shutdown):
    """A mob with an immortal's trust (stock get_trust reads ch->trust
    first) runs every line, so each IS_NPC(ch) path runs."""
    before = _world()
    objects_before = _objects([_room(ROOM), _room(TEMPLE), _room(TEMPLE_NORTH)])
    rooms_before = _rooms()
    scratch = _scratch_room()
    actor = spawn_mob(CITYGUARD, scratch)
    actor.name = "fuzzwizmob"
    actor.trust = merc.MAX_LEVEL
    actor.captured = []
    actor.send = lambda text: actor.captured.append(text)
    targets = _Targets(scratch)
    try:
        # Only "purge self", which would remove the actor itself.
        assert _run_all(actor, targets, scratch) == ["purge self"]
    finally:
        _check_and_clean(discord, before, objects_before, rooms_before, scratch, targets, actor)
