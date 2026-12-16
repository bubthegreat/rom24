from __future__ import annotations

import logging

from rom24 import api, game_utils, instance, merc

logger = logging.getLogger(__name__)


def do_mfind(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_mfind: list every mob template whose name matches the words, with vnum and short
    description.
    """
    ch = ctx.ch
    argument = ctx.arg
    _, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Find whom?\n")
        return
    fAll = False  # !str_cmp( arg, "all" )
    found = False
    # Yeah, so iterating over all vnum's takes 10,000 loops.
    # Get_mob_index is fast, and I don't feel like threading another link.
    # Do you?
    # -- Furey
    # Stock walks the vnums upward from 0 and matches the whole argument
    # (is_name(argument, ...)), not just its first word.
    for vnum in sorted(instance.npc_templates):
        pMobIndex = instance.npc_templates[vnum]
        if fAll or game_utils.is_name(argument, pMobIndex.name):
            found = True
            ch.send("[[%5d]] %s\n" % (pMobIndex.vnum, pMobIndex.short_descr))
    if not found:
        ch.send("No mobiles by that name.\n")
    return


api.register("mfind", do_mfind, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_NORMAL, show=1)
