"""The Task 11 Allows (tools/difftest/allowlist.py), each for its own
sweep only:

- `commands` (creation): the port's kept mortal commands `authenticator`,
  `scan` and `term` follow stock's list, and nothing else differs;
- the WIZ_SITES lines (idle_reset): the port names a site by its address,
  stock by its looked-up host name, and nothing else differs."""

from tools.difftest import allowlist
from tools.difftest.normalize import Hunk

STOCK_LAST = "steal       train       visible     wake        where       "
PORT_LAST = ["steal       train       visible     wake        where       authenticator", "scan        term        "]


def _commands_allow():
    [allow] = [a for a in allowlist.ALLOWS if isinstance(a, allowlist.Allow) and a.scenario_glob == "creation"]
    return allow


def test_the_kept_mortal_commands_after_where_are_covered():
    hunk = Hunk("changed", PORT_LAST, [STOCK_LAST])
    assert allowlist.find("creation", hunk) is _commands_allow()


def test_a_missing_stock_command_is_not_covered():
    hunk = Hunk("changed", [PORT_LAST[0].replace("wake        ", "sleep       "), PORT_LAST[1]], [STOCK_LAST])
    assert allowlist.find("creation", hunk) is None


def test_another_extra_command_is_not_covered():
    hunk = Hunk("changed", [PORT_LAST[0], "scan        term        mfind       "], [STOCK_LAST])
    assert allowlist.find("creation", hunk) is None


def test_another_scenario_is_not_covered():
    hunk = Hunk("changed", PORT_LAST, [STOCK_LAST])
    assert allowlist.find("smoke", hunk) is None


def _sites_allow():
    [allow] = [a for a in allowlist.ALLOWS if isinstance(a, allowlist.Allow) and a.scenario_glob == "idle_reset"]
    return allow


def test_the_address_for_the_host_name_in_a_sites_line_is_covered():
    for what in ("new player", "has connected"):
        hunk = Hunk("changed", ["Autoquitter@127.0.0.1 %s." % what], ["Autoquitter@localhost %s." % what])
        assert allowlist.find("idle_reset", hunk) is _sites_allow()


def test_a_sites_line_for_another_character_is_not_covered():
    """The name is pinned on both sides (fix round 1, I1)."""
    for port, stock in [("Foo", "Bar"), ("Foo", "Autoquitter"), ("Autoquitter", "Bar")]:
        hunk = Hunk("changed", ["%s@127.0.0.1 new player." % port], ["%s@localhost new player." % stock])
        assert allowlist.find("idle_reset", hunk) is None, (port, stock)


def test_the_sites_allow_quotes_the_hosts_are_ip_addresses_ruling():
    assert "does no reverse DNS lookup" in _sites_allow().reason
    assert "Bans are by IP only" not in _sites_allow().reason


def test_a_sites_line_with_the_client_port_is_not_covered():
    hunk = Hunk("changed", ["Autoquitter@127.0.0.1:57332 new player."], ["Autoquitter@localhost new player."])
    assert allowlist.find("idle_reset", hunk) is None
