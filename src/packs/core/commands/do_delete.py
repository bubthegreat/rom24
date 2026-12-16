from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, fight, handler_game, handler_pc, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_delete(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_delete: delete your character. The first use asks to confirm; a second use with
    no text quits and removes the pfile; any text cancels.
    """
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return
    ch = cast("Pc", ch)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)

    if ch.confirm_delete:
        if argument:
            ch.send("Delete status removed.\n")
            ch.confirm_delete = False
            return
        else:
            # Stock act_comm.c do_delete: do_quit saves the pfile, then
            # unlink(PLAYER_DIR + capitalize(name)) removes it. The port's
            # pfile is a folder (handler_pc.retire_pfile). Stock ignores a
            # failed unlink, so a missing file is no error here either.
            name = ch.name
            handler_game.wiznet("$N turns $Mself into line noise.", ch, None, 0, 0, 0)
            fight.stop_fighting(ch, True)
            ch.do_quit("")
            # Defense in depth (not stock): pfile_dir raises ValueError if
            # the resolved path would land outside PLAYER_DIR. The quit (and
            # its pfile save) has already happened, as in stock; just skip
            # the removal rather than delete outside PLAYER_DIR.
            try:
                handler_pc.retire_pfile(name)
            except ValueError:
                logger.error(
                    "do_delete: refusing to remove pfile for %r: path escapes PLAYER_DIR",
                    name,
                )
            return
    if argument:
        ch.send("Just type delete. No argument.\n")
        return

    ch.send("Type delete again to confirm this command.\n")
    ch.send("WARNING: this command is irreversible.\n")
    ch.send("Typing delete with an argument will undo delete status.\n")
    ch.confirm_delete = True
    handler_game.wiznet("$N is contemplating deletion.", ch, None, 0, 0, ch.trust)


def do_delet(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_delet: refuse the short form, so delete must be typed in full."""
    ch = ctx.ch
    ch.send("You must type the full command to delete yourself.\n")


api.register("delete", do_delete, pos=merc.POS_STANDING, level=0, log=merc.LOG_ALWAYS, show=1)
api.register("delet", do_delet, pos=merc.POS_DEAD, level=0, log=merc.LOG_ALWAYS, show=0)
