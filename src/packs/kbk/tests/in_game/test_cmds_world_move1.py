"""KBK's movement and position commands (commands/cmds_world_move1.py)."""

import pytest
from helpers import _room, pin_range, run, spawn_item, spawn_mob

from rom24 import const, handler_game, instance, merc
from rom24.flags import AffectFlag, ExitFlag, FurnitureFlag

CITYGUARD = 3060
TEMPLE = 3054  # KBK's Midgaard recall (tables.c hometown_table)
SCHOOL = merc.ROOM_VNUM_SCHOOL
DIRS = ("north", "east", "south", "west", "up", "down")


def affect(ch, name, bit=0):
    af = handler_game.AFFECT_DATA()
    af.where, af.type, af.level, af.duration = merc.TO_AFFECTS, name, ch.level, 10
    af.location, af.modifier, af.bitvector = merc.APPLY_NONE, 0, bit
    ch.affect_add(af)


def knows(skill):
    """A class that has the skill by level 50."""
    return next(name for name, guild in const.guild_table.items() if guild.level_of(const.skill_table[skill]) <= 50)


def move_to(ch, room):
    ch.packs["kbk"].newbie = False  # a newbie may not go where one explores (KBK act_move.c 242)
    ch.in_room.get(ch)
    room.put(ch)


def rooms():
    return sorted(instance.rooms.values(), key=lambda room: room.vnum)


def room_with(test):
    return next(room for room in rooms() if test(room))


def open_way(room, door):
    pexit = room.exit[door]
    return pexit is not None and pexit.to_room is not None and not pexit.exit_info & (ExitFlag.CLOSED | ExitFlag.ISDOOR)


def a_door(room):
    """A door between two rooms, with its other side."""
    for door in range(6):
        pexit = room.exit[door]
        if pexit is None or pexit.to_room is None or not pexit.exit_info & ExitFlag.ISDOOR:
            continue
        other = instance.rooms[pexit.to_room]
        back = other.exit[merc.rev_dir[door]]
        if back is not None and back.to_room == room.instance_id and not pexit.exit_info & ExitFlag.LOCKED:
            return door
    return None


# --- the directions --------------------------------------------------------------------


@pytest.mark.parametrize("door", range(6))
def test_each_direction_moves(players, door):
    ch = players("Mvdir%d" % door)
    room = room_with(lambda room: open_way(room, door) and not room.room_flags)
    move_to(ch, room)
    run(ch, DIRS[door])
    assert ch.in_room.instance_id == room.exit[door].to_room


def test_bloody_shackles_hurt_each_step(players, monkeypatch, said):
    """KBK act_move.c 634-637: number_range(25, 50) of bash damage, then the step."""
    ch = players("Mvshackle")
    ch.packs["kbk"].newbie = False  # KBK is_safe: a newbie is safe from its own harm
    room = room_with(lambda room: open_way(room, merc.DIR_NORTH) and not room.room_flags)
    move_to(ch, room)
    affect(ch, "bloody shackles")
    pin_range(monkeypatch, lambda a, b: 30 if (a, b) == (25, 50) else a)
    before = ch.hit
    run(ch, "north")
    assert ch.hit < before and ch.in_room.instance_id == room.exit[merc.DIR_NORTH].to_room


# --- doors -------------------------------------------------------------------------------


def test_close_and_open_a_door_and_its_other_side(players, said):
    room = room_with(lambda room: a_door(room) is not None)
    door = a_door(room)
    pexit = room.exit[door]
    other = instance.rooms[pexit.to_room]
    back = other.exit[merc.rev_dir[door]]
    ch, there = players("Mvdoor"), players("Mvdoorthere")
    move_to(ch, room)
    move_to(there, other)
    was = pexit.exit_info, back.exit_info
    try:
        pexit.exit_info &= ~ExitFlag.CLOSED
        back.exit_info &= ~ExitFlag.CLOSED
        assert run(ch, "close " + DIRS[door]) == "Ok.\n"
        assert pexit.exit_info & ExitFlag.CLOSED and back.exit_info & ExitFlag.CLOSED
        assert "closes." in said(there)
        assert run(ch, "close " + DIRS[door]) == "It's already closed.\n"
        assert run(ch, "open " + DIRS[door]) == "Ok.\n"
        assert not pexit.exit_info & ExitFlag.CLOSED and "opens." in said(there)
        assert run(ch, "open " + DIRS[door]) == "It's already open.\n"
    finally:
        pexit.exit_info, back.exit_info = was


def test_no_door_says_why(players):
    """KBK find_door's -2 and -3 (act_move.c 786-794)."""
    ch = players("Mvnodoor")
    room = room_with(lambda room: room.exit[merc.DIR_UP] is None and open_way(room, merc.DIR_NORTH))
    move_to(ch, room)
    assert run(ch, "close up") == "I see no door up here.\n"
    assert run(ch, "open north") == "You can't do that.\n"
    assert run(ch, "open xyzzy") == "I see no xyzzy here.\n"


def test_open_and_close_a_container(players):
    ch = players("Mvbag")
    bag = spawn_item(3032, ch)
    bag.value[1] = int(bag.value[1]) | 1  # closeable
    assert run(ch, "close bag").startswith("You close")
    assert run(ch, "open bag").startswith("You open")
    bag.extract()


# --- positions ---------------------------------------------------------------------------


def test_rest_sit_sleep_wake_stand(players, said):
    ch, other = players("Mvposition"), players("Mvwaker")
    assert run(ch, "rest") == "You rest.\n" and ch.position == merc.POS_RESTING
    assert run(ch, "sit") == "You stop resting.\n" and ch.position == merc.POS_SITTING
    assert run(ch, "sleep") == "You go to sleep.\n" and ch.position == merc.POS_SLEEPING
    run(other, "wake mvposition")
    assert ch.position == merc.POS_STANDING and "You wake and stand up." in said(ch)
    assert run(ch, "stand") == "You are already standing.\n"


def test_the_bloodthirsty_do_not_rest(players):
    ch = players("Mvthirst")
    affect(ch, "bloodthirst")
    for command in ("rest", "sit", "sleep"):
        assert run(ch, command) == "No way! You are still bloodthirsty!\n"
    assert ch.position == merc.POS_STANDING


def test_waking_breaks_camp(players):
    ch = players("Mvcamper")
    affect(ch, "camp")
    ch.position = merc.POS_SLEEPING
    text = run(ch, "rest")
    assert text == "You break camp feeling more refreshed.\nYou wake up and start resting.\n"
    assert not ch.is_affected("camp") and ch.position == merc.POS_RESTING


def test_the_blackjacked_cannot_wake(players):
    ch = players("Mvblackjack")
    affect(ch, "blackjack")
    ch.position = merc.POS_SLEEPING
    assert run(ch, "stand") == "You can't wake up!\n" and ch.position == merc.POS_SLEEPING


def test_sit_on_furniture(players, said):
    ch = players("Mvchair")
    chair = next(
        (
            proto
            for proto in instance.item_templates.values()
            if proto.item_type == merc.ITEM_FURNITURE
            and int(proto.value[2]) & FurnitureFlag.SIT_ON
            and proto.vnum not in (27, 8102)
            and int(proto.value[0]) > 0
        ),
    )
    item = spawn_item(chair.vnum, ch.in_room)
    try:
        text = run(ch, "sit " + item.name.split()[0])
        assert "You sit on" in text and "and rest." in text and ch.on == item.instance_id
        assert ch.position == merc.POS_SITTING
    finally:
        ch.on = None
        item.extract()


# --- hiding --------------------------------------------------------------------------------


def test_hide_only_in_a_city_inside_or_on_a_road(players, monkeypatch):
    ch = players("Mvhider", guild=knows("hide"))
    move_to(ch, room_with(lambda room: room.sector_type == merc.SECT_FOREST))
    assert run(ch, "hide") == "The shadows here are too natural to blend with."
    move_to(ch, room_with(lambda room: room.sector_type == merc.SECT_CITY))
    ch.learned["hide"] = 75
    pin_range(monkeypatch, lambda a, b: 1)
    assert run(ch, "hide").startswith("You attempt to hide.\n")
    assert ch.affected_by & AffectFlag.HIDE


def test_hide_not_while_glowing(players):
    ch = players("Mvglow")
    affect(ch, "faerie fire")
    assert run(ch, "hide") == "You can't hide while revealed.\n"


def test_sneak(players, monkeypatch):
    ch = players("Mvsneaker", guild=knows("sneak"))
    ch.learned["sneak"] = 75
    pin_range(monkeypatch, lambda a, b: 1)
    text = run(ch, "sneak")
    assert text.startswith("You attempt to move silently.\n") and text.endswith("You begin sneaking.\n")
    assert ch.is_affected("sneak") and ch.affected_by & AffectFlag.SNEAK
    assert run(ch, "sneak") == "You attempt to move silently.\n"


def test_visible(players):
    ch = players("Mvvisible", race="human")
    affect(ch, "sneak", AffectFlag.SNEAK)
    ch.affected_by |= AffectFlag.HIDE
    start = len(ch.captured)
    ch.do_visible("")  # the engine's interpret takes hiding away before any command (stock interp.c)
    text = "".join(ch.captured[start:])
    assert text == "You step out of the shadows.\nYou trample around loudly again.\n"
    assert not ch.affected_by & (AffectFlag.HIDE | AffectFlag.SNEAK)


def test_an_elf_keeps_sneaking(players):
    ch = players("Mvelf", race="elf")
    affect(ch, "sneak", AffectFlag.SNEAK)
    assert run(ch, "visible") == ""
    assert ch.is_affected("sneak")


# --- recall ---------------------------------------------------------------------------------


def test_recall_goes_to_the_hometown_temple(players, said):
    ch = players("Mvrecall")
    ch.move = 100
    run(ch, "recall")
    assert ch.in_room.vnum == TEMPLE and ch.move == 50


def test_anyone_of_a_low_level_recalls(players):
    """Not KBK's rule, whose players all began at 51. Past level 5 the mud
    school's rooms are closed (Living.can_see_room) and one quits only in a
    town: one with a cabal, no newbie, could never leave the school."""
    low, high = players("Mvlow", level=10), players("Mvhigh", level=11)
    for ch in (low, high):
        ch.packs["kbk"].newbie = False
    run(low, "recall")
    assert low.in_room.vnum == TEMPLE
    assert run(high, "recall") == "Those who are not a NEWBIE cannot recall.\n"


def test_slash_recalls_too(players):
    ch = players("Mvslash")
    run(ch, "/")
    assert ch.in_room.vnum == TEMPLE


def test_recall_from_a_fight(players, monkeypatch):
    """KBK act_move.c 2472-2490: a roll of 80% of the skill or more gets away,
    and it costs no experience."""
    ch = players("Mvfighter", guild=knows("recall"))
    room = ch.in_room
    mob = spawn_mob(CITYGUARD, room)
    ch.fighting, ch.position = mob, merc.POS_FIGHTING
    ch.learned["recall"] = 50
    exp = ch.exp
    pin_range(monkeypatch, lambda a, b: 1)  # under 40: fails
    assert run(ch, "recall").endswith("You failed!\n") and ch.in_room is room
    pin_range(monkeypatch, lambda a, b: 90)
    assert "You recall from combat! Pussy!\n" in run(ch, "recall")
    assert ch.in_room.vnum == TEMPLE and ch.fighting is None and ch.exp >= exp
    mob.extract(True)


# --- path -----------------------------------------------------------------------------------


def walk(room, steps):
    count = ""
    for letter in steps:
        if letter.isdigit():
            count += letter
            continue
        for _ in range(int(count or 1)):
            room = instance.rooms[room.exit["neswud".index(letter)].to_room]
        count = ""
    return room


def test_path_to_an_area(players):
    ch = players("Mvpath", level=10)
    move_to(ch, _room(SCHOOL))
    text = run(ch, "path midgaard")
    assert text.startswith("Shortest path to Midgaard is ") and text.endswith(".\n")
    number, steps = text[len("Shortest path to Midgaard is ") : -2].split(" steps: ")
    assert walk(ch.in_room, steps).area == _room(TEMPLE).area
    assert int(number) >= 1


def test_path_answers(players):
    ch = players("Mvpathno", level=10)
    assert run(ch, "path") == "<destination area>\n"
    assert run(ch, "path qqqqqq") == "No such destination.\n"
    move_to(ch, _room(TEMPLE))
    assert run(ch, "path midgaard") == "No need to walk to get there!\n"
