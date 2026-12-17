from __future__ import annotations

import logging

from rom24 import api, fight, game_utils, handler_game, hooks, merc, state_checks
from rom24.flags import AffectFlag

logger = logging.getLogger(__name__)


def do_kill(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_kill (also 'hit'): start a fight with a character in the room.
    Refuses safe victims and kill stealing. Costs one violence pulse of lag."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Kill whom?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if hooks.refused(ch, "kill", victim):
        return
    # Allow player killing
    # if not IS_NPC(victim) and not IS_SET(victim.act, PLR_KILLER) and not IS_SET(victim.act, PLR_THIEF):
    #     ch.send("You must MURDER a player.\n")
    #     return

    if victim == ch:
        ch.send("You hit yourself.  Ouch!\n")
        fight.multi_hit(ch, ch, merc.TYPE_UNDEFINED)
        return
    if fight.is_safe(ch, victim):
        return
    if not hooks.may_join_fight(ch, victim, victim.fighting):
        ch.send("Kill stealing is not permitted.\n")
        return
    if ch.is_affected(AffectFlag.CHARM) and ch.master == victim.instance_id:
        handler_game.act("$N is your beloved master.", ch, None, victim, merc.TO_CHAR)
        return
    if ch.position == merc.POS_FIGHTING:
        ch.send("You do the best you can!\n")
        return

    state_checks.WAIT_STATE(ch, 1 * merc.PULSE_VIOLENCE, "kill")
    fight.check_killer(ch, victim)
    fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)
    return


api.register("hit", do_kill, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=0)
api.register("kill", do_kill, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1)
