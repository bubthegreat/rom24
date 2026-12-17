"""Wave 3, Task 8: odd-input fuzz over `cast` and every magic.c spell from
magic missile to the end of the file.

Each spell is cast at level 1 and level 60 with no target, a missing
target, a self target and object targets (a sword, a vest, a scroll, a
wand and a staff), and once more with no target while fighting a mob.
`cast` itself also runs with the audit protocol's argument set. Every line
goes through the same boundary.guard("command") the live comm loop uses,
so a crash anywhere reaches discord. The test asserts discord stays empty.

The world is booted once per session, so each test also checks that it
left the world alone: no character it did not make moved or vanished, and
room 3008 holds only characters the test made. summon is the one spell
here that reaches across the world (get_char_world), so its targets are
limited to ones that cannot name a boot mob.
"""

import pytest
from helpers import _room, make_pc, spawn_item, spawn_mob

from rom24 import boundary, fight, handler_magic, instance, merc

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD
VEST = merc.OBJ_VNUM_SCHOOL_VEST

SPELLS = [
    "magic missile",
    "mass healing",
    "mass invis",
    "pass door",
    "plague",
    "poison",
    "protection evil",
    "protection good",
    "ray of truth",
    "recharge",
    "refresh",
    "remove curse",
    "sanctuary",
    "shield",
    "shocking grasp",
    "sleep",
    "slow",
    "stone skin",
    "summon",
    "teleport",
    "ventriloquate",
    "weaken",
    "word of recall",
    "acid breath",
    "fire breath",
    "frost breath",
    "gas breath",
    "lightning breath",
    "general purpose",
    "high explosive",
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


def _gone(ch):
    if ch is not None and ch.instance_id in instance.characters:
        ch.fighting = None
        ch.extract(True)


def _reset(pc, room):
    fight.stop_fighting(pc, True)
    if pc.in_room is not room:
        if pc.in_room is not None:
            pc.in_room.get(pc)
        room.put(pc)
    pc.hit = pc.max_hit = 500
    pc.mana = pc.max_mana = 5000
    pc.move = pc.max_move = 500
    pc.position = merc.POS_STANDING
    pc.wait = pc.daze = 0
    pc.alignment = 0


def _world():
    """{id: room id} for every character alive now (the boot mobs, and
    anything earlier tests left)."""
    return {
        cid: (ch.in_room.instance_id if ch.in_room is not None else None) for cid, ch in instance.characters.items()
    }


def _world_changes(before):
    """Characters from `before` that vanished or changed room, and the
    characters in ROOM that the test did not make."""
    changed = sorted(
        cid
        for cid, room_id in before.items()
        if cid not in instance.characters
        or (instance.characters[cid].in_room.instance_id if instance.characters[cid].in_room is not None else None)
        != room_id
    )
    strangers = sorted(cid for cid in _room(ROOM).people if cid in before)
    return changed, strangers


def _restore_world(before):
    """Put back any character from `before` that a spell moved, so a
    failing run cannot leak into later tests."""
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


def _summon_targets(pc, targets, before):
    """summon pulls get_char_world(target_name) into the caster's room.
    Keep only targets that cannot reach a character the test did not make
    (at level 60, "guard" and "all" reached boot mobs 3176 and 6525)."""
    keep = []
    for target in targets:
        victim = pc.get_char_world(target) if target else None
        if victim is None or victim.instance_id not in before:
            keep.append(target)
    return keep


def _guarded(pc, line):
    with boundary.guard("command", ch=pc, cmd=line[:40], room=ROOM, trips=False):
        pc.interpret(line)


def _restock(pc):
    """Keep a sword, a vest, a scroll, a wand and a staff in the pc's hands:
    object-target spells may destroy or change them."""
    names = {instance.items[i].name for i in pc.inventory if i in instance.items}
    if not any("sword" in n for n in names):
        spawn_item(SWORD, pc)
    if not any("vest" in n for n in names):
        spawn_item(VEST, pc)
    if "fuzzscroll" not in names:
        scroll = spawn_item(VEST, pc)
        scroll.item_type = merc.ITEM_SCROLL
        scroll.name = "fuzzscroll"
        scroll.value = [10, "armor", "", "", ""]
    if "fuzzwand" not in names:
        wand = spawn_item(VEST, pc)
        wand.item_type = merc.ITEM_WAND
        wand.name = "fuzzwand"
        wand.value = [10, 5, 2, "magic missile", 0]
    if "fuzzstaff" not in names:
        staff = spawn_item(VEST, pc)
        staff.item_type = merc.ITEM_STAFF
        staff.name = "fuzzstaff"
        staff.value = [10, 5, 2, "", 0]


@pytest.mark.parametrize("level", [1, 60])
def test_cast_survives_odd_input(discord, booted_world, level):
    room = _room(ROOM)
    before = _world()
    pc = make_pc(name="Fuzzcastz%d" % level, guild="mage", room_vnum=ROOM, level=level)
    pc.learned = {name: 100 for name in SPELLS}
    try:
        for arg in ARGS:
            _reset(pc, room)
            _guarded(pc, ("cast " + arg).strip())
        assert discord.drain() == []
        assert _world_changes(before) == ([], [])
    finally:
        _restore_world(before)
        _reset(pc, room)
        _gone(pc)


@pytest.mark.parametrize("level", [1, 60])
@pytest.mark.parametrize("spell", SPELLS)
def test_cast_spell_survives_every_target(discord, booted_world, spell, level):
    room = _room(ROOM)
    before = _world()
    name = "Fuzzm%s%d" % ("".join(w.capitalize() for w in spell.split()), level)
    pc = make_pc(name=name, guild="mage", room_vnum=ROOM, level=level)
    pc.learned = {spell: 100}
    mob = None
    try:
        targets = [
            "",
            "nosuchthing",
            "self",
            name.lower(),
            "sword",
            "vest",
            "fuzzscroll",
            "fuzzwand",
            "fuzzstaff",
            "guard",
        ]
        targets += ARGS
        if spell == "summon":
            targets = _summon_targets(pc, targets, before)
        for alignment in (0, -1000, 1000):
            for target in targets:
                _reset(pc, room)
                pc.alignment = alignment
                _restock(pc)
                _guarded(pc, ("cast '%s' %s" % (spell, target)).strip())
        # No target while fighting a mob (the TAR_*_OFF fallbacks), and at
        # the mob by name. The mob is low level, so killing spells kill it.
        _reset(pc, room)
        mob = spawn_mob(CITYGUARD, room, level=5)
        mob.hit = mob.max_hit = 1000
        pc.fighting = mob
        mob.fighting = pc
        pc.position = mob.position = merc.POS_FIGHTING
        _guarded(pc, "cast '%s'" % spell)
        _guarded(pc, "cast '%s' guard" % spell)
        _gone(mob)
        _reset(pc, room)
        mob = spawn_mob(CITYGUARD, room, level=1)
        mob.hit = mob.max_hit = 1
        _guarded(pc, "cast '%s' guard" % spell)
        assert discord.drain() == []
        assert _world_changes(before) == ([], [])
    finally:
        handler_magic.target_name = ""
        _restore_world(before)
        _gone(mob)
        _reset(pc, room)
        _gone(pc)


@pytest.mark.parametrize("spell", SPELLS)
def test_obj_cast_spell_survives_every_caster(discord, booted_world, spell):
    """The same spells from a scroll, wand or staff (obj_cast_spell), by a
    pc and by a mob (special.c's casters call the spell with a victim, as
    obj_cast_spell does), at a pc, at a mob, at nobody and at an object."""
    room = _room(ROOM)
    before = _world()
    name = "Fuzzo%s" % "".join(w.capitalize() for w in spell.split())
    pc = make_pc(name=name, guild="mage", room_vnum=ROOM, level=50)
    caster_mob = mob = None
    try:
        for npc_caster in (False, True):
            for level in (1, 60):
                _reset(pc, room)
                _restock(pc)
                _gone(caster_mob)
                caster_mob = spawn_mob(CITYGUARD, room, level=50)
                caster_mob.hit = caster_mob.max_hit = 1000
                ch = caster_mob if npc_caster else pc
                mob = spawn_mob(CITYGUARD, room, level=1)
                mob.hit = mob.max_hit = 1
                sword = next(
                    instance.items[i] for i in pc.inventory if i in instance.items and "sword" in instance.items[i].name
                )
                wand = next(
                    instance.items[i]
                    for i in pc.inventory
                    if i in instance.items and instance.items[i].name == "fuzzwand"
                )
                for victim, obj in ((None, None), (pc, None), (mob, None), (None, sword), (None, wand)):
                    if victim is not None and victim.instance_id not in instance.characters:
                        continue
                    if obj is not None and obj.instance_id not in instance.items:
                        continue
                    with boundary.guard("command", ch=ch, cmd=spell, room=ROOM, trips=False):
                        handler_magic.obj_cast_spell(spell, level, ch, victim, obj)
                _gone(mob)
                mob = None
        assert discord.drain() == []
        assert _world_changes(before) == ([], [])
    finally:
        handler_magic.target_name = ""
        _restore_world(before)
        _gone(mob)
        _gone(caster_mob)
        _reset(pc, room)
        _gone(pc)
