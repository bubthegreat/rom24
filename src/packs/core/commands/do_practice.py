from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, instance, merc
from rom24.flags import ActFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_practice(ctx: api.CommandCtx) -> None:
    """Stock act_info.c do_practice: with no argument, list the skills the player knows and the practice sessions left.
    With a skill name, spend a session at a practice mob in the room to raise it."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return
    ch = cast("Pc", ch)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    if not argument:
        col = 0
        for sn, skill in const.skill_table.items():
            if (
                ch.level < ch.guild.level_of(skill)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                or sn not in ch.learned
                or ch.learned[sn] < 1
            ):  # skill is not known
                continue

            ch.send("%-18s %3d%%  " % (skill.name, ch.learned[sn]))
            col += 1
            if col % 3 == 0:
                ch.send("\n")
        if col % 3 != 0:
            ch.send("\n")

        ch.send("You have %d practice sessions left.\n" % ch.practice)
    else:
        if not ch.is_awake():
            ch.send("In your dreams, or what?\n")
            return
        # Stock act_info.c do_practice breaks out of the people loop at the
        # first ACT_PRACTICE mob (the newest arrival: char_to_room prepends).
        practitioner = None
        for mob_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_practice (act_info.c 2562) walks the NULL in_room's people
            mob = instance.characters[mob_id]
            if mob.is_npc() and mob.act & ActFlag.PRACTICE:
                practitioner = mob
                break

        if not practitioner:
            ch.send("You can't do that here.\n")
            return
        else:
            mob = practitioner
        if ch.practice <= 0:
            ch.send("You have no practice sessions left.\n")
            return
        # Stock act_info.c 2580-2584: find_spell prefers a prefix match the
        # player knows. learned[sn] is 0 for a skill never learned.
        skill = handler_magic.find_spell(ch, argument)
        if (
            not skill
            or not ch.is_npc()
            and (
                ch.level < ch.guild.level_of(skill)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                or ch.learned.get(skill.name, 0) < 1
                or ch.guild.rating_of(skill) == 0  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            )
        ):

            ch.send("You can't practice that.\n")
            return
        adept = 100 if ch.is_npc() else ch.guild.skill_adept  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before

        if ch.learned[skill.name] >= adept:
            ch.send("You are already learned at %s.\n" % skill.name)
        else:
            ch.practice -= 1
            ch.learned[skill.name] += (
                game_utils.c_div(const.int_app[ch.stat(merc.STAT_INT)].learn, ch.guild.rating_of(skill))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            )
            if ch.learned[skill.name] < adept:
                handler_game.act("You practice $T.", ch, None, skill.name, merc.TO_CHAR)
                handler_game.act("$n practices $T.", ch, None, skill.name, merc.TO_ROOM)
            else:
                ch.learned[skill.name] = adept
                handler_game.act(
                    "You are now learned at $T.", ch, None, skill.name, merc.TO_CHAR
                )
                handler_game.act(
                    "$n is now learned at $T.", ch, None, skill.name, merc.TO_ROOM
                )
    return


api.register("practice", do_practice, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
