from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, handler_game, instance, merc
from rom24.flags import ActFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)


def do_train(ctx: api.CommandCtx) -> None:
    """Stock act_move.c do_train: spend a training session at a trainer mob in the room.
    Raises a stat, or hit, mana or move points. With no argument it shows the sessions left. Players only."""
    ch = ctx.ch
    argument = ctx.arg
    stat = -1
    pOutput = ""
    if ch.is_npc():
        return
    # Stock act_move.c do_train breaks out of the people loop at the first
    # ACT_TRAIN mob (the newest arrival, since char_to_room prepends).
    trainer = None
    for mob_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a trainee in no room raises AttributeError here, as before: stock do_train (act_move.c 1485) walks the NULL in_room's people
        mob = instance.characters[mob_id]
        if mob.is_npc() and mob.act & ActFlag.TRAIN:
            trainer = mob
            break

    if not trainer:
        ch.send("You can't do that here.\n")
        return
    if not argument:
        ch.send("You have %d training sessions.\n" % cast("Pc", ch).train)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        argument = "foo"
    # Stock compares the stat name with str_cmp, which ignores case.
    argument = argument.lower()
    cost = 1
    if argument == "str":
        if ch.guild.attr_prime == merc.STAT_STR:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            cost = 1
        stat = merc.STAT_STR
        pOutput = "strength"
    elif argument == "int":
        if ch.guild.attr_prime == merc.STAT_INT:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            cost = 1
        stat = merc.STAT_INT
        pOutput = "intelligence"
    elif argument == "wis":
        if ch.guild.attr_prime == merc.STAT_WIS:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            cost = 1
        stat = merc.STAT_WIS
        pOutput = "wisdom"
    elif argument == "dex":
        if ch.guild.attr_prime == merc.STAT_DEX:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            cost = 1
        stat = merc.STAT_DEX
        pOutput = "dexterity"
    elif argument == "con":
        if ch.guild.attr_prime == merc.STAT_CON:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            cost = 1
        stat = merc.STAT_CON
        pOutput = "constitution"
    elif argument == "hp":
        cost = 1
        if cost > cast("Pc", ch).train:  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
            ch.send("You don't have enough training sessions.\n")
            return
        cast("Pc", ch).train -= cost  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        ch.perm_hit += 10
        ch.max_hit += 10
        ch.hit += 10
        handler_game.act("Your durability increases!", ch, None, None, merc.TO_CHAR)
        handler_game.act("$n's durability increases!", ch, None, None, merc.TO_ROOM)
        return
    elif argument == "mana":
        cost = 1
        if cost > cast("Pc", ch).train:  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
            ch.send("You don't have enough training sessions.\n")
            return
        cast("Pc", ch).train -= cost  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        ch.perm_mana += 10
        ch.max_mana += 10
        ch.mana += 10
        handler_game.act("Your power increases!", ch, None, None, merc.TO_CHAR)
        handler_game.act("$n's power increases!", ch, None, None, merc.TO_ROOM)
        return
    else:
        ch.send("You can train:")
        if ch.perm_stat[merc.STAT_STR] < ch.get_max_train(merc.STAT_STR):
            ch.send(" str")
        if ch.perm_stat[merc.STAT_INT] < ch.get_max_train(merc.STAT_INT):
            ch.send(" int")
        if ch.perm_stat[merc.STAT_WIS] < ch.get_max_train(merc.STAT_WIS):
            ch.send(" wis")
        if ch.perm_stat[merc.STAT_DEX] < ch.get_max_train(merc.STAT_DEX):
            ch.send(" dex")
        if ch.perm_stat[merc.STAT_CON] < ch.get_max_train(merc.STAT_CON):
            ch.send(" con")
        # Stock act_move.c do_train (1554-1569): strcat(buf, ".\n\r"). The
        # buffer always ends in "mana", so stock's "nothing left to train"
        # branch never runs.
        ch.send(" hp mana.\n")
        return
    if ch.perm_stat[stat] >= ch.get_max_train(stat):
        handler_game.act(
            "Your $T is already at maximum.", ch, None, pOutput, merc.TO_CHAR
        )
        return
    if cost > cast("Pc", ch).train:  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        ch.send("You don't have enough training sessions.\n")
        return
    cast("Pc", ch).train -= cost  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    ch.perm_stat[stat] += 1
    handler_game.act("Your $T increases!", ch, None, pOutput, merc.TO_CHAR)
    handler_game.act("$n's $T increases!", ch, None, pOutput, merc.TO_ROOM)
    return


api.register("train", do_train, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
