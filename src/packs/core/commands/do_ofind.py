from __future__ import annotations

import logging

from rom24 import api, game_utils, instance, merc

logger = logging.getLogger(__name__)


def do_ofind(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_ofind: list every object template whose name matches the argument, with its vnum."""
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
