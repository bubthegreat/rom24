from __future__ import annotations

import logging

from rom24 import api, game_utils, merc, state_checks

logger = logging.getLogger(__name__)


def do_rset(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_rset (3976-4041). Stock has no "rset" command
    word: only do_set reaches it, so it is not registered."""
    ch = ctx.ch
    argument = game_utils.smash_tilde(ctx.arg)
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    arg3 = argument

    if not arg1 or not arg2 or not arg3:
        ch.send("Syntax:\n")
        ch.send("  set room <location> <field> <value>\n")
        ch.send("  Field being one of:\n")
        ch.send("    flags sector\n")
        return
    location = game_utils.find_location(ch, arg1)
    if not location:
        ch.send("No such location.\n")
        return
    if (
        not ch.is_room_owner(location)
        and ch.in_room != location
        and location.is_private()
        and not state_checks.IS_TRUSTED(ch, merc.MAX_LEVEL)  # IMPLEMENTOR
    ):
        ch.send("That room is private right now.\n")
        return
    # Snarf the value.
    if not game_utils.is_number(arg3):
        ch.send("Value must be numeric.\n")
        return
    value = game_utils.atoi(arg3)
    # Set something.
    if "flags".startswith(arg2):
        location.room_flags = value
        return
    if "sector".startswith(arg2):
        location.sector_type = value
        return
    # Generate usage message.
    do_rset(api.CommandCtx(ch, ""))


# RT set replaces sset, mset, oset, and rset
def do_set(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_set: send "set mob", "set skill", "set obj" or "set room" to its own command. Any
    other word shows the syntax.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Syntax:\n")
        ch.send("  set mob   <name> <field> <value>\n")
        ch.send("  set obj   <name> <field> <value>\n")
        ch.send("  set room  <room> <field> <value>\n")
        ch.send("  set skill <name> <spell or skill> <value>\n")
        return
    if "character".startswith(arg) or "mobile".startswith(arg):
        ch.do_mset(argument)
        return
    if "spell".startswith(arg) or "skill".startswith(arg):
        ch.do_sset(argument)
        return
    if "object".startswith(arg):
        ch.do_oset(argument)
        return
    if "room".startswith(arg):
        do_rset(api.CommandCtx(ch, argument))
        return
    # echo syntax
    ch.do_set("")


api.register("set", do_set, pos=merc.POS_DEAD, level=merc.L2, log=merc.LOG_ALWAYS, show=1)
