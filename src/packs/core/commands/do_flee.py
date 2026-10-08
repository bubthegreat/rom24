import logging

logger = logging.getLogger(__name__)

from rom24 import handler_game
from rom24 import handler_room
from rom24 import handler_ch
from rom24 import state_checks
from rom24 import merc
from rom24 import interp
from rom24 import fight
from rom24 import update
from rom24 import instance
from rom24 import api
from rom24 import game_utils


def do_flee(ctx):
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
        door = handler_room.number_door()
        pexit = was_in.exit[door]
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
        ch.environment = was_in.instance_id
        handler_game.act("$n has fled!", ch, None, None, merc.TO_ROOM)
        ch.environment = now_in.instance_id

        if not ch.is_npc():
            ch.send("You flee from combat!\n")
            if ch.guild.name == "thief" and (
                game_utils.number_range(1, 100) < 3 * game_utils.c_div(ch.level, 2)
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
