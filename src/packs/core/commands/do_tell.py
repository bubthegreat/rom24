from __future__ import annotations

import logging

from rom24 import api, channels, game_utils, handler_game, hooks, merc, state_checks
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def do_tell(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_tell: send a private message to a player anywhere or a mob in the room. If the
    target has no link the tell is kept. Refused when you have notell, quiet or deaf.
    """
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm & CommFlag.NOTELL or ch.comm & CommFlag.DEAF:
        ch.send("Your message didn't get through.\n")
        return
    if ch.comm & CommFlag.QUIET:
        ch.send("You must turn off quiet mode first.\n")
        return
    if ch.comm & CommFlag.DEAF:
        ch.send("You must turn off deaf mode first.\n")
        return
    argument, arg = game_utils.read_word(argument)

    if not arg or not argument:
        ch.send("Tell whom what?\n")
        return
        # Can tell to PC's anywhere, but NPC's only in same room.
        # -- Furey
    victim = ch.get_char_world(arg)
    argument = argument.strip()
    if not victim or (victim.is_npc() and victim.in_room != ch.in_room):
        ch.send("They aren't here.\n")
        return
    if victim.desc is None and not victim.is_npc():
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

    if (
        not (ch.is_immortal() and ch.level > merc.LEVEL_IMMORTAL) and not state_checks.IS_AWAKE(victim)
    ) or not hooks.hears(ch, victim, "tell"):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)  # stock act_comm.c 865 passes 0 (NULL)
        return

    if (
        victim.comm & CommFlag.QUIET
        or victim.comm & CommFlag.DEAF
    ) and not state_checks.IS_IMMORTAL(ch):
        handler_game.act("$E is not receiving tells.", ch, None, victim, merc.TO_CHAR)  # stock act_comm.c 872 passes 0 (NULL)
        return

    if victim.comm & CommFlag.AFK:
        if victim.is_npc():
            handler_game.act(
                "$E is AFK, and not receiving tells.", ch, None, victim, merc.TO_CHAR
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
        )
        return
    channels.tell(ch, victim, argument, "tell")


api.register("tell", do_tell, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
