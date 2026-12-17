from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, game_utils, handler_game, instance, merc, nanny
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)


def do_mwhere(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_mwhere: with no argument, list every visible playing character and its room.
    With a name, list every mob and character in the world that matches it."""
    ch = ctx.ch
    argument = ctx.arg
    count = 0
    if not argument:
        output = game_utils.Buffer()  # stock act_wiz.c 1941, one add a line (1958)
        # show characters logged
        for d in merc.descriptor_list:
            # Stock nests the "in the body of"/plain line INSIDE this check
            # (act_wiz.c:1942-1960) -- it used to run for every descriptor,
            # printing a line (or crashing on a stale `victim`) for ones
            # that failed the visibility/connected check.
            if (
                d.character
                and d.is_connected(nanny.con_playing)
                and cast(
                    "Living", d.character
                ).in_room  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
                and ch.can_see(
                    cast("Living", d.character)
                )  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
                and ch.can_see_room(
                    cast("Room", cast("Living", d.character).in_room).instance_id
                )  # Living: the con_playing test above; Room: the in_room test above
            ):
                victim = cast(
                    "Living", d.character
                )  # Living: the con_playing test above (a playing descriptor holds its character; a nanny CharDummy lasts only until the password)
                count += 1
                if d.original:
                    output.add(
                        "%3d) %s (in the body of %s) is in %s [[%d]]\n"
                        % (
                            count,
                            d.original.name,
                            terminal.as_typed(victim.short_descr),
                            cast("Room", victim.in_room).name,  # Room: the in_room test above
                            cast("Room", victim.in_room).vnum,  # Room: the in_room test above
                        )
                    )
                else:
                    output.add(
                        "%3d) %s is in %s [[%d]]\n"
                        % (
                            count,
                            victim.name,
                            cast("Room", victim.in_room).name,
                            cast("Room", victim.in_room).vnum,
                        )  # Room: the in_room test above
                    )
        comm.page_to_char(output.string, ch)
        return
    found = False
    output = game_utils.Buffer()  # stock act_wiz.c 1968, one add a line (1981)
    # Stock walks char_list, newest first; instance.characters is oldest
    # first.
    for victim in reversed(list(instance.characters.values())):
        if victim.in_room and game_utils.is_name(argument, victim.name):
            found = True
            count += 1
            output.add(
                # Stock act_wiz.c 1976-1980 pads the short description as it
                # is; padded first, then escaped, so its width stays stock's.
                "%3d) [[%5d]] %s [[%5d]] %s\n"
                % (
                    count,
                    0
                    if not victim.is_npc()
                    else cast("Npc", victim).vnum,  # Npc: is_npc() on the line (see Living.is_npc)
                    terminal.as_typed("%-28s" % (victim.short_descr if victim.is_npc() else victim.name)),
                    victim.in_room.vnum,
                    victim.in_room.name,
                )
            )
    if not found:
        handler_game.act("You didn't find any $T.", ch, None, argument, merc.TO_CHAR)
    else:
        comm.page_to_char(output.string, ch)


api.register("mwhere", do_mwhere, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
