"""Bugs found by playing KBK for real over telnet (tools/play_check.py kbk)."""


def test_a_new_connection_is_asked_its_name(new_player):
    """KBK db.c 1096-1113 puts sys/login.txt in the place of the help
    GREETING (whose text is "."), so a new connection sees the login screen
    and its question. With the help alone it saw nothing at all."""
    d, _ = new_player()
    d.socket_send()
    greeting = d.sock.sent.decode("cp1252").replace("\r", "")
    assert "Tartarus 1.0 code by Daniel Graham." in greeting
    assert greeting.split("\xff")[0].endswith("By what name do you wish to be known? ")  # then telnet DO TTYPE, DO NAWS
