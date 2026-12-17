from __future__ import annotations

import logging
from typing import cast

from rom24 import api, const, game_utils, handler_game, hooks, merc

logger = logging.getLogger(__name__)


def do_pour(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_pour: pour a drink container you carry out, or into another container or a
    character's. The target is the rest of the line.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    # Stock act_obj.c do_pour 1016-1056: after the first word, the whole
    # rest of the line is the target ("out", an object, or a character).
    arg2 = argument

    if not arg or not arg2:
        ch.send("Pour what into what?\n")
        return
    out = ch.get_item_carry(arg, ch)
    if not out:
        ch.send("You don't have that item.\n")
        return
    if out.item_type != merc.ITEM_DRINK_CON:
        ch.send("That's not a drink container.\n")
        return
    if arg2.lower() == "out":
        if out.value[1] == 0:
            ch.send("It's already empty.\n")
            return
        out.value[1] = 0
        out.value[3] = 0
        handler_game.act(
            "You invert $p, spilling %s all over the ground."
            % const.liq_table[
                cast("str", out.value[2])
            ].name,  # a drink container (item type tested above): value[2] is its liquid's name
            ch,
            out,
            None,
            merc.TO_CHAR,
        )
        handler_game.act(
            "$n inverts $p, spilling %s all over the ground."
            % const.liq_table[
                cast("str", out.value[2])
            ].name,  # a drink container (item type tested above): value[2] is its liquid's name
            ch,
            out,
            None,
            merc.TO_ROOM,
        )
        return
    into = ch.get_item_here(arg2)
    vch = None
    if not into:
        vch = ch.get_char_room(arg2)

        if vch is None:
            ch.send("Pour into what?\n")
            return
        into = vch.get_eq("held")
        if not into:
            # Stock act_obj.c do_pour 1068-1072: no newline, and return.
            ch.send("They aren't holding anything.")
            return

    if into.item_type != merc.ITEM_DRINK_CON:
        ch.send("You can only pour into other drink containers.\n")
        return
    if into == out:
        ch.send("You cannot change the laws of physics!\n")
        return
    if into.value[1] != 0 and into.value[2] != out.value[2]:
        ch.send("They don't hold the same liquid.\n")
        return
    if out.value[1] == 0:
        handler_game.act("There's nothing in $p to pour.", ch, out, None, merc.TO_CHAR)
        return
    if cast("int", into.value[1]) >= cast(
        "int", into.value[0]
    ):  # a drink container (item type tested above): value[1] is its amount, value[0] its capacity, numbers
        handler_game.act("$p is already filled to the top.", ch, into, None, merc.TO_CHAR)
        return
    if hooks.refused(ch, "give", vch) if vch else hooks.refused(ch, "use", into):
        return
    amount = min(
        cast("int", out.value[1]), cast("int", into.value[0]) - cast("int", into.value[1])
    )  # drink containers (item types tested above): value[1] is the amount, value[0] the capacity, numbers

    into.value[1] += amount  # ty: ignore[unsupported-operator] a drink container (item type tested above): value[1] is its amount, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
    out.value[1] -= amount  # ty: ignore[unsupported-operator] a drink container (item type tested above): value[1] is its amount, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
    into.value[2] = out.value[2]

    if not vch:
        handler_game.act(
            "You pour %s from $p into $P."
            % const.liq_table[
                cast("str", out.value[2])
            ].name,  # a drink container (item type tested above): value[2] is its liquid's name
            ch,
            out,
            into,
            merc.TO_CHAR,
        )
        handler_game.act(
            "$n pours %s from $p into $P."
            % const.liq_table[
                cast("str", out.value[2])
            ].name,  # a drink container (item type tested above): value[2] is its liquid's name
            ch,
            out,
            into,
            merc.TO_ROOM,
        )
    else:
        handler_game.act(
            "You pour some %s for $N."
            % const.liq_table[
                cast("str", out.value[2])
            ].name,  # a drink container (item type tested above): value[2] is its liquid's name
            ch,
            None,
            vch,
            merc.TO_CHAR,
        )
        handler_game.act(
            "$n pours you some %s."
            % const.liq_table[
                cast("str", out.value[2])
            ].name,  # a drink container (item type tested above): value[2] is its liquid's name
            ch,
            None,
            vch,
            merc.TO_VICT,
        )
        handler_game.act(
            "$n pours some %s for $N."
            % const.liq_table[
                cast("str", out.value[2])
            ].name,  # a drink container (item type tested above): value[2] is its liquid's name
            ch,
            None,
            vch,
            merc.TO_NOTVICT,
        )


api.register("pour", do_pour, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
