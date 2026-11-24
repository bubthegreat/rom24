import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import nanny
from rom24 import handler_ch
from rom24 import handler_game
from rom24.miniboa import terminal


def do_auction(ctx):
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.comm.is_set(merc.COMM_NOAUCTION):
            ch.send("Auction channel is now ON.\n")
            ch.comm.rem_bit(merc.COMM_NOAUCTION)
        else:
            ch.send("Auction channel is now OFF.\n")
            ch.comm.set_bit(merc.COMM_NOAUCTION)
    else:  # auction message sent, turn auction on if it is off */
        if ch.comm.is_set(merc.COMM_QUIET):
            ch.send("You must turn off quiet mode first.\n")
            return
        if ch.comm.is_set(merc.COMM_NOCHANNELS):
            ch.send("The gods have revoked your channel priviliges.\n")
            return

        ch.comm.rem_bit(merc.COMM_NOAUCTION)
        ch.send("You auction '%s'\n" % terminal.as_typed(argument))
        for d in merc.descriptor_list:
            victim = handler_ch.CH(d)
            if (
                d.is_connected(nanny.con_playing)
                and d.character != ch
                and not victim.comm.is_set(merc.COMM_NOAUCTION)  # ty: ignore[missing-union-attribute] victim is read only for a playing descriptor (is_connected(con_playing) comes first), which holds its character; handler_ch.CH gives None or a nanny CharDummy only before then
                and not victim.comm.is_set(merc.COMM_QUIET)  # ty: ignore[missing-union-attribute] victim is read only for a playing descriptor (is_connected(con_playing) comes first), which holds its character; handler_ch.CH gives None or a nanny CharDummy only before then
            ):
                handler_game.act(
                    "$n auctions '$t'",
                    ch,
                    argument,
                    d.character,
                    merc.TO_VICT,
                    merc.POS_DEAD,
                )

api.register("auction", do_auction, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
