from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, handler_ch, handler_game, hooks, merc
from rom24.flags import WizFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient

logger = logging.getLogger(__name__)


def do_quit(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_quit: save and leave the game. Not while fighting or below stunned."""
    ch = ctx.ch
    if ch.is_npc() or hooks.quits(cast("Pc", ch)):  # Pc: is_npc() is tested first (see Living.is_npc)
        return
    if ch.position == merc.POS_FIGHTING:
        ch.send("No way! You are fighting.\n")
        return
    if ch.position < merc.POS_STUNNED:
        ch.send("You're not DEAD yet.\n")
        return
    ch.send("Alas, all good things must come to an end.\n")
    handler_game.act("$n has left the game.", ch, None, None, merc.TO_ROOM)
    logger.info("%s has quit.", ch.name)
    handler_game.wiznet("$N rejoins the real world.", ch, None, WizFlag.LOGINS, 0, ch.trust)
    hooks.logged_out(cast("Pc", ch))  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    # After extract_char the ch is no longer valid!
    cast("Pc", ch).save(logout=True, force=True)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    # save.legacy_save_char_obj(ch)
    id = ch.id
    d = cast(
        "TelnetClient | None", ch.desc
    )  # a character's desc is the TelnetClient it plays on (Descriptor is the part of that client a character reads; comm.page_to_char)
    ch.extract(True)
    if d is not None:
        comm.close_socket(d)

    # toast evil cheating bastards
    # Only a second copy of this character has its id (game_utils.get_pc_id).
    # A connection at the password, authenticator (con_get_timecode) or
    # break-connect prompt holds a nanny.CharDummy, which has no id: the
    # port loads the pfile only after those prompts, so there is no loaded
    # copy there to toast.
    for d in merc.descriptor_list[:]:
        tch = handler_ch.CH(d)
        if tch and getattr(tch, "id", None) == id:
            cast("Living", tch).extract(
                True
            )  # Living: a CharDummy has no id (the getattr above gives None, and a Living's id is an int), so only a Living with this id gets here
            comm.close_socket(d)
    return


def do_qui(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_qui: refuse the short form, so quit must be typed in full."""
    ch = ctx.ch
    ch.send("If you want to QUIT, you have to spell it out.\n")
    return


api.register("quit", do_quit, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
api.register("qui", do_qui, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=0)
