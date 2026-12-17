from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, merc, state_checks

if TYPE_CHECKING:
    from rom24.const import skill_type
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_sset(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_sset: set one skill or spell, or all of them, of a player to a value from 0 to 100.
    Not on mobs."""
    ch = ctx.ch
    argument = ctx.arg
    """Set a skill to a specific level.

    Example:

        <26hp 128m 454mv> sset bub dagger 100
        Skill set.

        <26hp 128m 454mv> skill

        Level  1: mace                 1%      trip                 1%
                backstab             1%      wands                1%
                dodge                1%      peek                 1%
                recall              50%      dagger             100%
                sword                1%      scrolls              1%
                staves               1%      hide                 1%
        Level  5: steal                1%
        Level 12: second attack        1%      disarm               1%
        Level  7: pick lock            1%
        Level  4: sneak                1%

        <26hp 128m 454mv>
    """
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    argument, arg3 = game_utils.read_word(argument)

    if not arg1 or not arg2 or not arg3:
        ch.send("Syntax:\n")
        ch.send("  set skill <name> <spell or skill> <value>\n")
        ch.send("  set skill <name> all <value>\n")
        ch.send("   (use the name of the skill, not the number)\n")
        return
    victim = ch.get_char_world(arg1)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("Not on NPC's.\n")
        return
    fAll = arg2 == "all"
    sn = state_checks.prefix_lookup(const.skill_table, arg2)
    if not fAll and not sn:
        ch.send("No such skill or spell.\n")
        return

    # Snarf the value.
    # Stock is_number allows a sign, and atoi reads it (act_wiz.c 3294-3300).
    if not game_utils.is_number(arg3):
        ch.send("Value must be numeric.\n")
        return
    value = game_utils.atoi(arg3)
    if value < 0 or value > 100:
        ch.send("Value range is 0 to 100.\n")
        return

    if fAll:
        for sn in const.skill_table.keys():
            cast("Pc", victim).learned[sn] = value  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    else:
        cast("Pc", victim).learned[cast("skill_type", sn).name] = (
            value  # Pc: the is_npc() test above returned for a mob (see Living.is_npc); skill_type: the `not fAll and not sn` test above returned on a None sn
        )
    # Stock returns with no message.


api.register("sset", do_sset, pos=merc.POS_DEAD, level=merc.L2, log=merc.LOG_ALWAYS, show=1)
