from __future__ import annotations

import logging

from rom24 import api, instance, merc

logger = logging.getLogger(__name__)


def do_areas(ctx: api.CommandCtx) -> None:
    """Stock db.c do_areas: list every area's credits in two columns. Takes no argument."""
    ch = ctx.ch
    argument = ctx.arg
    if argument:
        ch.send("No argument is used with this command.\n")
        return
    # Stock db.c do_areas 2739-2752: the first half of the list on the
    # left, the second half on the right, one pair a line.
    areas = list(instance.areas.values())
    half = (len(areas) + 1) // 2
    for i in range(half):
        right = areas[i + half].credits if i + half < len(areas) else ""
        ch.send("%-39s%-39s\n" % (areas[i].credits, right))


api.register("areas", do_areas, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
