from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    game_utils,
    handler_game,
    handler_item,
    handler_room,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import WizFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


# command that is similar to load
def do_clone(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_clone: make a copy of an object or mob in the room, with its contents. Refused
    for things above your power.
    """
    ch = ctx.ch
    argument = ctx.arg
    rest, arg = game_utils.read_word(argument)
    mob = None
    obj = None
    if not arg:
        ch.send("Clone what?\n")
        return
    if "object".startswith(arg):
        mob = None
        obj = ch.get_item_here(rest)
        if not obj:
            ch.send("You don't see that here.\n")
            return
    elif "character".startswith(arg) or "mobile".startswith(arg):
        obj = None
        mob = ch.get_char_room(rest)
        if not mob:
            ch.send("You don't see that here.\n")
            return
    else:  # find both
        mob = ch.get_char_room(argument)
        obj = ch.get_item_here(argument)
        if mob is None and obj is None:
            ch.send("You don't see that here.\n")
            return
            # clone an object
    if obj:
        if not handler_item.item_check(ch, obj):
            ch.send("Your powers are not great enough for such a task.\n")
            return
        clone = object_creator.create_item(instance.item_templates[obj.vnum], 0)
        object_creator.clone_item(obj, clone)
        if obj.in_living:
            ch.put(clone)
        else:
            cast("Room", ch.in_room).put(
                clone
            )  # Room: get_item_here above read ch.in_room's items, which raises AttributeError for None
        handler_item.recursive_clone(ch, obj, clone)

        handler_game.act("$n has created $p.", ch, clone, None, merc.TO_ROOM)
        handler_game.act("You clone $p.", ch, clone, None, merc.TO_CHAR)
        handler_game.wiznet("$N clones $p.", ch, clone, WizFlag.LOAD, WizFlag.SECURE, ch.trust)
        return
    elif mob:
        if not state_checks.IS_NPC(mob):
            ch.send("You can only clone mobiles.\n")
            return
        mob = cast("Npc", mob)  # Npc: the IS_NPC test above returned for a player (see Living.is_npc)
        if (
            (mob.level > 20 and not state_checks.IS_TRUSTED(ch, merc.L4))
            or (mob.level > 10 and not state_checks.IS_TRUSTED(ch, merc.L5))
            or (mob.level > 5 and not state_checks.IS_TRUSTED(ch, merc.L6))
            or (mob.level > 0 and not state_checks.IS_TRUSTED(ch, merc.L7))
            or not state_checks.IS_TRUSTED(ch, merc.L8)
        ):
            ch.send("Your powers are not great enough for such a task.\n")
            return
        clone = object_creator.create_mobile(instance.npc_templates[mob.vnum])
        object_creator.clone_mobile(mob, clone)

        for obj_id in mob.inventory:
            obj = instance.items[obj_id]
            if handler_item.item_check(ch, obj):
                new_obj = object_creator.create_item(instance.item_templates[obj.vnum], 0)
                object_creator.clone_item(obj, new_obj)
                handler_item.recursive_clone(ch, obj, new_obj)
                clone.put(new_obj)
                # Stock: new_obj->wear_loc = obj->wear_loc (a raw copy of the
                # slot, bypassing equip_char's own AC/affect side effects,
                # which clone_mobile already copied onto the new mobile).
                wear_loc = obj.equipped_to
                if wear_loc:
                    clone.equipped[wear_loc] = new_obj.instance_id
        if ch.in_room is not None:
            ch.in_room.put(clone)
        else:
            # Stock char_to_room(clone, ch->in_room) (act_wiz.c 2419) with
            # the NULL room (handler.c 1380-1390): log it, then use the
            # temple if it exists. Only a mob cloning itself gets here: any
            # prefix of character or mobile, then self (get_char_room walks
            # the NULL room for any other name).
            logger.error("Char_to_room: NULL.")  # stock bug(), handler.c 1384
            if merc.ROOM_VNUM_TEMPLE in instance.instances_by_room:
                handler_room.get_room_by_vnum(merc.ROOM_VNUM_TEMPLE).put(clone)
        handler_game.act("$n has created $N.", ch, None, clone, merc.TO_ROOM)
        handler_game.act("You clone $N.", ch, None, clone, merc.TO_CHAR)
        handler_game.wiznet(
            # Stock act_wiz.c 2423: the short description goes
            # into the act format as typed.
            "$N clones %s." % terminal.as_typed(clone.short_descr),
            ch,
            None,
            WizFlag.LOAD,
            WizFlag.SECURE,
            ch.trust,
        )
        return


api.register("clone", do_clone, pos=merc.POS_DEAD, level=merc.L5, log=merc.LOG_ALWAYS, show=1)
