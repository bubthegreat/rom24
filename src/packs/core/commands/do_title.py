import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import api


def do_title(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return
    if not argument:
        ch.send("Change your title to what?\n")
        return
    # Stock act_info.c 2402-2406: cut at 45 characters and smash_tilde; the
    # text is not stripped.
    if len(argument) > 45:
        argument = argument[:45]
    argument = game_utils.smash_tilde(argument)
    game_utils.set_title(ch, argument)
    ch.send("Ok.\n")


api.register("title", do_title, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
