from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, merc
from rom24.flags import PlrFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_freeze(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_freeze: toggle the freeze flag on a player. It cannot hit a mob or an equal or
    higher trust."""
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
    if victim.act & PlrFlag.FREEZE:
        victim.act &= ~PlrFlag.FREEZE
        victim.send("You can play again.\n")
        ch.send("FREEZE removed.\n")
        handler_game.wiznet(
            "$N thaws %s." % victim.name,
            ch,
            None,
            WizFlag.PENALTIES,
            WizFlag.SECURE,
            0,
        )
    else:
        victim.act |= PlrFlag.FREEZE
        victim.send("You can't do ANYthing!\n")
        ch.send("FREEZE set.\n")
        handler_game.wiznet(
            "$N puts %s in the deep freeze." % victim.name,
            ch,
            None,
            WizFlag.PENALTIES,
            WizFlag.SECURE,
            0,
        )

    cast("Pc", victim).save(force=True)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    return


api.register("freeze", do_freeze, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
