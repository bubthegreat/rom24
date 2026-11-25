import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import miniboa
import rom24.miniboa.colors
from rom24 import api


def usage(ch):
    ch.send("Usage: term [[ttype]] [[cols N]] [[rows N]]\n")
    ch.send(
        "       valid ttypes are %s.\n\n" % ", ".join(miniboa.colors.TERMINAL_TYPES)
    )


def do_term(ctx):
    ch = ctx.ch
    argument = ctx.arg
    # A character with no connection (a mob ordered or forced to type
    # `term`) has no terminal. A stock command that needs ch->desc
    # returns at once when it is NULL (do_switch, act_wiz.c 2193-2194;
    # do_return, act_wiz.c 2253-2254).
    if ch.desc is None:
        return
    if not argument:
        ch.send(
            "Terminal Type is %s (%d columns, %d rows)\n"
            % (ch.desc.terminal_type, ch.desc.columns, ch.desc.rows)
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
                    ch.desc.rows = game_utils.to_integer(a)
                    expect_rows = False
                    changed = True
                elif expect_cols:
                    ch.desc.columns = game_utils.to_integer(a)
                    expect_cols = False
                    changed = True
                else:
                    ch.send("Invalid argument: %s\n\n" % a)
                    usage(ch)
                    return
            elif not got_type and a.lower() in miniboa.colors.TERMINAL_TYPES:
                ch.desc.terminal_type = a.lower()
                got_type = True
                changed = True
            else:
                ch.send("Invalid argument: %s\n\n" % a)
                usage(ch)
                return
        if changed:
            ch.send(
                "Terminal Type set to %s (%d columns, %d rows)\n"
                % (ch.desc.terminal_type, ch.desc.columns, ch.desc.rows)
            )


api.register("term", do_term, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
