from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, instance, merc, state_checks
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from collections.abc import Iterator

    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)


def _char_list() -> Iterator[Living]:
    """Stock's char_list walk with vch_next read before interpret: newest
    first, over a copy, so a forced quit cannot break the walk. A character
    an earlier command extracted is skipped."""
    for vch in reversed(list(instance.characters.values())):
        if vch.instance_id in instance.characters:
            yield vch


# Thanks to Grodyn for pointing out bugs in this function.
def do_force(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_force: make another character, or all, players or gods, run a command. Never
    "delete". Needs trust above the target.
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg or not argument:
        ch.send("Force whom to do what?\n")
        return
    temp, arg2 = game_utils.read_word(argument)
    if arg2 == "delete":
        ch.send("That will NOT be done.\n")
        return
    # Stock act_wiz.c 4112 puts the line into act's format: its "$" codes
    # still work there, and its brackets print as typed.
    buf = "$n forces you to '%s'." % terminal.as_typed(argument)
    if arg == "all":
        if ch.trust < merc.MAX_LEVEL - 3:
            ch.send("Not at your level!\n")
            return
        for vch in _char_list():
            if not vch.is_npc() and vch.trust < ch.trust:
                handler_game.act(buf, ch, None, vch, merc.TO_VICT)
                vch.interpret(argument)
    elif arg == "players":
        if ch.trust < merc.MAX_LEVEL - 2:
            ch.send("Not at your level!\n")
            return
        for vch in _char_list():
            if (
                not vch.is_npc()
                and vch.trust < ch.trust
                and vch.level < merc.LEVEL_HERO
            ):
                handler_game.act(buf, ch, None, vch, merc.TO_VICT)
                vch.interpret(argument)
    elif arg == "gods":
        if ch.trust < merc.MAX_LEVEL - 2:
            ch.send("Not at your level!\n")
            return
        for vch in _char_list():
            if (
                not vch.is_npc()
                and vch.trust < ch.trust
                and vch.level >= merc.LEVEL_HERO
            ):
                handler_game.act(buf, ch, None, vch, merc.TO_VICT)
                vch.interpret(argument)
    else:
        victim = ch.get_char_world(arg)
        if not victim:
            ch.send("They aren't here.\n")
            return
        if victim == ch:
            ch.send("Aye aye, right away!\n")
            return
        if (
            not ch.is_room_owner(cast("Room", victim.in_room))  # Room: get_char_world gives a character in a room (it skips one in none, as stock get_char_world does, handler.c 2052; get_char_room's are in ch's room); victim == ch returned above
            and ch.in_room != victim.in_room
            and cast("Room", victim.in_room).is_private()  # Room: get_char_world gives a character in a room (it skips one in none, as stock get_char_world does, handler.c 2052; get_char_room's are in ch's room); victim == ch returned above
            and not state_checks.IS_TRUSTED(ch, merc.MAX_LEVEL)
        ):
            ch.send("That character is in a private room.\n")
            return
        # Stock act_wiz.c 4206: any victim, mob or player (a switched immortal's
        # body has its player's trust).
        if victim.trust >= ch.trust:
            ch.send("Do it yourself!\n")
            return
        if not victim.is_npc() and ch.trust < merc.MAX_LEVEL - 3:
            ch.send("Not at your level!\n")
            return
        handler_game.act(buf, ch, None, victim, merc.TO_VICT)
        victim.interpret(argument)
    ch.send("Ok.\n")
    return


api.register("force", do_force, pos=merc.POS_DEAD, level=merc.L7, log=merc.LOG_ALWAYS, show=1)
