"""Wave 7 Task 13: a link lost at a login prompt closes quietly.

Stock comm.c game_loop_unix closes a connection whose read failed in the
input pass (739-746):

    if ( d->character != NULL && d->connected == CON_PLAYING )
        save_char_obj( d->character );
    d->outtop = 0;
    close_socket( d );

It tests the connected state first, and only then saves (save_char_obj
returns at once for an NPC, save.c 111-112).

The port's close_lost_socket asked ``ch.is_npc()`` first. At the password
prompt (and the authenticator and break-connect prompts) d.character is a
nanny.CharDummy, which has no is_npc. So a client that dropped its link
there raised AttributeError: the close still ran (a finally), but the
output was not dropped, and the boundary guard posted the error to
Discord for each such drop. Now the state is tested first, as in stock.
Each test runs at all three prompts.
"""

import pytest

from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _create_and_quit,
    _type,
    _with_authenticator,
    new_login,
)

from rom24 import comm, merc, nanny

STATES = ["password", "timecode", "break_connect"]


def _at_the_prompt(state, d, name, monkeypatch):
    """A connection waiting at the password, authenticator or break-connect
    prompt, with a nanny.CharDummy as its character. Returns it and the
    other connections the test must close."""
    others = []
    if state == "timecode":
        _with_authenticator(d, name, monkeypatch)
    else:
        _create_and_quit(d, name)
    if state == "break_connect":
        # The same character waits at the MOTD on another connection, so
        # the right password asks "Do you wish to connect anyway (Y/N)?".
        first = _connect()
        _type(first, name)
        _type(first, "secret1")
        assert first.is_connected(nanny.con_read_motd)
        others.append(first)
    d = _connect()
    _type(d, name)
    if state != "password":
        _type(d, "secret1")
    wanted = {
        "password": nanny.con_get_old_password,
        "timecode": nanny.con_get_timecode,
        "break_connect": nanny.con_break_connect,
    }[state]
    assert d.is_connected(wanted)
    assert isinstance(d.character, nanny.CharDummy)
    return d, others


def _close(others):
    for other in others:
        comm.close_socket(other)


@pytest.mark.parametrize("state", STATES)
def test_a_link_lost_at_a_login_prompt_closes_with_no_report(state, new_login, monkeypatch, discord):
    d, others = _at_the_prompt(state, new_login, "Lost" + state.replace("_", "")[:6], monkeypatch)
    try:
        d.send("waiting output")  # dropped by the close (stock outtop = 0)
        sent = len(d.sock.sent)
        d.input_lost = True  # a failed read (miniboa's poll)
        d.deactivate()

        comm.process_input()  # the input pass closes it

        assert d not in merc.descriptor_list
        assert d.character is None
        assert d.sock.sent[sent:] == []
        assert discord.drain() == []
    finally:
        _close(others)


@pytest.mark.parametrize("state", STATES)
def test_close_lost_socket_at_a_login_prompt_raises_nothing(state, new_login, monkeypatch, discord):
    d, others = _at_the_prompt(state, new_login, "Lostb" + state.replace("_", "")[:6], monkeypatch)
    try:
        d.input_lost = True
        d.deactivate()

        comm.close_lost_socket(d)

        assert d not in merc.descriptor_list
        assert d.character is None
        assert discord.drain() == []
    finally:
        _close(others)
