from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, hooks, merc, state_checks
from rom24.flags import AffectFlag, ExtraFlag, PlrFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_steal(ctx: api.CommandCtx) -> None:
    """Stock act_obj.c do_steal: steal coins or an item from a character in the room.
    Costs lag. The roll gets easier against a sleeping victim. A player outside a clan always fails.
    A failure shouts about the thief and may start a fight."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)

    if not arg1 or not arg2:
        ch.send("Steal what from whom?\n")
        return
    victim = ch.get_char_room(arg2)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if victim == ch:
        ch.send("That's pointless.\n")
        return
    if fight.is_safe(ch, victim):
        return

    if victim.is_npc() and victim.position == merc.POS_FIGHTING:
        ch.send(
            "Kill stealing is not permitted.\nYou'd better not -- you might get hit.\n"
        )
        return
    state_checks.WAIT_STATE(ch, const.skill_table["steal"].beats, "steal")
    percent = game_utils.number_percent()

    if not state_checks.IS_AWAKE(victim):
        percent -= 10
    elif not victim.can_see(ch):
        percent += 25
    else:
        percent += 50

    if (
        (
            (ch.level + 7 < victim.level or ch.level - 7 > victim.level)
            and not victim.is_npc()
            and not ch.is_npc()
        )
        or (not ch.is_npc() and percent > hooks.skill_chance(ch, victim, "steal", ch.get_skill("steal")))
        or (not ch.is_npc() and not ch.is_clan())
    ):
        # Failure.
        ch.send("Oops.\n")
        ch.affect_strip("sneak")
        ch.affected_by &= ~AffectFlag.SNEAK
        handler_game.act(
            "$n tried to steal from you.\n", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n tried to steal from $N.\n", ch, None, victim, merc.TO_NOTVICT
        )
        outcome = game_utils.number_range(0, 3)
        buf = ""
        if outcome == 0:
            buf = "%s is a lousy thief!" % ch.name
        elif outcome == 1:
            buf = "%s couldn't rob %s way out of a paper bag!" % (
                ch.name,
                ("her" if ch.sex == 2 else "his"),
            )
        elif outcome == 2:
            buf = "%s tried to rob me!" % ch.name
        elif outcome == 3:
            buf = "Keep your hands out of there, %s!" % ch.name
        if not state_checks.IS_AWAKE(victim):
            victim.do_wake("")
        if state_checks.IS_AWAKE(victim):
            victim.do_yell(buf)
        if not ch.is_npc():
            if victim.is_npc():
                if ch.is_pc:
                    cast("Pc", ch).check_improve("steal", False, 2)  # Pc: is_pc above (see Living.is_npc)
                fight.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
            else:
                handler_game.wiznet(
                    "$N tried to steal from %s." % victim.name,
                    ch,
                    None,
                    WizFlag.FLAGS,
                    0,
                    0,
                )
                if not ch.act & PlrFlag.THIEF:
                    ch.act |= PlrFlag.THIEF
                    ch.send("*** You are now a THIEF!! ***\n")
                    cast("Pc", ch).save()  # Pc: not is_npc() above (see Living.is_npc)
        return
    currency = ["coins", "coin", "gold", "silver"]
    if arg1 in currency:
        gold = game_utils.c_div(victim.gold * game_utils.number_range(1, ch.level), merc.MAX_LEVEL)
        silver = game_utils.c_div(victim.silver * game_utils.number_range(1, ch.level), merc.MAX_LEVEL)
        if gold <= 0 and silver <= 0:
            ch.send("You couldn't get any coins.\n")
            return
        ch.gold += gold
        ch.silver += silver
        victim.silver -= silver
        victim.gold -= gold
        if silver <= 0:
            ch.send("Bingo!  You got %d gold coins.\n" % gold)
        elif gold <= 0:
            ch.send("Bingo!  You got %d silver coins.\n" % silver)
        else:
            ch.send("Bingo!  You got %d silver and %d gold coins.\n" % (silver, gold))
        if ch.is_pc:
            cast("Pc", ch).check_improve("steal", True, 2)  # Pc: is_pc above (see Living.is_npc)
        return
    item = victim.get_item_carry(arg1, ch)
    if not item:
        ch.send("You can't find it.\n")
        return
    if not ch.can_drop_item(item) or item.extra_flags & ExtraFlag.INVENTORY or item.level > ch.level:
        ch.send("You can't pry it away.\n")
        return
    if ch.carry_number + item.get_number() > ch.can_carry_n():
        ch.send("You have your hands full.\n")
        return
    if ch.carry_weight + item.get_weight() > ch.can_carry_w():
        ch.send("You can't carry that much weight.\n")
        return
    if hooks.refused(ch, "take", item):
        return
    victim.get(item)
    ch.put(item)
    handler_game.act("You pocket $p.", ch, item, None, merc.TO_CHAR)
    if ch.is_pc:
        cast("Pc", ch).check_improve("steal", True, 2)  # Pc: is_pc above (see Living.is_npc)
    ch.send("Got it!\n")
    return


api.register("steal", do_steal, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
