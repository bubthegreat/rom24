"""KBK's movement and position commands (act_move.c, act_enter.c).

KBK's train (act_move.c 2502) and enter (act_enter.c 53) do what stock's do,
line for line, so core's answer for them. KBK's get_max_train is in
races/races.py.

What KBK has and this does not yet:
- The newbie flag, the hometown and the cabal of a player, and the empire:
  read from the player's KBK section when a part adds them (``_kbk_field``),
  with the defaults below until then.
- KBK's aftype and affect_list_msg of an affect.
"""

from __future__ import annotations

import sys
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_ch, handler_game, instance, merc, state_checks
from rom24.flags import ActFlag, AffectFlag, ContainerFlag, ExitFlag, FurnitureFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.world_classes import Area

SECT_ROAD = 11  # KBK merc.h 1865
OBJ_VNUM_EMPERORTHRONE = 8102  # KBK merc.h 1451
EMPIRE_EMPEROR = 5  # KBK merc.h 764
GRAELIK_CHAIR = 27  # KBK act_move.c 1782: only Graelik may sit on it
# KBK tables.c 136-146 hometown_table: each hometown's recall room.
HOMETOWN_RECALL = (0, 3054, 9609, 768, 20463, 1213)
HOMETOWN_MIDGAARD = 1
# KBK const.c race_table 3, 4 and 5: they sneak by nature (un_sneak, act_move.c 2339).
NATURAL_SNEAKS = ("elf", "svirfnebli", "dark-elf")
CAMOUFLAGE = api.flag(api.AffectFlag, "camouflage", 1 << 30)  # flags/flags.py, KBK merc.h
DIR_LETTERS = "neswud"  # dir_name[door][0], KBK act_move.c 36


# --- what KBK keeps that no part has yet ---------------------------------------------


def _kbk_field(ch: Living, name: str, default: int | str | bool) -> int | str | bool:
    """A field of KBK's pc_data (newbie, hometown, empire, cabal). The pack's
    sections do not have it yet; until a part adds it, KBK's default answers."""
    if ch.is_npc():
        return default
    return cast("int | str | bool", getattr(cast("Pc", ch).packs["kbk"], name, default))  # Pc: is_npc() above


def _is_newbie(ch: Living) -> bool:
    """KBK act_info.c isNewbie 4442. KBK sets the flag at creation (comm.c 2541)
    and clears it later (extra.c 350). Until the field exists, every player
    counts as one, so recall works as in stock."""
    return not ch.is_npc() and bool(_kbk_field(ch, "newbie", True))


def _room_affected(room: Room | None, name: str) -> bool:
    """KBK's IS_ROOM_AFFECTED of the room's bit of ice slick or a wall of
    thorns (KBK merc.h 1224-1226, 3292)."""
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    bits = {"ice slick": raffects.AFF_ROOM_ICE_SLICK, "wall of thorns": raffects.AFF_ROOM_WALL_THORNS}
    return bool(raffects.room_affected(room, bits[name]))


def _improve(ch: Living, name: str, success: bool, mult: int) -> None:
    if ch.is_pc:
        cast("Pc", ch).check_improve(name, success, mult)  # Pc: is_pc above


def _on(ch: Living) -> Items | None:
    return instance.items.get(ch.on) if ch.on else None


def _flags(obj: Items, slot: int) -> int:
    return cast("int", obj.value[slot])  # furniture, a portal or a container: its flags, a number


def _is_furniture(obj: Items, *bits: FurnitureFlag) -> bool:
    """KBK's rest and sit test IS_SET(obj->item_type, ITEM_FURNITURE), a bit test
    of the item type's number. Its intent is the item type; this tests that."""
    return obj.item_type == merc.ITEM_FURNITURE and any(_flags(obj, 2) & bit for bit in bits)


def _cannot_wake(ch: Living) -> bool:
    """KBK act_move.c 1491, 1617, 1771."""
    return bool(
        ch.is_affected(AffectFlag.SLEEP)
        or ch.is_affected("blackjack")
        or ch.is_affected("pummel")
        or ch.is_affected("healing sleep")
    )


def _break_camp(ch: Living) -> None:
    if ch.is_affected("camp"):
        ch.send("You break camp feeling more refreshed.\n")
        ch.affect_strip("camp")


def _rejected_by_throne(ch: Living, obj: Items) -> bool:
    """The emperor's throne (KBK act_move.c 1604-1612): it burns any other."""
    if ch.is_npc() or obj.vnum != OBJ_VNUM_EMPERORTHRONE or _kbk_field(ch, "empire", 0) == EMPIRE_EMPEROR:
        return False
    handler_game.act("$n is rejected by $p!", ch, obj, None, merc.TO_ROOM)
    fight.damage(ch, ch, ch.level * 200, merc.TYPE_HIT, merc.DAM_OTHER, True)
    return True


# --- the directions ------------------------------------------------------------------


def _check_ice_slick(ch: Living) -> bool:
    """KBK act_move.c check_ice_slick 581."""
    if not _room_affected(ch.in_room, "ice slick"):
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
    if ch.is_immortal() or api.pack_module("kbk/lib/cabals_helpers.py").of(ch) == "sylvan":
        return False
    if not _room_affected(ch.in_room, "wall of thorns"):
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


def _find_door(ch: Living, arg: str) -> int:
    """KBK act_move.c find_door 759: the door, or -1 (no such keyword), -2 (no
    exit that way) or -3 (no door that way). It says nothing itself."""
    room = cast("Room", ch.in_room)
    word = arg.lower()
    names = ("n", "north"), ("e", "east"), ("s", "south"), ("w", "west"), ("u", "up"), ("d", "down")
    door = next((number for number, pair in enumerate(names) if word in pair), None)
    if door is None:
        for number in range(6):
            pexit = room.exit[number]
            if pexit and pexit.exit_info & ExitFlag.ISDOOR and pexit.keyword and game_utils.is_name(arg, pexit.keyword):
                return number
        return -1
    pexit = room.exit[door]
    if pexit is None:
        return -2
    if not pexit.exit_info & ExitFlag.ISDOOR:
        return -3
    return door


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
    ch = ctx.ch
    arg = game_utils.read_word(ctx.arg)[1]
    if not arg:
        ch.send("Open what?\n")
        return
    door = _find_door(ch, arg)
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
    ch = ctx.ch
    arg = game_utils.read_word(ctx.arg)[1]
    if not arg:
        ch.send("Close what?\n")
        return
    door = _find_door(ch, arg)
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


def do_stand(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_stand 1456. Unlike stock, one who wakes does not look."""
    ch = ctx.ch
    argument = ctx.arg
    obj = None
    if argument:
        if ch.position == merc.POS_FIGHTING:
            ch.send("Maybe you should finish fighting first?\n")
            return
        obj = ch.get_item_list(argument, cast("Room", ch.in_room).items)
        if obj is None:
            ch.send("You don't see that here.\n")
            return
        if obj.item_type != merc.ITEM_FURNITURE or not _flags(obj, 2) & (
            FurnitureFlag.STAND_AT | FurnitureFlag.STAND_ON | FurnitureFlag.STAND_IN
        ):
            ch.send("You can't seem to find a place to stand.\n")
            return
        if ch.on != obj.instance_id and obj.count_users() >= cast("int", obj.value[0]):
            handler_game.act("There's no room to stand on $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            return
        ch.on = obj.instance_id
    if ch.position == merc.POS_SLEEPING:
        if _cannot_wake(ch):
            ch.send("You can't wake up!\n")
            return
        if obj is None:
            _break_camp(ch)
            ch.send("You wake and stand up.\n")
            handler_game.act("$n wakes and stands up.", ch, None, None, merc.TO_ROOM)
            ch.on = None
        else:
            where = _where(obj, FurnitureFlag.STAND_AT, FurnitureFlag.STAND_ON)
            handler_game.act("You wake and stand %s $p." % where, ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and stands %s $p." % where, ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_STANDING
    elif ch.position in (merc.POS_RESTING, merc.POS_SITTING):
        if obj is None:
            ch.send("You stand up.\n")
            handler_game.act("$n stands up.", ch, None, None, merc.TO_ROOM)
            ch.on = None
        else:
            where = _where(obj, FurnitureFlag.STAND_AT, FurnitureFlag.STAND_ON)
            handler_game.act("You stand %s $p." % where, ch, obj, None, merc.TO_CHAR)
            # KBK act_move.c 1546: "stands on" for one who stands in it too.
            handler_game.act("$n stands %s $p." % ("on" if where == "in" else where), ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_STANDING
    elif ch.position == merc.POS_STANDING:
        ch.send("You are already standing.\n")
    elif ch.position == merc.POS_FIGHTING:
        ch.send("You are already fighting!\n")


def _where(obj: Items, at: FurnitureFlag, on: FurnitureFlag) -> str:
    return "at" if _flags(obj, 2) & at else "on" if _flags(obj, 2) & on else "in"


def do_rest(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_rest 1564."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.position == merc.POS_FIGHTING:
        ch.send("You are already fighting!\n")
        return
    if ch.is_affected("bloodthirst"):
        ch.send("No way! You are still bloodthirsty!\n")
        return
    if argument:
        obj = ch.get_item_list(argument, cast("Room", ch.in_room).items)
        if obj is None:
            ch.send("You don't see that here.\n")
            return
    else:
        obj = _on(ch)
    if obj is not None:
        if not _is_furniture(obj, FurnitureFlag.REST_ON, FurnitureFlag.REST_IN, FurnitureFlag.REST_AT):
            ch.send("You can't rest on that.\n")
            return
        if ch.on != obj.instance_id and obj.count_users() >= cast("int", obj.value[0]):
            handler_game.act("There's no more room on $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            return
        if _rejected_by_throne(ch, obj):
            return
        ch.on = obj.instance_id
    where = _where(obj, FurnitureFlag.REST_AT, FurnitureFlag.REST_ON) if obj else ""
    if ch.position == merc.POS_SLEEPING:
        if _cannot_wake(ch):
            ch.send("You can't wake up!\n")
            return
        if obj is None:
            _break_camp(ch)
            ch.send("You wake up and start resting.\n")
            handler_game.act("$n wakes up and starts resting.", ch, None, None, merc.TO_ROOM)
        else:
            handler_game.act("You wake up and rest %s $p." % where, ch, obj, None, merc.TO_CHAR, merc.POS_SLEEPING)
            handler_game.act("$n wakes up and rests %s $p." % where, ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_RESTING
    elif ch.position == merc.POS_RESTING:
        ch.send("You are already resting.\n")
    elif ch.position == merc.POS_STANDING:
        if obj is None:
            ch.send("You rest.\n")
            handler_game.act("$n sits down and rests.", ch, None, None, merc.TO_ROOM)
        elif where == "at":
            handler_game.act("You sit down at $p and rest.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down at $p and rests.", ch, obj, None, merc.TO_ROOM)
        elif where == "on":
            handler_game.act("You sit on $p and rest.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits on $p and rests.", ch, obj, None, merc.TO_ROOM)
        else:
            handler_game.act("You rest in $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n rests in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_RESTING
    elif ch.position == merc.POS_SITTING:
        if obj is None:
            ch.send("You rest.\n")
            handler_game.act("$n rests.", ch, None, None, merc.TO_ROOM)
        else:
            handler_game.act("You rest %s $p." % where, ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n rests %s $p." % where, ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_RESTING


def _graelik_chair(ch: Living, obj: Items, you: str, them: str, burnt: str) -> None:
    """KBK act_move.c 1782-1795: the chair of vnum 27 is Graelik's, by the
    name he shows or his own."""
    if game_utils.is_name("Graelik", ch.name) or game_utils.is_name("Graelik", ch.true_name):
        handler_game.act(you, ch, obj, None, merc.TO_CHAR)
        handler_game.act(them, ch, obj, None, merc.TO_ROOM)
    else:
        handler_game.act("The mere touch of $p burns you to a crisp.", ch, obj, None, merc.TO_CHAR)
        handler_game.act(burnt, ch, obj, None, merc.TO_ROOM)
        fight.raw_kill(ch)


def do_sit(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_sit 1715."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.position == merc.POS_FIGHTING:
        ch.send("Maybe you should finish this fight first?\n")
        return
    if ch.is_affected("bloodthirst"):
        ch.send("No way! You are still bloodthirsty!\n")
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
        if _rejected_by_throne(ch, obj):
            return
        ch.on = obj.instance_id
    where = _where(obj, FurnitureFlag.SIT_AT, FurnitureFlag.SIT_ON) if obj else ""
    if ch.position == merc.POS_SLEEPING:
        if _cannot_wake(ch):
            ch.send("You can't wake up!\n")
            return
        if obj is None:
            ch.send("You wake and sit up.\n")
            handler_game.act("$n wakes and sits up.", ch, None, None, merc.TO_ROOM)
        elif where == "at":
            handler_game.act("You wake and sit at $p.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            handler_game.act("$n wakes and sits at $p.", ch, obj, None, merc.TO_ROOM)
        elif where == "on":
            if obj.vnum == GRAELIK_CHAIR:
                _graelik_chair(
                    ch, obj, "You sit on $p and rest.", "$n wakes and sits on $p and rests.",
                    "$n wakes and tries to sit on $p, but merely touching it burns them to a crisp.",
                )
            else:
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
            _sit_on(ch, obj)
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
            _sit_on(ch, obj)
        else:
            handler_game.act("You sit down in $p.", ch, obj, None, merc.TO_CHAR)
            handler_game.act("$n sits down in $p.", ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SITTING


def _sit_on(ch: Living, obj: Items) -> None:
    if obj.vnum == GRAELIK_CHAIR:
        _graelik_chair(
            ch, obj, "You sit on $p and rest.", "$n sits on $p and rests.",
            "$n tries to sit on $p, but merely touching it burns them to a crisp.",
        )
    else:
        handler_game.act("You sit on $p and rest.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$n sits on $p and rests.", ch, obj, None, merc.TO_ROOM)


def do_sleep(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_sleep 1892."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.position == merc.POS_SLEEPING:
        ch.send("You are already sleeping.\n")
    elif ch.position in (merc.POS_RESTING, merc.POS_SITTING, merc.POS_STANDING):
        if ch.is_affected("bloodthirst"):
            ch.send("No way! You are still bloodthirsty!\n")
            return
        if not argument and not ch.on:
            ch.send("You go to sleep.\n")
            handler_game.act("$n goes to sleep.", ch, None, None, merc.TO_ROOM)
            ch.position = merc.POS_SLEEPING
            return
        obj = _on(ch) if not argument else ch.get_item_list(argument, cast("Room", ch.in_room).items)
        if obj is None:
            ch.send("You don't see that here.\n")
            return
        if _rejected_by_throne(ch, obj):
            return
        if obj.item_type != merc.ITEM_FURNITURE or not _flags(obj, 2) & (
            FurnitureFlag.SLEEP_ON | FurnitureFlag.SLEEP_IN | FurnitureFlag.SLEEP_AT
        ):
            ch.send("You can't sleep on that!\n")
            return
        if ch.on != obj.instance_id and obj.count_users() >= cast("int", obj.value[0]):
            handler_game.act("There is no room on $p for you.", ch, obj, None, merc.TO_CHAR, merc.POS_DEAD)
            return
        ch.on = obj.instance_id
        where = _where(obj, FurnitureFlag.SLEEP_AT, FurnitureFlag.SLEEP_ON)
        handler_game.act("You go to sleep %s $p." % where, ch, obj, None, merc.TO_CHAR)
        handler_game.act("$n goes to sleep %s $p." % where, ch, obj, None, merc.TO_ROOM)
        ch.position = merc.POS_SLEEPING
    elif ch.position == merc.POS_FIGHTING:
        ch.send("You are already fighting!\n")


def do_wake(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_wake 1979. KBK asks whether the waker, not the
    sleeper, is blackjacked (1999); so does this."""
    ch = ctx.ch
    arg = game_utils.read_word(ctx.arg)[1]
    if not arg:
        ch.do_stand(ctx.arg)
        return
    if not ch.is_awake():
        ch.send("You are asleep yourself!\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if state_checks.IS_AWAKE(victim):
        handler_game.act("$N is already awake.", ch, None, victim, merc.TO_CHAR)
        return
    if victim.is_affected(AffectFlag.SLEEP) or ch.is_affected("blackjack"):
        handler_game.act("You can't wake $M!", ch, None, victim, merc.TO_CHAR)
        return
    handler_game.act("$n wakes you.", ch, None, victim, merc.TO_VICT, merc.POS_SLEEPING)
    victim.do_stand("")


api.register("wake", do_wake, pos=merc.POS_SLEEPING, show=1, override=True)
api.register("rest", do_rest, pos=merc.POS_SLEEPING, show=1, override=True)
api.register("sit", do_sit, pos=merc.POS_SLEEPING, show=1, override=True)
api.register("stand", do_stand, pos=merc.POS_SLEEPING, show=1, override=True)
api.register("sleep", do_sleep, pos=merc.POS_SLEEPING, show=1, override=True)


# --- hiding ------------------------------------------------------------------------------


def _revealed(ch: Living) -> bool:
    """Faerie fog, faerie fire or incandescense. KBK's gsn_incandescense is never
    set (db.c 444), so it is KBK's skill 0; no affect here has that name."""
    return bool(ch.is_affected("faerie fog") or ch.is_affected("faerie fire") or ch.is_affected("incandescense"))


def do_sneak(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_sneak 2020."""
    ch = ctx.ch
    if _revealed(ch):
        ch.send("You can't hide while glowing.\n")
        return
    ch.send("You attempt to move silently.\n")
    if ch.is_affected(AffectFlag.SNEAK):
        return
    if game_utils.number_percent() < ch.get_skill("sneak"):
        _improve(ch, "sneak", True, 3)
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_AFFECTS
        af.type = "sneak"
        af.level = ch.level
        af.duration = ch.level
        af.location = merc.APPLY_NONE
        af.modifier = 0
        af.bitvector = AffectFlag.SNEAK
        ch.affect_add(af)  # KBK's aftype AFT_SKILL and "grants quiet movement" are not here
        ch.send("You begin sneaking.\n")
    else:
        _improve(ch, "sneak", False, 3)


def do_hide(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_hide 2260."""
    ch = ctx.ch
    if _revealed(ch):
        ch.send("You can't hide while revealed.\n")
        return
    if cast("Room", ch.in_room).sector_type not in (merc.SECT_CITY, merc.SECT_INSIDE, SECT_ROAD):
        ch.send("The shadows here are too natural to blend with.")  # KBK sends no new line
        return
    ch.send("You attempt to hide.\n")
    if game_utils.number_percent() < ch.get_skill("hide"):
        ch.affected_by |= AffectFlag.HIDE
    _improve(ch, "hide", True, 5)


def do_visible(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_visible 2378, and its un_* 2289-2376."""
    ch = ctx.ch
    if ch.is_affected("earthfade"):
        ch.affect_strip("earthfade")
        handler_game.act("$n slowly emerges from the ground.", ch, None, None, merc.TO_ROOM)
        ch.send("You slowly emerge from the ground.\n")
        state_checks.WAIT_STATE(ch, 8)
    if ch.is_affected(CAMOUFLAGE):
        ch.affected_by &= ~CAMOUFLAGE
        handler_game.act("$n steps out from their cover.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out from your cover.\n")
    if ch.is_affected(AffectFlag.HIDE):
        ch.affected_by &= ~AffectFlag.HIDE
        handler_game.act("$n steps out of the shadows.", ch, None, None, merc.TO_ROOM)
        ch.send("You step out of the shadows.\n")
    if ch.is_affected(AffectFlag.INVISIBLE):
        ch.affect_strip("invisibility")
        ch.affect_strip("mass invis")
        ch.affected_by &= ~AffectFlag.INVISIBLE
        handler_game.act("$n fades into existence.\n", ch, None, None, merc.TO_ROOM)  # KBK's act has a \n\r too
        ch.send("You fade into existence.\n")
    if ch.race.name not in NATURAL_SNEAKS and ch.is_affected(AffectFlag.SNEAK):
        ch.affect_strip("sneak")
        ch.affected_by &= ~AffectFlag.SNEAK
        ch.send("You trample around loudly again.\n")
    if ch.is_affected("duo dimension"):
        ch.affect_strip("duo dimension")
        handler_game.act("$n pops back into existence.", ch, None, None, merc.TO_ROOM)
        ch.send("You step back into three dimensions.\n")
        state_checks.WAIT_STATE(ch, 2)


api.register("sneak", do_sneak, pos=merc.POS_STANDING, show=1, override=True)
api.register("hide", do_hide, pos=merc.POS_RESTING, show=1, override=True)
api.register("visible", do_visible, pos=merc.POS_SLEEPING, show=1, override=True)


# --- recall ------------------------------------------------------------------------------


def _rager_recall(ch: Living) -> None:
    """KBK act_move.c do_recall 2408-2453: a Rager's prayer to its Immortal."""
    state = api.pack_module("kbk/lib/state.py")
    if state.cabal_down(ch, "rager", True):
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
    hometown = cast("int", _kbk_field(ch, "hometown", HOMETOWN_MIDGAARD))
    rooms = instance.instances_by_room.get(HOMETOWN_RECALL[hometown] if 0 <= hometown < len(HOMETOWN_RECALL) else 0)
    if not rooms:
        ch.send("Your temple has been destroyed...pray to the Gods for help!\n")
        return
    cast("Room", ch.in_room).get(ch)
    instance.rooms[rooms[0]].put(ch)
    ch.do_look("auto")
    af = api.pack_module("kbk/lib/spells_magicA_helpers.py").affect(
        "recall", ch.level, 24, aftype=state.AFT_POWER, msg="unable to call upon your immortal to recall"
    )
    ch.affect_add(af)


def do_recall(ctx: api.CommandCtx) -> None:
    """KBK act_move.c do_recall 2389. Only a newbie recalls, to its hometown's
    temple. A Rager past level 10 prays to its Immortal instead (2408-2453),
    once a day and never from a fight. Fleeing a fight this way costs no
    experience."""
    ch = ctx.ch
    if ch.is_npc() and not ch.act & ActFlag.PET:
        ch.send("Only players can recall.\n")
        return
    if not _is_newbie(ch) and api.pack_module("kbk/lib/cabals_helpers.py").of(ch) != "rager":
        ch.send("Those who are not a NEWBIE cannot recall.\n")
        return
    if ch.level > 10 and api.pack_module("kbk/lib/cabals_helpers.py").of(ch) == "rager":
        _rager_recall(ch)
        return
    handler_game.act("$n prays for transportation!", ch, None, None, merc.TO_ROOM)
    hometown = cast("int", _kbk_field(ch, "hometown", HOMETOWN_MIDGAARD))
    rooms = instance.instances_by_room.get(HOMETOWN_RECALL[hometown] if 0 <= hometown < len(HOMETOWN_RECALL) else 0)
    location = instance.rooms[rooms[0]] if rooms else None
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
            _improve(ch, "recall", False, 6)
            state_checks.WAIT_STATE(ch, 4)
            ch.send("You failed!\n")
            return
        _improve(ch, "recall", True, 4)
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
                name = area.name if area is not None else _get_name(cast("Living", victim))
                ch.send("Shortest path to %s is %d steps: %s.\n" % (name, distance[_id(there)], _steps(here, door, came_from)))
                return
            came_from[_id(there)] = here
            queue.append(there)
    ch.send("No path to destination.\n")


def _id(room: Room) -> int:
    return cast("int", room.instance_id)  # a room of the world has its id


def _get_name(ch: Living) -> str:
    """KBK merc.h GetName 3288."""
    return ch.short_descr if ch.is_npc() else ch.name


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
