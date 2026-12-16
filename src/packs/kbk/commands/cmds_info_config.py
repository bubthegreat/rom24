"""KBK's commands of help, settings and one's own state (KBK act_info.c; its
prompt codes from comm.c bust_a_prompt). A command that stock has too is
KBK's here (override=True): its C differs from stock's."""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    api,
    comm,
    const,
    game_utils,
    handler_game,
    handler_magic,
    hooks,
    instance,
    interp,
    merc,
    nanny,
    passwords,
    state_checks,
)
from rom24.flags import AffectFlag, CommFlag, ImmFlag, PlrFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.const import skill_type
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living

# merc.h PLR_COLOR and PLR_NO_TRANSFER (flags/cmds_info_flags.py adds them too).
COLOR = api.flag(api.PlrFlag, "color", 1 << 8)
NO_TRANSFER = api.flag(api.PlrFlag, "no_transfer", 1 << 19)

# KBK act_info.c 2595-2605: a help of these levels is for that cabal's members.
HELP_CABALS = {61: "ancient", 62: "arcana", 63: "bounty", 64: "knight", 65: "outlaw", 66: "rager", 67: "sylvan"}

# KBK tables.c 1109-1123: sector_table's desc, by sector.
SECTOR_DESC = (
    "civilized",
    "civilized",
    "uncivilized",
    "uncivilized",
    "uncivilized",
    "uncivilized",
    "uncivilized",
    "uncivilized",
    "civilized",
    "uncivilized",
    "uncivilized",
    "civilized",
    "underwater",
)

DAY_NAME = ("the Moon", "the Bull", "Deception", "Thunder", "Freedom", "the Great Gods", "the Sun")
MONTH_NAME = (
    "Winter",
    "the Winter Wolf",
    "the Frost Giant",
    "the Old Forces",
    "the Grand Struggle",
    "the Spring",
    "Nature",
    "Futility",
    "the Dragon",
    "the Sun",
    "the Heat",
    "the Battle",
    "the Dark Shades",
    "the Shadows",
    "the Long Shadows",
    "the Ancient Darkness",
    "the Great Evil",
)


def kbk(ch: Living) -> Any:  # noqa: ANN401 KBK's section of a player (sections.py)
    return cast("Pc", ch).packs["kbk"]


def cabal_of(ch: Living) -> str:
    """KBK's ch->cabal, by its name ("": none); a mob's is not asked."""
    return cast("str", getattr(kbk(ch), "cabal", "")) if not ch.is_npc() else ""


def case_word(argument: str) -> tuple[str, str]:
    """The first word as typed and the rest, as KBK's do_title, do_extitle
    and do_password read it (act_info.c 3550-3567): a word in ' or " quotes
    may have spaces; the rest keeps its spaces after the word's end."""
    argument = argument.lstrip(" \t\n\r\f\v")
    end = " "
    if argument[:1] in ("'", '"'):
        end, argument = argument[0], argument[1:]
    at = argument.find(end)
    return (argument, "") if at < 0 else (argument[:at], argument[at + 1 :])


# --- commands -----------------------------------------------------------------------


def skill_of_command(name: str) -> skill_type | None:
    """KBK act_info.c find_skill_by_command 817-853: the skill a command's
    name starts, or whose name without its spaces it is."""
    found = handler_magic.skill_lookup(name)
    if found:
        return const.skill_table[found]
    return next((skill for skill in const.skill_table.values() if skill.name.replace(" ", "").lower() == name.lower()), None)


@api.command("commands", pos=merc.POS_DEAD, override=True)
def do_commands(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_commands 856-913: every command one's trust allows
    (an immortal's too), but a skill one has not learned or whose class
    does not have it."""
    ch = ctx.ch
    col = 0
    ch.send("Available commands:\n")
    for key, cmd in interp.ordered_commands():
        if cmd.level > ch.trust or not cmd.show:
            continue
        if not ch.is_npc():
            player = cast("Pc", ch)  # Pc: is_npc() above
            skill = skill_of_command(key)
            if skill and (player.learned.get(skill.name, 0) <= 1 or cast("const.Guild", player.guild).level_of(skill) >= merc.LEVEL_HERO):
                continue
        ch.send("%-12s" % key)
        col += 1
        if col % 6 == 0:
            ch.send("\n")
    if col % 6 != 0:
        ch.send("\n")
    ch.send("\nType 'socials' for a list of social commands.\n")
    if ch.is_immortal():
        ch.send("Type 'wizhelp' for a list of immortal commands.\n")


# --- help -----------------------------------------------------------------------------


def help_hidden(ch: Living, help_level: int) -> bool:
    """KBK act_info.c 2590-2609: a help above one's trust is hidden, but one
    of 68 and up, and a cabal's (61-67) from its members."""
    level = -help_level - 1 if help_level < 0 else help_level
    if level <= ch.trust:
        return False
    if help_level < 61:
        return True
    return help_level in HELP_CABALS and cabal_of(ch) != HELP_CABALS[help_level]


@api.command("help", pos=merc.POS_DEAD, override=True)
def do_help(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_help 2557-2720. `help 12` or `help #12` shows the
    help of that number. A word that several helps have lists them."""
    ch = ctx.ch
    argument = ctx.arg or "summary"
    by_id = False
    target = -1
    if argument[0] == "#":
        by_id, target = True, game_utils.atoi(argument[1:])
    elif game_utils.is_number(argument):
        by_id, target = True, game_utils.atoi(argument)
    words = []
    if not by_id:
        while argument:
            argument, word = game_utils.read_word(argument)
            words.append(word)
    argall = " ".join(words)

    matches = []
    for help_id, entry in enumerate(merc.help_list):
        if help_hidden(ch, entry.level):
            continue
        if by_id:
            if help_id == target:
                matches.append(entry)
                break
        elif game_utils.is_name(argall, entry.keyword) and len(matches) < 100:
            matches.append(entry)

    if len(matches) > 1 and not by_id:
        ch.send("Multiple help topics found. Did you mean:\n\n")
        for help_id, entry in enumerate(merc.help_list):
            if not help_hidden(ch, entry.level) and any(entry is match for match in matches):
                ch.send("  #%-4d - [[Level %2d]] %s\n" % (help_id, entry.level, entry.keyword))
        ch.send("\nUse 'help <number>' to view a specific help file.\n")
        return

    output = game_utils.Buffer()
    found = False
    for entry in matches:
        if found:
            output.add("\n============================================================\n\n")
        if entry.level >= 0 and argall != "imotd":
            output.add(entry.keyword)
            output.add("\n")
        output.add(entry.text[1:] if entry.text.startswith(".") else entry.text)
        found = True
        if ch.desc and not ch.desc.is_connected(nanny.con_playing) and not ch.desc.is_connected(nanny.con_gen_groups):
            break
    if not found:
        ch.send("No help on that word.\n")
    else:
        comm.page_to_char(output.string, ch)


# KBK act_info.c 915-942: do_motd, do_imotd, do_rules, do_story, do_wizlist.
for _name, _level in (("motd", 0), ("imotd", merc.IM), ("rules", 0), ("story", 0), ("wizlist", 0)):
    api.register(_name, do_help, pos=merc.POS_DEAD, level=_level, default_arg=_name, override=True)


# --- settings ---------------------------------------------------------------------------


def on_off(flag: bool) -> str:
    return "ON\n" if flag else "OFF\n"


@api.command("autolist", pos=merc.POS_DEAD, override=True)
def do_autolist(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_autolist 944-1032."""
    ch = ctx.ch
    if ch.is_npc():
        return
    player = cast("Pc", ch)  # Pc: is_npc() above
    ch.send("   action     status\n")
    ch.send("---------------------\n")
    for label, on in (
        ("autoassist     ", ch.act & PlrFlag.AUTOASSIST),
        ("autoexit       ", ch.act & PlrFlag.AUTOEXIT),
        ("autogold       ", ch.act & PlrFlag.AUTOGOLD),
        ("autoloot       ", ch.act & PlrFlag.AUTOLOOT),
        ("autosac        ", ch.act & PlrFlag.AUTOSAC),
        ("autosplit      ", ch.act & PlrFlag.AUTOSPLIT),
        ("compact mode   ", ch.comm & CommFlag.COMPACT),
        ("prompt         ", ch.comm & CommFlag.PROMPT),
        ("color          ", ch.act & COLOR),
        ("combine items  ", ch.comm & CommFlag.COMBINE),
    ):
        ch.send(label + on_off(bool(on)))
    if ch.act & PlrFlag.NOSUMMON:
        ch.send("You cannot be summoned by anyone out of PK.\n")
    else:
        ch.send("You can be summoned by anyone.\n")
    if ch.act & PlrFlag.NOFOLLOW:
        ch.send("You do not welcome followers.\n")
    else:
        ch.send("You accept followers.\n")
    if ch.act & NO_TRANSFER:
        ch.send("You do not accept transfered objects from transfer object spell.\n")
    else:
        ch.send("You accept transfered objects from transfer object spell.\n")
    if player.lines == 0:
        ch.send("You do not page long messages.\n")
    else:
        ch.send("You currently display %d lines per page.\n" % (player.lines + 2))


@api.command("color", pos=merc.POS_DEAD)
def do_color(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_color 1034-1061. It sets PLR_COLOR, which the
    engine keeps: its colour is one setting for the whole game."""
    ch = ctx.ch
    if not ctx.word():
        if not ch.act & COLOR:
            ch.act |= COLOR
            ch.send("You now see color.\n")
        else:
            ch.send("Color has been removed.\n")
            ch.act &= ~COLOR
        return
    ch.send("Color Configuration is unavailable in this\n")
    ch.send("version of color, sorry!\n")


@api.command("nofollow", pos=merc.POS_DEAD, override=True)
def do_nofollow(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_nofollow 1302-1324: a charmed one keeps its master."""
    ch = ctx.ch
    if ch.is_npc():
        return
    if ch.is_affected(AffectFlag.CHARM):
        ch.send("Now why would you want to leave your master?\n")
        return
    if ch.act & PlrFlag.NOFOLLOW:
        ch.send("You now accept followers.\n")
        ch.act &= ~PlrFlag.NOFOLLOW
    else:
        ch.send("You no longer accept followers.\n")
        ch.act |= PlrFlag.NOFOLLOW
        api.pack_module("kbk/lib/sys_world.py").die_follower(ch)


@api.command("nosummon", pos=merc.POS_DEAD, override=True)
def do_nosummon(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_nosummon 1326-1354."""
    ch = ctx.ch
    if ch.is_npc():
        if ch.imm_flags & ImmFlag.SUMMON:
            ch.send("You may now be summoned by anyone.\n")
            ch.imm_flags &= ~ImmFlag.SUMMON
        else:
            ch.send("You may no longer be summoned.\n")
            ch.imm_flags |= ImmFlag.SUMMON
    elif ch.act & PlrFlag.NOSUMMON:
        ch.send("You may now be summoned by anyone.\n")
        ch.act &= ~PlrFlag.NOSUMMON
    else:
        ch.send("You may only be summoned by those in PK.\n")
        ch.act |= PlrFlag.NOSUMMON


PROMPT_HELP = (
    "Syntax: prompt toggle\n"
    "Syntax: prompt default\n"
    "Syntax: prompt (string)\n\n"
    "The following key phrases may be used in the (string) and will be translated:\n"
    "    %h : Current hit            %g : Gold carried\n"
    "    %H : Maximum hit            %r : Name of occupied room\n"
    "    %m : Current mana           %e : Exits in NESWDU style\n"
    "    %M : Maximum mana           %c : Carriage return\n"
    "    %v : Current move           %T : Game time (5am)\n"
    "    %V : Maximum move           %l : Hit as percentage\n"
    "    %j : Mana as percentage     %k : Move as percentage\n"
    "    %Q : Quest credits carried  %W : Civilized/Uncivilized/Water\n"
)


@api.command("prompt", pos=merc.POS_DEAD, override=True)
def do_prompt(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_prompt 1208-1270."""
    ch = cast("Pc | Npc", ctx.ch)  # Pc | Npc: every Living is one, and both keep a prompt
    argument = ctx.arg
    if not argument:
        ch.send(PROMPT_HELP)
        if (ch.guild and ch.guild.name == "paladin") or ch.is_immortal():
            ch.send("    %Z : Swordplay Counter PC   %z : Swordplay Counter NPC\n")
        ch.send("    %I : Inside/Outside\n")
        if ch.is_immortal():
            ch.send("    %r : Room vnum              %A : Area name\n")
            ch.send("    %w : Invis level\n")
        return
    if "TOGGLE".startswith(argument.upper()):
        if ch.comm & CommFlag.PROMPT:
            ch.send("Prompts disabled.\n")
            ch.comm &= ~CommFlag.PROMPT
        else:
            ch.send("Prompts enabled.\n")
            ch.comm |= CommFlag.PROMPT
        return
    if argument == "default":
        buf = "%W <%h/%l%%hp %m/%j%%m %v/%k%%mv> (%Q qc) %I %T"
    else:
        buf = game_utils.smash_tilde(argument[:75])
        if not buf.lower().endswith("%c"):
            buf += " "
    ch.prompt = buf
    ch.send("Your prompt is now set to %s.\n" % terminal.as_typed(ch.prompt))


def percent(cur: int, most: int) -> int:
    """KBK merc.h PERCENT."""
    return 0 if most == 0 else game_utils.c_div(cur * 100, most)


def counter(ch: Living, sn: str) -> str:
    """%Z and %z: the level of a paladin's swordplay counter."""
    if not ch.guild or ch.guild.name != "paladin":
        return "X"
    level = next((paf.level for paf in ch.affected if paf.type == sn), None)
    return "%d" % level if level is not None else "0"


@api.hook(api.hooks.prompt_code)
def prompt_code(ch: Living, code: str) -> str:
    """KBK comm.c bust_a_prompt 1166-1352: its codes; any other is " "."""
    if code in ("e", "c", "h", "H", "m", "M", "v", "V", "g", "r", "R", "%"):
        return comm.prompt_code(ch, code)
    clock = handler_game.time_info.hour
    room = ch.in_room
    codes = {
        "l": lambda: "%d" % percent(ch.hit, ch.max_hit),
        "j": lambda: "%d" % percent(ch.mana, ch.max_mana),
        "k": lambda: "%d" % percent(ch.move, ch.max_move),
        "Q": lambda: "%d" % getattr(cast("Pc", ch).packs.get("kbk"), "quest_credits", 0),
        "Z": lambda: counter(ch, "paladin combo counter PC"),
        "z": lambda: counter(ch, "paladin combo counter NPC"),
        "T": lambda: "%d%s" % (12 if clock % 12 == 0 else clock % 12, "pm" if clock >= 12 else "am"),
        "A": lambda: str(instance.area_templates[cast("str", room.area)].name) if ch.is_immortal() and room else " ",
        "w": lambda: "%d" % ch.invis_level,
        "W": lambda: SECTOR_DESC[room.sector_type] if room else " ",
        "I": lambda: "outside" if state_checks.IS_OUTSIDE(ch) else "inside",
    }
    return str(codes[code]()) if code in codes else " "


@api.command("title", pos=merc.POS_DEAD, level=merc.IM, override=True)
def do_title(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_title 3538-3601: an immortal sets one's title."""
    ch = ctx.ch
    if ch.is_npc() or ch.level < 52:
        return
    name, argument = case_word(ctx.arg)
    if not name or not argument:
        ch.send("Change who's title to what?\n")
        return
    victim = ch.get_char_world(name)
    if victim is None:
        ch.send("Player isn't on.\n")
        return
    if victim.is_npc():
        ch.send("Trying to change a mob's title?\n")
        return
    if ch is not victim and victim.trust >= ch.trust:
        ch.send("You can't do that to that person.\n")
        return
    cast("Pc", victim).title = game_utils.smash_tilde(argument[:45])  # Pc: is_npc() above; its setter is set_title
    ch.send("Ok.\n")


@api.command("extitle", pos=merc.POS_DEAD, level=merc.L5)
def do_extitle(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_extitle 3628-3700: what `who` shows after the
    title. With no text it clears one's own (as KBK's C does, whoever was
    named)."""
    ch = ctx.ch
    if ch.is_npc():
        return
    name, argument = case_word(ctx.arg)
    if not name:
        ch.send("Change who's extra title to what?\n")
        return
    victim = ch.get_char_world(name)
    if victim is None:
        ch.send("That player isn't on.\n")
        return
    if victim.is_npc():
        ch.send("Trying to change a mob's extra title?\n")
        return
    if ch is not victim and victim.trust >= ch.trust:
        ch.send("You can't do that to that person.\n")
        return
    if not argument:
        kbk(ch).extitle = " "
        ch.send("Extitle cleared.\n")
        return
    title = game_utils.smash_tilde(argument[:45])
    kbk(victim).extitle = title if title[:1] in (".", ",", "!", "?") else " " + title
    ch.send("Ok.\n")


@api.command("description", pos=merc.POS_DEAD, override=True)
def do_description(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_description 3702-3778: stock's, for players only."""
    ch = ctx.ch
    if ch.is_npc():
        return
    argument = ctx.arg
    desc = ch.description
    if argument:
        argument = game_utils.smash_tilde(argument)
        if argument[0] == "-":
            if not desc:
                ch.send("No lines left to remove.\n")
                return
            last = desc.rfind("\n")
            cut = desc.rfind("\n", 0, last) if last >= 0 else -1
            if cut >= 0:
                ch.description = desc[: cut + 1]
                ch.send("Your description is:\n")
                ch.send(terminal.as_typed(ch.description))
                return
            ch.description = ""
            ch.send("Description cleared.\n")
            return
        buf = ""
        if argument[0] == "+":
            buf = desc
            argument = argument[1:].lstrip()
        if len(buf) + buf.count("\n") >= 1024:
            ch.send("Description too long.\n")
            return
        ch.description = desc = buf + argument + "\n"
    ch.send("Your description is:\n")
    ch.send(terminal.as_typed(desc))


@api.command("wimpy", pos=merc.POS_DEAD, override=True)
def do_wimpy(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_wimpy 3954-4001: under level 30 wimpy is a share
    of one's hit points, at most half."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        wimpy = game_utils.c_div(ch.max_hit, 5) if ch.level >= 30 else 20
    else:
        wimpy = game_utils.atoi(arg)
    if wimpy < 0:
        ch.send("Your courage exceeds your wisdom.\n")
        return
    if ch.level >= 30:
        if wimpy > game_utils.c_div(ch.max_hit, 2):
            ch.send("Such cowardice ill becomes you.\n")
            return
        ch.wimpy = wimpy
        ch.send("Wimpy set to %d hit points.\n" % wimpy)
        return
    if wimpy > 50:
        ch.send("Such cowardice ill becomes you.\n")
        return
    ch.wimpy = wimpy
    ch.send("Wimpy set to %d%% hit points.\n" % wimpy)


@api.command("password", pos=merc.POS_DEAD, log=merc.LOG_NEVER, override=True)
def do_password(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_password 4003-4089. The password is kept hashed,
    as the engine keeps every one."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_npc():
        return
    player = cast("Pc", ch)  # Pc: is_npc() above
    old, argument = case_word(ctx.arg)
    new, _rest = case_word(argument)
    if not old or not new:
        ch.send("Syntax: password <old> <new>.\n")
        return
    if not passwords.verify(old, player.pwd):
        state.wait_state(ch, 40)
        ch.send("Wrong password.  Wait 10 seconds.\n")
        return
    if len(new) < 5:
        ch.send("New password must be at least five characters long.\n")
        return
    if "~" in new:
        ch.send("New password not acceptable, try again.\n")
        return
    player.pwd = passwords.hash_password(new)
    player.save()
    ch.send("Ok.\n")


# --- one's state -----------------------------------------------------------------------


@api.command("report", pos=merc.POS_RESTING, override=True)
def do_report(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_report 3780-3809: shares, not numbers."""
    ch = ctx.ch
    shares = (percent(ch.hit, ch.max_hit), percent(ch.mana, ch.max_mana), percent(ch.move, ch.max_move), ch.exp)
    ch.send("You say 'I have %d%% hp %d%% mana %d%% mv %d xp.'\n" % shares)
    handler_game.act("$n says 'I have %d%% hp %d%% mana %d%% mv %d xp.'" % shares, ch, None, None, merc.TO_ROOM)


@api.command("practice", pos=merc.POS_SLEEPING, override=True)
def do_practice(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_practice 3811-3949: it needs no teacher, and
    `practice all` brings each skill to 75%."""
    ch = ctx.ch
    if ch.is_npc():
        return
    player = cast("Pc", ch)  # Pc: is_npc() above
    guild = cast("const.Guild", player.guild)  # a player has one once creation chose it
    argument = ctx.arg
    if not argument:
        col = 0
        for skill in const.skill_table.values():
            level = guild.level_of(skill)
            if level > 52 or ch.level < level or player.learned.get(skill.name, 0) < 1:
                continue
            ch.send("%-19s %3d%% " % (skill.name[:19], player.learned[skill.name]))
            col += 1
            if col % 3 == 0:
                ch.send("\n")
        if col % 3 != 0:
            ch.send("\n")
        ch.send("You have %d practice sessions left.\n" % player.practice)
        if kbk(ch).newbie:
            ch.send("Type 'practice all' to practice all of your abilities of 75% automatically.\n")
        return
    if not ch.is_awake():
        ch.send("In your dreams, or what?\n")
        return
    if player.practice <= 0:
        ch.send("You have no practice sessions left.\n")
        return
    if argument.lower() == "all":
        pracs = 2 if ch.stat(merc.STAT_INT) < 23 else 1
        for skill in const.skill_table.values():
            if ch.level >= guild.level_of(skill) and 1 <= player.learned.get(skill.name, 0) < 75:
                if player.practice < pracs:
                    ch.send("You do not have enough practice sessions to finish practicing everything.")
                    return
                player.learned[skill.name] = 75
                player.practice -= pracs
        ch.send("You are now learned at all your skills.\n")
        return
    skill = handler_magic.find_spell(ch, argument)
    if (
        not skill
        or ch.level < guild.level_of(skill)
        or player.learned.get(skill.name, 0) < 1
        or guild.rating_of(skill) == 0
    ):
        ch.send("You can't practice that.\n")
        return
    adept = guild.skill_adept
    if player.learned[skill.name] >= adept:
        ch.send("You are already learned at %s.\n" % skill.name)
        return
    player.practice -= 1
    player.learned[skill.name] += game_utils.c_div(const.int_app[ch.stat(merc.STAT_INT)].learn, guild.rating_of(skill))
    if player.learned[skill.name] < adept:
        handler_game.act("You practice $T.", ch, None, skill.name, merc.TO_CHAR)
        handler_game.act("$n practices $T.", ch, None, skill.name, merc.TO_ROOM)
    else:
        player.learned[skill.name] = adept
        handler_game.act("You are now learned at $T.", ch, None, skill.name, merc.TO_CHAR)
        handler_game.act("$n is now learned at $T.", ch, None, skill.name, merc.TO_ROOM)


@api.command("ability", pos=merc.POS_DEAD)
def do_ability(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_ability 4568-4612: how well one knows a skill.
    A mob has no learned skills (KBK's C reads a mob's missing pcdata)."""
    ch = ctx.ch
    arg = ctx.word()
    if not arg:
        ch.send("Check your ability in the skill or spell?\n")
        return
    learned = {} if ch.is_npc() else cast("Pc", ch).learned

    def tell(name: str) -> None:
        if learned.get(name, 0) <= 1:
            ch.send("You are not learned in the skill or spell '%s'.\n" % name)
        else:
            ch.send("Your ability in the skill or spell '%s' is %d%%.\n" % (name, learned[name]))

    if arg == "all":
        for name in const.skill_table:
            tell(name)
        return
    found = handler_magic.skill_lookup(arg)
    if not found:
        ch.send("No such skill or spell.\n")
        return
    tell(found)


@api.command("worth", pos=merc.POS_SLEEPING, override=True)
def do_worth(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_worth 1962-1982: gold, quest credits and experience."""
    ch = ctx.ch
    if ch.is_npc():
        ch.send("You have %d gold.\n" % ch.gold)
        return
    ch.send(
        "You have %d gold, %d quest credits, and %d experience (%d exp to level).\n"
        % (ch.gold, kbk(ch).quest_credits, ch.exp, hooks.exp_for_level(cast("Pc", ch), ch.level + 1) - ch.exp)
    )


@api.command("time", pos=merc.POS_DEAD, override=True)
def do_time(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_time 2475-2508."""
    clock = handler_game.time_info
    day = clock.day + 1
    if 4 < day < 20:
        suf = "th"
    else:
        suf = {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    ctx.ch.send(
        "It is %d o'clock %s, Day of %s, %d%s the Month of %s.\n"
        % (12 if clock.hour % 12 == 0 else clock.hour % 12, "pm" if clock.hour >= 12 else "am", DAY_NAME[day % 7], day, suf, MONTH_NAME[clock.month])
    )
    # str_boot_time and ctime() each end in a newline.
    ctx.ch.send("KBK started up at %s\nThe system time is %s\n" % (time.ctime(merc.boot_time), time.ctime(merc.current_time)))


MOONS = (
    (1, 1, "A new moon will be in the night sky.\n"),
    (2, 7, "A waxing half moon will be in the night sky.\n"),
    (8, 8, "A half moon will be in the night sky.\n"),
    (9, 14, "A waxing full moon will be in the night sky.\n"),
    (15, 15, "A full moon will be in the night sky.\n"),
    (16, 21, "A waning full moon will be in the night sky.\n"),
    (22, 22, "A half moon will be in the night sky.\n"),
    (23, 28, "A waning half moon will be in the night sky.\n"),
)


@api.command("weather", pos=merc.POS_RESTING, override=True)
def do_weather(ctx: api.CommandCtx) -> None:
    """KBK act_info.c do_weather 2510-2555: the sky, and the moon of the day."""
    ch = ctx.ch
    if not state_checks.IS_OUTSIDE(ch):
        ch.send("You can't see the weather indoors.\n")
        return
    sky = ("cloudless", "cloudy", "rainy", "lit by flashes of lightning")[handler_game.weather_info.sky]
    breeze = "a warm southerly breeze blows" if handler_game.weather_info.change >= 0 else "a cold northern gust blows"
    ch.send("The sky is %s and %s.\n" % (sky, breeze))
    day = handler_game.time_info.day + 1
    ch.send(next((moon for low, high, moon in MOONS if low <= day <= high), ""))
