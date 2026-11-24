import logging

logger = logging.getLogger(__name__)

from rom24 import comm
from rom24 import game_utils
from rom24 import merc
from rom24 import const
from rom24 import interp
from rom24 import nanny
from rom24 import handler_ch
from rom24 import api
from rom24.miniboa import terminal


def do_whois(ctx):
    ch = ctx.ch
    argument = ctx.arg
    found = False
    argument, arg = game_utils.read_word(argument)

    if not arg:
        ch.send("You must provide a name.\n")
        return
    output = game_utils.Buffer()  # stock act_info.c 1827, one add a line (1874)
    for d in merc.descriptor_list[:]:
        if not d.is_connected(nanny.con_playing) or not ch.can_see(d.character):
            continue
        wch = handler_ch.CH(d)
        if not ch.can_see(wch):
            continue
        if wch.name.lower().startswith(arg):  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
            found = True
            # work out the printing
            guild = wch.guild.who_name  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
            if wch.level == merc.MAX_LEVEL - 0:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "IMP"
            elif wch.level == merc.MAX_LEVEL - 1:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "CRE"
            elif wch.level == merc.MAX_LEVEL - 2:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "SUP"
            elif wch.level == merc.MAX_LEVEL - 3:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "DEI"
            elif wch.level == merc.MAX_LEVEL - 4:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "GOD"
            elif wch.level == merc.MAX_LEVEL - 5:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "IMM"
            elif wch.level == merc.MAX_LEVEL - 6:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "DEM"
            elif wch.level == merc.MAX_LEVEL - 7:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "ANG"
            elif wch.level == merc.MAX_LEVEL - 8:  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                guild = "AVA"
            # a little formatting */
            output.add(
                "[[%2d %6s %s]] %s%s%s%s%s%s%s%s\n"
                % (
                    wch.level,  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                    (
                        const.pc_race_table[wch.race.name].who_name  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                        if wch.race.name in const.pc_race_table  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                        else "     "
                    ),
                    guild,
                    ("(Incog) " if wch.incog_level >= merc.LEVEL_HERO else ""),  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                    ("(Wizi) " if wch.invis_level >= merc.LEVEL_HERO else ""),  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                    wch.clan.who_name if wch.clan else "",  # ty: ignore[missing-union-attribute, redundant-condition] a playing descriptor (con_playing, checked above) has a character; and clan is a clan_type (a non-empty namedtuple), so the test is always true and an unclanned player shows the empty who_name, as before
                    ("[[AFK]] " if wch.comm.is_set(merc.COMM_AFK) else ""),  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                    ("(KILLER) " if wch.act.is_set(merc.PLR_KILLER) else ""),  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                    ("(THIEF) " if wch.act.is_set(merc.PLR_THIEF) else ""),  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                    wch.name,  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                    # Stock act_info.c 1873 copies the title as it is.
                    ("" if wch.is_npc() else terminal.as_typed(wch.title)),  # ty: ignore[missing-union-attribute] a playing descriptor (con_playing, checked above) has a character, and a player has a guild (nanny's class choice); a None raises AttributeError, as before
                )
            )

    if not found:
        ch.send("No one of that name is playing.\n")
        return

    comm.page_to_char(output.string, ch)


api.register("whois", do_whois, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
