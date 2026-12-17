from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, merc
from rom24.flags import PlrFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_deny(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_deny: set the deny flag on a player of lower trust, then save and quit them. Not
    on mobs.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Deny whom?\n")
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
    victim.act |= PlrFlag.DENY
    victim.send("You are denied access!\n")
    handler_game.wiznet(
        "$N denies access to %s" % victim.name,
        ch,
        None,
        WizFlag.PENALTIES,
        WizFlag.SECURE,
        0,
    )
    ch.send("OK.\n")
    cast("Pc", victim).save(
        logout=True, force=True
    )  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    fight.stop_fighting(victim, True)
    victim.do_quit("")
    return


api.register("deny", do_deny, pos=merc.POS_DEAD, level=merc.L1, log=merc.LOG_ALWAYS, show=1)
