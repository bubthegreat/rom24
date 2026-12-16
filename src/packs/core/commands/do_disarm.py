from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import handler_game
from rom24 import state_checks
from rom24 import merc
from rom24 import const
from rom24 import interp
from rom24 import fight
from rom24 import api
from rom24 import hooks
from rom24 import game_utils
from rom24.flags import OffFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc


def do_disarm(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    hth = 0
    chance = ch.get_skill("disarm")
    if chance == 0:
        ch.send("You don't know how to disarm opponents.\n")
        return
    # Stock fight.c do_disarm: `get_eq_char(ch,WEAR_WIELD) == NULL &&
    # ((hth = get_skill(ch,gsn_hand_to_hand)) == 0 || (IS_NPC(ch) &&
    # !IS_SET(ch->off_flags,OFF_DISARM)))`. The OFF_DISARM test applies
    # only to an unarmed NPC; an armed mob may always try.
    if not ch.get_eq("main_hand"):
        hth = ch.get_skill("hand to hand")
    if not ch.get_eq("main_hand") and (
        hth == 0 or (ch.is_npc() and not cast("Npc", ch).off_flags & OffFlag.DISARM)  # Npc: is_npc() on the line (see Living.is_npc)
    ):
        ch.send("You must wield a weapon to disarm.\n")
        return
    victim = ch.fighting
    if not victim:
        ch.send("You aren't fighting anyone.\n")
        return
    item = victim.get_eq("main_hand")
    if not item:
        ch.send("Your opponent is not wielding a weapon.\n")
        return

    # find weapon skills
    ch_weapon = ch.get_weapon_skill(ch.get_weapon_sn())
    vict_weapon = victim.get_weapon_skill(victim.get_weapon_sn())
    ch_vict_weapon = ch.get_weapon_skill(victim.get_weapon_sn())

    # modifiers

    # skill
    if not ch.get_eq("main_hand"):
        chance = game_utils.c_div(chance * hth, 150)
    else:
        chance = game_utils.c_div(chance * ch_weapon, 100)

    # ch_vict_weapon // 2 - vict_weapon can go negative; c_div matches
    # stock's truncating `/` instead of Python's floor `//`.
    chance += game_utils.c_div(game_utils.c_div(ch_vict_weapon, 2) - vict_weapon, 2)

    # dex vs. strength
    chance += ch.stat(merc.STAT_DEX)
    chance -= 2 * victim.stat(merc.STAT_STR)

    # level
    chance += (ch.level - victim.level) * 2

    chance = hooks.skill_chance(ch, victim, "disarm", chance)
    # and now the attack
    if game_utils.number_percent() < chance:
        state_checks.WAIT_STATE(ch, const.skill_table["disarm"].beats, "disarm")
        fight.disarm(ch, victim)
        if ch.is_pc:
            cast("Pc", ch).check_improve("disarm", True, 1)  # Pc: is_pc above (see Living.is_npc)
    else:
        state_checks.WAIT_STATE(ch, const.skill_table["disarm"].beats, "disarm")
        handler_game.act("You fail to disarm $N.", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "$n tries to disarm you, but fails.", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$n tries to disarm $N, but fails.", ch, None, victim, merc.TO_NOTVICT
        )
        if ch.is_pc:
            cast("Pc", ch).check_improve("disarm", False, 1)  # Pc: is_pc above (see Living.is_npc)
    fight.check_killer(ch, victim)
    return


api.register("disarm", do_disarm, pos=merc.POS_FIGHTING, level=0, log=merc.LOG_NORMAL, show=1)
