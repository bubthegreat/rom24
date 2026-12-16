from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, instance, merc, object_creator
from rom24.flags import WizFlag

logger = logging.getLogger(__name__)


def do_mload(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_mload: create the mob with a vnum in your room. Logs to wiznet."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    # Stock act_wiz.c 2470-2476: is_number allows a leading sign, and
    # get_mob_index(atoi(arg)) finds no mob for a negative vnum.
    if not arg or not game_utils.is_number(arg):
        ch.send("Syntax: load mob <vnum>.\n")
        return
    vnum = game_utils.atoi(arg)
    if vnum not in instance.npc_templates:
        ch.send("No mob has that vnum.\n")
        return
    template = instance.npc_templates[vnum]
    victim = object_creator.create_mobile(template)
    ch.in_room.put(victim)  # ty: ignore[missing-union-attribute] a loader in no room raises AttributeError here, as before; stock char_to_room (act_wiz.c 2483, handler.c 1380-1388) logs a bug for the NULL room and puts the mob in the temple (backlog)
    handler_game.act("$n has created $N!", ch, None, victim, merc.TO_ROOM)
    handler_game.wiznet(
        "$N loads %s." % victim.short_descr,
        ch,
        None,
        WizFlag.LOAD,
        WizFlag.SECURE,
        ch.trust,
    )
    ch.send("Ok.\n")
    return


api.register("mload", do_mload, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
