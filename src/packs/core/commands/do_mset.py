from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import const
from rom24 import interp
from rom24 import tables
from rom24 import game_utils
from rom24 import state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc


def do_mset(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # Stock act_wiz.c 3333-3336: smash_tilde, two words, and arg3 is the
    # rest of the line as typed (strcpy), not one more word.
    argument = game_utils.smash_tilde(argument)
    argument, arg1 = game_utils.read_word(argument)
    argument, arg2 = game_utils.read_word(argument)
    arg3 = argument

    if not arg1 or not arg2 or not arg3:
        ch.send("Syntax:\n")
        ch.send("  set char <name> <field> <value>\n")
        ch.send("  Field being one of:\n")
        ch.send("    str int wis dex con sex class level\n")
        ch.send("    race group gold silver hp mana move prac\n")
        ch.send("    align train thirst hunger drunk full\n")
        return
    victim = ch.get_char_world(arg1)
    if not victim:
        ch.send("They aren't here.\n")
        return
    # clear zones for mobs
    victim.zone = None
    # Snarf the value (which need not be numeric).
    # Stock act_wiz.c 3361: is_number allows a leading sign ("align -500").
    value = game_utils.atoi(arg3) if game_utils.is_number(arg3) else -1
    # Stock returns from every field it sets with no message.
    # Set something.
    if arg2 == "str":
        if value < 3 or value > victim.get_max_train(merc.STAT_STR):
            ch.send(
                "Strength range is 3 to %d\n." % victim.get_max_train(merc.STAT_STR)
            )
            return
        victim.perm_stat[merc.STAT_STR] = value
        return
    if arg2 == "int":
        if value < 3 or value > victim.get_max_train(merc.STAT_INT):
            ch.send(
                "Intelligence range is 3 to %d.\n" % victim.get_max_train(merc.STAT_INT)
            )
            return
        victim.perm_stat[merc.STAT_INT] = value
        return
    if arg2 == "wis":
        if value < 3 or value > victim.get_max_train(merc.STAT_WIS):
            ch.send("Wisdom range is 3 to %d.\n" % victim.get_max_train(merc.STAT_WIS))
            return
        victim.perm_stat[merc.STAT_WIS] = value
        return
    if arg2 == "dex":
        if value < 3 or value > victim.get_max_train(merc.STAT_DEX):
            ch.send(
                "Dexterity range is 3 to %d.\n" % victim.get_max_train(merc.STAT_DEX)
            )
            return
        victim.perm_stat[merc.STAT_DEX] = value
        return
    if arg2 == "con":
        if value < 3 or value > victim.get_max_train(merc.STAT_CON):
            ch.send(
                "Constitution range is 3 to %d.\n" % victim.get_max_train(merc.STAT_CON)
            )
            return
        victim.perm_stat[merc.STAT_CON] = value
        return
    if "sex".startswith(arg2):
        if value < 0 or value > 2:
            ch.send("Sex range is 0 to 2.\n")
            return
        victim.sex = value
        if not victim.is_npc():
            victim.true_sex = value
        return
    if "class".startswith(arg2):
        if victim.is_npc():
            ch.send("Mobiles have no class.\n")
            return
        guild = state_checks.prefix_lookup(const.guild_table, arg3)
        if not guild:
            # Stock act_wiz.c 3468-3478: one line, the names joined by single spaces.
            ch.send(
                "Possible classes are: %s.\n" % " ".join(const.guild_table.keys())
            )
            return
        victim.guild = guild
        return
    if "level".startswith(arg2):
        if not victim.is_npc():
            ch.send("Not on PC's.\n")
            return
        if value < 0 or value > merc.MAX_LEVEL:
            ch.send("Level range is 0 to %d.\n" % merc.MAX_LEVEL)
            return
        victim.level = value
        return
    if "gold".startswith(arg2):
        victim.gold = value
        return
    if "silver".startswith(arg2):
        victim.silver = value
        return
    if "hp".startswith(arg2):
        if value < -10 or value > 30000:
            ch.send("Hp range is -10 to 30,000 hit points.\n")
            return
        victim.max_hit = value
        if not victim.is_npc():
            victim.perm_hit = value
        return
    if "mana".startswith(arg2):
        if value < 0 or value > 30000:
            ch.send("Mana range is 0 to 30,000 mana points.\n")
            return
        victim.max_mana = value
        if not victim.is_npc():
            victim.perm_mana = value
        return
    if "move".startswith(arg2):
        if value < 0 or value > 30000:
            ch.send("Move range is 0 to 30,000 move points.\n")
            return
        victim.max_move = value
        if not victim.is_npc():
            victim.perm_move = value
        return
    if "practice".startswith(arg2):
        if value < 0 or value > 250:
            ch.send("Practice range is 0 to 250 sessions.\n")
            return
        victim.practice = value  # ty: ignore[invalid-assignment] a PC-only field in the port: stock do_mset sets it on any character (act_wiz.c 3561); the port's Npc has none until this sets it
        return
    if "train".startswith(arg2):
        if value < 0 or value > 50:
            ch.send("Training session range is 0 to 50 sessions.\n")
            return
        victim.train = value  # ty: ignore[invalid-assignment] a PC-only field in the port: stock do_mset sets it on any character (act_wiz.c 3572); the port's Npc has none until this sets it
        return
    if "align".startswith(arg2):
        if value < -1000 or value > 1000:
            ch.send("Alignment range is -1000 to 1000.\n")
            return
        victim.alignment = value
        return
    if "thirst".startswith(arg2):
        if victim.is_npc():
            ch.send("Not on NPC's.\n")
            return
        if value < -1 or value > 100:
            ch.send("Thirst range is -1 to 100.\n")
            return
        cast("Pc", victim).condition[merc.COND_THIRST] = value  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        return
    if "drunk".startswith(arg2):
        if victim.is_npc():
            ch.send("Not on NPC's.\n")
            return
        if value < -1 or value > 100:
            ch.send("Drunk range is -1 to 100.\n")
            return
        cast("Pc", victim).condition[merc.COND_DRUNK] = value  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        return
    if "full".startswith(arg2):
        if victim.is_npc():
            ch.send("Not on NPC's.\n")
            return
        if value < -1 or value > 100:
            ch.send("Full range is -1 to 100.\n")
            return
        cast("Pc", victim).condition[merc.COND_FULL] = value  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        return
    if "hunger".startswith(arg2):
        if victim.is_npc():
            ch.send("Not on NPC's.\n")
            return
        if value < -1 or value > 100:
            ch.send("Full range is -1 to 100.\n")
            return
        cast("Pc", victim).condition[merc.COND_HUNGER] = value  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        return
    if "race".startswith(arg2):
        race = state_checks.prefix_lookup(const.race_table, arg3)
        # Stock race_lookup returns 0 both for no match and for race 0
        # ("unique"), and 0 is "not a valid race" (act_wiz.c 3663-3668).
        if not race or race is next(iter(const.race_table.values())):
            ch.send("That is not a valid race.\n")
            return
        if not victim.is_npc() and race.name not in const.pc_race_table:
            ch.send("That is not a valid player race.\n")
            return
        victim.race = race
        return
    if "group".startswith(arg2):
        if not victim.is_npc():
            ch.send("Only on NPCs.\n")
            return
        victim.group = value
        return
    # Generate usage message.
    ch.do_mset("")


api.register("mset", do_mset, pos=merc.POS_DEAD, level=merc.L2, log=merc.LOG_ALWAYS, show=1)
