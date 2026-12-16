from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, merc, shop_utils

logger = logging.getLogger(__name__)


def do_value(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_value: ask a shopkeeper in the room what he would pay for an item you carry,
    without selling it.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Value what?\n")
        return
    keeper = shop_utils.find_keeper(ch)
    if not keeper:
        return
    obj = ch.get_item_carry(arg, ch)
    if not obj:
        handler_game.act(
            "$n tells you 'You don't have that item'.", keeper, None, ch, merc.TO_VICT
        )
        ch.reply = keeper
        return
    if not keeper.can_see_item(obj):
        handler_game.act(
            "$n doesn't see what you are offering.", keeper, None, ch, merc.TO_VICT
        )
        return
    if not ch.can_drop_item(obj):
        ch.send("You can't let go of it.\n")
        return
    cost = shop_utils.get_cost(keeper, obj, False)
    if cost <= 0:
        handler_game.act("$n looks uninterested in $p.", keeper, obj, ch, merc.TO_VICT)
        return
    handler_game.act(
        "$n tells you 'I'll give you %d silver and %d gold coins for $p'."
        % (cost - game_utils.c_div(cost, 100) * 100, game_utils.c_div(cost, 100)),
        keeper,
        obj,
        ch,
        merc.TO_VICT,
    )
    ch.reply = keeper
    return


api.register("value", do_value, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
