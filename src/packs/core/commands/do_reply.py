from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, channels, handler_game, hooks, merc, state_checks
from rom24.flags import CommFlag

if TYPE_CHECKING:
    from rom24.living import Living

logger = logging.getLogger(__name__)


def do_reply(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_reply: tell the last character who told you. Refused when quiet, deaf, asleep or
    without a link, with the tell kept where stock keeps it.
    """
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.NOTELL:
        ch.send("Your message didn't get through.\n")
        return
    # Stock act_comm.c do_reply (912-916): victim = ch->reply, the last
    # character to tell ch something. The port replied to ch itself.
    victim = ch.reply
    if not victim:
        ch.send("They aren't here.\n")
        return
    victim = cast("Living", victim)  # Living: the test above returned for reply's 0 and None; any other reply is a character (do_tell, do_give, do_buy and the rest store one)
    if not victim.desc and not victim.is_npc():
        if not channels.keep_tell(ch, victim, argument):
            return
        handler_game.act(
            "$N seems to have misplaced $S link...try again later.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        return
    if (not ch.is_immortal() and not state_checks.IS_AWAKE(victim)) or not hooks.hears(ch, victim, "reply"):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)
        return

    if (
        (victim.comm & CommFlag.QUIET or victim.comm & CommFlag.DEAF)
        and not ch.is_immortal()
        and not state_checks.IS_IMMORTAL(victim)
    ):
        handler_game.act(
            "$E is not receiving tells.", ch, None, victim, merc.TO_CHAR, merc.POS_DEAD
        )
        return
    if not state_checks.IS_IMMORTAL(victim) and not ch.is_awake():
        ch.send("In your dreams, or what?\n")
        return
    if victim.comm & CommFlag.AFK:
        if victim.is_npc():
            handler_game.act(
                "$E is AFK, and not receiving tells.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
                merc.POS_DEAD,
            )
            return
        if not channels.keep_tell(ch, victim, argument):
            return
        handler_game.act(
            "$E is AFK, but your tell will go through when $E returns.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
            merc.POS_DEAD,
        )
        return
    channels.tell(ch, victim, argument, "reply", merc.POS_DEAD)


api.register("reply", do_reply, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
