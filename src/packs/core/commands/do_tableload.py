from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import interp
from rom24 import merc
from rom24.database.read import read_tables


def do_tableload(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        ch.send("Reloading all tables.")
        read_tables.read_tables(ch)


api.register("tableload", do_tableload, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1)
