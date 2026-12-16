from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import ImmFlag, PlrFlag

logger = logging.getLogger(__name__)


def do_nosummon(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_nosummon: toggle immunity to summoning (a mob's immunity flag, or a player's setting)."""
    ch = ctx.ch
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
