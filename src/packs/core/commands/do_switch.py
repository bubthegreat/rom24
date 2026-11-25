from __future__ import annotations

import copy
import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24 import handler_game
from rom24 import state_checks
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room


def do_switch(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("Switch into whom?\n")
        return
    if ch.desc is None:
        return
    if ch.desc.original:
        ch.send("You are already switched.\n")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim == ch:
        ch.send("Ok.\n")
        return
    if not victim.is_npc():
        ch.send("You can only switch into mobiles.\n")
        return
    if (
        not ch.is_room_owner(cast("Room", victim.in_room))  # Room: get_char_world gives a character in a room (it skips one in none, as stock get_char_world does, handler.c 2052; get_char_room's are in ch's room)
        and ch.in_room != victim.in_room
        and cast("Room", victim.in_room).is_private()  # Room: as above
        and not state_checks.IS_TRUSTED(ch, merc.MAX_LEVEL)
    ):
        ch.send("That character is in a private room.\n")
        return
    if victim.desc:
        ch.send("Character in use.\n")
        return

    handler_game.wiznet(
        # Stock act_wiz.c 2231: the short description as typed.
        "$N switches into %s" % terminal.as_typed(victim.short_descr),
        ch,
        None,
        merc.WIZ_SWITCHES,
        merc.WIZ_SECURE,
        ch.trust,
    )

    d = ch.desc
    d.character = victim
    d.original = ch
    victim.desc = d
    ch.desc = None
    # Link-dead convention (Task 15): a character with no desc drops
    # output through the no-op Living.send. The original has no desc while
    # switched, so unbind it; the switched mob needs the descriptor's send
    # bound, or a switched immortal sees nothing.
    vars(ch).pop("send", None)
    victim.send = d.send  # ty: ignore[invalid-assignment] the switched mob takes its connection's output (do_return and comm.check_reconnect do the same); the two send methods differ only in their parameter's name
    # change communications to match
    if cast("Pc | Npc", ch).prompt:  # Pc | Npc: every Living is a Pc or an Npc (the only two subclasses), and both declare prompt
        cast("Npc", victim).prompt = cast("Pc | Npc", ch).prompt  # Npc: the is_npc() test above returned for a player (see Living.is_npc); Pc | Npc: as above
    # Stock copies the bits (act_wiz.c 2241); a shared Bit would let the
    # switched body's channel toggles change the player's own flags.
    victim.comm = copy.copy(ch.comm)
    victim.lines = ch.lines
    victim.send("Ok.\n")
    return


api.register("switch", do_switch, pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_ALWAYS, show=1)
