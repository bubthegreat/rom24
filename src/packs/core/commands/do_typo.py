from __future__ import annotations

import logging

from rom24 import api, game_utils, merc, settings

logger = logging.getLogger(__name__)


def do_typo(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_typo: add the text to the typo log file."""
    ch = ctx.ch
    argument = ctx.arg
    game_utils.append_file(ch, settings.TYPO_FILE, argument)
    ch.send("Typo logged.\n")
    return


api.register("typo", do_typo, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
