"""Who is playing, in KBK (act_info.c do_who, do_whois, do_ratings).

Left out until the empire is here: an empire's rank in a line, and the
empire's filters
(anathema, bloodoath, citizen, leader); a disguised one's own name
(original_name) is its name. KBK's PLR_CRIMINAL ("(WANTED) ", `who
wanted`) has the bit of the engine's own omni flag here, so nobody is
wanted yet. A permanent ghost shows "(Ghost) " (hooks.marks) before its
name, as in stock's `who`.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast

from rom24 import api, comm, const, game_utils, handler_ch, handler_game, hooks, merc, nanny, state_checks
from rom24.flags import CommFlag, PlrFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living

# merc.h PLR_HEROIMM and PLR_MORON (flags/cmds_info_config_flags.py adds them too).
HEROIMM = api.flag(api.PlrFlag, "heroimm", 1 << 12)
MORON = api.flag(api.PlrFlag, "moron", 1 << 21)
BUILDER = api.flag(api.CommFlag, "builder", 1 << 23)  # merc.h COMM_BUILDER (flags/cmds_info_flags.py)
MIN_LEVEL_TO_PK = 10  # merc.h 2015
GODS = {60: "IMP", 59: "CRE", 58: "SUP", 57: "DEI", 56: "GOD", 55: "IMM", 54: "DEM", 53: "ANG", 52: "AVA"}


def kbk(ch: Living) -> Any:  # noqa: ANN401 KBK's section of a player (sections.py)
    return cast("Pc", ch).packs["kbk"]


def held(ch: Living, field: str, default: object) -> object:
    """A field of KBK's section of a player, or its default when the section
    does not keep it yet (cabals, disguises)."""
    return default if ch.is_npc() else getattr(kbk(ch), field, default)


def is_ghost(ch: Living) -> bool:
    """KBK ch->ghost > 0: the short ghost (Player.ghost_timer), or this
    pack's permanent ghost (hooks/ghosts.py)."""
    return bool(held(ch, "ghost", "")) or cast("int", held(ch, "ghost_timer", 0)) > 0


def is_newbie(ch: Living) -> bool:
    """KBK act_info.c isNewbie 4442-4451."""
    return bool(held(ch, "newbie", False))


def can_pk(ch: Living, victim: Living) -> bool:
    """KBK handler.c can_pk 1089-1108 (is_ghost: KBK's ghost)."""
    if ch is victim:
        return True
    if ch.is_npc() or victim.is_npc() or is_ghost(ch) or is_ghost(victim):
        return False
    if ch.level < MIN_LEVEL_TO_PK or victim.level < MIN_LEVEL_TO_PK:
        return False
    return not is_newbie(victim) and not is_newbie(ch)


def cabal(ch: Living) -> str:
    """KBK ch->cabal (lib/cabals_helpers.py)."""
    return cast("str", api.pack_module("kbk/lib/cabals_helpers.py").of(ch))


def own_name(ch: Living) -> str:
    """KBK's original_name: one's name under a disguise."""
    return cast("str", held(ch, "original_name", "")) or ch.name


def cloaked(ch: Living) -> bool:
    return bool(ch.is_affected("cloak"))


def who_class(wch: Living) -> str:
    """The class's who_name, or an immortal's rank."""
    return GODS.get(wch.level, cast("const.Guild", wch.guild).who_name)


def race_name(wch: Living) -> str:
    return const.pc_race_table[wch.race.name].who_name if wch.race.name in const.pc_race_table else "     "


def titles(wch: Living) -> str:
    """The title and the extra title, as typed."""
    if wch.is_npc():
        return ""
    return terminal.as_typed(cast("Pc", wch).title) + cast("str", terminal.as_typed(held(wch, "extitle", "")))


def players(ch: Living) -> list[Living]:
    """Each playing descriptor whose character ``ch`` can see, and the one it
    stands for (its original while switched)."""
    found = []
    for d in merc.descriptor_list:
        if not d.is_connected(nanny.con_playing) or not ch.can_see(cast("Living", d.character)):
            continue
        wch = cast("Living", handler_ch.CH(d))  # Living: a playing descriptor holds its character
        if ch.can_see(wch):
            found.append(wch)
    return found


def un_duo(ch: Living) -> None:
    """KBK act_move.c un_duo 2366-2376."""
    if ch.is_affected("duo dimension"):
        ch.affect_strip("duo dimension")
        handler_game.act("$n pops back into existence.", ch, None, None, merc.TO_ROOM)
        ch.send("You step back into three dimensions.\n")
        state_checks.WAIT_STATE(ch, 2)


def line(ch: Living, wch: Living, full: bool, who: bool) -> str:
    """One line of `who` (``who``) or `whois`. ``full`` is the form one sees
    of an immortal, of oneself, or as an immortal (act_info.c 3138-3186,
    2793-2857)."""
    bounty = cast("int", held(wch, "bounty", 0))
    mark = terminal.as_typed(hooks.marks(wch))
    parts = [
        "(PK) " if can_pk(ch, wch) else "",
        "[[C]] " if who and cloaked(wch) else "",
        "(Incog) " if wch.incog_level >= merc.LEVEL_HERO else "",
        "(Wizi) " if wch.invis_level >= merc.LEVEL_HERO else "",
        terminal.as_typed(api.pack_module("kbk/lib/cabals_helpers.py").row(cabal(wch)).who_name),
        "[[AFK]] " if wch.comm & CommFlag.AFK else "",
    ]
    if full:
        parts += [
            "(MORON) " if ch.trust >= 57 and wch.act & MORON else "",
            "(%d gp) " % bounty if bounty else "",
            "(THIEF) " if wch.act & PlrFlag.THIEF else "",
            "(NEWBIE) " if is_newbie(wch) else "",
        ]
        history = " *" if ch.trust >= 52 and held(wch, "history", "") else "  " if ch.trust >= 52 else ""
        rank = "[[%2d %5s %s%s]] " % (wch.level, race_name(wch), who_class(wch), history)
        name = own_name(wch)
    else:
        parts += [
            "(%d gp) " % bounty if bounty else "",
            "(THIEF) " if wch.act & PlrFlag.THIEF else "",
            "(NEWBIE) " if is_newbie(wch) else "",
        ]
        rank = "[[%2d %5s %s]] " % (wch.level, race_name(wch), who_class(wch))
        name = own_name(wch) if who and cabal(ch) == "ancient" and cloaked(wch) else wch.name if who else own_name(wch)
    return rank + "".join(parts) + mark + name + titles(wch) + "\n"


@api.command("who", pos=merc.POS_DEAD, override=True)
def do_who(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_who 2869-3194: `who [immortals|pk|newbie|<race>]`,
    and a class for an immortal. One who wears the cloak of Ancient is
    hidden from mortals."""
    ch = ctx.ch
    argument = ctx.arg
    immortal_only = pk_only = newbie_only = builder_only = criminal_only = False
    races: set[str] = set()
    guilds: set[str] = set()
    cabals: set[str] = set()
    un_duo(ch)
    while True:
        argument, arg = game_utils.read_word(argument)
        if not arg:
            break
        if game_utils.is_number(arg):
            ch.send("That's not a valid race or cabal.\n")
            return
        if "immortals".startswith(arg):
            immortal_only = True
        elif arg == "isafuckingidiot":
            ch.send("You.\n")
            return
        elif arg == "group":
            ch.send("Who group disabled.\n")
            return
        elif "pk".startswith(arg):
            pk_only = True
        elif "wanted".startswith(arg) or "criminal".startswith(arg):
            criminal_only = True
        elif "builder".startswith(arg) and ch.is_immortal():
            builder_only = True
        elif "newbie".startswith(arg):
            newbie_only = True
        else:
            guild = state_checks.prefix_lookup(const.guild_table, arg)
            if guild:
                if not ch.is_immortal():
                    ch.send("That's not a valid race or cabal.\n")
                    return
                guilds.add(guild.name)
                continue
            race = state_checks.prefix_lookup(const.race_table, arg)
            if race and race.name in const.pc_race_table:
                races.add(race.name)
                continue
            found = api.pack_module("kbk/lib/cabals_helpers.py").lookup(arg)
            if not found:
                ch.send("That's not a valid race or cabal.\n")
                return
            if found != cabal(ch) and not ch.is_immortal():
                ch.send("You're not a member of that cabal.\n")
                return
            cabals.add(found)

    matches = 0
    prowl = False
    output = game_utils.Buffer()
    for wch in players(ch):
        if not ch.is_immortal() and cloaked(wch) and ch is not wch and not (cabal(ch) == "ancient" and held(ch, "induct", 0) == 5):
            prowl = prowl or can_pk(ch, wch)
            if cabal(ch) != "ancient":
                continue
        if (
            (immortal_only and wch.level < merc.LEVEL_IMMORTAL and not wch.act & HEROIMM)
            or (pk_only and not can_pk(ch, wch))
            or (guilds and (not wch.guild or wch.guild.name not in guilds))
            or (races and wch.race.name not in races)
            or criminal_only
            or (builder_only and not wch.comm & BUILDER)
            or (newbie_only and not is_newbie(wch))
            or (cabals and cabal(wch) not in cabals)
        ):
            continue
        matches += 1
        full = wch.level >= 52 or ch.is_immortal() or wch is ch or bool(wch.act & HEROIMM)
        output.add(line(ch, wch, full, True))
    output.add("Players found: %d\n" % matches)
    if prowl:
        output.add("Ancient is on the prowl.\n")
    comm.page_to_char(output.string, ch)


@api.command("whois", pos=merc.POS_DEAD, override=True)
def do_whois(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_whois 2722-2864."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Whois who?\n")
        return
    found = False
    output = game_utils.Buffer()
    for wch in players(ch):
        if wch.name != own_name(wch):
            if ch.is_immortal() or (cloaked(wch) and cabal(ch) == "ancient"):
                named = own_name(wch).lower().startswith(arg)
            else:
                named = False
        else:
            named = wch.name.lower().startswith(arg)
        if not named:
            continue
        found = True
        full = wch.level >= 52 or wch is ch or ch.is_immortal() or bool(wch.act & HEROIMM)
        if not full and cast("int", held(wch, "shifted", -1)) > -1:
            continue
        output.add(line(ch, wch, full, False))
    if not found:
        ch.send("No one of that name is playing.\n")
        return
    comm.page_to_char(output.string, ch)


@api.command("ratings", pos=merc.POS_DEAD)
def do_ratings(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_ratings 4399-4431: each mortal's player kills, deaths
    by players, hours and quest credits."""
    ch = ctx.ch
    if ch.is_npc():
        return
    ch.send("Name            PK Wins         PK Deaths       Hours Played Quest\n")
    ch.send("------------------------------------------------------------------\n")
    buf = ""
    for d in merc.descriptor_list:
        one = cast("Living | None", d.character)
        if (
            one is None
            or not ch.can_see(one)
            or one.is_immortal()
            or not d.is_connected(nanny.con_playing)
            or (cloaked(one) and not ch.is_immortal() and cabal(ch) != "ancient")
            or one.is_npc()
        ):
            continue
        player = cast("Pc", one)  # Pc: is_npc() above
        section = kbk(player)
        buf += "%-14s    %3d              %3d              %3d      %d\n" % (
            own_name(player),
            cast("list[int]", getattr(section, "kills"))[0],
            cast("list[int]", getattr(section, "killed"))[0],
            (player.played + int(merc.current_time - player.logon)) // 3600,
            cast("int", getattr(section, "quest_credits")),
        )
    comm.page_to_char(buf, ch)
    if not buf:
        ch.send("No players found.\n")

