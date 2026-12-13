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


def test_a_gold_coin_weighs_a_three_hundredth_of_a_pound(players):
    """KBK merc.h 3287: get_carry_weight is what one carries and gold /
    GOLD_PER_POUND (300). Under stock's rule (gold * 2 / 5) a new KBK
    character's 5000 gold weighed 2000 pounds, and it could pick up nothing."""
    from rom24 import state_checks

    ch = players("Coinweight", level=51)
    ch.gold, ch.silver = 5000, 30
    assert state_checks.get_carry_weight(ch) == ch.carry_weight + 16
    assert state_checks.get_carry_weight(ch) < ch.can_carry_w()
