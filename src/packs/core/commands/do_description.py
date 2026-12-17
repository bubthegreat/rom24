from __future__ import annotations

import logging

from rom24 import api, game_utils, merc
from rom24.miniboa import terminal

logger = logging.getLogger(__name__)


def do_description(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_description: show your description. "+text" adds a line, "-" removes the last
    line, other text replaces it.
    """
    ch = ctx.ch
    argument = ctx.arg
    # Stock act_info.c do_description (2412-2486). Stock ends each line
    # with "\n\r"; the port keeps "\n".
    desc = ch.description
    if argument:
        argument = game_utils.smash_tilde(argument)
        if argument[0] == "-":
            if not desc:
                ch.send("No lines left to remove.\n")
                return
            # Stock walks back to the last line end, then to the one before
            # it, and cuts there: the last line goes. With no earlier line
            # end, the whole description is cleared. (A description always
            # ends in a line end, except one set by "string desc".)
            last = desc.rfind("\n")
            cut = desc.rfind("\n", 0, last) if last >= 0 else -1
            if cut >= 0:
                ch.description = desc[: cut + 1]
                ch.send("Your description is:\n")
                ch.send(terminal.as_typed(ch.description))
                return
            ch.description = ""
            ch.send("Description cleared.\n")
            return
        buf = ""
        if argument[0] == "+":
            buf = desc
            argument = argument[1:].lstrip()
        # Stock 2471 measures only the old text, where each line end is two
        # bytes ("\n\r").
        if len(buf) + buf.count("\n") >= 1024:
            ch.send("Description too long.\n")
            return
        ch.description = desc = buf + argument + "\n"

    # Stock 2484: the description is never NULL, so an empty one prints
    # nothing (the "(None)." branch never runs).
    # Stock 2483-2484 (and 2449-2450 above): the description as typed.
    ch.send("Your description is:\n")
    ch.send(terminal.as_typed(desc))
    return


api.register("description", do_description, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
