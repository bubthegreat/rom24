from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.flags import CommFlag, PlrFlag

logger = logging.getLogger(__name__)


# RT this following section holds all the auto commands from ROM, as well as replacements for config
def do_autolist(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_autolist: show ON or OFF for each auto setting, compact, prompt and combine, and
    whether your corpse may be looted. Players only.
    """
    ch = ctx.ch
    # lists most player flags */
    if ch.is_npc():
        return
    ch.send("   action     status\n")
    ch.send("---------------------\n")
    ch.send("autoassist     ")
    if ch.act & PlrFlag.AUTOASSIST:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autoexit       ")
    if ch.act & PlrFlag.AUTOEXIT:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autogold       ")
    if ch.act & PlrFlag.AUTOGOLD:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autoloot       ")
    if ch.act & PlrFlag.AUTOLOOT:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autosac        ")
    if ch.act & PlrFlag.AUTOSAC:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("autosplit      ")
    if ch.act & PlrFlag.AUTOSPLIT:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("compact mode   ")
    if ch.comm & CommFlag.COMPACT:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("prompt         ")
    if ch.comm & CommFlag.PROMPT:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")

    ch.send("combine items  ")
    if ch.comm & CommFlag.COMBINE:
        ch.send("ON\n")
    else:
        ch.send("OFF\n")
    if not ch.act & PlrFlag.CAN_LOOT:
        ch.send("Your corpse is safe from thieves.\n")
    else:
        ch.send("Your corpse may be looted.\n")
    if ch.act & PlrFlag.NOSUMMON:
        ch.send("You cannot be summoned.\n")
    else:
        ch.send("You can be summoned.\n")
    if ch.act & PlrFlag.NOFOLLOW:
        ch.send("You do not welcome followers.\n")
    else:
        ch.send("You accept followers.\n")


api.register("autolist", do_autolist, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
