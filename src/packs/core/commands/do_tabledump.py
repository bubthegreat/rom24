from __future__ import annotations

import logging

from rom24 import api, merc
from rom24.database.write import write_tables

logger = logging.getLogger(__name__)


def do_tabledump(ctx: api.CommandCtx) -> None:
    """Port-only: with no argument, write every table out to files."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Dumping all tables.\n")
        write_tables.write_tables(ch)


api.register("tabledump", do_tabledump, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1)
