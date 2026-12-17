"""Wave 3, Task 6: odd-input fuzz over every command stock fight.c owns.

Each command runs at level 1 and level 60 with the audit protocol's
argument set, both out of combat and while fighting a mob. Every line goes
through the same boundary.guard("command") the live comm loop uses, and
each fighting step also runs one violence_update round, so a crash anywhere
reaches discord. The test asserts discord stays empty.
"""

import pytest
from helpers import _room, make_pc, spawn_item, spawn_mob

from rom24 import boundary, fight, instance, merc

ROOM = 3008  # The Defunct Reception: empty, lit, not safe
CITYGUARD = 3068
SWORD = merc.OBJ_VNUM_SCHOOL_SWORD

COMMANDS = [
    "berserk",
    "bash",
    "dirt",
    "trip",
    "kill",
    "hit",
    "murde",
    "murder",
    "backstab",
    "bs",
    "flee",
    "rescue",
    "kick",
    "disarm",
    "sla",
    "slay",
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
SKILLS = [
    "bash",
    "berserk",
    "dirt kicking",
    "trip",
    "backstab",
    "rescue",
    "kick",
    "disarm",
    "hand to hand",
    "second attack",
    "third attack",
    "enhanced damage",
    "parry",
    "dodge",
    "sword",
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
    pc.mana = pc.max_mana = 500
    pc.move = pc.max_move = 500
    pc.position = merc.POS_STANDING
    pc.wait = pc.daze = 0


def _sweep_room(room, keep):
    """Extract every item that landed in the room during the test: weapons
    a disarm sent flying, corpses, death-cry parts."""
    for item_id in list(room.items):
        if item_id not in keep and item_id in instance.items:
            instance.items[item_id].extract()


def _rearm(pc):
    if pc.get_eq("main_hand") is None:
        sword = spawn_item(SWORD, pc)
        pc.equip(sword, to_loc="main_hand")


def _guarded(pc, line):
    with boundary.guard("command", ch=pc, cmd=line[:40], room=ROOM, trips=False):
        pc.interpret(line)


@pytest.mark.parametrize("level", [1, 60])
@pytest.mark.parametrize("command", COMMANDS)
def test_fight_commands_survive_odd_input(discord, booted_world, command, level):
    room = _room(ROOM)
    pc = make_pc(name="Fuzzfight%s%d" % (command.capitalize(), level), room_vnum=ROOM, level=level)
    pc.learned = {name: 75 for name in SKILLS}
    keep = set(room.items)
    mob = None
    try:
        for arg in ARGS:
            line = (command + " " + arg).strip()
            # Out of combat.
            _reset(pc, room)
            _rearm(pc)
            _guarded(pc, line)
            # In combat with an armed mob.
            _reset(pc, room)
            _rearm(pc)
            mob = spawn_mob(CITYGUARD, room, level=5)
            mob.hit = mob.max_hit = 1000
            mob_sword = spawn_item(SWORD, mob)
            mob.equip(mob_sword, to_loc="main_hand")
            pc.fighting = mob
            mob.fighting = pc
            pc.position = mob.position = merc.POS_FIGHTING
            _guarded(pc, line)
            fight.violence_update()
            _gone(mob)
            mob = None
            _sweep_room(room, keep)
        assert discord.drain() == []
    finally:
        _gone(mob)
        _reset(pc, room)
        _gone(pc)
        _sweep_room(room, keep)
