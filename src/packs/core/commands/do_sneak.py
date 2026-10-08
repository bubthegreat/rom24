import logging


logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import handler_game
from rom24 import merc
from rom24 import interp
from rom24 import game_utils


def do_sneak(ctx):
    ch = ctx.ch
    argument = ctx.arg
    ch.send("You attempt to move silently.\n")
    ch.affect_strip("sneak")

    if ch.is_affected(merc.AFF_SNEAK):
        return

    if game_utils.number_range(1, 100) < ch.get_skill("sneak"):
        if ch.is_pc:
            ch.check_improve("sneak", True, 3)
        af = handler_game.AFFECT_DATA()
        af.where = merc.TO_AFFECTS
        af.type = "sneak"
        af.level = ch.level
        af.duration = ch.level
        af.location = merc.APPLY_NONE
        af.modifier = 0
        af.bitvector = merc.AFF_SNEAK
        ch.affect_add(af)
    else:
        if ch.is_pc:
            ch.check_improve("sneak", False, 3)
    return


api.register("sneak", do_sneak, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
