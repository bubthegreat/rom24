"""Parity wave 4, Task 11: login and character creation, as the
differential sweep (tools/difftest/scenarios/creation.py and smoke.py)
found them.

Each test drives the real nanny through comm.process_input with a
TelnetClient, as test_new_character_login.py does, and checks the text
stock comm.c nanny sends (1543-2134).
"""

from helpers import make_pc
from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _creation,
    _gone,
    _type,
    new_login,
)

from rom24 import comm, merc, nanny, settings
from rom24.flags import PlrFlag, WizFlag

PASSWORD = "secret1"
WILL_ECHO = "\xff\xfb\x01"  # IAC WILL ECHO, as cp1252 text
WONT_ECHO = "\xff\xfc\x01"


def _text(out):
    """The text without the echo telnet commands."""
    return out.replace(WILL_ECHO, "").replace(WONT_ECHO, "")


def _to(d, lines):
    out = ""
    for line in lines:
        out += _type(d, line)
    return out


# --- CON_GET_NEW_PASSWORD and CON_CONFIRM_NEW_PASSWORD -----------------------


def test_a_new_password_line_gets_a_line_end_first(new_login, discord):
    """Stock comm.c 1751-1753 (CON_GET_NEW_PASSWORD) writes "\\n\\r" before
    anything else: the client does not echo the typed password, so the
    next prompt would share its line."""
    d = new_login
    try:
        _to(d, ["Pwnewline", "y"])
        assert _type(d, PASSWORD) == "\nPlease retype password: "
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_a_short_new_password_gets_a_line_end_first(new_login, discord):
    """The "\\n\\r" comes before the length check (comm.c 1751-1760)."""
    d = new_login
    try:
        _to(d, ["Pwshort", "y"])
        assert _type(d, "abc") == "\nPassword must be at least five characters long.\nPassword: "
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_the_echo_stays_off_until_the_password_is_retyped_right(new_login, discord):
    """Stock turns the echo off once, with "Give me a password" (comm.c
    1731-1733), and on again only after a right retype, after its "\n\r"
    (1782-1795). The port sent IAC WILL ECHO again with each password
    prompt."""
    d = new_login
    try:
        _to(d, ["Pwecho"])
        assert _type(d, "y").count(WILL_ECHO) == 1
        assert WILL_ECHO not in _type(d, "abc")
        assert WILL_ECHO not in _type(d, PASSWORD)
        assert WILL_ECHO not in _type(d, "wrong12")
        assert WILL_ECHO not in _type(d, PASSWORD)
        assert _type(d, PASSWORD).startswith("\n" + WONT_ECHO + "The following races are available:")
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_the_retyped_password_line_gets_a_line_end_first(new_login, discord):
    """Stock comm.c 1782-1784 (CON_CONFIRM_NEW_PASSWORD): "\\n\\r" first,
    for a match and for a mismatch."""
    d = new_login
    try:
        _to(d, ["Pwretype", "y", PASSWORD])
        assert _type(d, "wrong12") == "\nPasswords don't match.\nRetype password: "
        _type(d, PASSWORD)
        assert _text(_type(d, PASSWORD)).startswith("\nThe following races are available:\n  human elf dwarf giant \n")
        assert discord.drain() == []
    finally:
        _gone(d.character)


# --- CON_GET_NEW_RACE ----------------------------------------------------------


def test_race_help_is_followed_by_the_prompt_with_no_blank_line(new_login, discord):
    """Stock comm.c 1812-1820: do_help, then "What is your race (help for
    more information)? " right after the help text."""
    d = new_login
    try:
        _to(d, _creation("Racehelp")[:4])
        out = _type(d, "help")
        assert out.endswith("(i.e. 'help dwarf')\nWhat is your race (help for more information)? "), out
        out = _type(d, "help giant")
        assert out.endswith("(Only giant warriors recive bash).\nWhat is your race (help for more information)? ")
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_only_the_word_help_asks_for_race_help(new_login, discord):
    """Stock comm.c 1810-1812: one_argument, then strcmp(arg, "help"). A
    word that only starts with "help" goes to race_lookup and is refused."""
    d = new_login
    try:
        _to(d, _creation("Racehelper")[:4])
        assert _type(d, "helper").startswith("That is not a valid race.\n")
        assert d.is_connected(nanny.con_get_new_race)
        assert discord.drain() == []
    finally:
        _gone(d.character)


# --- CON_GET_NEW_SEX -------------------------------------------------------------


def test_the_class_list_has_no_trailing_space(new_login, discord):
    """Stock comm.c 1884-1891 joins the class names with single spaces:
    "Select a class [mage cleric thief warrior]: "."""
    d = new_login
    try:
        _to(d, _creation("Classlist")[:5])
        assert _type(d, "m") == "Select a class [mage cleric thief warrior]: "
        assert discord.drain() == []
    finally:
        _gone(d.character)


# --- CON_READ_MOTD -----------------------------------------------------------------


def test_entering_the_game_prints_no_terminal_line(new_login, discord):
    """Stock CON_READ_MOTD (comm.c 2062-2130) ends with do_look "auto",
    the wiznet, the pet and do_unread. The port also sent two blank lines
    and do_term("") ("Terminal Type is ...")."""
    d = new_login
    try:
        out = _to(d, _creation("Noterm"))
        assert "Terminal Type" not in out
        assert "passed level 5.'\nYou have no unread notes.\n" in out, out
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_a_returning_character_gets_no_terminal_line(new_login, discord):
    d = new_login
    try:
        _to(d, _creation("Noterm"))
        _type(d, "quit")
        d = _connect()
        out = _to(d, ["Noterm", PASSWORD, ""])
        assert "Terminal Type" not in out
        assert "passed level 5.'\nYou have no unread notes.\n" in out, out
        assert discord.drain() == []
    finally:
        _gone(d.character)


# --- close_socket: process_output(dclose, FALSE) -----------------------------------


def test_a_snooper_sees_the_last_output_of_a_quitting_victim(new_login, discord):
    """Stock close_socket (comm.c 966-973) flushes the victim's output with
    process_output(dclose, FALSE), which sends the snooper "> " and that
    output (1290-1296; no name: extract_char cleared d->character), and
    then "Your victim has left the game." The port flushed it raw, so the
    snooper never saw "Alas, all good things must come to an end."."""
    d = new_login
    imp = make_pc(name="Snoopquitimp", room_vnum=3001, level=60)
    di = _connect()
    di.character, imp.desc = imp, di
    imp.send = di.send
    di.set_connected(nanny.con_playing)
    try:
        _to(d, _creation("Snoopquit"))
        d.snoop_by = di
        di.send_buffer = ""
        _type(d, "quit")
        heard = di.send_buffer.replace("\r\n", "\n")
        assert "\n% quit\n> Alas, all good things must come to an end.\nYour victim has left the game.\n" in heard, (
            heard
        )
        assert discord.drain() == []
    finally:
        comm.close_socket(di)
        _gone(imp)
        _gone(d.character)


# --- CON_GET_NAME: refusals, and CON_GET_OLD_PASSWORD -------------------------


def _closed(d):
    return not d.active and d not in merc.descriptor_list


def test_a_denied_character_is_told_and_closed(new_login, discord):
    """Stock comm.c 1585-1592: "You are denied access.\\n\\r", then
    close_socket."""
    d = new_login
    try:
        _to(d, _creation("Denyme"))
        d.character.act |= PlrFlag.DENY
        _type(d, "quit")
        d = _connect()
        assert _type(d, "Denyme") == "You are denied access.\n"
        assert _closed(d)
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_wizlock_refuses_a_mortal_with_stock_text(new_login, monkeypatch, discord):
    """Stock comm.c 1601-1610: "The game is wizlocked.\\n\\r"."""
    monkeypatch.setattr(settings, "WIZLOCK", True)
    d = new_login
    assert _type(d, "Wizlocknew") == "The game is wizlocked.\n"
    assert _closed(d)
    assert discord.drain() == []


def test_newlock_refuses_a_new_name_with_stock_text(new_login, monkeypatch, discord):
    """Stock comm.c 1624-1629: "The game is newlocked.\\n\\r"."""
    monkeypatch.setattr(settings, "NEWLOCK", True)
    d = new_login
    assert _type(d, "Newlocknew") == "The game is newlocked.\n"
    assert _closed(d)
    assert discord.drain() == []


def test_the_old_password_line_end_comes_before_the_echo_turns_on(new_login, discord):
    """Stock CON_GET_OLD_PASSWORD writes "\\n\\r" first (comm.c 1648-1650),
    and echo_on_str only after a right password (1659). A wrong one gets
    "Wrong password." with the echo still off, and the close."""
    d = new_login
    try:
        _to(d, _creation("Oldecho"))
        _type(d, "quit")
        d = _connect()
        _type(d, "Oldecho")
        assert _type(d, PASSWORD).startswith("\n" + WONT_ECHO)
        _type(d, "")
        _type(d, "quit")
        d = _connect()
        _type(d, "Oldecho")
        assert _type(d, "wrongpw") == "\nWrong password.\n"
        assert _closed(d)
        assert discord.drain() == []
    finally:
        _gone(d.character)


# --- CON_GET_NAME: the name's case ---------------------------------------------
#
# Stock comm.c 1573 capitalizes only the first letter (argument[0] =
# UPPER(argument[0])), so a new character keeps the case it was typed in,
# and check_parse_name sees that case (two capitals in a row are refused).
# load_char_obj finds the pfile by capitalize(name) and takes the name the
# pfile holds. check_playing and check_reconnect compare names with
# str_cmp, which ignores case. The port title-cased the whole name.


def test_a_new_name_keeps_the_case_it_was_typed_in(new_login, discord):
    d = new_login
    try:
        assert _type(d, "mcDuck") == "Did I get that right, McDuck (Y/N)? "
        _to(d, _creation("McDuck")[1:])
        assert d.character.name == "McDuck"
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_two_capitals_in_a_row_is_an_illegal_new_name(new_login, discord):
    d = new_login
    assert _type(d, "LOginmort") == "Illegal name, try another.\nName: "
    assert d.is_connected(nanny.con_get_name)
    assert discord.drain() == []


def test_an_old_name_typed_in_another_case_gets_the_pfile_name(new_login, discord):
    d = new_login
    try:
        _to(d, _creation("McQuack"))
        _type(d, "quit")
        d = _connect()
        assert _type(d, "mcquack") == "Password: " + WILL_ECHO
        _to(d, [PASSWORD, ""])
        assert d.character.name == "McQuack"
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_a_link_dead_character_reconnects_by_a_name_in_another_case(new_login, discord):
    """Stock check_reconnect (comm.c 2251-2255) matches with str_cmp: a
    link-dead level-1 character with no pfile yet is found by "mcwaddle"."""
    d = new_login
    ch = None
    try:
        _to(d, _creation("McWaddle"))
        ch = d.character
        comm.close_socket(d)  # link-dead, never saved
        d = _connect()
        assert _type(d, "mcwaddle") == "Password: " + WILL_ECHO
        assert "Reconnecting." in _type(d, PASSWORD)
        assert d.character is ch
        assert discord.drain() == []
    finally:
        _gone(ch)


def test_a_playing_character_is_found_by_a_name_in_another_case(new_login, discord):
    """Stock check_playing (comm.c 2290-2300) compares with str_cmp."""
    d = new_login
    try:
        _to(d, _creation("McHonk"))
        _type(d, "save")
        d2 = _connect()
        _type(d2, "mchonk")
        out = _type(d2, PASSWORD)
        assert "That character is already playing.\nDo you wish to connect anyway (Y/N)?" in out
        assert d2.is_connected(nanny.con_break_connect)
        comm.close_socket(d2)
        assert discord.drain() == []
    finally:
        _gone(d.character)


# --- WIZ_SITES: the site is d->host --------------------------------------------


def _sites(monkeypatch):
    from rom24 import handler_game

    heard = []
    real = handler_game.wiznet

    def spy(text, ch, obj, flag, flag_skip, min_level):
        if flag == WizFlag.SITES:
            heard.append(text)
        return real(text, ch, obj, flag, flag_skip, min_level)

    monkeypatch.setattr(handler_game, "wiznet", spy)
    return heard


def test_the_sites_lines_name_the_host_without_the_client_port(new_login, monkeypatch, discord):
    """Stock comm.c 1908 ("%s@%s new player.") and 1667 ("%s@%s has
    connected.") print d->host. The port printed addrport(): the address
    and the client's port number."""
    heard = _sites(monkeypatch)
    d = new_login
    try:
        _to(d, _creation("Sitenew"))
        _type(d, "quit")
        d = _connect()
        _to(d, ["Sitenew", PASSWORD])
        assert heard == ["Sitenew@127.0.0.1 new player.", "Sitenew@127.0.0.1 has connected."]
        assert discord.drain() == []
    finally:
        _gone(d.character)


def test_an_unsaved_playing_character_is_taken_over_by_a_name_in_another_case(new_login, discord):
    """Fix round 1, I2 (the reviewer's case). "McHonk" plays and was never
    saved, so the only match is the one in the game. A second connection
    types "mchonk": check_reconnect hands it the password (comm.c
    2251-2255), check_playing finds the player with str_cmp (2296-2302)
    and asks; "y" closes the old connection with str_cmp
    (CON_BREAK_CONNECT, 1695-1697) and check_reconnect takes McHonk over.
    With `==` in check_playing, the second connection enters the game as
    a blank "Mchonk"; with `!=` in CON_BREAK_CONNECT, the old connection
    stays and "Reconnect attempt failed."."""
    d = new_login
    ch = None
    try:
        _to(d, _creation("McHonk"))
        ch = d.character
        d2 = _connect()
        _type(d2, "mchonk")
        out = _type(d2, PASSWORD)
        assert "That character is already playing.\nDo you wish to connect anyway (Y/N)?" in out, out
        out = _type(d2, "y")
        assert "Reconnecting." in out, out
        assert "Reconnect attempt failed." not in out
        assert _closed(d), "the old connection is broken"
        assert d2.character is ch and ch.desc is d2
        assert d2.is_connected(nanny.con_playing)
        assert ch.name == "McHonk"
        assert discord.drain() == []
    finally:
        _gone(ch)
