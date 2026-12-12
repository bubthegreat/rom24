from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import state_checks
from rom24 import merc
from rom24 import interp
from rom24 import game_utils
from rom24.miniboa import terminal
from rom24.flags import CommFlag, PlrFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc


def do_score(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    # Stock act_info.c 1407-1412 on the game clock (current_time). get_age
    # (merc.h GET_AGE) works on any character; an Npc keeps no played or
    # logon, so it reads as just created (played 0, logon now).
    played = getattr(ch, "played", 0)
    logon = getattr(ch, "logon", merc.current_time)
    ch.send(
        "You are %s%s, level %d, %d years old (%d hours).\n"
        % (
            # Stock act_info.c 1407-1408 copies the name and the title as
            # they are. A switched immortal's ch is the mob, whose name
            # `string` can set.
            terminal.as_typed(ch.name),
            "" if ch.is_npc() else terminal.as_typed(cast("Pc", ch).title),  # Pc: is_npc() on the line (see Living.is_npc)
            ch.level,
            17 + game_utils.c_div(played + merc.current_time - logon, 72000),
            game_utils.c_div(played + (merc.current_time - logon), 3600),
        )
    )

    if ch.trust != ch.level:
        ch.send("You are trusted at level %d.\n" % ch.trust)
    ch.send(
        "Race: %s  Sex: %s  Class: %s\n"
        % (
            ch.race.name,
            "sexless" if ch.sex == 0 else "male" if ch.sex == 1 else "female",
            "mobile" if ch.is_npc() else ch.guild.name,  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        )
    )
    ch.send(
        "You have %d/%d hit, %d/%d mana, %d/%d movement.\n"
        % (ch.hit, ch.max_hit, ch.mana, ch.max_mana, ch.move, ch.max_move)
    )
    ch.send(
        "You have %d practices and %d training sessions.\n"
        # An Npc keeps neither; stock's are 0 for a mob.
        % (getattr(ch, "practice", 0), getattr(ch, "train", 0))
    )
    ch.send(
        "You are carrying %d/%d items with weight %ld/%d pounds.\n"
        % (
            ch.carry_number,
            ch.can_carry_n(),
            game_utils.c_div(state_checks.get_carry_weight(ch), 10),
            game_utils.c_div(ch.can_carry_w(), 10),
        )
    )
    ch.send(
        "Str: %d(%d)  Int: %d(%d)  Wis: %d(%d)  Dex: %d(%d)  Con: %d(%d)\n"
        % (
            ch.perm_stat[merc.STAT_STR],
            ch.stat(merc.STAT_STR),
            ch.perm_stat[merc.STAT_INT],
            ch.stat(merc.STAT_INT),
            ch.perm_stat[merc.STAT_WIS],
            ch.stat(merc.STAT_WIS),
            ch.perm_stat[merc.STAT_DEX],
            ch.stat(merc.STAT_DEX),
            ch.perm_stat[merc.STAT_CON],
            ch.stat(merc.STAT_CON),
        )
    )

    ch.send(
        "You have scored %d exp, and have %ld gold and %ld silver coins.\n"
        % (ch.exp, ch.gold, ch.silver)
    )
    # RT shows exp to level
    if not ch.is_npc() and ch.level < merc.LEVEL_HERO:
        ch.send(
            "You need %d exp to level.\n"
            % ((ch.level + 1) * ch.exp_per_level(cast("Pc", ch).points) - ch.exp)  # Pc: not is_npc() above (see Living.is_npc)
        )
    ch.send("Wimpy set to %d hit points.\n" % ch.wimpy)
    if not ch.is_npc() and cast("Pc", ch).condition[merc.COND_DRUNK] > 10:  # Pc: is_npc() on the line (see Living.is_npc)
        ch.send("You are drunk.\n")
    if not ch.is_npc() and cast("Pc", ch).condition[merc.COND_THIRST] == 0:  # Pc: is_npc() on the line (see Living.is_npc)
        ch.send("You are thirsty.\n")
    if not ch.is_npc() and cast("Pc", ch).condition[merc.COND_HUNGER] == 0:  # Pc: is_npc() on the line (see Living.is_npc)
        ch.send("You are hungry.\n")

    if ch.position == merc.POS_DEAD:
        ch.send("You are DEAD!!\n")
    elif ch.position == merc.POS_MORTAL:
        ch.send("You are mortally wounded.\n")
    elif ch.position == merc.POS_INCAP:
        ch.send("You are incapacitated.\n")
    elif ch.position == merc.POS_STUNNED:
        ch.send("You are stunned.\n")
    elif ch.position == merc.POS_SLEEPING:
        ch.send("You are sleeping.\n")
    elif ch.position == merc.POS_RESTING:
        ch.send("You are resting.\n")
    elif ch.position == merc.POS_SITTING:
        ch.send("You are sitting.\n")
    elif ch.position == merc.POS_STANDING:
        ch.send("You are standing.\n")
    elif ch.position == merc.POS_FIGHTING:
        ch.send("You are fighting.\n")
    # print AC values
    if ch.level >= 25:
        ch.send(
            "Armor: pierce: %d  bash: %d  slash: %d  magic: %d\n"
            % (
                state_checks.GET_AC(ch, merc.AC_PIERCE),
                state_checks.GET_AC(ch, merc.AC_BASH),
                state_checks.GET_AC(ch, merc.AC_SLASH),
                state_checks.GET_AC(ch, merc.AC_EXOTIC),
            )
        )
    for i in range(4):
        temp = ""
        if i == merc.AC_PIERCE:
            temp = "piercing"
        elif i == merc.AC_BASH:
            temp = "bashing"
        elif i == merc.AC_SLASH:
            temp = "slashing"
        elif i == merc.AC_EXOTIC:
            temp = "magic"
        else:
            temp = "error"
        ch.send("You are ")

        if state_checks.GET_AC(ch, i) >= 101:
            ch.send("hopelessly vulnerable to %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= 80:
            ch.send("defenseless against %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= 60:
            ch.send("barely protected from %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= 40:
            ch.send("slightly armored against %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= 20:
            ch.send("somewhat armored against %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= 0:
            ch.send("armored against %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= -20:
            ch.send("well-armored against %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= -40:
            ch.send("very well-armored against %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= -60:
            ch.send("heavily armored against %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= -80:
            ch.send("superbly armored against %s.\n" % temp)
        elif state_checks.GET_AC(ch, i) >= -100:
            ch.send("almost invulnerable to %s.\n" % temp)
        else:
            ch.send("divinely armored against %s.\n" % temp)

    # RT wizinvis and holy light
    if ch.is_immortal():
        ch.send("Holy Light: ")
        if ch.act & PlrFlag.HOLYLIGHT:
            ch.send("on")
        else:
            ch.send("off")

        if ch.invis_level:
            ch.send("  Invisible: level %d" % ch.invis_level)
        if ch.incog_level:
            ch.send("  Incognito: level %d" % ch.incog_level)
        ch.send("\n")

    if ch.level >= 15:
        ch.send(
            "Hitroll: %d  Damroll: %d.\n"
            % (state_checks.GET_HITROLL(ch), state_checks.GET_DAMROLL(ch))
        )
    if ch.level >= 10:
        ch.send("Alignment: %d.  " % ch.alignment)
    ch.send("You are ")
    if ch.alignment > 900:
        ch.send("angelic.\n")
    elif ch.alignment > 700:
        ch.send("saintly.\n")
    elif ch.alignment > 350:
        ch.send("good.\n")
    elif ch.alignment > 100:
        ch.send("kind.\n")
    elif ch.alignment > -100:
        ch.send("neutral.\n")
    elif ch.alignment > -350:
        ch.send("mean.\n")
    elif ch.alignment > -700:
        ch.send("evil.\n")
    elif ch.alignment > -900:
        ch.send("demonic.\n")
    else:
        ch.send("satanic.\n")

    if ch.comm & CommFlag.SHOW_AFFECTS:
        ch.do_affects("")


api.register("score", do_score, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
