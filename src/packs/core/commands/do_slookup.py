from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import const
from rom24 import interp
from rom24 import game_utils
from rom24 import state_checks


def do_slookup(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Lookup which skill or spell?\n")
        return
    # Stock prints each skill's sn: its index in skill_table (const.c order).
    if arg == "all":
        for sn, skill in enumerate(const.skill_table.values()):
            ch.send(
                "Sn: %3d  Slot: %3d  Skill/spell: '%s'\n"
                % (sn, skill.slot, skill.name)
            )
    else:
        skill = state_checks.prefix_lookup(const.skill_table, arg)
        if not skill:
            ch.send("No such skill or spell.\n")
            return
        sn = list(const.skill_table.values()).index(skill)
        ch.send(
            "Sn: %3d  Slot: %3d  Skill/spell: '%s'\n"
            % (sn, skill.slot, skill.name)
        )


api.register("slookup", do_slookup, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
