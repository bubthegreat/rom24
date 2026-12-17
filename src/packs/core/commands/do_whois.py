from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, const, game_utils, handler_ch, hooks, merc, nanny
from rom24.flags import CommFlag, PlrFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)


def do_whois(ctx: api.CommandCtx) -> None:
    """List visible players whose name starts with the argument, in the format of the who list.
    Immortal levels show as a rank name such as IMP or GOD."""
    ch = ctx.ch
    argument = ctx.arg
    found = False
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("You must provide a name.\n")
        return
    output = game_utils.Buffer()  # stock act_info.c 1827, one add a line (1874)
    for d in merc.descriptor_list[:]:
        if not d.is_connected(nanny.con_playing) or not ch.can_see(
            cast("Living", d.character)
        ):  # Living: the con_playing test before the `or` (a playing descriptor holds its character)
            continue
        wch = cast(
            "Living", handler_ch.CH(d)
        )  # Living: the test above skipped every descriptor that is not playing; a playing descriptor holds its character (and, while switched, its original)
        if not ch.can_see(wch):
            continue
        if wch.name.lower().startswith(arg):
            found = True
            # work out the printing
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
            # a little formatting */
            output.add(
                "[[%2d %6s %s]] %s%s%s%s%s%s%s%s%s\n"
                % (
                    wch.level,
                    (const.pc_race_table[wch.race.name].who_name if wch.race.name in const.pc_race_table else "     "),
                    guild,
                    ("(Incog) " if wch.incog_level >= merc.LEVEL_HERO else ""),
                    ("(Wizi) " if wch.invis_level >= merc.LEVEL_HERO else ""),
                    wch.clan.who_name
                    if wch.clan
                    else "",  # clan is a clan_type, always true: an unclanned player shows the empty who_name, as before
                    ("[[AFK]] " if wch.comm & CommFlag.AFK else ""),
                    ("(KILLER) " if wch.act & PlrFlag.KILLER else ""),
                    ("(THIEF) " if wch.act & PlrFlag.THIEF else ""),
                    terminal.as_typed(hooks.marks(wch)),
                    wch.name,
                    # Stock act_info.c 1873 copies the title as it is.
                    (
                        "" if wch.is_npc() else terminal.as_typed(cast("Pc", wch).title)
                    ),  # Pc: is_npc() on the line (see Living.is_npc)
                )
            )

    if not found:
        ch.send("No one of that name is playing.\n")
        return

    comm.page_to_char(output.string, ch)


api.register("whois", do_whois, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
