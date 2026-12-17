from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, hooks, merc, update

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_advance(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_advance: set a player to a level (1 to MAX_LEVEL, at most your trust). Lowering
    resets to level 1 and climbs back.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    # Stock act_wiz.c 2635: is_number(arg2) allows a leading sign; 2653
    # reads it with atoi.
    if not arg1 or not arg2 or not game_utils.is_number(arg2):
        ch.send("Syntax: advance <char> <level>.\n")
        return
    victim = ch.get_char_world(arg1)
    if not victim:
        ch.send("That player is not here.\n")
        return
    if victim.is_npc():
        ch.send("Not on NPC's.\n")
        return
    victim = cast("Pc", victim)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    level = game_utils.atoi(arg2)
    if level < 1 or level > merc.MAX_LEVEL:
        ch.send("Level must be 1 to %d.\n" % merc.MAX_LEVEL)
        return
    if level > ch.trust:
        ch.send("Limited to your trust level.\n")
        return

        # Lower level:
        # Reset to level 1.
        # Then raise again.
        #   Currently, an imp can lower another imp.
        #   -- Swiftest

    if level <= victim.level:
        ch.send("Lowering a player's level!\n")
        victim.send("**** OOOOHHHHHHHHHH  NNNNOOOO ****\n")
        temp_prac = victim.practice
        victim.level = 1
        victim.exp = hooks.exp_for_level(victim, 1)
        victim.max_hit = 10
        victim.max_mana = 100
        victim.max_move = 100
        victim.practice = 0
        victim.hit = victim.max_hit
        victim.mana = victim.max_mana
        victim.move = victim.max_move
        update.advance_level(victim, True)
        victim.practice = temp_prac
    else:
        ch.send("Raising a player's level!\n")
        victim.send("**** OOOOHHHHHHHHHH  YYYYEEEESSS ****\n")
    for iLevel in range(victim.level, level):
        victim.level += 1
        update.advance_level(victim, True)
    victim.send("You are now level %d.\n" % victim.level)
    victim.exp = hooks.exp_for_level(victim, max(1, victim.level))
    victim.trust = 0
    # Stock save_char_obj(victim) (2708) always writes, as Pc.save does.
    victim.save(force=True)
    return


api.register("advance", do_advance, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1)
