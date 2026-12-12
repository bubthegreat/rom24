from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24.flags import ImmFlag, PlrFlag


def do_nosummon(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        if ch.imm_flags & ImmFlag.SUMMON:
            ch.send("You are no longer immune to summon.\n")
            ch.imm_flags &= ~ImmFlag.SUMMON
        else:
            ch.send("You are now immune to summoning.\n")
            ch.imm_flags |= ImmFlag.SUMMON
    else:
        if ch.act & PlrFlag.NOSUMMON:
            ch.send("You are no longer immune to summon.\n")
            ch.act &= ~PlrFlag.NOSUMMON
        else:
            ch.send("You are now immune to summoning.\n")
            ch.act |= PlrFlag.NOSUMMON


api.register("nosummon", do_nosummon, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
