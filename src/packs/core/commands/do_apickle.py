from __future__ import annotations

__author__ = "syn"

from rom24 import api
from rom24 import merc


def do_apickle(ctx: api.CommandCtx) -> None:
    """Port-only, with no stock counterpart. It once pickled the areas and
    wrote the area and social lists into the area folder. The areas are
    JSON now (the old pickler, an empty stub, is deleted), and the lists it
    wrote read settings.PAREA_LIST and merc.area_list, which no longer
    exist (so the command raised). Whether the command stays is an owner
    decision (wave-3 backlog item 1); until then it only says so."""
    ctx.ch.send("Areas are JSON now; there is nothing to pickle.\n")


api.register("apickle", do_apickle, pos=merc.POS_DEAD, level=merc.ML, log=merc.LOG_ALWAYS, show=1)
