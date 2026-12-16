from __future__ import annotations

import logging

from rom24 import api, fight, game_utils, handler_game, hooks, merc

logger = logging.getLogger(__name__)


def do_slay(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_slay: kill a character in the room outright. Not yourself, and not a player whose
    level is at or above your trust. It stops if fight.is_saved says the victim is saved.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Slay whom?\n")
        return
    victim = ch.get_char_room(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if ch == victim:
        ch.send("Suicide is a mortal sin.\n")
        return
    if not victim.is_npc() and victim.level >= ch.trust:
        ch.send("You failed.\n")
        return
    handler_game.act("You slay $M in cold blood!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n slays you in cold blood!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n slays $N in cold blood!", ch, None, victim, merc.TO_NOTVICT)
    if fight.is_saved(victim, ch):
        return
    hooks.character_died(victim, ch)
    if victim.in_room is not None:
        fight.raw_kill(victim)
    return


def do_sla(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_sla: refuse the short form, so slay must be typed in full."""
    ch = ctx.ch
    ch.send("If you want to SLAY, spell it out.\n")
    return


api.register("slay", do_slay, pos=merc.POS_DEAD, level=merc.L3, log=merc.LOG_ALWAYS, show=1)
api.register("sla", do_sla, pos=merc.POS_DEAD, level=merc.L3, log=merc.LOG_NORMAL, show=0)
