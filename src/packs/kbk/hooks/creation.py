"""KBK's creation of a character and its login (comm.c nanny 1595-2680).

The engine asks the name, the password and its echo (stock's steps); KBK's
rules for a name and a password are the decisions legal_name and
password_too_short. Then KBK asks its own questions (creation_begins): the
race, the sex, the class, a Return for the stats (each the race's most), the
alignment, the ethos, the cabal and the hometown. There is no
customization and no weapon to pick. A new character starts at level 51 by
the newbie temple, with 5000 gold and no gear, as a newbie (first_login).
At every login KBK sees to its skills and to what one may not bring in
(logged_in).

The log and the immortals hear KBK's words at a login and a reconnect
(tell_login, tell_reconnect), with its multi-character check. A lost link
saves the player and tells only the immortals (tell_link_lost). One's unread
notes and its cloak come before its room (unread_before_room, entering).

A login is in KBK's log of logins (login_log, a sqlite table in the system
folder that ``ltrack`` searches), and its site in the player's sitetrack. One
who was cloaked is cloaked again (comm.c 2499-2537). Left out: the
arena and the player database. A new character
is a short ghost for 24 ticks (KBK's char_data ghost, Player.ghost_timer).
"""

from __future__ import annotations

import logging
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
    merc,
    nanny,
    state_checks,
)

if TYPE_CHECKING:
    import types

    from rom24.handler_pc import Pc
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient

logger = logging.getLogger(__name__)

_WORDS = {"g": "good", "n": "neutral", "e": "evil"}
# KBK comm.c 2259-2270: the classes that are not asked their ethos (3, 4, 6).
_NO_ETHOS_ASKED = ("paladin", "anti-paladin", "druid")
_RACE_PROMPT = "What is your race (type 'help' for more information)? "
# KBK comm.c 2508: race skills that a login gives at less than 100.
_AT_75 = ("forest blending", "awareness", "breath fire", "globe of darkness", "psionic blast", "door bash")


def _tables() -> types.ModuleType:
    return api.pack_module("kbk/lib/creation_helpers.py")


def _held(ch: Pc) -> Any:  # noqa: ANN401 KBK's section of a player (sections.py Player)
    return ch.packs["kbk"]


def _line(d: TelnetClient) -> str:
    """The line typed, as nanny reads it: the spaces before it skipped."""
    return (d.get_command() or "").lstrip()


def _ch(d: TelnetClient) -> Pc:
    return cast("Pc", d.character)  # the new Pc con_get_name made (no pfile)


# --- the name and the password ------------------------------------------------------


@api.hook(api.hooks.legal_name)
def legal_name(name: str) -> str:
    """KBK comm.c 2682-2748 check_parse_name: not a reserved word, 3 to 12
    letters, no mob's name; the letters after the first are made small. A
    second connection that makes a new character of that name, before the
    first is in the game, closes the first and is refused ("Double newbie
    alert")."""
    if game_utils.is_name(name, _tables().RESERVED):
        return ""
    if len(name) < 3 or len(name) > 12:
        return ""
    if not name.isascii() or not name.isalpha():
        return ""
    name = name[:1] + name[1:].lower()
    for template in instance.npc_templates.values():
        if game_utils.is_name(name, template.name):
            return ""
    count = 0
    for d in merc.descriptor_list[:]:
        if (
            not d.is_connected(nanny.con_playing)
            and d.character is not None
            and d.character.name
            and d.character.name.lower() == name.lower()
        ):
            count += 1
            comm.close_socket(d)
    if count:
        handler_game.wiznet("Double newbie alert (%s)" % name, None, None, api.WizFlag.LOGINS, 0, 0)
        return ""
    return name


@api.hook(api.hooks.password_too_short)
def password_too_short(password: str) -> bool:
    """KBK comm.c 1853: under four characters (its message says five)."""
    return len(password) < 4


@api.hook(api.hooks.wrong_password)
def wrong_password(name: str, d: TelnetClient) -> None:
    """KBK comm.c 1722-1726."""
    handler_game.wiznet("BAD PASSWORD ATTEMPT ON PLAYER %s BY SITE %s." % (name, d.host), None, None, 0, 0, 0)


# --- the race -------------------------------------------------------------------------


def _races() -> str:
    """KBK comm.c 1883-1902: the races a new character may be, two to a line."""
    out, col = "", 0
    for name in const.races_to_pick():
        out += "     %-15s" % name
        col += 1
        if col == 2:
            out += "\n"
            col = 0
        else:
            out += "   "
    return out + "\n"


@api.hook(api.hooks.creation_begins)
def creation_begins(ch: Pc) -> bool:
    """KBK comm.c 1880-1907 (CON_CONFIRM_NEW_PASSWORD)."""
    ch.send("\nChoose your race:\n" + _races() + _RACE_PROMPT)
    cast("TelnetClient", ch.desc).set_connected(get_new_race)
    return True


def _race_lookup(name: str) -> str:
    """KBK handler.c 106 race_lookup, by name ("null": none)."""
    names = ("null", *(race for race in const.race_table if race != "null"))
    number = _tables().lookup(names, name)
    return cast("str", names[number]) if number > 0 else "null"


def get_new_race(self: TelnetClient) -> None:
    """KBK comm.c 1910-1977 CON_GET_NEW_RACE."""
    argument = _line(self)
    ch = _ch(self)
    rest, word = game_utils.read_word(argument)
    if word == "help":
        ch.do_help(rest if rest else "race")
        ch.send("\nWhat is your race (type 'help' for more information)?")
        return
    name = _race_lookup(argument)
    race = const.races_to_pick().get(name)
    if race is None:
        ch.send("\nThat is not a valid race. Choose one of the following:\n" + _races())
        ch.send("\nWhat is your race? (type 'help' for more information)")
        return
    ch.race = const.race_table[name]
    for i in range(merc.MAX_STATS):
        ch.perm_stat[i] = race.stats[i]
    ch.affected_by |= race.aff
    ch.imm_flags |= race.imm
    ch.res_flags |= race.res
    ch.vuln_flags |= race.vuln
    ch.form = race.form
    ch.parts = race.parts
    for skill in race.skills[:5]:
        found = handler_magic.skill_lookup(skill)
        if found is not None:
            ch.learned[const.skill_table[found].name] = 100
    ch.size = race.size
    ch.send("\nWhat is your sex (M/F)? ")
    self.set_connected(get_new_sex)


# --- the sex and the class --------------------------------------------------------------


def _race_classes(ch: Pc) -> str:
    """The classes of one's race, each and a space (comm.c 2023-2030)."""
    return "".join(
        "%s " % name
        for name in const.guild_table
        if hooks.may_choose_class(const.pc_race_table[ch.race.name], const.guild_table[name])
    )


def get_new_sex(self: TelnetClient) -> None:
    """KBK comm.c 1980-2032 CON_GET_NEW_SEX."""
    argument = _line(self)[:1].lower()
    ch = _ch(self)
    if argument == "m":
        ch.sex = ch.true_sex = merc.SEX_MALE
    elif argument == "f":
        ch.sex = ch.true_sex = merc.SEX_FEMALE
    else:
        ch.send("That's not a sex.\nWhat IS your sex? ")
        return
    out, col = "\nThe following classes are available:\n", 0
    for name in const.guild_table:
        if name in ("bard", "channeler"):
            continue
        out += "     %-15s" % name
        col += 1
        if col == 2:
            out += "\n"
            col = 0
        else:
            out += "   "
    ch.send(out)
    ch.send("\nYour race may be one of these classes:\n")
    ch.send(_race_classes(ch) + "\n")
    ch.send("Choose your class (type 'help' for more infomation): ")
    self.set_connected(get_new_class)


def get_new_class(self: TelnetClient) -> None:
    """KBK comm.c 2035-2095 CON_GET_NEW_CLASS."""
    argument = _line(self)
    ch = _ch(self)
    rest, word = game_utils.read_word(argument)
    if word == "help":
        _rest, topic = game_utils.read_word(rest)
        ch.do_help(topic if topic else "class")
        ch.send("\nChoose your class (type 'help' for more information): ")
        return
    names = tuple(const.guild_table)
    number = _tables().lookup(names, argument)
    if number < 0:
        ch.send("That's not a class.\nChoose your class (type 'help' for more information): ")
        return
    guild = const.guild_table[names[number]]
    if not hooks.may_choose_class(const.pc_race_table[ch.race.name], guild):
        ch.send("Your race may only be one of these classes:\n" + _race_classes(ch) + "\n")
        ch.send("What is your class ? (type 'help' for more infomation): ")
        return
    ch.guild = guild
    ch.group_add("class basics", False)
    ch.learned["recall"] = 100
    for _name, vnum, skill in _tables().WEAPONS:
        if guild.weapon == vnum and skill in const.skill_table:
            ch.learned[skill] = 40
    ch.comm |= api.CommFlag.SHOW_AFFECTS
    tables = _tables()
    log_buf = "%s@%s new player.%s" % (ch.name, self.host, tables.multi_char(self))
    logger.info(log_buf)
    tables.login_log(ch, self, tables.LTYPE_NEW)
    _held(ch).new_here = True
    handler_game.wiznet("Newbie alert!  $N sighted.", ch, None, api.WizFlag.NEWBIES, 0, 0)
    handler_game.wiznet(log_buf, None, None, api.WizFlag.SITES, 0, ch.trust)
    ch.send("[Hit Return to Continue]\n")
    self.set_connected(rolling_stats)


# --- the stats, the alignment and the ethos ------------------------------------------------


def _choices(ch: Pc) -> dict[str, int]:
    race, guild = const.pc_race_table[ch.race.name], cast("const.Guild", ch.guild)  # CON_GET_NEW_CLASS set it
    return cast("dict[str, int]", hooks.alignment_choices(race, guild))


def _which(choices: dict[str, int]) -> str:
    return "Which alignment (%s)? " % "/".join(letter.upper() for letter in choices)


def rolling_stats(self: TelnetClient) -> None:
    """KBK comm.c 2098-2148 CON_ROLLING_STATS: each stat the race's most."""
    self.get_command()
    ch = _ch(self)
    race = const.pc_race_table[ch.race.name]
    for stat in (merc.STAT_STR, merc.STAT_INT, merc.STAT_WIS, merc.STAT_DEX, merc.STAT_CON):
        ch.perm_stat[stat] = race.max_stats[stat]
        ch.mod_stat[stat] = 0
    ch.send("Your stats are Str: %2d Int: %2d Wis: %2d Dex: %2d Con: %2d\n" % tuple(ch.perm_stat[:5]))
    choices = _choices(ch)
    if len(choices) > 1:
        words = [_WORDS[letter] for letter in choices]
        either = ", ".join(words[:-1]) + ("," if len(words) > 2 else "") + " or " + words[-1]
        ch.send("\nYou may be %s.\n" % either + _which(choices))
    else:
        ch.send("[Hit Return to Continue]")
    self.set_connected(get_alignment)


def get_alignment(self: TelnetClient) -> None:
    """KBK comm.c 2151-2255 CON_GET_ALIGNMENT."""
    argument = _line(self)[:1].lower()
    ch = _ch(self)
    choices = _choices(ch)
    if len(choices) > 1:
        if argument not in choices:
            ch.send("That's not a valid alignment.\n" + _which(choices))
            return
        ch.alignment = choices[argument]
    for letter, alignment in choices.items() if len(choices) == 1 else ():
        ch.send("\nYou must be of %s alignment.\n" % _WORDS[letter])
        ch.alignment = alignment
    if cast("const.Guild", ch.guild).name not in _NO_ETHOS_ASKED:
        ch.send("\nYou may be lawful, neutral, or chaotic.\nWhich ethos (L/N/C)? ")
    else:
        ch.send("\n[Hit Return to Continue]")
    self.set_connected(get_ethos)


def get_ethos(self: TelnetClient) -> None:
    """KBK comm.c 2258-2307 CON_GET_ETHOS. An anti-paladin and a druid are
    not asked, yet their Return is no answer: KBK then asks them."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    argument = _line(self)[:1].lower()
    ch = _ch(self)
    if cast("const.Guild", ch.guild).name == "paladin":
        ch.send("\nYou must be lawful.\n")
        _held(ch).ethos = 1000
    elif argument in ("l", "n", "c"):
        _held(ch).ethos = {"l": 1000, "n": 0, "c": -1000}[argument]
    else:
        ch.send("That's not a valid ethos.\nWhich ethos (L/N/C)? ")
        return
    tables = _tables()
    ch.send("The following cabals are available to you based on your race, class, alignment, and ethos.\n\n")
    ch.send("Cabal                           Name       Align  Ethos  Active Chars  Limit\n")
    for number, cabal in enumerate(cabals.CABALS):
        if number == 0 or not tables.can_join_cabal(ch, number):
            continue
        ch.send(
            "%-30s  %-10s %-6s %-6s %-2d            %-2d\n"
            % (
                cabal.long_name,
                cabal.name,
                tables.ALIGN_NAMES.get(cabals.RESTRICTIONS[number].align, "None"),
                tables.ETHOS_NAMES.get(cabals.RESTRICTIONS[number].ethos, "None"),
                cabals.members(cabal.name),
                0 if cabal.max_members == 1 else cabal.max_members,
            )
        )
    ch.send("Type 'none' to be uncaballed.\nWhich cabal do you wish to join? ")
    self.set_connected(get_cabal)


# --- the cabal and the hometown --------------------------------------------------------------


def get_cabal(self: TelnetClient) -> None:
    """KBK comm.c 2310-2372 CON_GET_CABAL. A word that names no cabal is
    "none" (cabal_lookup gives 0)."""
    wiz = api.pack_module("kbk/lib/wiz_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    argument = _line(self)
    ch = _ch(self)
    tables = _tables()
    if not argument:
        ch.send("Which cabal do you wish to join? ")
        return
    number = cabals.number(cabals.lookup(argument))
    if number and not tables.can_join_cabal(ch, number):
        ch.send(
            "That cabal is either closed, full, or incompatible with your character. "
            "Please select a valid cabal or 'none'.\n"
        )
        ch.send("Which cabal do you wish to join? ")
        return
    cabal = cabals.CABALS[number]
    _held(ch).cabal = cabal.name
    ch.send("You have been inducted into the %s.\n" % cabal.long_name)
    wiz.add_history(None, ch, "AUTO: Inducted into %s by Nanny.\n" % cabal.name.capitalize())
    if number:
        ch.group_add(cabal.name, False)
        group = const.group_table.get(cabal.name)
        for spell in group.spells if group else ():
            found = handler_magic.skill_lookup(spell)
            if (
                found is not None
                and cast("const.Guild", ch.guild).level_of(const.skill_table[found]) < merc.LEVEL_HERO + 1
            ):
                ch.learned[const.skill_table[found].name] = 70
    if cabal.name == "knight":
        state.set_extitle(ch, ", Knight of Thera")
    if cabal.name == "bounty":
        state.set_extitle(ch, ", Neophyte Hunter")
    if cabal.name == "empire":
        _held(ch).empire = cabals.EMPIRE_CITIZEN
        state.set_extitle(ch, ", Citizen of the Empire")
    ch.send("\nYour hometown can be: %s.\nWhich hometown will you begin in? " % tables.hometowns_of(ch))
    self.set_connected(default_choice)


def default_choice(self: TelnetClient) -> None:
    """KBK comm.c 2375-2403 CON_DEFAULT_CHOICE, then CON_NEW_CHAR."""
    argument = _line(self)
    ch = _ch(self)
    tables = _tables()
    hometown = tables.lookup(tuple(town.name for town in tables.HOMETOWNS), argument)
    if hometown <= 0 or not tables.can_live_in(ch, hometown):
        ch.send("Invalid selection. Your hometown can be: %s.\nChoose your hometown? " % tables.hometowns_of(ch))
        return
    _held(ch).hometown = hometown
    ch.send("\n")
    ch.do_help("motd")
    self.set_connected(nanny.con_read_motd)


# --- the login ------------------------------------------------------------------------------------


@api.hook(api.hooks.tell_login)
def tell_login(ch: Pc, d: TelnetClient) -> bool:
    """KBK comm.c 1749-1765: the time, the room one comes back to, and
    whether another of its site plays (auto_check_multi)."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    tables = _tables()
    room = ch.in_room.vnum if ch.in_room is not None else 0  # the saved room; KBK's has one, at least Limbo
    log_buf = "(%s) %s@%s has connected. Room: %d %s" % (
        extra.timestamp(),
        ch.true_name,
        d.host,
        room,
        tables.multi_char(d),
    )
    logger.info(log_buf)
    handler_game.wiznet(log_buf, None, None, api.WizFlag.SITES, 0, ch.trust)
    return True


@api.hook(api.hooks.tell_reconnect)
def tell_reconnect(ch: Pc, d: TelnetClient) -> bool:
    """KBK comm.c check_reconnect 2779-2786: the log, the immortals of its
    trust, and four rounds of wait. (KBK then frees its static log_buf,
    which C may not do: left out.)"""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    logger.info("(%s) %s@%s reconnected.", extra.timestamp(), ch.name, d.host)
    handler_game.wiznet(
        "(%s) $N recovers from link death." % extra.timestamp(), ch, None, api.WizFlag.LINKS, 0, ch.trust
    )
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 4)
    ch.comm |= api.CommFlag.TELNET_GA  # 2788-2789
    return True


@api.hook(api.hooks.tell_link_lost)
def tell_link_lost(ch: Living, d: TelnetClient) -> bool:
    """KBK comm.c close_socket 796-810: no word to the room; the player is
    saved, and the immortals of its trust are told when it last fought
    another player (fight.c violence_update 249, extra.c
    update_pc_last_fight). KBK runs these while ch->desc is still the
    connection: its get_trust looks through a switched body to the
    immortal (d.original), and save_char_obj saves no mob. A player under
    age death is not saved (save.c save_char_obj 97-98; the line it
    would tell goes to the closing connection)."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    held = api.pack_module("kbk/lib/state.py").char(ch)
    seconds = int(merc.current_time - held.last_fight_time) if held.last_fight_time else -1
    text = "(%s) $N has lost $S link: (Last fought %s %d seconds ago)." % (
        extra.timestamp(),
        held.last_fight_name or "nobody",
        seconds,
    )
    if ch.is_pc and not state_checks.is_affected(ch, "age death"):
        cast("Pc", ch).save()
    handler_game.wiznet(text, ch, None, api.WizFlag.LINKS, 0, (d.original or ch).trust)
    return True


@api.hook(api.hooks.unread_before_room)
def unread_before_room(ch: Pc) -> bool:
    """KBK comm.c 2466: do_unread comes before one is put in a room."""
    return True


@api.hook(api.hooks.entering)
def entering(ch: Pc) -> None:
    """KBK comm.c 2470-2537, after do_unread and before the room: one who was
    cloaked is cloaked again."""
    _cloak_again(ch)


@api.hook(api.hooks.welcome)
def welcome(ch: Pc) -> str:
    """KBK comm.c 2425."""
    return "\nWelcome to Kill or be Killed. Let the bloodshed begin!\n\n"


@api.hook(api.hooks.first_login)
def first_login(ch: Pc) -> bool:
    """KBK comm.c 2540-2590: no 3 more in the class's attribute, no gear."""
    ch.act |= api.PlrFlag.AUTOASSIST | api.PlrFlag.AUTOEXIT | api.PlrFlag.AUTOGOLD | _tables().flag_color()
    ch.comm |= api.CommFlag.TELNET_GA
    ch.send("Autoassist, autoexit and autogold have been set.\n")
    ch.send("Type 'newbie off' to remove your NEWBIE PROTECTION.\n")
    ch.level = 51
    ch.exp = 0
    ch.max_hit = ch.perm_stat[merc.STAT_CON] * 100 + 250
    ch.hit = ch.max_hit
    ch.perm_hit = ch.max_hit
    ch.max_mana = ch.perm_stat[merc.STAT_INT] * 50 + 250
    ch.perm_mana = ch.max_mana
    ch.max_move = ch.perm_stat[merc.STAT_DEX] * 50 + 150
    ch.mana = ch.max_mana
    ch.move = ch.max_move
    ch.train = 30
    ch.practice = 150
    ch.exp = 550000
    held = _held(ch)
    held.ghost_timer = 24  # KBK 2539: ch->ghost, a new character's short ghost
    held.shifted = -1
    held.newbie = True
    held.roll_time = merc.current_time
    ch.gold = 5000
    held.base_enhanced_dam_mod = 100
    held.base_regen = 0
    held.regen_rate = 0
    held.base_num_attacks = 0
    held.base_dam_mod = 100
    held.enhanced_dam_mod = 100
    held.dam_mod = 100
    held.dedication = 0
    held.special = 2 if cast("const.Guild", ch.guild).name == "warrior" else 0
    ch.title = "the %s" % cast("const.Guild", ch.guild).titles[ch.level][1 if ch.sex == merc.SEX_FEMALE else 0]
    rooms = instance.instances_by_room[_tables().TEMPLE_NEWBIE]
    instance.rooms[rooms[0]].put(ch)
    ch.send("\n")
    return True


@api.hook(api.hooks.logged_in)
def logged_in(ch: Pc) -> None:
    """KBK comm.c 2416-2680, what every login does that stock's does not:
    the telnet GA, rot owned by oneself, the class's basics, staves and
    wands, the race's skills, and (under level 10) no limited object."""
    _logged(ch)
    ch.comm |= api.CommFlag.TELNET_GA
    _own_rot(ch)
    ch.group_add("class basics", False)
    if cast("const.Guild", ch.guild).name != "warrior":
        for skill in ("staves", "wands"):
            if skill in const.skill_table and ch.learned.get(skill, 0) < 2:
                ch.learned[skill] = 1
    for skill in const.pc_race_table[ch.race.name].skills[:5] if ch.race.name in const.pc_race_table else ():
        found = handler_magic.skill_lookup(skill)
        if found is None:
            continue
        name = const.skill_table[found].name
        known = ch.learned.get(name, 0)
        if name in _AT_75 and known == 0:
            ch.learned[name] = 75
        elif name == "regeneration" and known <= 3:
            ch.learned[name] = 50
        elif name == "tertiary wield" and known == 0:
            ch.learned[name] = 75
        else:
            ch.learned[name] = 100
    # A cabal's item, and the cabal guardian's word: hooks/cabals.py cabal_login.
    for number in list(ch.inventory):
        obj = instance.items.get(number)
        if obj is None:
            continue
        template = instance.item_templates.get(obj.vnum)
        if template is not None and template.packs["kbk"].limit != 0 and ch.level < 10:
            obj.extract()


def _logged(ch: Pc) -> None:
    """KBK comm.c 1759-1763, at the password of one made before: its site
    (update_sitetrack) and the log of logins (login_log, LTYPE_IN)."""
    held = _held(ch)
    if held.new_here:
        held.new_here = False
        return
    tables = _tables()
    d = cast("TelnetClient | None", ch.desc)  # a player's desc is the TelnetClient it plays on
    if d is not None:
        tables.update_sitetrack(ch, d.host)
    tables.login_log(ch, d, tables.LTYPE_IN)


@api.hook(api.hooks.logged_out)
def logged_out(ch: Pc) -> None:
    """KBK act_comm.c do_quit_new 1868-1871: the log of logins has the quit,
    by hand (LTYPE_OUT) or the game's own (LTYPE_AUTO: idle, a delete)."""
    held = _held(ch)
    tables = _tables()
    tables.login_log(ch, ch.desc, tables.LTYPE_OUT if held.quit_by_hand else tables.LTYPE_AUTO)
    held.quit_by_hand = False


def _cloak_again(ch: Pc) -> None:
    """KBK save.c 456 writes no affect of a disguise or a cloak; the engine
    writes every affect, so a login takes those away. comm.c 2499-2537: one
    who was cloaked (IsCloaked) is cloaked again, with no roll."""
    state = api.pack_module("kbk/lib/state.py")
    cloaked = state.char(ch).cloaked
    for name in ("disguise", "cloak"):
        ch.affect_strip(name)  # their end would say one is not cloaked
    ch.name = ch.true_name
    if cloaked:
        state.cloak(ch)
        ch.send("You cloak your presence.\n")


def _own_rot(ch: Pc) -> None:
    """KBK comm.c 2427-2455: rot, as it was, of one's own making."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    rot = next((af for af in ch.affected if af.type == "rot"), None)
    if rot is None:
        return
    level, duration, modifier = rot.level, rot.duration, rot.modifier
    ch.affect_strip("rot")
    state = api.pack_module("kbk/lib/state.py")
    ch.affect_add(
        handler.init_affect(
            "rot",
            level,
            duration,
            location=merc.APPLY_CON,
            modifier=modifier,
            aftype=state.AFT_MALADY,
            owner=state.original_name(ch),
        )
    )
