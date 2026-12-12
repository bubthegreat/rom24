from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

logger = logging.getLogger(__name__)

from rom24 import comm
from rom24 import game_utils
from rom24 import merc
from rom24 import const
from rom24 import interp
from rom24 import nanny
from rom24 import tables
from rom24 import state_checks
from rom24 import handler_ch
from rom24 import api
from rom24 import hooks
from rom24.miniboa import terminal
from rom24.flags import CommFlag, PlrFlag

if TYPE_CHECKING:
    from rom24.const import Guild, Race
    from rom24.handler_pc import Pc
    from rom24.living import Living
    from rom24.tables import clan_type

# New 'who' command originally by Alander of Rivers of Mud.
def do_who(ctx: api.CommandCtx) -> None:
    ch = ctx.ch
    argument = ctx.arg
    fClassRestrict = False
    fClanRestrict = False
    fClan = False
    fRaceRestrict = False
    fImmortalOnly = False
    # Set default arguments.
    iLevelLower = 0
    iLevelUpper = merc.MAX_LEVEL
    rgfClass: dict[str, bool | Guild] = {k: False for k, g in const.guild_table.items()}
    rgfRace: dict[str, bool | Race] = {k: False for k, r in const.pc_race_table.items()}
    rgfClan: dict[str, bool | clan_type] = {k: False for k, r in tables.clan_table.items()}

    # Parse arguments.
    nNumber = 0
    while True:
        argument, arg = game_utils.read_word(argument)
        if not arg:
            break
        # Stock act_info.c 1938-1999: is_number allows a sign (atoi reads
        # it), and class_lookup, race_lookup and clan_lookup (handler.c
        # 237 and 116, lookup.c 52) each take the first name the word
        # prefixes, in table order.
        if game_utils.is_number(arg):
            nNumber += 1
            if nNumber == 1:
                iLevelLower = game_utils.atoi(arg)
            elif nNumber == 2:
                iLevelUpper = game_utils.atoi(arg)
            else:
                ch.send("Only two level numbers allowed.\n")
                return
        else:
            # Look for classes to turn on.
            if "immortals".startswith(arg):
                fImmortalOnly = True
            else:
                guild = state_checks.prefix_lookup(const.guild_table, arg)
                if not guild:
                    # race_lookup searches every race; only a PC race
                    # (not "unique", index 0) restricts.
                    race = state_checks.prefix_lookup(const.race_table, arg)
                    if not race or race.name not in const.pc_race_table:
                        if "clan".startswith(arg):
                            fClan = True
                        else:
                            clan = state_checks.prefix_lookup(tables.clan_table, arg)
                            if clan:
                                fClanRestrict = True
                                rgfClan[clan.name] = clan
                            else:
                                ch.send("That's not a valid race, class, or clan.\n")
                                return
                    else:
                        fRaceRestrict = True
                        rgfRace[race.name] = race
                else:
                    fClassRestrict = True
                    rgfClass[guild.name] = guild

    # Now show matching chars.
    nMatch = 0
    output = game_utils.Buffer()  # stock act_info.c 2007, one add a line (2072)
    for d in merc.descriptor_list:
        # Check for match against restrictions.
        # Don't use trust as that exposes trusted mortals.
        if not d.is_connected(nanny.con_playing) or not ch.can_see(cast("Living", d.character)):  # Living: the con_playing test before the `or` (a playing descriptor holds its character)
            continue

        wch = cast("Living", handler_ch.CH(d))  # Living: the test above skipped every descriptor that is not playing; a playing descriptor holds its character (and, while switched, its original)

        if not ch.can_see(wch):
            continue

        if (
            wch.level < iLevelLower
            or wch.level > iLevelUpper
            or (fImmortalOnly and wch.level < merc.LEVEL_IMMORTAL)
            or (fClassRestrict and not rgfClass[wch.guild.name])  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            or (fRaceRestrict and not rgfRace[wch.race.name])
            or (fClan and not wch.is_clan())
            or (fClanRestrict and not rgfClan[wch.clan.name])
        ):
            continue

        nMatch += 1

        # Figure out what to print for class.
        guild = wch.guild.who_name  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        if wch.level == merc.MAX_LEVEL - 0:
            guild = "IMP"
        elif wch.level == merc.MAX_LEVEL - 1:
            guild = "CRE"
        elif wch.level == merc.MAX_LEVEL - 2:
            guild = "SUP"
        elif wch.level == merc.MAX_LEVEL - 3:
            guild = "DEI"
        elif wch.level == merc.MAX_LEVEL - 4:
            guild = "GOD"
        elif wch.level == merc.MAX_LEVEL - 5:
            guild = "IMM"
        elif wch.level == merc.MAX_LEVEL - 6:
            guild = "DEM"
        elif wch.level == merc.MAX_LEVEL - 7:
            guild = "ANG"
        elif wch.level == merc.MAX_LEVEL - 8:
            guild = "AVA"
        # a little formatting
        output.add(
            "[[%2d %6s %s]] %s%s%s%s%s%s%s%s%s\n"
            % (
                wch.level,
                const.pc_race_table[wch.race.name].who_name
                if wch.race.name in const.pc_race_table
                else "     ",
                guild,
                "(Incog) " if wch.incog_level >= merc.LEVEL_HERO else "",
                "(Wizi) " if wch.invis_level >= merc.LEVEL_HERO else "",
                wch.clan.who_name,
                "[[AFK]] " if wch.comm & CommFlag.AFK else "",
                "(KILLER) " if wch.act & PlrFlag.KILLER else "",
                "(THIEF) " if wch.act & PlrFlag.THIEF else "",
                terminal.as_typed(hooks.marks(wch)),
                wch.name,
                # Stock act_info.c 2071 copies the title as it is.
                "" if wch.is_npc() else terminal.as_typed(cast("Pc", wch).title),  # Pc: is_npc() on the line (see Living.is_npc)
            )
        )
    output.add("\nPlayers found: %d\n" % nMatch)
    comm.page_to_char(output.string, ch)
    return


api.register("who", do_who, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
