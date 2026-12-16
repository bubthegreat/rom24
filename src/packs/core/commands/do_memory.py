from __future__ import annotations

import logging

from rom24 import api, mem_report, merc

logger = logging.getLogger(__name__)


def do_memory(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    for line in mem_report.memory_lines():
        ch.send(line + "\n")


api.register("memory", do_memory, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
