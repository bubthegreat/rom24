from __future__ import annotations

import logging
from typing import cast

from rom24 import api, game_utils, handler_game, handler_magic, hooks, merc, prog_triggers, state_checks

logger = logging.getLogger(__name__)


def do_quaff(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_quaff: drink a potion you carry, which casts its three spells on you and is used
    up. Needs the potion's level.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Quaff what?\n")
        return
    obj = ch.get_item_carry(arg, ch)
    if not obj:
        ch.send("You do not have that potion.\n")
        return
    if obj.item_type != merc.ITEM_POTION:
        ch.send("You can quaff only potions.\n")
        return
    if ch.level < hooks.level_to_use(obj):
        ch.send("This liquid is too powerful for you to drink.\n")
        return
    if hooks.refused(ch, "quaff", obj):
        return
    handler_game.act("$n quaffs $p.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("You quaff $p.", ch, obj, None, merc.TO_CHAR)
    state_checks.WAIT_STATE(ch, 0, "quaff")  # stock: no wait
    if prog_triggers.fire_object("quaff", obj, ch):
        return

    handler_magic.obj_cast_spell(
        cast("str", obj.value[1]), cast("int", obj.value[0]), ch, ch, None
    )  # a potion (item type tested above): value[1] is a spell name ("" for none), value[0] its level, a number
    handler_magic.obj_cast_spell(
        cast("str", obj.value[2]), cast("int", obj.value[0]), ch, ch, None
    )  # a potion (item type tested above): value[2] is a spell name ("" for none), value[0] its level, a number
    handler_magic.obj_cast_spell(
        cast("str", obj.value[3]), cast("int", obj.value[0]), ch, ch, None
    )  # a potion (item type tested above): value[3] is a spell name ("" for none), value[0] its level, a number

    obj.extract()
    return


api.register("quaff", do_quaff, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
