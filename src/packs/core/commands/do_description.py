import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import game_utils


def do_description(ctx):
    ch = ctx.ch
    argument = ctx.arg
    # Stock act_info.c do_description (2412-2486). Stock ends each line
    # with "\n\r"; the port keeps "\n". Stock text always ends in a line
    # end; a mob's JSON area text has lost its last one, so put it back.
    desc = ch.description
    if desc and not desc.endswith("\n"):
        desc += "\n"
    if argument:
        argument = game_utils.smash_tilde(argument)
        if argument[0] == "-":
            if not desc:
                ch.send("No lines left to remove.\n")
                return
            # Stock walks back past the last line end to the one before it
            # and cuts there: the last line goes. With no earlier line end,
            # the whole description is cleared.
            cut = desc.rfind("\n", 0, len(desc) - 1)
            if cut >= 0:
                ch.description = desc[: cut + 1]
                ch.send("Your description is:\n")
                ch.send(ch.description)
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
    ch.send("Your description is:\n")
    ch.send(desc)
    return

api.register("description", do_description, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
