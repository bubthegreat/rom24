from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, const, game_utils, hooks, merc

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


# RT spells and skills show the players spells (or skills)
def do_spells(ctx: api.CommandCtx) -> None:
    """Stock skills.c do_spells: list the spells you know with their mana cost, by level. A level range, or
    "all", widens it. Players only.
    """
    ch = ctx.ch
    argument = ctx.arg
    fAll = False
    min_lev = 1
    max_lev = merc.LEVEL_HERO
    level = 0
    skill = None

    if ch.is_npc():
        return
    argument = argument.lower()
    if argument:
        fAll = True

        if not "all".startswith(argument):
            # Stock is_number (a sign is allowed) and atoi.
            argument, arg = game_utils.read_word(argument)
            if not game_utils.is_number(arg):
                ch.send("Arguments must be numerical or all.\n")
                return

            max_lev = game_utils.atoi(arg)

            if max_lev < 1 or max_lev > merc.LEVEL_HERO:
                ch.send("Levels must be between 1 and %d.\n" % merc.LEVEL_HERO)
                return

            if argument:
                argument, arg = game_utils.read_word(argument)
                if not game_utils.is_number(arg):
                    ch.send("Arguments must be numerical or all.\n")
                    return
                min_lev = max_lev
                max_lev = game_utils.atoi(arg)
                if max_lev < 1 or max_lev > merc.LEVEL_HERO:
                    ch.send("Levels must be between 1 and %d.\n" % merc.LEVEL_HERO)
                    return

                if min_lev > max_lev:
                    ch.send("That would be silly.\n")
                    return

    found = False
    spell_list = {}
    spell_column = {}
    for sn, skill in const.skill_table.items():
        level = ch.guild.level_of(skill)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        if (
            level < merc.LEVEL_HERO + 1
            and (fAll or level <= ch.level)
            and level >= min_lev
            and level <= max_lev
            and skill.spell_fun is not None
            and cast("Pc", ch).learned.get(sn, 0)
            > 0  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        ):
            found = True
            level = ch.guild.level_of(skill)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            if ch.level < level:
                buf = "%-18s n/a      " % skill.name  # stock skills.c 330
            else:
                mana = hooks.mana_cost(ch, skill)
                buf = "%-18s  %3d mana  " % (skill.name, mana)

            if level not in spell_list:
                spell_list[level] = "\nLevel %2d: %s" % (level, buf)
                spell_column[level] = 0
            else:  # append
                spell_column[level] += 1
                if spell_column[level] % 2 == 0:
                    spell_list[level] += "\n          "
                spell_list[level] += buf

    # return results
    if not found:
        ch.send("No spells found.\n")
        return

    # Stock prints spell_list[0..LEVEL_HERO] in level order (skills.c 362-365).
    # Stock adds each level's line to a BUFFER, then "\n\r" (skills.c 366-371).
    output = game_utils.Buffer()
    for lev in sorted(spell_list):
        output.add(spell_list[lev])
    output.add("\n")
    comm.page_to_char(output.string, ch)


api.register("spells", do_spells, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
