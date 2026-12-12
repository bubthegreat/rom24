from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import handler_game
from rom24 import state_checks
from rom24.miniboa import terminal
from rom24.flags import CommFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living


def do_reply(ctx: api.CommandCtx) -> None:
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
        handler_game.act(
            "$N seems to have misplaced $S link...try again later.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        buf = "%s tells you '%s'\n" % (terminal.as_typed(state_checks.PERS(ch, victim)), terminal.as_typed(argument))
        # Stock: buf[0] = UPPER(buf[0]) ("Someone").
        cast("Pc", victim).buffer.add(buf[:1].upper() + buf[1:])  # Pc: the not is_npc() test above (see Living.is_npc)
        return
    if not ch.is_immortal() and not state_checks.IS_AWAKE(victim):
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
        handler_game.act(
            "$E is AFK, but your tell will go through when $E returns.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
            merc.POS_DEAD,
        )
        buf = "%s tells you '%s'\n" % (terminal.as_typed(state_checks.PERS(ch, victim)), terminal.as_typed(argument))
        # Stock: buf[0] = UPPER(buf[0]) ("Someone").
        cast("Pc", victim).buffer.add(buf[:1].upper() + buf[1:])  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        return
    handler_game.act(
        "You tell $N '$t'", ch, argument, victim, merc.TO_CHAR, merc.POS_DEAD
    )
    handler_game.act(
        "$n tells you '$t'", ch, argument, victim, merc.TO_VICT, merc.POS_DEAD
    )
    victim.reply = ch
    return


api.register("reply", do_reply, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
