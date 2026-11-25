from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import game_utils
from rom24 import handler_game
from rom24 import state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc


def do_freeze(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Freeze whom?\n")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("Not on NPC's.\n")
        return
    if victim.trust >= ch.trust:
        ch.send("You failed.\n")
        return
    if victim.act.is_set(merc.PLR_FREEZE):
        victim.act.rem_bit(merc.PLR_FREEZE)
        victim.send("You can play again.\n")
        ch.send("FREEZE removed.\n")
        handler_game.wiznet(
            "$N thaws %s." % victim.name,
            ch,
            None,
            merc.WIZ_PENALTIES,
            merc.WIZ_SECURE,
            0,
        )
    else:
        # Stock SET_BIT sets the flag in place; the port's returns a new
        # value, so set the Bit itself.
        victim.act.set_bit(merc.PLR_FREEZE)
        victim.send("You can't do ANYthing!\n")
        ch.send("FREEZE set.\n")
        handler_game.wiznet(
            "$N puts %s in the deep freeze." % victim.name,
            ch,
            None,
            merc.WIZ_PENALTIES,
            merc.WIZ_SECURE,
            0,
        )

    cast("Pc", victim).save(force=True)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    return


api.register("freeze", do_freeze, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
