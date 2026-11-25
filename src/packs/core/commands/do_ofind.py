from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import instance


def do_ofind(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # Stock keeps `argument` as the whole original text (one_argument's
    # remainder return is discarded); only `arg` (the first word) is used,
    # and only to check for emptiness.
    _, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Find what?\n")
        return

    fAll = False  # !str_cmp( arg, "all" )
    found = False
    nMatch = 0

    # Yeah, so iterating over all vnum's takes 10,000 loops.
    # Get_obj_index is fast, and I don't feel like threading another link.
    # Do you?
    # -- Furey
    # Stock walks vnum 0 upward and prints "[%5d] %s" (act_wiz.c 1844-1855).
    for vnum, objTemplate in sorted(instance.item_templates.items()):
        if fAll or game_utils.is_name(argument, objTemplate.name):
            found = True
            ch.send("[[%5d]] %s\n" % (objTemplate.vnum, objTemplate.short_descr))
    if not found:
        ch.send("No objects by that name.\n")
    return


api.register("ofind", do_ofind, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_NORMAL, show=1)
