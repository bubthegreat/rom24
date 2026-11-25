from __future__ import annotations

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
    from rom24.handler_pc import Pc


def do_tell(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    if ch.comm.is_set(merc.COMM_NOTELL) or ch.comm.is_set(merc.COMM_DEAF):
        ch.send("Your message didn't get through.\n")
        return
    if ch.comm.is_set(merc.COMM_QUIET):
        ch.send("You must turn off quiet mode first.\n")
        return
    if ch.comm.is_set(merc.COMM_DEAF):
        ch.send("You must turn off deaf mode first.\n")
        return
    argument, arg = game_utils.read_word(argument)

    if not arg or not argument:
        ch.send("Tell whom what?\n")
        return
        # Can tell to PC's anywhere, but NPC's only in same room.
        # -- Furey
    victim = ch.get_char_world(arg)
    argument = argument.strip()
    if not victim or (victim.is_npc() and victim.in_room != ch.in_room):
        ch.send("They aren't here.\n")
        return
    if victim.desc is None and not victim.is_npc():
        handler_game.act(
            "$N seems to have misplaced $S link...try again later.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        buf = "%s tells you '%s'\n" % (terminal.as_typed(state_checks.PERS(ch, victim)), terminal.as_typed(argument))
        # Stock act_comm.c do_tell: buf[0] = UPPER(buf[0]) ("Someone").
        cast("Pc", victim).buffer.add(buf[:1].upper() + buf[1:])  # Pc: the `not victim.is_npc()` test above (see Living.is_npc)
        return

    if not (
        ch.is_immortal() and ch.level > merc.LEVEL_IMMORTAL
    ) and not state_checks.IS_AWAKE(victim):
        handler_game.act("$E can't hear you.", ch, None, victim, merc.TO_CHAR)  # stock act_comm.c 865 passes 0 (NULL)
        return

    if (
        victim.comm.is_set(merc.COMM_QUIET)
        or state_checks.IS_SET(victim.comm, merc.COMM_DEAF)
    ) and not state_checks.IS_IMMORTAL(ch):
        handler_game.act("$E is not receiving tells.", ch, None, victim, merc.TO_CHAR)  # stock act_comm.c 872 passes 0 (NULL)
        return

    if victim.comm.is_set(merc.COMM_AFK):
        if victim.is_npc():
            handler_game.act(
                "$E is AFK, and not receiving tells.", ch, None, victim, merc.TO_CHAR
            )
            return
        handler_game.act(
            "$E is AFK, but your tell will go through when $E returns.",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        buf = "%s tells you '%s'\n" % (terminal.as_typed(state_checks.PERS(ch, victim)), terminal.as_typed(argument))
        # Stock act_comm.c do_tell: buf[0] = UPPER(buf[0]) ("Someone").
        cast("Pc", victim).buffer.add(buf[:1].upper() + buf[1:])  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        return
    handler_game.act("You tell $N '$t'", ch, argument, victim, merc.TO_CHAR)
    handler_game.act(
        "$n tells you '$t'", ch, argument, victim, merc.TO_VICT, merc.POS_DEAD
    )
    victim.reply = ch
    return


api.register("tell", do_tell, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
