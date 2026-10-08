"""Final fix wave: descriptor walks that reach a nanny.CharDummy.

Stock load_char_obj loads the whole pfile at CON_GET_NAME, so every stock
descriptor's d->character is a real character. The port loads the pfile
only after the password: at the password prompt (and the authenticator and
break-connect prompts) d.character is a nanny.CharDummy that holds only the
login stub. It has no invis_level, no is_npc() and no affects.

Stock act_wiz.c do_sockets and do_restore ("restore all") walk
descriptor_list and work on every real d->character. The port crashed on
the CharDummy (AttributeError) with any connection at the password prompt.
Stock only lists or acts on real characters, so both skip it.
"""
from helpers import make_pc, run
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


def test_sockets_skips_a_connection_at_the_password_prompt(new_login, discord):
    d = new_login
    imm = make_pc(name="Cdsocketsimm", level=merc.MAX_LEVEL)
    imm.trust = merc.MAX_LEVEL
    try:
        d = _at_the_password_prompt(d, "Cdwaiting")

        out = run(imm, "sockets")

        assert "Cdwaiting" not in out
        assert "No one by that name is connected." in out
        assert discord.drain() == []
    finally:
        comm.close_socket(d)


def test_restore_all_skips_a_connection_at_the_password_prompt(new_login, discord):
    d = new_login
    imm = make_pc(name="Cdrestoreimm", level=merc.MAX_LEVEL)
    imm.trust = merc.MAX_LEVEL
    try:
        d = _at_the_password_prompt(d, "Cdresting")

        out = run(imm, "restore all")

        assert "All active players restored." in out
        assert d.is_connected(nanny.con_get_old_password)
        assert discord.drain() == []
    finally:
        comm.close_socket(d)
