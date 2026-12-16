from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, hooks, instance, magic, merc, skills
from rom24.flags import ActFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc

logger = logging.getLogger(__name__)

def do_gain(ctx: api.CommandCtx) -> None:
    """Stock skills.c do_gain: with a trainer in the room, "list" shows what you can buy; "convert" turns
    10 practices into 1 train; "points" trades 2 trains for 1 less creation point; a name buys that
    group or skill. Players only.
    """
    ch = ctx.ch
    argument = ctx.arg
    if ch.is_npc():
        return
    ch = cast("Pc", ch)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    # find a trainer: stock breaks out at the first ACT_GAIN mob, and then
    # refuses if ch cannot see that one.
    trainer = None
    for t_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_gain (skills.c 55) walks the NULL in_room's people
        t = instance.characters[t_id]
        if t.is_npc() and t.act & ActFlag.GAIN:
            trainer = t
            break
    if not trainer or not ch.can_see(trainer):
        ch.send("You can't do that here.\n")
        return
    argmod, arg = game_utils.read_word(argument)
    if not arg:
        trainer.do_say("Pardon me?")
        return
    if "list".startswith(arg):
        col = 0
        ch.send(
            "%-18s %-5s %-18s %-5s %-18s %-5s\n"
            % ("group", "cost", "group", "cost", "group", "cost")
        )
        for gn, group in const.group_table.items():
            if gn not in ch.group_known and ch.guild.cost_of(group) > 0:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                ch.send("%-18s %-5d " % (group.name, ch.guild.cost_of(group)))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                col += 1
                if (col % 3) == 0:
                    ch.send("\n")
        if (col % 3) != 0:
            ch.send("\n")
        ch.send("\n")
        col = 0
        ch.send(
            "%-18s %-5s %-18s %-5s %-18s %-5s\n"
            % ("skill", "cost", "skill", "cost", "skill", "cost")
        )

        for sn, skill in const.skill_table.items():
            if (
                not ch.learned.get(sn, 0)  # stock !learned[sn]: 0 is not known
                and ch.guild.rating_of(skill) > 0  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                and (skill.spell_fun is None or skill.spell_fun == magic.spell_null)
            ):
                ch.send(
                    "%-18s %-5d "
                    % (const.skill_table[sn].name, ch.guild.rating_of(skill))  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
                )
                col += 1
                if (col % 3) == 0:
                    ch.send("\n")
        if (col % 3) != 0:
            ch.send("\n")
        return

    if "convert".startswith(arg):
        if ch.practice < 10:
            handler_game.act(
                "$N tells you 'You are not yet ready.'", ch, None, trainer, merc.TO_CHAR
            )
            return
        handler_game.act(
            "$N helps you apply your practice to training",
            ch,
            None,
            trainer,
            merc.TO_CHAR,
        )
        ch.practice -= 10
        ch.train += 1
        return

    if "points".startswith(arg):
        if ch.train < 2:
            handler_game.act(
                "$N tells you 'You are not yet ready.'", ch, None, trainer, merc.TO_CHAR
            )
            return

        if ch.points <= 40:
            handler_game.act(
                "$N tells you 'There would be no point in that.'",
                ch,
                None,
                trainer,
                merc.TO_CHAR,
            )
            return
        handler_game.act(
            "$N trains you, and you feel more at ease with your skills.",
            ch,
            None,
            trainer,
            merc.TO_CHAR,
        )
        ch.train -= 2
        ch.points -= 1
        ch.exp = hooks.exp_for_level(ch, ch.level)
        return
    # else add a group/skill. Stock finds both by prefix, and takes a group
    # only when `gn > 0`: group 0, "rom basics", is never gained.
    gn = skills.group_lookup(argument)
    if gn is not None and gn.name != "rom basics":
        if gn.name in ch.group_known:
            handler_game.act(
                "$N tells you 'You already know that group!'",
                ch,
                None,
                trainer,
                merc.TO_CHAR,
            )
            return
        if ch.guild.cost_of(gn) <= 0:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            handler_game.act(
                "$N tells you 'That group is beyond your powers.'",
                ch,
                None,
                trainer,
                merc.TO_CHAR,
            )
            return

        if ch.train < ch.guild.cost_of(gn):  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            handler_game.act(
                "$N tells you 'You are not yet ready for that group.'",
                ch,
                None,
                trainer,
                merc.TO_CHAR,
            )
            return

        # add the group
        ch.gn_add(gn)
        handler_game.act(
            "$N trains you in the art of $t", ch, gn.name, trainer, merc.TO_CHAR
        )
        ch.train -= ch.guild.cost_of(gn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        return

    sn = handler_magic.skill_lookup(argument)
    if sn is not None:
        sn = const.skill_table[sn]
        if sn.spell_fun is not None and sn.spell_fun != magic.spell_null:
            handler_game.act(
                "$N tells you 'You must learn the full group.'",
                ch,
                None,
                trainer,
                merc.TO_CHAR,
            )
            return
        if ch.learned.get(sn.name, 0):  # stock learned[sn]: 0 is not known
            handler_game.act(
                "$N tells you 'You already know that skill!'",
                ch,
                None,
                trainer,
                merc.TO_CHAR,
            )
            return
        if ch.guild.rating_of(sn) <= 0:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            handler_game.act(
                "$N tells you 'That skill is beyond your powers.'",
                ch,
                None,
                trainer,
                merc.TO_CHAR,
            )
            return
        if ch.train < ch.guild.rating_of(sn):  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            handler_game.act(
                "$N tells you 'You are not yet ready for that skill.'",
                ch,
                None,
                trainer,
                merc.TO_CHAR,
            )
            return
        # add the skill
        ch.learned[sn.name] = 1
        handler_game.act(
            "$N trains you in the art of $t", ch, sn.name, trainer, merc.TO_CHAR
        )
        ch.train -= ch.guild.rating_of(sn)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        return

    handler_game.act(
        "$N tells you 'I do not understand...'", ch, None, trainer, merc.TO_CHAR
    )
    return


api.register("gain", do_gain, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
