from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, hooks, merc, shop_utils
from rom24.flags import ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_sell(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_sell: sell a carried item to the shopkeeper in the room, who must be willing to buy it."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Sell what?\n")
        return
    keeper = shop_utils.find_keeper(ch)
    if not keeper:
        return
    item = ch.get_item_carry(arg, ch)
    if not item:
        handler_game.act(
            "$n tells you 'You don't have that item'.", keeper, None, ch, merc.TO_VICT
        )
        ch.reply = keeper
        return
    if not ch.can_drop_item(item):
        ch.send("You can't let go of it.\n")
        return
    if hooks.refused(ch, "sell", item):
        return
    if not keeper.can_see_item(item):
        handler_game.act(
            "$n doesn't see what you are offering.", keeper, None, ch, merc.TO_VICT
        )
        return
    cost = shop_utils.get_cost(keeper, item, False)
    if cost <= 0:
        handler_game.act("$n looks uninterested in $p.", keeper, item, ch, merc.TO_VICT)
        return
    if cost > (keeper.silver + 100 * keeper.gold):
        handler_game.act(
            "$n tells you 'I'm afraid I don't have enough wealth to buy $p.",
            keeper,
            item,
            ch,
            merc.TO_VICT,
        )
        return
    handler_game.act("$n sells $p.", ch, item, None, merc.TO_ROOM)
    # haggle
    roll = game_utils.number_percent()
    if not item.extra_flags & ExtraFlag.SELL_EXTRACT and roll < ch.get_skill("haggle"):
        ch.send("You haggle with the shopkeeper.\n")
        cost += game_utils.c_div(game_utils.c_div(item.cost, 2) * roll, 100)
        cost = min(cost, game_utils.c_div(95 * shop_utils.get_cost(keeper, item, True), 100))
        cost = min(cost, (keeper.silver + 100 * keeper.gold))
        if ch.is_pc:
            cast("Pc", ch).check_improve("haggle", True, 4)  # Pc: is_pc above (see Living.is_npc)
    handler_game.act(
        "You sell $p for %d silver and %d gold piece%s."
        % (cost - game_utils.c_div(cost, 100) * 100, game_utils.c_div(cost, 100), ("" if cost == 1 else "s")),
        ch,
        item,
        None,
        merc.TO_CHAR,
    )
    ch.gold += game_utils.c_div(cost, 100)
    ch.silver += cost - game_utils.c_div(cost, 100) * 100

    keeper.deduct_cost(cost)
    if keeper.gold < 0:
        keeper.gold = 0
    if keeper.silver < 0:
        keeper.silver = 0
    if item.item_type == merc.ITEM_TRASH or item.extra_flags & ExtraFlag.SELL_EXTRACT:
        item.extract()
    else:
        ch.get(item)
        if item.timer:
            item.extra_flags |= ExtraFlag.HAD_TIMER
        else:
            item.timer = game_utils.number_range(50, 100)
        shop_utils.obj_to_keeper(item, keeper)
    return


api.register("sell", do_sell, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
