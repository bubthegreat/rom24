from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import handler_game
from rom24 import handler_ch
from rom24 import state_checks
from rom24 import merc
from rom24 import interp
from rom24 import fight
from rom24 import update
from rom24 import instance
from rom24 import api
from rom24 import game_utils

if TYPE_CHECKING:
    from rom24.handler_room import Room


def do_flee(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    victim = ch.fighting
    if not victim:
        if ch.position == merc.POS_FIGHTING:
            ch.position = merc.POS_STANDING
        ch.send("You aren't fighting anyone.\n")
        return

    was_in = ch.in_room
    for attempt in range(6):
        door = game_utils.number_door()  # stock fight.c 2823
        pexit = was_in.exit[door]  # ty: ignore[missing-union-attribute] a fleer in no room raises AttributeError here, as before: stock do_flee (fight.c 2824) reads the NULL was_in's exits
        if (
            not pexit
            or not pexit.to_room
            or pexit.exit_info.is_set(merc.EX_CLOSED)
            or game_utils.number_range(0, ch.daze) != 0
            or (
                ch.is_npc()
                and state_checks.IS_SET(
                    instance.rooms[pexit.to_room].room_flags, merc.ROOM_NO_MOB
                )
            )
        ):
            continue

        handler_ch.move_char(ch, door, False)
        now_in = ch.in_room
        if now_in == was_in:
            continue
        ch.environment = cast("Room", was_in).instance_id  # Room: was_in.exit above raised AttributeError for None
        handler_game.act("$n has fled!", ch, None, None, merc.TO_ROOM)
        ch.environment = now_in.instance_id  # ty: ignore[missing-union-attribute] now_in is None only when an entry or greet prog killed and extracted a fleeing mob in move_char; that raises AttributeError here, as before (backlog; stock has no progs and only stores the pointer, fight.c 2838)

        if not ch.is_npc():
            ch.send("You flee from combat!\n")
            if ch.guild.name == "thief" and (  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                game_utils.number_percent() < 3 * game_utils.c_div(ch.level, 2)
            ):
                ch.send("You snuck away safely.\n")
            else:
                ch.send("You lost 10 exp.\n")
                update.gain_exp(ch, -10)

        fight.stop_fighting(ch, True)
        return
    ch.send("PANIC! You couldn't escape!\n")
    return


api.register("flee", do_flee, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1)
