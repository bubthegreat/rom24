from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, hooks, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_rescue(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_rescue: step in front of an ally so the ally's attacker fights the rescuer instead.
    Costs lag. A player cannot rescue a mob. A failed skill roll does nothing."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Rescue whom?\n")
        return
    victim = ch.get_char_room(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim == ch:
        ch.send("What about fleeing instead?\n")
        return
    if not ch.is_npc() and victim.is_npc():
        ch.send("Doesn't need your help!\n")
        return
    if ch.fighting == victim:
        ch.send("Too late.\n")
        return
    fch = victim.fighting
    if not fch:
        ch.send("That person is not fighting right now.\n")
        return
    if state_checks.IS_NPC(fch) and not hooks.may_join_fight(ch, fch, victim):
        ch.send("Kill stealing is not permitted.\n")
        return
    if hooks.refused(ch, "rescue", victim):
        return
    state_checks.WAIT_STATE(ch, const.skill_table["rescue"].beats, "rescue")
    if game_utils.number_percent() > hooks.skill_chance(ch, victim, "rescue", ch.get_skill("rescue")):
        ch.send("You fail the rescue.\n")
        if ch.is_pc:
            cast("Pc", ch).check_improve("rescue", False, 1)  # Pc: is_pc above (see Living.is_npc)
        return
    handler_game.act("You rescue $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n rescues you!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n rescues $N!", ch, None, victim, merc.TO_NOTVICT)
    if ch.is_pc:
        cast("Pc", ch).check_improve("rescue", True, 1)  # Pc: is_pc above (see Living.is_npc)

    fight.stop_fighting(fch, False)
    fight.stop_fighting(victim, False)

    fight.check_killer(ch, fch)
    fight.set_fighting(ch, fch)
    fight.set_fighting(fch, ch)
    return


api.register("rescue", do_rescue, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=0)
