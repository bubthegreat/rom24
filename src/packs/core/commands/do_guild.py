from __future__ import annotations

import logging

from rom24 import api, game_utils, merc, state_checks, tables

logger = logging.getLogger(__name__)


def do_guild(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_guild: put a player in a named clan, or take them out with "none"."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    if not arg1 or not arg2:
        ch.send("Syntax: guild <char> <cln name>\n")
        return

    victim = ch.get_char_world(arg1)
    if not victim:
        ch.send("They aren't playing.\n")
        return

    if "none".startswith(arg2):
        ch.send("They are now clanless.\n")
        victim.send("You are now a member of no clan!\n")
        # Stock victim->clan = 0, clan_table[0] (""). The port stores the
        # clan table key, and its setter ignores a key it does not know,
        # so the number 0 left the old clan in place.
        victim.clan = ""
        return
    clan = state_checks.prefix_lookup(tables.clan_table, arg2)
    if not clan:
        ch.send("No such clan exists.\n")
        return
    if clan.independent:
        ch.send("They are now a %s.\n" % clan.name)
        victim.send("You are now a %s.\n" % clan.name)
    else:
        ch.send("They are now a member of clan %s.\n" % clan.name.capitalize())
        # Stock act_wiz.c 224-225 builds this line and never sends it (a
        # stock bug); the port sends it. Owner decision: wave-4 backlog.
        victim.send("You are now a member of clan %s.\n" % clan.name.capitalize())
    victim.clan = clan.name


api.register("guild", do_guild, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
