"""Wave 7 Task 13: a link lost at the password prompt closes quietly.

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
"""

from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _create_and_quit,
    _type,
    new_login,
)

from rom24 import comm, merc, nanny


def _at_the_password_prompt(d, name):
    _create_and_quit(d, name)
    d = _connect()
    _type(d, name)
    assert d.is_connected(nanny.con_get_old_password)
    assert isinstance(d.character, nanny.CharDummy)
    return d


def test_a_link_lost_at_the_password_prompt_closes_with_no_report(new_login, discord):
    d = _at_the_password_prompt(new_login, "Lostatpwd")
    d.send("waiting output")  # dropped by the close (stock outtop = 0)
    sent = len(d.sock.sent)
    d.input_lost = True  # a failed read (miniboa's poll)
    d.deactivate()

    comm.process_input()  # the input pass closes it

    assert d not in merc.descriptor_list
    assert d.character is None
    assert d.sock.sent[sent:] == []
    assert discord.drain() == []


def test_close_lost_socket_at_the_password_prompt_raises_nothing(new_login, discord):
    d = _at_the_password_prompt(new_login, "Lostatpwdb")
    d.input_lost = True
    d.deactivate()

    comm.close_lost_socket(d)

    assert d not in merc.descriptor_list
    assert d.character is None
    assert discord.drain() == []
