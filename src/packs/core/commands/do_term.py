from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import miniboa
import rom24.miniboa.colors
from rom24 import api

if TYPE_CHECKING:
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient


def usage(ch: Living) -> None:
    ch.send("Usage: term [[ttype]] [[cols N]] [[rows N]]\n")
    ch.send(
        "       valid ttypes are %s.\n\n" % ", ".join(miniboa.colors.TERMINAL_TYPES)
    )


def do_term(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # A character with no connection (a mob ordered or forced to type
    # `term`) has no terminal. A stock command that needs ch->desc
    # returns at once when it is NULL (do_switch, act_wiz.c 2191-2192;
    # do_return, act_wiz.c 2253-2254).
    if ch.desc is None:
        return
    if not argument:
        ch.send(
            "Terminal Type is %s (%d columns, %d rows)\n"
            % (cast("TelnetClient", ch.desc).terminal_type, cast("TelnetClient", ch.desc).columns, cast("TelnetClient", ch.desc).rows)  # TelnetClient: the None test above returned, and every desc the game sets is a miniboa TelnetClient (Living.desc's type is the Descriptor protocol)
        )
        return
    else:
        args = argument.split()
        expect_rows = False
        expect_cols = False
        got_type = False
        changed = False
        for a in args:
            if a.lower() == "help":
                usage(ch)
                return
            if a.lower() == "rows":
                expect_rows = True
                continue
            elif a.lower() == "columns" or a.lower() == "cols":
                expect_cols = True
                continue
            elif a.isnumeric():
                if expect_rows:
                    cast("TelnetClient", ch.desc).rows = game_utils.to_integer(a)  # TelnetClient: as above
                    expect_rows = False
                    changed = True
                elif expect_cols:
                    cast("TelnetClient", ch.desc).columns = game_utils.to_integer(a)  # TelnetClient: as above
                    expect_cols = False
                    changed = True
                else:
                    ch.send("Invalid argument: %s\n\n" % a)
                    usage(ch)
                    return
            elif not got_type and a.lower() in miniboa.colors.TERMINAL_TYPES:
                cast("TelnetClient", ch.desc).terminal_type = a.lower()  # TelnetClient: as above
                got_type = True
                changed = True
            else:
                ch.send("Invalid argument: %s\n\n" % a)
                usage(ch)
                return
        if changed:
            ch.send(
                "Terminal Type set to %s (%d columns, %d rows)\n"
                % (cast("TelnetClient", ch.desc).terminal_type, cast("TelnetClient", ch.desc).columns, cast("TelnetClient", ch.desc).rows)  # TelnetClient: as above
            )


api.register("term", do_term, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
