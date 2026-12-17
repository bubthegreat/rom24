"""Final fix wave: `delete` removes the character's real pfile.

Stock act_comm.c do_delete: on the confirming `delete` it runs do_quit (which
saves the pfile) and then unlink()s PLAYER_DIR/<Name>, the one pfile stock
keeps per character. The name is then free: the next login of that name is
a new character.

The port removed PLAYER_DIR/<Name>.json, a file it never writes. It keeps a
character in PLAYER_DIR/<initial>/<Name>/: login.json (the login stub),
player.json and the inventory/ folder. So os.remove raised
FileNotFoundError right after the quit, nothing was deleted, and the deleted
character could log straight back in.
"""

import os

from test_new_character_login import (  # noqa: F401 (new_login is a fixture)
    _connect,
    _create_and_quit,
    _log_back_in,
    _pfile_dir,
    _play,
    _registered,
    _type,
    new_login,
)

from rom24 import comm, nanny


def test_delete_removes_the_whole_pfile_and_frees_the_name(new_login, discord):
    d = new_login
    try:
        _create_and_quit(d, "Dlgoner")
        assert os.path.isfile(os.path.join(_pfile_dir("Dlgoner"), "login.json"))
        assert os.listdir(os.path.join(_pfile_dir("Dlgoner"), "inventory"))

        d = _log_back_in("Dlgoner")
        out = _play(d, "delete")
        assert "Type delete again to confirm this command." in out

        out = _play(d, "delete")

        assert "Alas, all good things must come to an end." in out
        assert not d.active
        assert _registered("Dlgoner") == ([], [])
        # The stub, player.json and inventory/ all go with the folder.
        assert not os.path.exists(_pfile_dir("Dlgoner"))
        assert discord.drain() == []

        # The name is free: stock asks to confirm a NEW name, no password.
        d = _connect()
        out = _type(d, "Dlgoner")
        assert "Did I get that right, Dlgoner (Y/N)?" in out
        assert "Password:" not in out
        assert d.is_connected(nanny.con_confirm_new_name)
    finally:
        comm.close_socket(d)


def test_delete_with_an_argument_cancels_and_keeps_the_pfile(new_login, discord):
    d = new_login
    try:
        _create_and_quit(d, "Dlkeeper")
        d = _log_back_in("Dlkeeper")
        _play(d, "delete")

        out = _play(d, "delete now")

        assert "Delete status removed." in out
        assert d.character.confirm_delete is False
        assert os.path.isfile(os.path.join(_pfile_dir("Dlkeeper"), "login.json"))
        assert discord.drain() == []
    finally:
        if d.character is not None and d.is_connected(nanny.con_playing):
            d.character.extract(True)
        comm.close_socket(d)
