from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, merc, update
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_eat(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_eat: eat a food or pill you carry. Raises fullness and hunger, and may poison
    you. Immortals may eat anything.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Eat what?\n")
        return
    obj = ch.get_item_carry(arg, ch)
    if not obj:
        ch.send("You do not have that item.\n")
        return
    if not ch.is_immortal():
        if obj.item_type != merc.ITEM_FOOD and obj.item_type != merc.ITEM_PILL:
            ch.send("That's not edible.\n")
            return
        if (
            not ch.is_npc() and cast("Pc", ch).condition[merc.COND_FULL] > 40
        ):  # Pc: not is_npc() on the line (see Living.is_npc)
            ch.send("You are too full to eat more.\n")
            return
    handler_game.act("$n eats $p.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("You eat $p.", ch, obj, None, merc.TO_CHAR)
    if obj.item_type == merc.ITEM_FOOD:
        if not ch.is_npc():
            condition = cast("Pc", ch).condition[
                merc.COND_HUNGER
            ]  # Pc: the not is_npc() test above (see Living.is_npc)
            update.gain_condition(
                ch, merc.COND_FULL, cast("int", obj.value[0])
            )  # food (item type tested above): value[0] is its fullness, a number
            update.gain_condition(
                ch, merc.COND_HUNGER, cast("int", obj.value[1])
            )  # food (item type tested above): value[1] is its hunger value, a number
            if (
                condition == 0 and cast("Pc", ch).condition[merc.COND_HUNGER] > 0
            ):  # Pc: the not is_npc() test above (see Living.is_npc)
                ch.send("You are no longer hungry.\n")
            elif cast("Pc", ch).condition[merc.COND_FULL] > 40:  # Pc: the not is_npc() test above (see Living.is_npc)
                ch.send("You are full.\n")
        if obj.value[3] != 0:
            # The food was poisoned!
            af = handler_game.AFFECT_DATA()
            handler_game.act(
                "$n chokes and gags.", ch, None, None, merc.TO_ROOM
            )  # stock act_obj.c 1316 passes 0, 0 (NULL)
            ch.send("You choke and gag.\n")
            af.where = merc.TO_AFFECTS
            af.type = "poison"
            af.level = game_utils.number_fuzzy(
                cast("int", obj.value[0])
            )  # food (item type tested above): value[0] is a number
            af.duration = 2 * cast("int", obj.value[0])  # food (item type tested above): value[0] is a number
            af.location = merc.APPLY_NONE
            af.modifier = 0
            af.bitvector = AffectFlag.POISON
            ch.affect_join(af)
    elif obj.item_type == merc.ITEM_PILL:
        handler_magic.obj_cast_spell(
            cast("str", obj.value[1]), cast("int", obj.value[0]), ch, ch, None
        )  # a pill (item type tested above): value[1] is a spell name ("" for none), value[0] its level, a number
        handler_magic.obj_cast_spell(
            cast("str", obj.value[2]), cast("int", obj.value[0]), ch, ch, None
        )  # a pill (item type tested above): value[2] is a spell name ("" for none), value[0] its level, a number
        handler_magic.obj_cast_spell(
            cast("str", obj.value[3]), cast("int", obj.value[0]), ch, ch, None
        )  # a pill (item type tested above): value[3] is a spell name ("" for none), value[0] its level, a number
    obj.extract()
    return


api.register("eat", do_eat, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
