from __future__ import annotations

import logging

from rom24 import api, comm, game_utils, handler_game, merc

logger = logging.getLogger(__name__)


def do_disconnect(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_disconnect: close a connection by descriptor number or by character name."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        ch.send("Disconnect whom?\n")
        return
    # Stock act_wiz.c 555-559: is_number(arg) allows a leading sign, then
    # atoi(arg).
    if game_utils.is_number(arg):
        desc = game_utils.atoi(arg)
        for d in merc.descriptor_list:
            # Stock compares against d->descriptor, the socket's file
            # descriptor number; TelnetClient exposes that as d.fileno
            # (set from sock.fileno() in init_descriptor) -- the same
            # number do_sockets would show for this connection.
            if d.fileno == desc:
                comm.close_socket(d)
                ch.send("Ok.\n")
                return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.desc is None:
        handler_game.act(
            "$N doesn't have a descriptor.", ch, None, victim, merc.TO_CHAR
        )
        return
    for d in merc.descriptor_list:
        if d == victim.desc:
            comm.close_socket(d)
            ch.send("Ok.\n")
            return
    logger.error("BUG: Do_disconnect: desc not found.")  # stock bug()
    ch.send("Descriptor not found!\n")
    return


api.register("disconnect", do_disconnect, pos=merc.POS_DEAD, level=merc.L3, log=merc.LOG_ALWAYS, show=1)
