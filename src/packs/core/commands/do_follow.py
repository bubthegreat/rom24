from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_ch, handler_game, hooks, instance, merc
from rom24.flags import AffectFlag, PlrFlag

logger = logging.getLogger(__name__)


def do_follow(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_follow: follow someone in the room, or stop following when the name is yourself.
    A charmed follower cannot change leader.
    """
    ch = ctx.ch
    argument = ctx.arg
    # RT changed to allow unlimited following and follow the NOFOLLOW rules
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Follow whom?\n")
        return
    victim = ch.get_char_room(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master:
        handler_game.act(
            "But you'd rather follow $N!",
            ch,
            None,
            instance.characters[ch.master],
            merc.TO_CHAR,
        )
        return
    if victim == ch:
        if ch.master is None:
            ch.send("You already follow yourself.\n")
            return
        handler_ch.stop_follower(ch)
        return
    if (
        not victim.is_npc()
        and victim.act & PlrFlag.NOFOLLOW
        and not ch.is_immortal()
    ):
        handler_game.act(
            "$N doesn't seem to want any followers.\n", ch, None, victim, merc.TO_CHAR
        )
        return
    if hooks.refused(ch, "follow", victim):
        return
    ch.act &= ~PlrFlag.NOFOLLOW
    if ch.master:
        handler_ch.stop_follower(ch)
    handler_ch.add_follower(ch, victim)
    return


api.register("follow", do_follow, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
