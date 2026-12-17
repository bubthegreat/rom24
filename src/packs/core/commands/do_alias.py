from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_alias(ctx: api.CommandCtx) -> None:
    """Stock alias.c do_alias: with no word, list your aliases; with a word and text, set that alias; with
    only a word, show it.
    """
    ch = ctx.ch
    # Stock alias.c 111: smash_tilde(argument), arg and substitution alike.
    argument = game_utils.smash_tilde(ctx.arg)
    # Stock 113-116: the aliases are rch's, the original while switched;
    # the messages go to ch.
    if not ch.desc:
        rch = ch
    else:
        rch = ch.desc.original if ch.desc.original else ch
    if rch.is_npc():
        return
    rch = cast("Pc", rch)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)

    # Stock only pulls the first word with one_argument(); everything left
    # over (`argument`) is the substitution text verbatim, not a second word.
    argument, arg = game_utils.read_word(argument)

    if not arg:
        if not rch.alias:
            ch.send("You have no aliases defined.\n")
            return
        # Stock alias.c 139-140, 162-163, 188 and 203 show the alias and its
        # text as typed.
        ch.send("Your current aliases are:\n")

        for alias, sub in rch.alias.items():
            ch.send("    %s:  %s\n" % (terminal.as_typed(alias), terminal.as_typed(sub)))
        return

    # Stock: !str_prefix("una",arg) || !str_cmp("alias",arg)
    if arg.startswith("una") or arg == "alias":
        ch.send("Sorry, that word is reserved.\n")
        return

    if not argument:
        if arg not in rch.alias:
            ch.send("That alias is not defined.\n")
            return
        ch.send("%s aliases to '%s'.\n" % (terminal.as_typed(arg), terminal.as_typed(rch.alias[arg])))
        return

    # Stock: !str_prefix(argument,"delete") || !str_prefix(argument,"prefix")
    # i.e. argument is a (case-insensitive) prefix of the literal word.
    low = argument.lower()
    if "delete".startswith(low) or "prefix".startswith(low):
        ch.send("That shall not be done!\n")
        return

    if arg in rch.alias:
        rch.alias[arg] = argument
        ch.send("%s is now realiased to '%s'.\n" % (terminal.as_typed(arg), terminal.as_typed(argument)))
        return
    if len(rch.alias) >= merc.MAX_ALIAS:
        ch.send("Sorry, you have reached the alias limit.\n")
        return
    rch.alias[arg] = argument
    ch.send("%s is now aliased to '%s'.\n" % (terminal.as_typed(arg), terminal.as_typed(argument)))
    return


def do_alia(ctx: api.CommandCtx) -> None:
    """Stock alias.c do_alia: refuse the short form, so alias must be typed in full."""
    ch = ctx.ch
    ch.send("I'm sorry, alias must be entered in full.\n")
    return


api.register("alias", do_alias, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
api.register("alia", do_alia, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=0)
