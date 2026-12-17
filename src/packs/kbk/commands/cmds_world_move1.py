"""KBK's movement and position commands (act_move.c, act_enter.c).

KBK's train (act_move.c 2502) and enter (act_enter.c 53) do what stock's do,
line for line, so core's answer for them. KBK's get_max_train is in
races/races.py. KBK's stand, rest, sleep and wake are core's too, with what
KBK changes in hooks/commands.py and the progs of two thrones (areas/empire,
areas/limbo).
"""

from __future__ import annotations

import sys
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_ch, handler_game, hooks, instance, merc, prog_triggers, state_checks
from rom24.flags import ActFlag, AffectFlag, ContainerFlag, ExitFlag, FurnitureFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import Area

SECT_ROAD = 11  # KBK merc.h 1865
CAMOUFLAGE = api.flag(api.AffectFlag, "camouflage", 1 << 30)  # flags/flags.py, KBK merc.h
DIR_LETTERS = "neswud"  # dir_name[door][0], KBK act_move.c 36


def _on(ch: Living) -> Items | None:
    return instance.items.get(ch.on) if ch.on else None


def _flags(obj: Items, slot: int) -> int:
    return cast("int", obj.value[slot])  # furniture, a portal or a container: its flags, a number


def _is_furniture(obj: Items, *bits: FurnitureFlag) -> bool:
    """KBK's rest and sit test IS_SET(obj->item_type, ITEM_FURNITURE), a bit test
    of the item type's number. Its intent is the item type; this tests that."""
    return obj.item_type == merc.ITEM_FURNITURE and any(_flags(obj, 2) & bit for bit in bits)


# --- the directions ------------------------------------------------------------------


def _check_ice_slick(ch: Living) -> bool:
    """KBK act_move.c check_ice_slick 581."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    if not raffects.room_affected(ch.in_room, raffects.AFF_ROOM_ICE_SLICK):
        return False
    chance = game_utils.number_range(80, 100)
    chance = int(chance - ch.stat(merc.STAT_DEX) * 3.25)
    chance += game_utils.c_div(state_checks.get_carry_weight(ch), 20)
    if ch.is_affected(AffectFlag.HASTE):
        chance += 20
    if ch.is_affected(AffectFlag.SLOW):
        chance -= 15
    chance = min(chance, 90)
    if ch.is_affected(AffectFlag.FLYING) or ch.is_affected("shield of frost"):
        return False
    if game_utils.number_percent() > chance:
        return False
    handler_game.act("$n slips on the ice and falls to the ground!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You slip on the ice and fall to the ground!", ch, None, None, merc.TO_CHAR)
    fight.damage(ch, ch, game_utils.number_range(20, 40), "ice slick", merc.DAM_BASH, True)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    return True


def check_wall_thorns(ch: Living) -> bool:
    """KBK act_move.c check_wall_thorns 609. KBK also lets the cabal Sylvan and
    its own short ghosts through (ch->ghost); neither is here."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    if ch.is_immortal() or api.pack_module("kbk/lib/cabals_helpers.py").of(ch) == "sylvan":
        return False
    if not raffects.room_affected(ch.in_room, raffects.AFF_ROOM_WALL_THORNS):
        return False
    if game_utils.number_percent() < 40:
        return False
    handler_game.act("A wall of thorns entraps $n, shredding $s unprotected skin!", ch, None, None, merc.TO_ROOM)
    handler_game.act("A wall of thorns entraps you, shredding any unprotected skin!", ch, None, None, merc.TO_CHAR)
    fight.damage(ch, ch, game_utils.number_range(20, 40), "wall of thorns", merc.DAM_BASH, True)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    return True


def _go(ch: Living, door: int) -> None:
    """KBK act_move.c do_north 627 (and do_east to do_down, the same)."""
    original_room = ch.in_room
    if _check_ice_slick(ch) or check_wall_thorns(ch):
        return
    if ch.is_affected("bloody shackles"):
        fight.damage(ch, ch, game_utils.number_range(25, 50), "bloody shackles", merc.DAM_BASH, True)
    handler_ch.move_char(ch, door, False)
    if ch.in_room is not original_room and _check_ice_slick(ch):
        return
    if ch.in_room is not original_room:
        check_wall_thorns(ch)


def do_north(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 627."""
    _go(ctx.ch, merc.DIR_NORTH)


def do_east(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 648."""
    _go(ctx.ch, merc.DIR_EAST)


def do_south(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 669."""
    _go(ctx.ch, merc.DIR_SOUTH)


def do_west(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 690."""
    _go(ctx.ch, merc.DIR_WEST)


def do_up(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 711."""
    _go(ctx.ch, merc.DIR_UP)


def do_down(ctx: api.CommandCtx) -> None:
    """KBK act_move.c 732."""
    _go(ctx.ch, merc.DIR_DOWN)


for _name, _func in (
    ("north", do_north),
    ("east", do_east),
    ("south", do_south),
    ("west", do_west),
    ("up", do_up),
    ("down", do_down),
):
    api.register(_name, _func, pos=merc.POS_STANDING, log=merc.LOG_NEVER, show=0, override=True)


# --- doors ----------------------------------------------------------------------------


def _no_door(ch: Living, door: int, arg: str) -> None:
    """KBK act_move.c 902-916 and 1027-1041."""
    if door == -1:
        handler_game.act("I see no $T here.", ch, None, arg, merc.TO_CHAR)
    elif door == -2:
        handler_game.act("I see no door $T here.", ch, None, arg, merc.TO_CHAR)
    elif door == -3:
        ch.send("You can't do that.\n")


def _swing_door(ch: Living, door: int, closed: bool) -> None:
    """Close or open a door, and its other side."""
    room = cast("Room", ch.in_room)
    pexit = room.exit[door]
    assert pexit is not None  # _find_door gave a door that is there
    word = "closes" if closed else "opens"
    if closed:
        pexit.exit_info |= ExitFlag.CLOSED
    else:
        pexit.exit_info &= ~ExitFlag.CLOSED
    handler_game.act("$n %s the $d." % word, ch, None, pexit.keyword, merc.TO_ROOM)
    ch.send("Ok.\n")
    to_room = instance.rooms.get(pexit.to_room) if pexit.to_room else None
    pexit_rev = to_room.exit[merc.rev_dir[door]] if to_room else None
    if to_room and pexit_rev and pexit_rev.to_room == room.instance_id:
        if closed:
            pexit_rev.exit_info |= ExitFlag.CLOSED
        else:
            pexit_rev.exit_info &= ~ExitFlag.CLOSED
        for rch_id in to_room.people[:]:
            handler_game.act("The $d %s." % word, instance.characters[rch_id], None, pexit_rev.keyword, merc.TO_CHAR)


def do_open(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_open 799: a door comes before an object."""
    world = api.pack_module("kbk/lib/sys_world.py")
    ch = ctx.ch
    arg = game_utils.read_word(ctx.arg)[1]
    if not arg:
        ch.send("Open what?\n")
        return
    door = world.find_door(ch, arg)
    if door >= 0:
        pexit = cast("Room", ch.in_room).exit[door]
        assert pexit is not None
        if not pexit.exit_info & ExitFlag.CLOSED:
            ch.send("It's already open.\n")
        elif pexit.exit_info & ExitFlag.LOCKED:
            ch.send("It's locked.\n")
        else:
            _swing_door(ch, door, False)
        return
    obj = ch.get_item_here(arg)
    if obj is not None:
        if obj.item_type == merc.ITEM_PORTAL:
            if not _flags(obj, 1) & ExitFlag.ISDOOR:
                ch.send("You can't do that.\n")
            elif not _flags(obj, 1) & ExitFlag.CLOSED:
                ch.send("It's already open.\n")
            elif _flags(obj, 1) & ExitFlag.LOCKED:
                ch.send("It's locked.\n")
            else:
                obj.value[1] = _flags(obj, 1) & ~ExitFlag.CLOSED.value
                handler_game.act("You open $p.", ch, obj, None, merc.TO_CHAR)
                handler_game.act("$n opens $p.", ch, obj, None, merc.TO_ROOM)
            return
        if obj.item_type != merc.ITEM_CONTAINER:
            ch.send("That's not a container.\n")
        elif not _flags(obj, 1) & ContainerFlag.CLOSED:
            ch.send("It's already open.\n")
        elif not _flags(obj, 1) & ContainerFlag.CLOSEABLE:
            ch.send("You can't do that.\n")
        elif _flags(obj, 1) & ContainerFlag.LOCKED:
            ch.send("It's locked.\n")
        else:
            obj.value[1] = _flags(obj, 1) & ~ContainerFlag.CLOSED.value
            handler_game.act("You open $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n opens $p.", ch, obj, None, merc.TO_ROOM)
        return
    _no_door(ch, door, arg)


def do_close(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_close 924: a door comes before an object."""
    world = api.pack_module("kbk/lib/sys_world.py")
    ch = ctx.ch
    arg = game_utils.read_word(ctx.arg)[1]
    if not arg:
        ch.send("Close what?\n")
        return
    door = world.find_door(ch, arg)
    if door >= 0:
        pexit = cast("Room", ch.in_room).exit[door]
        assert pexit is not None
        if pexit.exit_info & ExitFlag.CLOSED:
            ch.send("It's already closed.\n")
        else:
            _swing_door(ch, door, True)
        return
    obj = ch.get_item_here(arg)
    if obj is not None:
        if obj.item_type == merc.ITEM_PORTAL:
            if not _flags(obj, 1) & ExitFlag.ISDOOR or _flags(obj, 1) & ExitFlag.NOCLOSE:
                ch.send("You can't do that.\n")
            elif _flags(obj, 1) & ExitFlag.CLOSED:
                ch.send("It's already closed.\n")
            else:
                obj.value[1] = _flags(obj, 1) | ExitFlag.CLOSED.value
                handler_game.act("You close $p.", ch, obj, None, merc.TO_CHAR)
                handler_game.act("$n closes $p.", ch, obj, None, merc.TO_ROOM)
            return
        if obj.item_type != merc.ITEM_CONTAINER:
            ch.send("That's not a container.\n")
        elif _flags(obj, 1) & ContainerFlag.CLOSED:
            ch.send("It's already closed.\n")
        elif not _flags(obj, 1) & ContainerFlag.CLOSEABLE:
            ch.send("You can't do that.\n")
        else:
            obj.value[1] = _flags(obj, 1) | ContainerFlag.CLOSED.value
            handler_game.act("You close $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n closes $p.", ch, obj, None, merc.TO_ROOM)
        return
    _no_door(ch, door, arg)


api.register("open", do_open, pos=merc.POS_RESTING, show=1, override=True)
api.register("close", do_close, pos=merc.POS_RESTING, show=1, override=True)


# --- positions --------------------------------------------------------------------------


def _where(obj: Items, at: FurnitureFlag, on: FurnitureFlag) -> str:
    return "at" if _flags(obj, 2) & at else "on" if _flags(obj, 2) & on else "in"


def do_sit(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_sit 1715."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.position == merc.POS_FIGHTING:
        ch.send("Maybe you should finish this fight first?\n")
        return
    if hooks.refused(ch, "sit", None):
        return
    if argument:
        obj = ch.get_item_list(argument, cast("Room", ch.in_room).items)
        if obj is None:
            ch.send("You don't see that here.\n")
            return
    else:
        obj = _on(ch)
    if obj is not None:
        if not _is_furniture(obj, FurnitureFlag.SIT_ON, FurnitureFlag.SIT_IN, FurnitureFlag.SIT_AT):
            ch.send("You can't sit on that.\n")
            return
        if ch.on != obj.instance_id and obj.count_users() >= cast("int", obj.value[0]):
            handler_game.act("There's no more room on $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            return
        if hooks.refused(ch, "sit", obj) or prog_triggers.fire_object("sit", obj, ch, "sit"):
            return
        ch.on = obj.instance_id
    where = _where(obj, FurnitureFlag.SIT_AT, FurnitureFlag.SIT_ON) if obj else ""
    if ch.position == merc.POS_SLEEPING:
        if ch.is_affected(AffectFlag.SLEEP):
            ch.send("You can't wake up!\n")
            return
        if hooks.refused(ch, "wake", ch):
            return
        hooks.wakes(ch, merc.POS_SITTING, obj)
        if obj is None:
            ch.send("You wake and sit up.\n")
            handler_game.act("$n wakes and sits up.", ch, None, None, merc.TO_ROOM)
        elif where == "at":
            handler_game.act("You wake and sit at $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and sits at $p.", ch, obj, None, merc.TO_ROOM)
        elif where == "on":
            handler_game.act("You wake and sit in $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and sits in $p.", ch, obj, None, merc.TO_ROOM)
        # KBK act_move.c 1798: one who wakes in a SIT_IN thing is told nothing.
        ch.position = merc.POS_SITTING
    elif ch.position == merc.POS_RESTING:
        if obj is None:
            ch.send("You stop resting.\n")
        elif where == "at":
            handler_game.act("You sit at $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits at $p.", ch, obj, None, merc.TO_ROOM)
        elif where == "on":
            handler_game.act("You sit on $p and rest.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits on $p and rests.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SITTING
    elif ch.position == merc.POS_SITTING:
        ch.send("You are already sitting down.\n")
    elif ch.position == merc.POS_STANDING:
        if obj is None:
            ch.send("You sit down.\n")
            handler_game.act("$n sits down on the ground.", ch, None, None, merc.TO_ROOM)
        elif where == "at":
            handler_game.act("You sit down at $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down at $p.", ch, obj, None, merc.TO_ROOM)
        elif where == "on":
            handler_game.act("You sit on $p and rest.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits on $p and rests.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You sit down in $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SITTING


api.register("sit", do_sit, pos=merc.POS_SLEEPING, show=1, override=True)


# --- hiding ------------------------------------------------------------------------------


def do_sneak(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_sneak 2020."""
    world = api.pack_module("kbk/lib/sys_world.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if world.revealed(ch):
        ch.send("You can't hide while glowing.\n")
        return
    ch.send("You attempt to move silently.\n")
    if ch.is_affected(AffectFlag.SNEAK):
        return
    if game_utils.number_percent() < ch.get_skill("sneak"):
        state.improve(ch, "sneak", True, 3)
        ch.affect_add(
            handler.init_affect(
                "sneak",
                ch.level,
                ch.level,
                bitvector=AffectFlag.SNEAK,
                aftype=state.AFT_SKILL,
                msg="grants quiet movement",
            )
        )
        ch.send("You begin sneaking.\n")
    else:
        state.improve(ch, "sneak", False, 3)


def do_hide(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_hide 2260."""
    world = api.pack_module("kbk/lib/sys_world.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if world.revealed(ch):
        ch.send("You can't hide while revealed.\n")
        return
    if cast("Room", ch.in_room).sector_type not in (merc.SECT_CITY, merc.SECT_INSIDE, SECT_ROAD):
        ch.send("The shadows here are too natural to blend with.")  # KBK sends no new line
        return
    ch.send("You attempt to hide.\n")
    if game_utils.number_percent() < ch.get_skill("hide"):
        ch.affected_by |= AffectFlag.HIDE
    state.improve(ch, "hide", True, 5)


def do_visible(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_visible 2378, and its un_* 2289-2376."""
    api.pack_module("kbk/lib/sys_world.py").visible(ctx.ch)


api.register("sneak", do_sneak, pos=merc.POS_STANDING, show=1, override=True)
api.register("hide", do_hide, pos=merc.POS_RESTING, show=1, override=True)
api.register("visible", do_visible, pos=merc.POS_SLEEPING, show=1, override=True)


# --- recall ------------------------------------------------------------------------------


def _rager_recall(ch: Living) -> None:
    """KBK act_move.c do_recall 2408-2453: a Rager's prayer to its Immortal."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    if cabals.cabal_down(ch, "rager", True):
        return
    if ch.is_affected("recall"):
        ch.send("You have already been granted recall by your Immortal recently.\n")
        return
    if ch.fighting is not None or ch.position == merc.POS_FIGHTING:
        ch.send("You are a Rager..you don't ask to be taken from battles!\n")
        return
    ch.send("You pray to the Immortal of Ragers and recall!\n")
    if cast("Room", ch.in_room).room_flags & RoomFlag.NO_RECALL or ch.is_affected(AffectFlag.CURSE):
        ch.send("The gods have forsaken you.\n")
        return
    handler_game.act("$n calls to $s Immortal leader and vanishes!", ch, None, None, merc.TO_ROOM)
    recall = state.recall_room(ch)
    if recall is None:
        ch.send("Your temple has been destroyed...pray to the Gods for help!\n")
        return
    state.move(ch, recall)
    ch.do_look("auto")
    af = api.pack_module("kbk/lib/sys_handler.py").init_affect(
        "recall", ch.level, 24, aftype=state.AFT_POWER, msg="unable to call upon your immortal to recall"
    )
    ch.affect_add(af)


LOW_LEVEL = 10  # one of this level and under may recall


def do_recall(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_recall 2389. Only a newbie recalls, to its hometown's
    temple, and (the pack's own rule, since one starts at level 1) anyone of
    level 10 and under. A Rager past level 10 prays to its Immortal instead (2408-2453),
    once a day and never from a fight. Fleeing a fight this way costs no
    experience."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_npc() and not ch.act & ActFlag.PET:
        ch.send("Only players can recall.\n")
        return
    rager = api.pack_module("kbk/lib/cabals_helpers.py").of(ch) == "rager"
    if not state.is_newbie(ch) and not rager and ch.level > LOW_LEVEL:
        ch.send("Those who are not a NEWBIE cannot recall.\n")
        return
    if ch.level > LOW_LEVEL and rager:
        _rager_recall(ch)
        return
    handler_game.act("$n prays for transportation!", ch, None, None, merc.TO_ROOM)
    location = cast("Room | None", state.recall_room(ch))
    if location is None:
        ch.send("Your temple has been destroyed...pray to the Gods for help!\n")
        return
    room = cast("Room", ch.in_room)
    if room is location:
        return
    if room.room_flags & RoomFlag.NO_RECALL or ch.is_affected(AffectFlag.CURSE):
        ch.send("The gods have forsaken you.\n")
        return
    if ch.fighting is not None:
        skill = ch.get_skill("recall")
        if game_utils.number_percent() < game_utils.c_div(80 * skill, 100):
            state.improve(ch, "recall", False, 6)
            state_checks.WAIT_STATE(ch, 4)
            ch.send("You failed!\n")
            return
        state.improve(ch, "recall", True, 4)
        ch.send("You recall from combat! Pussy!\n")
        fight.stop_fighting(ch, True)
    ch.move = game_utils.c_div(ch.move, 2)
    handler_game.act("$n disappears.", ch, None, None, merc.TO_ROOM)
    room.get(ch)
    location.put(ch)
    handler_game.act("$n appears in the room.", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")


api.register("recall", do_recall, pos=merc.POS_FIGHTING, show=1, override=True)
api.register("/", do_recall, pos=merc.POS_STANDING, show=1, override=True)


# --- path ---------------------------------------------------------------------------------


def _area_lookup(arg: str) -> Area | None:
    """KBK lookup.c area_lookup 246: its number, or a prefix of its name or of
    its file's name."""
    low = arg.lower()
    for number, area in enumerate(instance.areas.values()):
        if arg.isdigit() and int(arg) == number:
            return area
        if area.name and low[:1] == area.name[0].lower() and area.name.lower().startswith(low):
            return area
        if area.file_name and low[:1] == area.file_name[0].lower() and area.file_name.lower().startswith(low):
            return area
    return None


def _area_begin(area: Area) -> Room | None:
    """KBK lookup.c area_begin 264: its room of the lowest vnum."""
    for vnum in range(max(1, area.min_vnum), area.max_vnum + 1):
        rooms = instance.instances_by_room.get(vnum)
        if rooms:
            return instance.rooms[rooms[0]]
    return None


def do_path(ctx: api.CommandCtx) -> None:
    """KBK act_enter.c do_path 197: the shortest way to an area (an immortal:
    or to a character), through every exit, open or not."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("<destination area>\n" if not ch.is_immortal() else "<destination player, mob, or area>\n")
        return
    if ch.is_affected(AffectFlag.BLIND) and not ch.is_immortal():
        ch.send("You can't see to get there.\n")
        return
    source = ch.in_room
    if source is None:
        ch.send("You must be somewhere to go anywhere.\n")
        return
    destination: Room | None = None
    victim = None
    area = _area_lookup(argument)
    if area is not None:
        destination = _area_begin(area)
    elif ch.is_immortal() and (victim := ch.get_char_world(argument)) is not None:
        destination = victim.in_room
    if destination is None:
        ch.send("No such destination.\n")
        return
    if (area is not None and source.area == destination.area) or source is destination:
        ch.send("No need to walk to get there!\n")
        return
    distance: dict[int, int] = {_id(source): 0}
    came_from: dict[int, Room] = {}
    queue = [source]
    for here in queue:  # the queue grows as the rooms are found
        for door in range(6):
            pexit = here.exit[door]
            there = instance.rooms.get(pexit.to_room) if pexit and pexit.to_room is not None else None
            if there is None or distance.get(_id(there), sys.maxsize) <= distance[_id(here)] + 1:
                continue
            distance[_id(there)] = distance[_id(here)] + 1
            if (area is not None and there.area == destination.area) or there is destination:
                name = area.name if area is not None else state.get_name(cast("Living", victim))
                ch.send(
                    "Shortest path to %s is %d steps: %s.\n"
                    % (name, distance[_id(there)], _steps(here, door, came_from))
                )
                return
            came_from[_id(there)] = here
            queue.append(there)
    ch.send("No path to destination.\n")


def _id(room: Room) -> int:
    return cast("int", room.instance_id)  # a room of the world has its id


def _steps(last: Room, door: int, came_from: dict[int, Room]) -> str:
    """KBK act_enter.c 263-312: the way, from the end back, each run of one
    direction as its count and letter ("2ne")."""
    letter = DIR_LETTERS[door]
    path, count = letter, 1
    room = last
    while _id(room) in came_from:
        before = came_from[_id(room)]
        for door2 in range(6):
            pexit = before.exit[door2]
            if pexit is None or pexit.to_room != room.instance_id:
                continue
            if DIR_LETTERS[door2] == letter:
                count += 1
            else:
                path = DIR_LETTERS[door2] + (str(count) if count > 1 else "") + path
                count, letter = 1, DIR_LETTERS[door2]
        room = before
    return str(count) + path if count > 1 else path


api.register("path", do_path, pos=merc.POS_DEAD, show=1)
