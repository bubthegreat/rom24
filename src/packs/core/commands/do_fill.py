from __future__ import annotations

import logging
from typing import cast

from rom24 import api, const, game_utils, handler_game, hooks, instance, merc

logger = logging.getLogger(__name__)


def do_fill(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_fill: fill a carried drink container from a fountain in the room.
    Fails if the liquids differ or the container is full."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Fill what?\n")
        return
    obj = ch.get_item_carry(arg, ch)
    if not obj:
        ch.send("You do not have that item.\n")
        return
    # Stock act_obj.c do_fill 962-977: no fountain in the room is "There
    # is no fountain here!" (fountain was unset here, an UnboundLocalError).
    fountain = None
    for f_id in ch.in_room.items:  # ty: ignore[missing-union-attribute] a filler in no room raises AttributeError here, as before: stock do_fill (act_obj.c 963) walks the NULL in_room's contents
        f = instance.items[f_id]
        if f.item_type == merc.ITEM_FOUNTAIN:
            fountain = f
            break
    if not fountain:
        ch.send("There is no fountain here!\n")
        return
    if hooks.refused(ch, "use", fountain):
        return
    if obj.item_type != merc.ITEM_DRINK_CON:
        ch.send("You can't fill that.\n")
        return
    if obj.value[1] != 0 and obj.value[2] != fountain.value[2]:
        ch.send("There is already another liquid in it.\n")
        return
    if cast("int", obj.value[1]) >= cast(
        "int", obj.value[0]
    ):  # a drink container (item type tested above): value[1] is its amount, value[0] its capacity, numbers
        ch.send("Your container is full.\n")
        return
    handler_game.act(
        "You fill $p with %s from $P."
        % const.liq_table[
            cast("str", fountain.value[2])
        ].name,  # a fountain (item type tested above): value[2] is its liquid's name
        ch,
        obj,
        fountain,
        merc.TO_CHAR,
    )
    handler_game.act(
        "$n fills $p with %s from $P."
        % const.liq_table[
            cast("str", fountain.value[2])
        ].name,  # a fountain (item type tested above): value[2] is its liquid's name
        ch,
        obj,
        fountain,
        merc.TO_ROOM,
    )
    obj.value[2] = fountain.value[2]
    obj.value[1] = obj.value[0]
    return


api.register("fill", do_fill, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
