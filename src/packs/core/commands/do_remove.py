import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import game_utils
from rom24 import settings


def do_remove(ctx):
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Remove what?\n")
        return
    # Port extra, off by default (wave-4 backlog item 10): "remove all"
    # takes off everything in one command. Stock act_obj.c do_remove
    # (1713-1734) has no "all" keyword; "remove all" just looks for a worn
    # item literally named "all" and fails.
    if settings.REMOVE_ALL and arg == "all":
        for loc, item_id in ch.equipped.items():
            if item_id:
                ch.unequip(loc, True)
        return
    item = ch.get_item_wear(arg)
    if not item:
        ch.send("You do not have that item.\n")  # stock act_obj.c do_remove 1728
        return
    ch.unequip(item.equipped_to, True)
    return


api.register("remove", do_remove, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
