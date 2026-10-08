import logging

logger = logging.getLogger(__name__)

from rom24.merc import *
from rom24 import const
from rom24 import game_utils
from rom24 import state_checks


def group_lookup(name):
    # Stock skills.c group_lookup: the first group, in group_table order,
    # whose name starts with `name` (str_prefix, so case-insensitive).
    return state_checks.prefix_lookup(const.group_table, name)


# The group functions (gn_add, gn_remove, group_add, group_remove,
# list_group_costs, list_group_chosen, parse_gen_groups) live on Pc
# (handler_pc.py). This module keeps group_lookup and check_improve.


# checks for skill improvement */
def check_improve(ch, sn, success, multiplier):
    from rom24 import const
    from rom24 import update

    if ch.is_npc():
        return
    if type(sn) == str:
        sn = const.skill_table[sn]

    if (
        ch.level < sn.skill_level[ch.guild.name]
        or sn.rating[ch.guild.name] == 0
        or sn.name not in ch.learned
        or ch.learned[sn.name] == 100
    ):
        return  # skill is not known */

    # check to see if the character has a chance to learn */
    chance = 10 * const.int_app[ch.stat(STAT_INT)].learn
    chance = game_utils.c_div(chance, multiplier * sn.rating[ch.guild.name] * 4)
    chance += ch.level

    if game_utils.number_range(1, 1000) > chance:
        return

    # now that the character has a CHANCE to learn, see if they really have */

    if success:
        chance = max(5, min(100 - ch.learned[sn.name], 95))
        if game_utils.number_range(1, 100) < chance:
            ch.send("You have become better at %s!\n" % sn.name)
            ch.learned[sn.name] += 1
            update.gain_exp(ch, 2 * sn.rating[ch.guild.name])
    else:
        chance = max(5, min(game_utils.c_div(ch.learned[sn.name], 2), 30))
        if game_utils.number_range(1, 100) < chance:
            ch.send(
                "You learn from your mistakes, and your %s skill improves.\n" % sn.name
            )
            ch.learned[sn.name] += game_utils.number_range(1, 3)
            ch.learned[sn.name] = min(ch.learned[sn.name], 100)
            update.gain_exp(ch, 2 * sn.rating[ch.guild.name])
