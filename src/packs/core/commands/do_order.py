from __future__ import annotations

import logging

from rom24 import api, game_utils, handler_game, instance, merc, state_checks
from rom24.flags import AffectFlag
from rom24.miniboa import terminal

logger = logging.getLogger(__name__)


def do_order(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_order: tell a charmed follower, or all of them with 'all', to run a command.
    A charmed character cannot give orders. 'delete' is refused."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    remainder, arg2 = game_utils.read_word(argument)

    if arg2 == "delete":
        ch.send("That will NOT be done.\n")
        return
    if not arg or not argument:
        ch.send("Order whom to do what?\n")
        return

    if ch.is_affected(AffectFlag.CHARM):
        ch.send("You feel like taking, not giving, orders.\n")
        return
    victim = None
    if arg == "all":
        fAll = True
        victim = None
    else:
        fAll = False
        victim = ch.get_char_room(arg)
        if not victim:
            ch.send("They aren't here.\n")
            return
        if victim == ch:
            ch.send("Aye aye, right away!\n")
            return
        if (
            not victim.is_affected(AffectFlag.CHARM)
            or victim.master != ch.instance_id
            # Stock act_comm.c do_order (1660-1661) compares the raw trust
            # fields (victim->trust >= ch->trust), not get_trust.
            or (state_checks.IS_IMMORTAL(victim) and victim._trust >= ch._trust)
        ):
            ch.send("Do it yourself!\n")
            return
    found = False
    for och_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_order (act_comm.c 1669) walks the NULL in_room's people; get_char_room above walks it too for a named follower
        och = instance.characters.get(och_id)
        if och is None:
            continue  # an earlier order's command extracted it
        if (
            och.affected_by & AffectFlag.CHARM
            and och.master == ch.instance_id
            and (fAll or och == victim)
        ):
            found = True
            # Stock act_comm.c 1678 puts the line into act's format: its
            # "$" codes still work there, and its brackets print as typed.
            handler_game.act(
                "$n orders you to '%s'." % terminal.as_typed(argument), ch, None, och, merc.TO_VICT
            )
            och.interpret(argument)

    if found:
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE, "order")
        ch.send("Ok.\n")
    else:
        ch.send("You have no followers here.\n")
    return


api.register("order", do_order, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
