import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import nanny
from rom24 import state_checks
from rom24 import handler_game


def do_immtalk(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm.is_set(merc.COMM_NOWIZ):
            ch.send("Immortal channel is now ON\n")
            ch.comm.rem_bit(merc.COMM_NOWIZ)
        else:
            ch.send("Immortal channel is now OFF\n")
            ch.comm.set_bit(merc.COMM_NOWIZ)
        return

    ch.comm.rem_bit(merc.COMM_NOWIZ)
    handler_game.act("$n: $t", ch, argument, None, merc.TO_CHAR, merc.POS_DEAD)
    for d in merc.descriptor_list:
        if (
            d.is_connected(nanny.con_playing)
            and state_checks.IS_IMMORTAL(d.character)
            and not state_checks.IS_SET(d.character.comm, merc.COMM_NOWIZ)  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, never a CharDummy (it lasts only until the password); a None raises AttributeError, as before
        ):
            handler_game.act(
                "$n: $t", ch, argument, d.character, merc.TO_VICT, merc.POS_DEAD
            )


api.register("immtalk", do_immtalk, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
api.register(":", do_immtalk, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=0)
