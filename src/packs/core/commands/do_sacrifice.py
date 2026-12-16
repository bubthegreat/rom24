from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, hooks, instance, merc, prog_triggers
from rom24.flags import PlrFlag, WearFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


def do_sacrifice(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_sacrifice: offer an object from the room to Mota for silver.
    The reward is 3 silver a level (at least 1), capped at the object's cost unless it is a corpse."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg or arg == ch.name.lower():
        handler_game.act(
            "$n offers $mself to Mota, who graciously declines.",
            ch,
            None,
            None,
            merc.TO_ROOM,
        )
        ch.send("Mota appreciates your offer and may accept it later.\n")
        return
    item = ch.get_item_list(arg, ch.in_room.items)  # ty: ignore[missing-union-attribute] a sacrificer in no room raises AttributeError here, as before: stock do_sacrifice (act_obj.c 1762) reads the NULL in_room's contents
    if item is None:
        ch.send("You can't find it.\n")
        return
    if item.item_type == merc.ITEM_CORPSE_PC:
        if item.inventory:
            ch.send("Mota wouldn't like that.\n")
            return
    if not item.wear_flags & WearFlag.TAKE or item.wear_flags & WearFlag.NO_SAC:
        handler_game.act(
            "$p is not an acceptable sacrifice.", ch, item, None, merc.TO_CHAR
        )  # stock act_obj.c 1782 passes 0 (NULL)
        return
    if item.in_room:
        for gch_id in item.in_room.people:
            gch = instance.characters[gch_id]
            if gch.on == item.instance_id:
                handler_game.act(
                    "$N appears to be using $p.", ch, item, gch, merc.TO_CHAR
                )
                return

    if hooks.refused(ch, "sacrifice", item):
        return
    silver = max(1, item.level * 3)
    if item.item_type != merc.ITEM_CORPSE_NPC and item.item_type != merc.ITEM_CORPSE_PC:
        silver = min(silver, item.cost)

    if silver == 1:
        ch.send("Mota gives you one silver coin for your sacrifice.\n")
    else:
        ch.send("Mota gives you %d silver coins for your sacrifice.\n" % silver)
    ch.silver += silver
    if ch.act & PlrFlag.AUTOSPLIT:
        # AUTOSPLIT code
        members = 0
        for gch_id in cast("Room", ch.in_room).people:  # Room: get_item_list above read ch.in_room, which raises AttributeError for None
            gch = instance.characters[gch_id]
            if gch.is_same_group(ch):
                members += 1
        if members > 1 and silver > 1:
            ch.do_split("%d" % silver)
    handler_game.act("$n sacrifices $p to Mota.", ch, item, None, merc.TO_ROOM)
    if prog_triggers.fire_object("sacrifice", item, ch) or item.in_room is None:
        return
    handler_game.wiznet(
        "$N sends up $p as a burnt offering.", ch, item, WizFlag.SACCING, 0, 0
    )
    item.in_room.get(item)  # the prog may have moved ch
    item.extract()
    return


api.register("sacrifice", do_sacrifice, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("junk", do_sacrifice, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=0)
api.register("tap", do_sacrifice, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=0)
