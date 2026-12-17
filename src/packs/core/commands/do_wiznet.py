from __future__ import annotations

import logging

from rom24 import api, const, merc, state_checks
from rom24.flags import WizFlag

logger = logging.getLogger(__name__)


def do_wiznet(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_wiznet: turn wiznet on or off, show your status or the options you may use ('show'),
    or toggle one wiznet option by name. An option needs the right trust."""
    ch = ctx.ch
    argument = ctx.arg
    if not argument:
        if ch.wiznet & WizFlag.ON:
            ch.send("Signing off of Wiznet.\n")
            ch.wiznet &= ~WizFlag.ON
        else:
            ch.send("Welcome to Wiznet!\n")
            ch.wiznet |= WizFlag.ON
        return

    if "on".startswith(argument.lower()):
        ch.send("Welcome to Wiznet!\n")
        ch.wiznet |= WizFlag.ON
        return
    if "off".startswith(argument.lower()):
        ch.send("Signing off of Wiznet.\n")
        ch.wiznet &= ~WizFlag.ON
        return
    buf = ""
    # show wiznet status
    if "status".startswith(argument.lower()):
        if not ch.wiznet & WizFlag.ON:
            buf += "off "
        for name, flag in const.wiznet_table.items():
            if ch.wiznet & flag.bit:
                buf += name + " "
        # Stock act_wiz.c 90-101: send once, after the whole table.
        ch.send("Wiznet status:\n%s\n" % buf)
        return
    if "show".startswith(argument.lower()):
        # list of all wiznet options
        buf = ""
        for name, flag in const.wiznet_table.items():
            if flag.level <= ch.trust:
                buf += name + " "
        ch.send("Wiznet options available to you are:\n%s\n" % buf)
        return
    flag = state_checks.prefix_lookup(const.wiznet_table, argument)
    if not flag or ch.trust < flag.level:
        ch.send("No such option.\n")
        return
    if ch.wiznet & flag.bit:
        ch.send("You will no longer see %s on wiznet.\n" % flag.name)
        ch.wiznet &= ~flag.bit
        return
    else:
        ch.send("You will now see %s on wiznet.\n" % flag.name)
        ch.wiznet |= flag.bit
        return


api.register("wiznet", do_wiznet, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
