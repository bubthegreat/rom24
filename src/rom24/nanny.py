"""Login and character creation (stock comm.c nanny): one function for each connection state,
from the name prompt to the motd and play."""

from __future__ import annotations

import logging
import os
import string
from typing import TYPE_CHECKING, cast, override

from rom24 import (
    ban,
    comm,
    const,
    game_utils,
    handler_game,
    handler_pc,
    hooks,
    instance,
    merc,
    object_creator,
    passwords,
    pet_persist,
    player_files,
    save,
    settings,
    state_checks,
    tables,
    update,
    world_classes,
)
from rom24.auth import TwoFactorAuth
from rom24.flags import FormFlag, PartFlag, PlrFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.miniboa.telnet import TelnetClient

logger = logging.getLogger(__name__)


class CharDummy:
    """d->character between CON_GET_NAME and the password for a character
    with a pfile. The port reads only the login stub there and loads the
    pfile after the password."""

    name: str
    pwd: str | None  # what CON_GET_OLD_PASSWORD checks
    auth: TwoFactorAuth | None  # the authenticator (a port addition)
    desc: TelnetClient | None
    stub: player_files.LoginFile | None  # the login stub (Pc.load_stub)
    failed_attempts: int
    # _UNREAD until the first pfile_view(), then what it read.
    _view: PfileView | None | object

    def __init__(self) -> None:
        self.name = ""
        self.pwd = None  # what CON_GET_OLD_PASSWORD checks
        self.auth = None  # the authenticator (a port addition)
        self.desc = None
        self.stub = None
        self.failed_attempts = 0
        self._view = _UNREAD

    @property
    def true_name(self) -> str:
        """The name it logs in with (Living.true_name)."""
        return self.name

    def send(self, pstr: str) -> None:
        """Do nothing. A login in progress has no output yet; con_get_name replaces this with the connection's
        send."""
        pass

    def pfile_view(self) -> PfileView | None:
        """The saved character, as stock's d->character holds it here, for
        can_see (act_wiz.c do_sockets 4059). Read from player.json at the
        first call and kept; None when the pfile cannot be read, and that
        is kept too, so a broken pfile is read and logged once."""
        if self._view is _UNREAD:
            self._view = PfileView.read(self.name)
        # Read above, so it is no longer _UNREAD.
        return cast("PfileView | None", self._view)


_UNREAD = object()  # CharDummy._view before the first pfile_view()


class PfileView(handler_pc.Pc):
    """Stock's d->character at the password and break-connect prompts, as
    can_see reads it.

    Stock CON_GET_NAME calls load_char_obj (comm.c 1581), so from then on
    d->character is the saved character, and do_sockets asks can_see of it
    (act_wiz.c 4059). can_see (handler.c 2440-2488) reads the victim's
    invis and incog levels, its room (fread_char "Room", save.c 1036-1043,
    sets in_room though no room lists the character), its affect bits
    (AfBy), and for the sneak roll its sneak skill, dexterity and level.
    The port reads the pfile only after the password (a CharDummy holds
    the login stub), so this view reads just those fields from
    player.json, and the real Pc methods (get_skill, stat, is_affected)
    work on them. It skips Pc.__init__: it is on no list, holds no object,
    has no descriptor and is never saved. Stock reads the pfile at the
    name; the view reads it at the first sockets, so a save in between
    (the same character playing on another connection) is seen.
    """

    _view_room: Room | None

    def __init__(self, file: player_files.PlayerFile) -> None:  # Pc.__init__ is skipped on purpose (see above)
        """Only the fields can_see's path reads. A race that only mobs have, or
        an act with the npc bit, raises ValueError, and read() returns None:
        stat would raise inside can_see, where nothing guards it."""
        self.name = file.name
        self.instance_id = None  # registered nowhere
        self.desc = None
        # Stock never writes an NPC to a pfile (save.c save_char_obj
        # 111-112). With ACT_IS_NPC, is_npc() would be true and get_skill
        # would take its mobile branch (handler.c 367-377).
        if file.act & PlrFlag.NPC:
            raise ValueError("act holds ACT_IS_NPC")
        self.act = file.act or PlrFlag.NOSUMMON
        self.affected_by = file.affected_by
        self.affected = []
        self._trust = file.trust
        self.level = file.level
        self.invis_level = file.invis_level
        self.incog_level = file.incog_level
        if file.race in const.race_table and file.race not in const.pc_race_table:
            raise ValueError("no player race %r" % file.race)
        self._race = file.race
        self._guild = file.guild
        self.perm_stat = file.perm_stat
        self.mod_stat = file.mod_stat
        self.condition = file.condition
        self.learned = file.learned
        self._read_learned()
        self.daze = 0  # stock fread_char never reads daze: new_char's 0
        self._fighting = None  # stock saves no fight (save.c 225-226)
        self._view_room = None
        if file.room is not None:
            ids = instance.instances_by_room.get(file.room) or instance.instances_by_room.get(merc.ROOM_VNUM_LIMBO)
            self._view_room = instance.rooms.get(ids[0]) if ids else None

    @property
    @override
    def in_room(self) -> Room | None:
        return self._view_room

    @override
    def __del__(self) -> None:
        # Pc.__del__ unregisters a Pc by its instance id. A view has none,
        # and the character it shows may be playing on another connection.
        pass

    @override
    def __repr__(self) -> str:
        return "<PfileView: %s>" % self.name

    @classmethod
    def read(cls, name: str) -> PfileView | None:
        """The view of ``name``'s pfile, or None when it cannot be read.
        sockets runs on the live server: a missing, broken or deeply nested
        file (json raises RecursionError; the boot walk guards login.json
        the same way, db.py), or a name pfile_dir refuses, is logged and
        leaves the connection listed as before."""
        try:
            path = os.path.join(handler_pc.pfile_dir(name), "player.json")
            return cls(player_files.read(path, player_files.PlayerFile))
        except (OSError, ValueError, RecursionError) as exc:
            logger.error("Could not read the pfile of %s for sockets: %s", name, exc)
            return None


def check_parse_name(name: str) -> bool:
    """Stock comm.c check_parse_name (2141-2244)."""
    # Reserved words (is_exact_name: whole words, any case).
    if game_utils.is_exact_name(name, "all auto immortal self someone something the you loner"):
        return False

    # Clan names (str_cmp).
    for clan in tables.clan_table.values():
        if clan.name and name.lower() == clan.name.lower():
            return False

    # Anything that starts "Alan" or ends "Alander", except Alander.
    low = name.lower()
    if low != "alander" and (low.startswith("alan") or low.endswith("alander")):
        return False

    # Length restrictions.
    if len(name) < 2 or len(name) > 12:
        return False

    # Alphanumerics only (C isalpha: ASCII letters). Lock out IllIll twits,
    # and two capitals in a row (or a short name of mostly capitals).
    f_ill = True
    adjcaps = cleancaps = False
    total_caps = 0
    for c in name:
        if c not in string.ascii_letters:
            return False
        if c in string.ascii_uppercase:
            if adjcaps:
                cleancaps = True
            total_caps += 1
            adjcaps = True
        else:
            adjcaps = False
        if c.lower() not in ("i", "l"):
            f_ill = False
    if f_ill:
        return False
    if cleancaps or (total_caps > len(name) // 2 and len(name) < 3):
        return False

    # Prevent players from naming themselves after mobs.
    for template in instance.npc_templates.values():
        if game_utils.is_name(name, template.name):
            return False

    return True


def _old_port_name_ok(name: str) -> bool:
    """The name rules the port used before Task 18: not one of ten reserved
    names, 2 to 12 letters (str.isalpha), and not only i and l. A character
    made under them keeps logging in (con_get_name)."""
    if name in ("All", "Auto", "Immortal", "Self", "Someone", "Something", "The", "You", "Loner", "Alander"):
        return False
    if len(name) < 2 or len(name) > 12 or not name.isalpha():
        return False
    return any(c.lower() not in ("i", "l") for c in name)


def con_get_name(self: TelnetClient) -> None:
    """State CON_GET_NAME (stock comm.c nanny): the name was typed. An empty line closes the connection.
    A name a pack or the rules refuse, a denied or banned site, a wizlock or a newlock end it too. A saved
    character goes to the password, and a new name asks "Did I get that right?"."""
    argument = (self.get_command() or "").strip()
    # Stock: an empty line ends the connection.
    if not argument:
        comm.close_socket(self)
        return
    # Stock comm.c 1573: argument[0] = UPPER(argument[0]). Only the first
    # letter: a new character keeps the case it was typed in, and
    # check_parse_name sees it (two capitals in a row are refused).
    name = argument[:1].upper() + argument[1:]

    # Stock checks the name at every login (comm.c 1573-1577). The port
    # checks a NEW name only: a character whose pfile exists still logs in
    # when its name passes the rules the port used before Task 18, though
    # stock would refuse it (a mob's keyword, "Rom", "Alan...", a letter
    # outside ASCII). An owner decision: wave-4 backlog item 28. Those
    # rules saw the name title-cased.
    # hooks.legal_name: stock's check_parse_name, or a pack's rules, which
    # may give the name back in another case.
    accepted = hooks.legal_name(name)
    legal = bool(accepted)
    name = accepted or name
    if not legal and not _old_port_name_ok(name.title()):
        self.send("Illegal name, try another.\nName: ")
        return
    if hooks.name_denied(name):
        self.send("You are denied access.\n")
        comm.close_socket(self)
        return

    stub = handler_pc.Pc.load_stub(name)
    if not stub and (not legal or hooks.name_refused(name)):
        self.send("Illegal name, try another.\nName: ")
        return
    if stub:
        # Stock load_char_obj reads the whole pfile here; the port reads the
        # login stub and loads the pfile after the password.
        found = True
        ch_dummy = CharDummy()
        ch_dummy.desc = self
        self.character = ch_dummy
        ch_dummy.send = self.send  # ty: ignore[invalid-assignment] the character's output goes straight to its connection (save.legacy_load_char_obj does the same); the two send methods differ only in their parameter's name
        # Stock load_char_obj finds the pfile by capitalize(name) and takes
        # the name the pfile holds (save.c fread_char "Name").
        name = stub.name
        ch_dummy.name = name
        ch_dummy.stub = stub
        ch_dummy.pwd = stub.pwd
        ch_dummy.auth = TwoFactorAuth(stub.auth) if stub.auth else None
        denied = stub.is_banned
        permitted = stub.is_permit
    else:
        found, ch_dummy = save.legacy_load_char_obj(self, name)
        # Stock load_char_obj makes the character, but only CON_READ_MOTD
        # puts it on char_list. Until then no update loop, autosave or world
        # search may reach it (a half-made character was saved and kept its
        # name taken).
        ch_dummy.remove_from_char_list()
        ch_dummy.send = self.send  # ty: ignore[invalid-assignment] the character's output goes straight to its connection (save.legacy_load_char_obj does the same); the two send methods differ only in their parameter's name
        ch_dummy.desc = self
        self.character = ch_dummy
        denied = ch_dummy.act & PlrFlag.DENY
        permitted = ch_dummy.act & PlrFlag.PERMIT

    if denied:
        logger.info("Denying access to %s@%s" % (name, self.host))
        self.send("You are denied access.\n")  # stock comm.c 1585-1592
        comm.close_socket(self)
        return
    if ban.check_ban(self.host, ban.BAN_PERMIT) and not permitted:
        self.send("Your site has been banned from this mud.\n")
        comm.close_socket(self)
        return

    # Stock check_reconnect(d, name, FALSE): a character already in the
    # game, playing or link-dead, is an old player even before it has a
    # pfile. It also hands its password over, and only then does stock
    # check the wizlock.
    if comm.check_reconnect(self, name, False):
        found = True
    elif settings.WIZLOCK and not (
        stub.is_immortal
        if stub
        else cast(
            "handler_pc.Pc", ch_dummy
        ).is_immortal()  # Pc: with no stub, ch_dummy is the new Pc save.legacy_load_char_obj made above
    ):
        self.send("The game is wizlocked.\n")  # stock comm.c 1601-1610
        comm.close_socket(self)
        return

    if found:
        ch_dummy.send("Password: ")
        self.password_mode_on()
        self.set_connected(con_get_old_password)
        return
    else:
        if settings.NEWLOCK:
            ch_dummy.send("The game is newlocked.\n")  # stock comm.c 1624-1629
            comm.close_socket(self)
            return
        if ban.check_ban(self.host, ban.BAN_NEWBIES):
            ch_dummy.send("New players are not allowed from your site.\n")
            comm.close_socket(self)
            return
        ch_dummy.send("Did I get that right, %s (Y/N)? " % ch_dummy.name)
        self.set_connected(con_confirm_new_name)
    return


def con_confirm_new_name(self: TelnetClient) -> None:
    """State CON_CONFIRM_NEW_NAME (stock comm.c nanny): Y asks for a password for the new name,
    N goes back to the name prompt."""
    argument = cast("str", self.get_command())[:1].lower()  # a nanny state runs only with a line waiting
    ch_dummy = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)
    if argument == "y":
        ch_dummy.send("New character.\nGive me a password for %s: " % ch_dummy.name)
        cast("TelnetClient", ch_dummy.desc).password_mode_on()  # this descriptor: save.legacy_load_char_obj bound it
        self.set_connected(con_get_new_password)
    elif argument == "n":
        ch_dummy.send("Ok, what IS it, then? ")
        # Stock: free_char(d->character); d->character = NULL. The new Pc
        # con_get_name made still holds an instance id, so release it too.
        comm._free_unplaced_character(ch_dummy)
        ch_dummy.desc = None
        self.character = None
        self.set_connected(con_get_name)
    else:
        ch_dummy.send("Please type Yes or No? ")


def con_get_new_password(self: TelnetClient) -> None:
    """State CON_GET_NEW_PASSWORD (stock comm.c nanny): the first password of a new character.
    Refuses one that hooks.password_too_short does, and asks it again."""
    argument = cast("str", self.get_command())  # a nanny state runs only with a line waiting
    ch_dummy = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)
    # Stock comm.c 1751-1753: "\n\r" first. The client echoes nothing
    # while the echo is off, so the next prompt would share the line.
    ch_dummy.send("\n")
    if hooks.password_too_short(argument):
        ch_dummy.send("Password must be at least five characters long.\nPassword: ")
        return
    ch_dummy.pwd = passwords.hash_password(argument)

    # Stock sends no echo_off_str here: the echo is still off from
    # CON_CONFIRM_NEW_NAME (comm.c 1731-1733).
    ch_dummy.send("Please retype password: ")
    self.set_connected(con_confirm_new_password)


def con_confirm_new_password(self: TelnetClient) -> None:
    """State CON_CONFIRM_NEW_PASSWORD (stock comm.c nanny): the password typed again. A mismatch goes back to the
    first one. A match starts creation (hooks.creation_begins)."""
    argument = cast("str", self.get_command())  # a nanny state runs only with a line waiting
    ch_dummy = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)
    # Stock comm.c 1782-1784: "\n\r" first, as in CON_GET_NEW_PASSWORD.
    ch_dummy.send("\n")

    if not passwords.verify(argument, ch_dummy.pwd):
        # The echo stays off (stock 1787-1792 sends no echo_off_str).
        ch_dummy.send("Passwords don't match.\nRetype password: ")
        self.set_connected(con_get_new_password)
        return
    # Stock keeps using the one character load_char_obj made in
    # CON_GET_NAME (here save.legacy_load_char_obj, which already bound it
    # to this descriptor). Building a second Pc left the first registered,
    # with this live descriptor as its desc.
    ch = ch_dummy
    cast("TelnetClient", ch.desc).password_mode_off()  # this descriptor: save.legacy_load_char_obj bound it
    hooks.creation_begins(ch)


def ask_race(ch: handler_pc.Pc) -> None:
    """Stock's first question of creation (hooks.creation_begins)."""
    ch.send("The following races are available:\n  ")
    for race in const.races_to_pick():
        ch.send("%s " % race)

    ch.send("\nWhat is your race (help for more information)? ")
    cast("TelnetClient", ch.desc).set_connected(con_get_new_race)  # this descriptor: save.legacy_load_char_obj bound it


def con_get_new_race(self: TelnetClient) -> None:
    """State CON_GET_NEW_RACE (stock comm.c nanny): the race. "help" shows help, and a name that is not
    a race lists those to pick from. Then asks for the sex."""
    argument = cast("str", self.get_command()).lower()  # a nanny state runs only with a line waiting
    ch = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)
    # Stock comm.c 1810-1821: one_argument, then strcmp(arg, "help"), so
    # only the word "help" asks for help. The prompt follows the help
    # text at once.
    rest, word = game_utils.read_word(argument)
    if word == "help":
        if not rest:
            ch.do_help("race help")
        else:
            ch.do_help(rest)
        ch.send("What is your race (help for more information)? ")
        return

    race = state_checks.prefix_lookup(const.races_to_pick(), argument)

    if not race:
        ch.send("That is not a valid race.\n")
        ch.send("The following races are available:\n  ")
        for name in const.races_to_pick():
            ch.send("%s " % name)
        ch.send("\nWhat is your race? (help for more information) ")
        return

    ch.race = const.race_table[race.name]
    # initialize stats */
    for i in range(merc.MAX_STATS):
        ch.perm_stat[i] = race.stats[i]
    ch.affected_by |= const.race_table[race.name].aff
    ch.imm_flags |= const.race_table[race.name].imm
    ch.res_flags |= const.race_table[race.name].res
    ch.vuln_flags |= const.race_table[race.name].vuln
    # Stock assigns form and parts (ch->form = race_table[race].form).
    ch.form = FormFlag(0)
    ch.form |= const.race_table[race.name].form
    ch.parts = PartFlag(0)
    ch.parts |= const.race_table[race.name].parts

    # add skills */
    for i in race.skills:
        ch.group_add(i, False)

    # add cost */
    ch.points = race.points
    ch.size = race.size

    ch.send("What is your sex (M/F)? ")
    self.set_connected(con_get_new_sex)
    return


def con_get_new_sex(self: TelnetClient) -> None:
    """State CON_GET_NEW_SEX (stock comm.c nanny): m or f sets the sex, then the class is asked."""
    argument = cast("str", self.get_command())[:1].lower()  # a nanny state runs only with a line waiting
    ch = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)

    if argument == "m":
        ch.sex = merc.SEX_MALE
        ch.true_sex = merc.SEX_MALE
    elif argument == "f":
        ch.sex = merc.SEX_FEMALE
        ch.true_sex = merc.SEX_FEMALE
    else:
        ch.send("That's not a sex.\nWhat IS your sex? ")
        return

    # Stock comm.c 1884-1891: the names joined by single spaces. "[[" and
    # "]]" are the color-code escapes for "[" and "]".
    ch.send("Select a class [[%s]]: " % " ".join(_classes_to_pick(ch)))
    self.set_connected(con_get_new_class)
    return


def _pc_race(ch: handler_pc.Pc) -> const.PcRace:
    """A new character's race: one of races_to_pick."""
    return const.pc_race_table[ch.race.name]


def _classes_to_pick(ch: handler_pc.Pc) -> dict[str, const.Guild]:
    """The classes a new character of its race may take (hooks.may_choose_class)."""
    race = _pc_race(ch)
    return {name: guild for name, guild in const.guild_table.items() if hooks.may_choose_class(race, guild)}


_ALIGNMENT_WORDS = {"g": "good", "n": "neutral", "e": "evil"}


def _which_alignment(choices: dict[str, int]) -> str:
    """Stock's question, "Which alignment (G/N/E)? ", for the letters of the choices."""
    return "Which alignment (%s)? " % "/".join(letter.upper() for letter in choices)


def con_get_new_class(self: TelnetClient) -> None:
    """State CON_GET_NEW_CLASS (stock comm.c nanny): the class (guild). Tells wiznet of a new player.
    Then the alignment is asked, or set at once if the race and class allow one (hooks.alignment_choices)."""
    argument = cast("str", self.get_command())  # a nanny state runs only with a line waiting
    ch = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)

    guild = state_checks.prefix_lookup(_classes_to_pick(ch), argument)

    if not guild:
        ch.send("That's not a class.\nWhat IS your class? ")
        return

    ch.guild = guild

    log_buf = "%s@%s new player." % (ch.name, self.host)  # stock comm.c 1908: d->host
    logger.info(log_buf)
    handler_game.wiznet("Newbie alert!  $N sighted.", ch, None, WizFlag.NEWBIES, 0, 0)
    handler_game.wiznet(log_buf, None, None, WizFlag.SITES, 0, ch.trust)

    choices = hooks.alignment_choices(_pc_race(ch), guild)
    if len(choices) < 2:
        for letter, alignment in choices.items():
            ch.send("\nYou must be of %s alignment.\n" % _ALIGNMENT_WORDS[letter])
            ch.alignment = alignment
        _alignment_chosen(ch)
        self.set_connected(con_default_choice)
        return
    words = [_ALIGNMENT_WORDS[letter] for letter in choices]
    either = ", ".join(words[:-1]) + ("," if len(words) > 2 else "") + " or " + words[-1]
    ch.send("\nYou may be %s.\n" % either)
    ch.send(_which_alignment(choices))
    self.set_connected(con_get_alignment)
    return


def con_get_alignment(self: TelnetClient) -> None:
    """State CON_GET_ALIGNMENT (stock comm.c nanny): the alignment letter, from those hooks.alignment_choices
    gives. Then asks whether to customize."""
    argument = cast("str", self.get_command())[:1].lower()  # a nanny state runs only with a line waiting
    ch = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)

    choices = hooks.alignment_choices(_pc_race(ch), cast("const.Guild", ch.guild))  # CON_GET_NEW_CLASS set it
    if argument not in choices:
        ch.send("That's not a valid alignment.\n")
        ch.send(_which_alignment(choices))
        return
    ch.alignment = choices[argument]

    ch.send("\n")
    _alignment_chosen(ch)
    self.set_connected(con_default_choice)


def _alignment_chosen(ch: handler_pc.Pc) -> None:
    """The rest of stock CON_GET_ALIGNMENT, once the alignment is set."""
    ch.group_add("rom basics", False)
    ch.group_add(ch.guild.base_group, False)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
    ch.learned["recall"] = 50
    ch.send("Do you wish to customize this character?\n")
    ch.send("Customization takes time, but allows a wider range of skills and abilities.\n")
    ch.send("Customize (Y/N)? ")


def con_default_choice(self: TelnetClient) -> None:
    """State CON_DEFAULT_CHOICE (stock comm.c nanny): Y starts customizing skills and groups.
    N takes the class's default group and asks for a weapon."""
    argument = cast("str", self.get_command())[:1].lower()  # a nanny state runs only with a line waiting
    ch = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)

    ch.send("\n")
    if argument == "y":
        ch.gen_data = world_classes.Gen()
        ch.gen_data.points_chosen = ch.points
        ch.do_help("group header")
        ch.list_group_costs()
        ch.send("You already have the following skills:\n")
        ch.do_skills("")
        ch.do_help("menu choice")
        self.set_connected(con_gen_groups)
    elif argument == "n":
        ch.group_add(ch.guild.default_group, True)  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        ch.send("\n")
        ch.send("Please pick a weapon from the following choices:\n")
        ch.send(_weapon_choices(ch))
        self.set_connected(con_pick_weapon)

    else:
        ch.send("Please answer (Y/N)? ")


def _weapon_choices(ch: handler_pc.Pc) -> str:
    """Stock's weapon list: each weapon learned above 0, then the prompt."""
    names = [weapon.name for weapon in const.weapon_table.values() if ch.learned.get(weapon.gsn, 0) > 0]
    return "".join("%s " % name for name in names) + "\nYour choice? "


def con_pick_weapon(self: TelnetClient) -> None:
    """State CON_PICK_WEAPON (stock comm.c nanny): the starting weapon, which must be a skill the character
    knows. It is learned to 40 percent, then the motd is shown."""
    argument = cast("str", self.get_command())  # a nanny state runs only with a line waiting
    ch = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)
    ch.send("\n")
    weapon = state_checks.prefix_lookup(const.weapon_table, argument)
    # Stock reads learned[] directly: a skill never learned is 0.
    if not weapon or ch.learned.get(weapon.gsn, 0) <= 0:
        ch.send("That's not a valid selection. Choices are:\n")
        ch.send(_weapon_choices(ch))
        return

    ch.learned[weapon.gsn] = 40
    ch.send("\n")
    ch.do_help("motd")
    self.set_connected(con_read_motd)


def con_gen_groups(self: TelnetClient) -> None:
    """State CON_GEN_GROUPS (stock comm.c nanny): the skill and group menu. Each line is a menu command.
    "done" needs more than 40 points taken over the race's own. Then the cost is shown and the weapon asked."""
    argument = cast("str", self.get_command()).lower()  # a nanny state runs only with a line waiting
    ch = cast("handler_pc.Pc", self.character)  # the new Pc con_get_name made (no pfile)
    ch.send("\n")

    if argument == "done":
        if ch.points == const.pc_race_table[ch.race.name].points:
            ch.send("You didn't pick anything.\n")
            return
        if ch.points <= 40 + const.pc_race_table[ch.race.name].points:
            ch.send(
                "You must take at least %d points of skills and groups"
                % (40 + const.pc_race_table[ch.race.name].points)
            )
            return

        ch.send("Creation points: %d\n" % ch.points)
        ch.send(
            # con_default_choice set gen_data before this state.
            "Experience per level: %d\n" % ch.exp_per_level(cast("world_classes.Gen", ch.gen_data).points_chosen)
        )
        if ch.points < 40:
            ch.train = game_utils.c_div(40 - ch.points + 1, 2)
        del ch.gen_data
        ch.gen_data = None
        ch.send("\n")
        ch.send("Please pick a weapon from the following choices:\n")
        ch.send(_weapon_choices(ch))
        self.set_connected(con_pick_weapon)
        return

    if not ch.parse_gen_groups(argument):
        ch.send("Choices are: list,learned,premise,add,drop,info,help, and done.\n")
    # Stock shows the menu prompt after every command but "done".
    ch.do_help("menu choice")


def con_get_old_password(self: TelnetClient) -> None:
    """State CON_GET_OLD_PASSWORD (stock comm.c nanny): the password of a saved character. A wrong one closes
    the connection. A right one goes on to the authenticator code if the character has one, else in."""
    argument = self.get_command() or ""
    ch_dummy = cast(
        "CharDummy | handler_pc.Pc", self.character
    )  # con_get_name made it: a CharDummy, or a new Pc (no pfile)
    # Stock comm.c 1648-1650: "\n\r" first (the typed password was not
    # echoed); echo_on_str only after a right password (1659).
    ch_dummy.send("\n")
    # ch_dummy.pwd is the pfile's password, or the one check_reconnect
    # handed over from the character already in the game. The line as
    # typed is tried first, as stock checks it (spaces kept). Then the
    # line with its spaces stripped: before wave 4, miniboa stripped every
    # line, so a password made then was hashed without the spaces at its
    # ends (wave-4 backlog item 29, ruled 2026-10-12).
    typed = argument
    right = passwords.verify(typed, ch_dummy.pwd)
    if not right and argument != argument.strip():
        typed = argument.strip()
        right = passwords.verify(typed, ch_dummy.pwd)
    if not right:
        # Stock closes the connection on the first wrong password.
        ch_dummy.send("Wrong password.\n")
        hooks.wrong_password(ch_dummy.name, self)
        comm.close_socket(self)
        return
    if passwords.needs_upgrade(ch_dummy.pwd):
        # Only here is the password known as text. The character takes the
        # new hash when this login reaches it (_password_accepted, or
        # comm.check_reconnect), and its next save writes it.
        ch_dummy.pwd = passwords.hash_password(typed)
    # write_to_buffer(d, echo_on_str, 0). The desc is this descriptor
    # (con_get_name bound it).
    cast("TelnetClient", ch_dummy.desc).password_mode_off()

    if ch_dummy.auth:
        ch_dummy.failed_attempts = 0
        ch_dummy.send("Authenticator code: ")
        self.set_connected(con_get_timecode)
        return

    _password_accepted(self, ch_dummy)


def con_get_timecode(self: TelnetClient) -> None:
    """The port's authenticator code, asked after a right password."""
    argument = cast("str", self.get_command())  # a nanny state runs only with a line waiting
    ch_dummy = cast(
        "CharDummy | handler_pc.Pc", self.character
    )  # con_get_name made it: a CharDummy, or a new Pc (no pfile)

    # con_get_old_password comes to this state only when auth is set.
    if not cast("TwoFactorAuth", ch_dummy.auth).verify(argument):
        ch_dummy.send("\nWrong timecode.\n")
        ch_dummy.failed_attempts += 1
        if ch_dummy.failed_attempts > 3:
            comm.close_socket(self)
        else:
            ch_dummy.send("Authenticator code: ")
            self.set_connected(con_get_timecode)
        return

    ch_dummy.send("\n")
    _password_accepted(self, ch_dummy)


def _password_accepted(self: TelnetClient, ch_dummy: CharDummy | handler_pc.Pc) -> None:
    """The rest of stock CON_GET_OLD_PASSWORD, once the password (and the
    authenticator code) is right."""
    if comm.check_playing(self, ch_dummy.name):
        return

    if comm.check_reconnect(self, ch_dummy.name, True):
        return
    # Stock enters with the character load_char_obj made at CON_GET_NAME.
    # The port reads the pfile only now.
    ch = handler_pc.Pc.load(ch_dummy.name)
    if ch is not None:
        if passwords.needs_upgrade(ch.pwd):
            ch.pwd = cast(
                "str", ch_dummy.pwd
            )  # str: con_get_old_password checked it, and put a new hash there for an old one
        # Free what CON_GET_NAME made instead: a CharDummy, or the blank Pc
        # of a name whose character had no pfile yet.
        comm._free_unplaced_character(ch_dummy)
        ch.remove_from_char_list()  # until CON_READ_MOTD, as for a new character
    elif isinstance(ch_dummy, handler_pc.Pc):
        # No pfile: the in-game character this name matched left unsaved
        # (eg. purged at level 1). Stock enters with the blank character
        # CON_GET_NAME made; it is already off the char list.
        ch = ch_dummy
    else:
        # The pfile behind the login stub is gone: nothing to enter with.
        self.send("Reconnect attempt failed.\nName: ")
        comm._free_unplaced_character(ch_dummy)
        self.character = None
        self.set_connected(con_get_name)
        return
    del ch_dummy
    ch.send = self.send  # ty: ignore[invalid-assignment] the character's output goes straight to its connection (save.legacy_load_char_obj does the same); the two send methods differ only in their parameter's name
    ch.desc = self
    self.character = ch
    hooks.tell_login(ch, self)
    if ch.is_immortal():
        ch.do_help("imotd")
        self.set_connected(con_read_imotd)
    else:
        ch.do_help("motd")
        self.set_connected(con_read_motd)
    return


def stock_tell_login(ch: handler_pc.Pc, d: TelnetClient) -> None:
    """Stock comm.c CON_GET_OLD_PASSWORD's log and wiznet (hooks.tell_login)."""
    log_buf = "%s@%s has connected." % (ch.name, d.host)  # stock comm.c 1667: d->host
    logger.info(log_buf)
    handler_game.wiznet(log_buf, None, None, WizFlag.SITES, 0, ch.trust)


# RT code for breaking link */
def con_break_connect(self: TelnetClient) -> None:
    """State CON_BREAK_CONNECT (stock comm.c nanny): the name is already playing. Y closes the old
    connection and reconnects, N goes back to the name prompt."""
    argument = cast("str", self.get_command())[:1].lower()  # a nanny state runs only with a line waiting
    ch = cast("CharDummy | handler_pc.Pc", self.character)  # con_get_name made it: a CharDummy, or a new Pc (no pfile)

    if argument == "y":
        for d_old in merc.descriptor_list[:]:
            if d_old == self or not d_old.character:
                continue
            chname = d_old.original.true_name if d_old.original else d_old.character.true_name
            if ch.name.lower() != chname.lower():  # stock str_cmp
                continue
            comm.close_socket(d_old)
        if comm.check_reconnect(self, ch.name, True):
            return
        self.send("Reconnect attempt failed.\nName: ")
        comm._free_unplaced_character(self.character)  # stock free_char
        self.character = None
        self.set_connected(con_get_name)
        return
    if argument == "n":
        self.send("Name: ")
        comm._free_unplaced_character(self.character)  # stock free_char
        self.character = None
        self.set_connected(con_get_name)
        return

    self.send("Please type Y or N? ")
    return


def con_read_imotd(self: TelnetClient) -> None:
    """State CON_READ_IMOTD (stock comm.c nanny): any key after the immortal motd. Shows the motd."""
    self.get_command()  # stock nanny takes the line; this state ignores it
    ch = cast("handler_pc.Pc", self.character)  # the Pc _password_accepted or creation bound
    ch.send("\n")
    ch.do_help("motd")
    self.set_connected(con_read_motd)


def con_read_motd(self: TelnetClient) -> None:
    """State CON_READ_MOTD (stock comm.c nanny): any key after the motd. The character joins the game.
    It is put in a room (a new one in the school, an immortal in the chat room, else where it quit or the
    temple), the room is told, and it looks. The first player ever to log in becomes the implementor."""
    self.get_command()  # stock nanny takes the line; this state ignores it
    ch = cast("handler_pc.Pc", self.character)  # the Pc _password_accepted or creation bound
    if not ch.pwd:
        ch.send("Warning! Null password!\n")
        ch.send("Please report old password with bug.\n")
        ch.send("Type 'password null <new password>' to fix.\n")

    ch.send(hooks.welcome(ch))
    # Stock builds the pet in load_char_obj (save.c fread_pet 1150:
    # create_mobile puts it on char_list), before the owner joins char_list
    # here: the pet is older than its owner.
    pet_persist.restore_pet(ch)
    # Stock: ch->next = char_list; char_list = ch. The world's loops see the
    # character from here on, not while it was still in the nanny.
    ch.add_to_char_list()
    ch.reset()
    self.set_connected(con_playing)
    unread_first = hooks.unread_before_room(ch)
    if unread_first:
        ch.do_unread("")
    hooks.entering(ch)

    # Stock places the character with ONE if / else if chain. The level-0
    # block changes ch.level, so decide which branch runs before it does.
    new_player = ch.level == 0
    if new_player:
        hooks.first_login(ch)

        # TODO: create a player manifest that we can use/check, instead of needing to walk the dir.
        player_files = os.listdir(settings.PLAYER_DIR)
        if len(player_files) < 1:
            for iLevel in range(ch.level, merc.MAX_LEVEL):
                ch.level += 1
                update.advance_level(ch, True)
            ch.exp = hooks.exp_for_level(ch, max(1, ch.level))
            ch.trust = 0
            ch.save()
            ch.send(
                "\n\nCongratulations!  As the first player to log into this MUD, you are now\n"
                + "the IMPLEMENTOR, the sucker in charge, the place where the buck stops.\n"
                + "Enjoy!\n\n"
            )
    elif ch._environment in instance.global_instances.keys():
        # Stock: else if (ch->in_room != NULL) char_to_room(ch, ch->in_room).
        # A valid saved room id only means the room object still exists
        # (eg. no reboot since this player quit); the player's own id was
        # never re-added to its people list, so always put() them in,
        # unconditionally (the room object fetched by this exact id can
        # never fail `!= room.instance_id`, so that check never ran).
        # A character's _environment is the room that holds it.
        room = cast("Room | None", instance.global_instances.get(ch._environment, None))
        if room:
            room.put(ch)
    elif ch.is_immortal():
        to_instance_id = instance.instances_by_room[merc.ROOM_VNUM_CHAT][0]
        to_instance = instance.rooms[to_instance_id]
        to_instance.put(ch)
    else:
        to_instance_id = instance.instances_by_room[merc.ROOM_VNUM_TEMPLE][0]
        to_instance = instance.rooms[to_instance_id]
        to_instance.put(ch)

    handler_game.act("$n has entered the game.", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")

    handler_game.wiznet(
        "$N has left real life behind.",
        ch,
        None,
        WizFlag.LOGINS,
        WizFlag.SITES,
        ch.trust,
    )
    if ch.pet:
        pet = instance.characters[ch.pet]
        cast("Room", ch.in_room).put(pet)  # every branch above put ch in a room
        handler_game.act("$n has entered the game.", pet, None, None, merc.TO_ROOM)

    if not unread_first:
        ch.do_unread("")
    hooks.logged_in(ch)


def stock_first_login(ch: handler_pc.Pc) -> None:
    """Stock comm.c CON_READ_MOTD's new character (hooks.first_login)."""
    ch.perm_stat[ch.guild.attr_prime] += 3  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
    ch.position = merc.POS_STANDING
    ch.level = 1
    ch.exp = hooks.exp_for_level(ch, 1)
    ch.hit = ch.max_hit
    ch.mana = ch.max_mana
    ch.move = ch.max_move
    ch.train = 3
    ch.practice = 5
    buf = (
        "the %s"
        % ch.guild.titles[ch.level][  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            1 if ch.sex == merc.SEX_FEMALE else 0
        ]
    )
    ch.title = buf
    # ch.prompt = "<%hhp %mm %vmv> "
    # Stock do_outfit("") takes the weapon the character knows best:
    # CON_PICK_WEAPON set the picked one to 40.
    ch.do_outfit("")
    ch.put(object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_MAP], 0))
    school_id = instance.instances_by_room[merc.ROOM_VNUM_SCHOOL][0]
    school = instance.rooms[school_id]
    school.put(ch)
    ch.send("\n")
    ch.do_help("newbie info")
    ch.send("\n")


def con_playing(self: TelnetClient) -> None:
    """State CON_PLAYING (stock comm.c nanny): one line typed by a player in the game. A blank line becomes
    a single space, and the line goes through the alias check to the command interpreter."""
    command = cast("str", self.get_command())  # a nanny state runs only with a line waiting
    # Stock comm.c read_from_buffer (1137-1139) turns a blank line into " ",
    # and game_loop hands every line to substitute_alias: with a prefix set,
    # a blank line runs the prefix ("say" -> "say  "). Without one,
    # interpret drops it.
    if not command.strip():
        command = " "
    handler_game.substitute_alias(self, command)
