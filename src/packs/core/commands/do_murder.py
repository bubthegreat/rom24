from __future__ import annotations

import logging

from rom24 import api, fight, game_utils, handler_game, hooks, merc, state_checks
from rom24.flags import ActFlag, AffectFlag

logger = logging.getLogger(__name__)


def do_murder(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_murder: start a fight with a character in the room, even a player.
    Refuses safe victims, kill stealing, and a charmed or pet attacker. Costs one violence pulse of lag."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Murder whom?\n")
        return

    if ch.is_affected(AffectFlag.CHARM) or (ch.is_npc() and ch.act & ActFlag.PET):
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim == ch:
        ch.send("Suicide is a mortal sin.\n")
        return
    if fight.is_safe(ch, victim):
        return
    if victim.is_npc() and not hooks.may_join_fight(ch, victim, victim.fighting):
        ch.send("Kill stealing is not permitted.\n")
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("$N is your beloved master.", ch, None, victim, merc.TO_CHAR)
        return
    if ch.position == merc.POS_FIGHTING:
        ch.send("You do the best you can!\n")
        return

    state_checks.WAIT_STATE(ch, 1 * merc.PULSE_VIOLENCE, "murder")
    if ch.is_npc():
        buf = "Help! I am being attacked by %s!" % ch.short_descr
    else:
        buf = "Help!  I am being attacked by %s!" % ch.name
    victim.do_yell(buf)
    fight.check_killer(ch, victim)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return


def do_murde(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_murde: tell the player to spell out 'murder'."""
    ch = ctx.ch
    ch.send("If you want to MURDER, spell it out.\n")
    return


api.register("murder", do_murder, pos=merc.POS_FIGHTING, level=5, log=merc.LOG_ALWAYS, show=1)
api.register("murde", do_murde, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=0)
