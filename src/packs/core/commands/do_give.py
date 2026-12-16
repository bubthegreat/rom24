from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, hooks, merc, prog_triggers, state_checks
from rom24.flags import ActFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc

logger = logging.getLogger(__name__)


def do_give(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_give: give coins ('give 10 gold bob') or an item to a character in the room.
    A money-changer mob answers coin gifts with change, less 5 percent."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    if not arg1 or not arg2:
        ch.send("Give what to whom?\n")
        return
    # Stock act_obj.c do_give 670-676: is_number (an optional sign) and atoi.
    if game_utils.is_number(arg1):
        # 'give NNNN coins victim'
        amount = game_utils.atoi(arg1)
        if amount <= 0 or (
            arg2 != "coins" and arg2 != "coin" and arg2 != "gold" and arg2 != "silver"
        ):
            ch.send("Sorry, you can't do that.\n")
            return
        silver = arg2 != "gold"
        argument, arg2 = game_utils.read_word(argument)
        if not arg2:
            ch.send("Give what to whom?\n")
            return
        victim = ch.get_char_room(arg2)
        if not victim:
            ch.send("They aren't here.\n")
            return
        if (not silver and ch.gold < amount) or (silver and ch.silver < amount):
            ch.send("You haven't got that much.\n")
            return
        if hooks.refused(ch, "give coins", victim):
            return
        if silver:
            ch.silver -= amount
            victim.silver += amount
        else:
            ch.gold -= amount
            victim.gold += amount

        handler_game.act(
            "$n gives you %d %s." % (amount, "silver" if silver else "gold"),
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act("$n gives $N some coins.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act(
            "You give $N %d %s." % (amount, "silver" if silver else "gold"),
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )

        if victim.is_npc() and victim.act & ActFlag.CHANGER:
            change = game_utils.c_div(game_utils.c_div(95 * amount, 100), 100) if silver else 95 * amount
            if not silver and change > victim.silver:
                victim.silver += change
            if silver and change > victim.gold:
                victim.gold += change
            if change < 1 and victim.can_see(ch):
                handler_game.act(
                    "$n tells you 'I'm sorry, you did not give me enough to change.'",
                    victim,
                    None,
                    ch,
                    merc.TO_VICT,
                )
                ch.reply = victim
                victim.do_give(
                    "%d %s %s" % (amount, "silver" if silver else "gold", ch.name)
                )
            elif victim.can_see(ch):
                victim.do_give(
                    "%d %s %s" % (change, "gold" if silver else "silver", ch.name)
                )
                if silver:
                    victim.do_give(
                        "%d silver %s" % ((game_utils.c_div(95 * amount, 100) - change * 100), ch.name)
                    )
                handler_game.act(
                    "$n tells you 'Thank you, come again.'",
                    victim,
                    None,
                    ch,
                    merc.TO_VICT,
                )
                ch.reply = victim
        return
    item = ch.get_item_carry(arg1, ch)
    if not item:
        ch.send("You do not have that item.\n")
        return
    if item.equipped_to:
        ch.send("You must remove it first.\n")
        return
    victim = ch.get_char_room(arg2)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc() and cast("Npc", victim).pShop is not None:  # Npc: is_npc() on the line (see Living.is_npc)
        handler_game.act(
            "$N tells you 'Sorry, you'll have to sell that.'",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        ch.reply = victim
        return
    if hooks.refused(ch, "give", victim):
        return
    if not ch.can_drop_item(item):
        ch.send("You can't let go of it.\n")
        return
    if victim.carry_number + item.get_number() > victim.can_carry_n():
        handler_game.act("$N has $S hands full.", ch, None, victim, merc.TO_CHAR)
        return
    if state_checks.get_carry_weight(victim) + item.get_weight() > victim.can_carry_w():
        handler_game.act(
            "$N can't carry that much weight.", ch, None, victim, merc.TO_CHAR
        )
        return
    if not victim.can_see_item(item):
        handler_game.act("$N can't see it.", ch, None, victim, merc.TO_CHAR)
        return
    if prog_triggers.fire_object("give", item, ch, victim=victim):
        return
    ch.get(item)
    victim.put(item)
    handler_game.act("$n gives $p to $N.", ch, item, victim, merc.TO_NOTVICT)
    handler_game.act("$n gives you $p.", ch, item, victim, merc.TO_VICT)
    handler_game.act("You give $p to $N.", ch, item, victim, merc.TO_CHAR)
    if victim.is_npc():
        prog_triggers.fire_give(cast("Npc", victim), ch, item, victim.in_room)  # Npc: is_npc() above (see Living.is_npc)
    return


api.register("give", do_give, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
