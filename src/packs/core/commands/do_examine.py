from __future__ import annotations

import logging

from rom24 import api, game_utils, merc

logger = logging.getLogger(__name__)


def do_examine(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_examine: look at something, then add detail: a jukebox's song list, a coin
    pile's count, or a container's contents.
    """
    ch = ctx.ch
    argument = ctx.arg
    _rest, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Examine what?\n")
        return
    ch.do_look(arg)
    buf = ""
    obj = ch.get_item_here(arg)
    if obj:
        if obj.item_type == merc.ITEM_JUKEBOX:
            ch.do_play("list")
        elif obj.item_type == merc.ITEM_MONEY:
            if obj.value[0] == 0:
                if obj.value[1] == 0:
                    buf = "Odd...there's no coins in the pile.\n"
                elif obj.value[1] == 1:
                    buf = "Wow. One gold coin.\n"
                else:
                    buf = "There are %d gold coins in the pile.\n" % obj.value[1]
            elif obj.value[1] == 0:
                if obj.value[0] == 1:
                    buf = "Wow. One silver coin.\n"
                else:
                    buf = "There are %d silver coins in the pile.\n" % obj.value[0]
            else:
                buf = "There are %d gold and %d silver coins in the pile.\n" % (
                    obj.value[1],
                    obj.value[0],
                )
            ch.send(buf)
        elif (
            obj.item_type == merc.ITEM_DRINK_CON
            or obj.item_type == merc.ITEM_CONTAINER
            or obj.item_type == merc.ITEM_CORPSE_NPC
            or obj.item_type == merc.ITEM_CORPSE_PC
        ):
            # Stock act_info.c 1304: "in %s" with the whole argument, quotes
            # and all, not just its first word.
            ch.do_look("in %s" % argument)


api.register("examine", do_examine, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
