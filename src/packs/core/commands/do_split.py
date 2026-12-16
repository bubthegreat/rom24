from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, instance, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)

# 'Split' originally by Gnort, God of Chaos.
def do_split(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_split: share silver and gold with the group in the room.
    The leftover coins stay with the splitter."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    if not arg1:
        ch.send("Split how much?\n")
        return
    # Stock act_comm.c do_split (1806-1809): atoi, so a sign counts and the
    # digits stop at the first non-digit.
    amount_gold = 0
    amount_silver = game_utils.atoi(arg1)
    if arg2:
        amount_gold = game_utils.atoi(arg2)
    if amount_gold < 0 or amount_silver < 0:
        ch.send("Your group wouldn't like that.\n")
        return
    if amount_gold == 0 and amount_silver == 0:
        ch.send("You hand out zero coins, but no one notices.\n")
        return
    if ch.gold < amount_gold or ch.silver < amount_silver:
        ch.send("You don't have that much to split.\n")
        return
    members = 0
    for gch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a splitter in no room raises AttributeError here, as before: stock do_split (act_comm.c 1830) walks the NULL in_room's people
        gch = instance.characters[gch_id]
        if gch.is_same_group(ch) and not gch.affected_by & AffectFlag.CHARM:
            members += 1
    if members < 2:
        ch.send("Just keep it all.\n")
        return
    share_silver = game_utils.c_div(amount_silver, members)
    extra_silver = amount_silver % members
    share_gold = game_utils.c_div(amount_gold, members)
    extra_gold = amount_gold % members
    if share_gold == 0 and share_silver == 0:
        ch.send("Don't even bother, cheapskate.\n")
        return
    ch.silver -= amount_silver
    ch.silver += share_silver + extra_silver
    ch.gold -= amount_gold
    ch.gold += share_gold + extra_gold
    if share_silver > 0:
        ch.send(
            "You split %d silver coins. Your share is %d silver.\n"
            % (amount_silver, share_silver + extra_silver)
        )
    if share_gold > 0:
        ch.send(
            "You split %d gold coins. Your share is %d gold.\n"
            % (amount_gold, share_gold + extra_gold)
        )
    if share_gold == 0:
        buf = "$n splits %d silver coins. Your share is %d silver." % (
            amount_silver,
            share_silver,
        )
    elif share_silver == 0:
        buf = "$n splits %d gold coins. Your share is %d gold." % (
            amount_gold,
            share_gold,
        )
    else:
        buf = (
            "$n splits %d silver and %d gold coins, giving you %d silver and %d gold.\n"
            % (amount_silver, amount_gold, share_silver, share_gold)
        )

    for gch_id in cast("Room", ch.in_room).people:  # Room: the members loop above read ch.in_room, which raises AttributeError for None
        gch = instance.characters[gch_id]
        if (
            gch != ch
            and gch.is_same_group(ch)
            and not gch.affected_by & AffectFlag.CHARM
        ):
            handler_game.act(buf, ch, None, gch, merc.TO_VICT)
            gch.gold += share_gold
            gch.silver += share_silver
    return


api.register("split", do_split, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
