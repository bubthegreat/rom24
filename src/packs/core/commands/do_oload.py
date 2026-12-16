from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, instance, merc, object_creator
from rom24.flags import WearFlag, WizFlag

logger = logging.getLogger(__name__)


def do_oload(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_oload: make an object from its vnum, at an optional level up to the caller's trust.
    It goes to the caller's inventory if it can be taken, else to the room."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    # Stock is_number allows a sign, and atoi reads it (act_wiz.c 2503-2526).
    if not arg1 or not game_utils.is_number(arg1):
        ch.send("Syntax: load obj <vnum> <level>.\n")
        return
    level = ch.trust  # default

    if arg2:  # load with a level
        if not game_utils.is_number(arg2):
            ch.send("Syntax: oload <vnum> <level>.\n")
            return
        level = game_utils.atoi(arg2)
        if level < 0 or level > ch.trust:
            ch.send("Level must be be between 0 and your level.\n")
            return
    vnum = game_utils.atoi(arg1)
    if vnum not in instance.item_templates:
        ch.send("No object has that vnum.\n")
        return
    item = object_creator.create_item(instance.item_templates[vnum], level)
    if item.wear_flags & WearFlag.TAKE:
        ch.put(item)
    else:
        ch.in_room.put(item)  # ty: ignore[missing-union-attribute] a loader in no room raises AttributeError here, as before: stock do_oload (act_wiz.c 2536) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
    handler_game.act("$n has created $p!", ch, item, None, merc.TO_ROOM)
    handler_game.wiznet(
        "$N loads $p.", ch, item, WizFlag.LOAD, WizFlag.SECURE, ch.trust
    )
    ch.send("Ok.\n")
    return


api.register("oload", do_oload, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
