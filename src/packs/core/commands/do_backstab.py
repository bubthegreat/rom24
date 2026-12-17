from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, hooks, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_backstab(ctx: api.CommandCtx) -> None:
    """Stock fight.c do_backstab: open a fight with a backstab on a victim who is not fighting.
    Needs a wielded weapon, and the victim must be at or above a third of its max hit points.
    A hit starts multi_hit with the backstab skill. A miss does 0 damage."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Backstab whom?\n")
        return
    victim = None
    if ch.fighting:
        ch.send("You're facing the wrong end.\n")
        return
    else:
        victim = ch.get_char_room(arg)
        if not victim:
            ch.send("They aren't here.\n")
            return
        if victim == ch:
            ch.send("How can you sneak up on yourself?\n")
            return
        if fight.is_safe(ch, victim):
            return
        if victim.is_npc() and not hooks.may_join_fight(ch, victim, victim.fighting):
            ch.send("Kill stealing is not permitted.\n")
            return
        item = ch.get_eq("main_hand")
        if not item:
            ch.send("You need to wield a weapon to backstab.\n")
            return
        if victim.hit < game_utils.c_div(victim.max_hit, 3):
            handler_game.act(
                "$N is hurt and suspicious ... you can't sneak up.",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            return
        fight.check_killer(ch, victim)
        state_checks.WAIT_STATE(ch, const.skill_table["backstab"].beats, "backstab")
        chance = hooks.skill_chance(ch, victim, "backstab", ch.get_skill("backstab"))
        if game_utils.number_percent() < chance or (chance >= 2 and not state_checks.IS_AWAKE(victim)):
            if ch.is_pc:
                cast("Pc", ch).check_improve("backstab", True, 1)  # Pc: is_pc above (see Living.is_npc)
            fight.multi_hit(ch, victim, "backstab")
        else:
            if ch.is_pc:
                cast("Pc", ch).check_improve("backstab", False, 1)  # Pc: is_pc above (see Living.is_npc)
            fight.damage(ch, victim, 0, "backstab", merc.DAM_NONE, True)
    return


api.register("backstab", do_backstab, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("bs", do_backstab, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=0)
