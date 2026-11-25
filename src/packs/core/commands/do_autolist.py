from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api


# RT this following section holds all the auto commands from ROM, as well as replacements for config
def do_autolist(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # lists most player flags */
    if ch.is_npc():
        return
    ch.send("   action     status\n")
    ch.send("---------------------\n")
    ch.send("autoassist     ")
    if ch.act.is_set(merc.PLR_AUTOASSIST):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autoexit       ")
    if ch.act.is_set(merc.PLR_AUTOEXIT):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autogold       ")
    if ch.act.is_set(merc.PLR_AUTOGOLD):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autoloot       ")
    if ch.act.is_set(merc.PLR_AUTOLOOT):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autosac        ")
    if ch.act.is_set(merc.PLR_AUTOSAC):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autosplit      ")
    if ch.act.is_set(merc.PLR_AUTOSPLIT):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("compact mode   ")
    if ch.comm.is_set(merc.COMM_COMPACT):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("prompt         ")
    if ch.comm.is_set(merc.COMM_PROMPT):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("combine items  ")
    if ch.comm.is_set(merc.COMM_COMBINE):
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    if not ch.act.is_set(merc.PLR_CANLOOT):
        ch.send("Your corpse is safe from thieves.\n")
    else:
        ch.send("Your corpse may be looted.\n")
    if ch.act.is_set(merc.PLR_NOSUMMON):
        ch.send("You cannot be summoned.\n")
    else:
        ch.send("You can be summoned.\n")
    if ch.act.is_set(merc.PLR_NOFOLLOW):
        ch.send("You do not welcome followers.\n")
    else:
        ch.send("You accept followers.\n")

api.register("autolist", do_autolist, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
