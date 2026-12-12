"""Wave 2 Task 13: site bans (stock ban.c, comm.c).

Owner decisions (docs/superpowers/specs/2026-10-07-wave2-new-systems-design.md
section 3): bans match on IP only (``d.host = d.address`` -- no reverse DNS);
stock's check_ban matching bugs are fixed, not kept (an exact ban with no
``*`` matches exactly, and a ``*x*`` ban is a substring test the right way
round); ``is_permit`` lives in ``login.json`` (the save_stub) so BAN_PERMIT
can be checked before the full pfile loads; ``ban``/``allow`` are L2,
``permban`` is L1.
"""
import json
import os
import select
import time

import pytest

from helpers import make_pc, run

from rom24 import ban, comm, handler_pc, merc, nanny, pyom, settings
from rom24.miniboa.asyncio import TelnetServer
from rom24.miniboa.telnet import TelnetClient
from rom24.flags import PlrFlag


class _FakeSock:
    """Just enough of a socket for TelnetClient: captures what gets sent."""

    def __init__(self, fileno=-1):
        self.sent = []
        self.closed = False
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        self.closed = True


def _raw_client():
    """A real TelnetClient over a fake socket, NOT yet run through
    comm.init_descriptor (used for the accept-time BAN_ALL hook, which
    runs inside init_descriptor itself)."""
    return TelnetClient(_FakeSock(), ("127.0.0.1", 4000))


def _client(monkeypatch):
    """A real TelnetClient, wired up by init_descriptor, over a fake
    socket (same pattern as test_reconnect_disconnect.py's _client)."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    d = TelnetClient(_FakeSock(), ("127.0.0.1", 4000))
    comm.init_descriptor(d)
    d.send_buffer = ""  # drop the random greeting
    return d


def _server(monkeypatch, *clients):
    """A real TelnetServer, wired as pyom wires it (on_disconnect =
    pyom.on_disconnect, which runs comm.close_socket inside a boundary
    guard). No real listening socket: built with __new__, and
    select.select is replaced with a fake that reports nothing extra to
    read/write (same pattern as test_reconnect_disconnect.py's _server)."""
    server = TelnetServer.__new__(TelnetServer)
    server.clients = {c.fileno: c for c in clients}
    server.server_fileno = 99
    server.timeout = 0.0
    server.on_disconnect = pyom.on_disconnect

    def fake_select(recv, send, err, timeout):
        return [], list(send), []

    monkeypatch.setattr(select, "select", fake_select)
    return server


# ---------------------------------------------------------------------------
# check_ban matching, including the fixed stock bugs
# ---------------------------------------------------------------------------


def test_prefix_wildcard_matches_host_ending_in_name():
    # "*.evil.com" -> prefix flag, bare name ".evil.com"
    ban.ban_list.append(ban.Ban(".evil.com", 10, {"prefix", ban.BAN_ALL}))
    assert ban.check_ban("dial.evil.com", ban.BAN_ALL) is True
    assert ban.check_ban("evil.com.au", ban.BAN_ALL) is False


def test_suffix_wildcard_matches_host_starting_with_name():
    # "10.0.*" -> suffix flag, bare name "10.0."
    ban.ban_list.append(ban.Ban("10.0.", 10, {"suffix", ban.BAN_ALL}))
    assert ban.check_ban("10.0.3.4", ban.BAN_ALL) is True
    assert ban.check_ban("11.0.3.4", ban.BAN_ALL) is False


def test_both_wildcards_fixed_bug_matches_name_inside_host():
    """Ban matching (Global Constraints "Ban matching", ruled 2026-10-13):
    stock check_ban (ban.c 117-128) matches a both-wildcard ban when the
    host is part of the ban name (strstr(name, host)), or, through its
    prefix and suffix branches, when the host ends or starts with the name.
    A host with the name only in its middle, as here, never matches in
    stock. The port matches any host that contains the name."""
    ban.ban_list.append(ban.Ban("evil", 10, {"prefix", "suffix", ban.BAN_ALL}))
    assert ban.check_ban("dial.evil.com", ban.BAN_ALL) is True
    assert ban.check_ban("fine.com", ban.BAN_ALL) is False


def test_exact_ban_fixed_bug_matches_exactly():
    """Stock bug: an exact ban (no `*` at all, neither BAN_PREFIX nor
    BAN_SUFFIX set) never matches anything -- none of check_ban's three
    IS_SET branches fire. This port fixes it: no wildcard means an exact
    match."""
    ban.ban_list.append(ban.Ban("1.2.3.4", 10, {ban.BAN_ALL}))
    assert ban.check_ban("1.2.3.4", ban.BAN_ALL) is True
    assert ban.check_ban("1.2.3.40", ban.BAN_ALL) is False


def test_check_ban_only_matches_its_own_type():
    ban.ban_list.append(ban.Ban("1.2.3.4", 10, {ban.BAN_NEWBIES}))
    assert ban.check_ban("1.2.3.4", ban.BAN_NEWBIES) is True
    assert ban.check_ban("1.2.3.4", ban.BAN_ALL) is False
    assert ban.check_ban("1.2.3.4", ban.BAN_PERMIT) is False


def test_check_ban_is_case_insensitive():
    ban.ban_list.append(ban.Ban("evil.com", 10, {ban.BAN_ALL}))
    assert ban.check_ban("EVIL.COM", ban.BAN_ALL) is True


# ---------------------------------------------------------------------------
# BAN_ALL at accept (comm.init_descriptor)
# ---------------------------------------------------------------------------


def test_ban_all_refuses_connection_before_greeting(monkeypatch, booted_world):
    monkeypatch.setattr(merc, "descriptor_list", [])
    ban.ban_list.append(ban.Ban("1.2.3.4", 10, {ban.BAN_ALL}))

    d = _raw_client()
    d.address = "1.2.3.4"
    comm.init_descriptor(d)

    assert d.active is False
    assert d not in merc.descriptor_list
    sent = b"".join(d.sock.sent).decode("cp1252")
    assert "Your site has been banned from this mud." in sent


def test_non_banned_site_still_gets_the_greeting(monkeypatch, booted_world):
    monkeypatch.setattr(merc, "descriptor_list", [])
    ban.ban_list.append(ban.Ban("1.2.3.4", 10, {ban.BAN_ALL}))

    d = _raw_client()
    d.address = "9.9.9.9"
    comm.init_descriptor(d)

    assert d.active is True
    assert d in merc.descriptor_list
    assert d.host == "9.9.9.9"


def test_ban_all_rejection_survives_the_next_poll_without_crashing(
    monkeypatch, booted_world, discord
):
    """(CRITICAL, fix round 1) comm.init_descriptor's BAN_ALL branch used to
    send the refusal and `return` before d.character/d.original/d.snoop_by
    were ever set (those were only set on the normal, not-banned path,
    further down). TelnetClient never sets them itself.

    miniboa's TelnetServer.poll() registers a brand-new client in
    server.clients BEFORE calling on_connect (init_descriptor) -- so even a
    client this function refuses and never adds to merc.descriptor_list is
    still polled again on the very next pass. An inactive client there goes
    to on_disconnect -> comm.close_socket, which reads those three
    attributes unconditionally: AttributeError, caught and reported to
    Discord by boundary.guard (pyom.on_disconnect), for every single banned
    connection attempt.
    """
    monkeypatch.setattr(merc, "descriptor_list", [])
    ban.ban_list.append(ban.Ban("1.2.3.4", 10, {ban.BAN_ALL}))

    d = TelnetClient(_FakeSock(1), ("1.2.3.4", 4000))
    d.address = "1.2.3.4"

    # TelnetServer.poll() would have already done this (self.clients[fileno]
    # = new_client) before ever calling on_connect.
    server = _server(monkeypatch, d)
    comm.init_descriptor(d)  # on_connect: the accept-time BAN_ALL refusal

    assert d.active is False
    assert d not in merc.descriptor_list
    sent = b"".join(d.sock.sent).decode("cp1252")
    assert "Your site has been banned from this mud." in sent

    server.poll()  # the next pass: on_disconnect(d) -> close_socket(d)

    assert d.fileno not in server.clients
    assert d not in merc.descriptor_list
    assert discord.drain() == []


def test_newbies_ban_does_not_trip_the_all_check_at_accept(monkeypatch, booted_world):
    monkeypatch.setattr(merc, "descriptor_list", [])
    ban.ban_list.append(ban.Ban("1.2.3.4", 10, {ban.BAN_NEWBIES}))

    d = _raw_client()
    d.address = "1.2.3.4"
    comm.init_descriptor(d)

    assert d.active is True
    assert d in merc.descriptor_list


# ---------------------------------------------------------------------------
# BAN_NEWBIES at new-character creation only
# ---------------------------------------------------------------------------


def test_newbie_ban_refuses_a_brand_new_name(monkeypatch, booted_world):
    monkeypatch.setattr(handler_pc.Pc, "load_stub", classmethod(lambda cls, name: None))
    ban.ban_list.append(ban.Ban("127.0.0.1", 10, {ban.BAN_NEWBIES}))

    d = _client(monkeypatch)
    d.command_list = ["Newarrival"]
    d.cmd_ready = True

    nanny.con_get_name(d)

    assert d.active is False
    assert d not in merc.descriptor_list
    sent = b"".join(d.sock.sent).decode("cp1252")
    assert "New players are not allowed from your site." in sent


def test_newbie_ban_does_not_block_an_existing_character(monkeypatch, booted_world):
    """BAN_NEWBIES only gates NEW names -- an existing character (a stub
    is found) goes straight to the password prompt."""
    monkeypatch.setattr(
        handler_pc.Pc,
        "load_stub",
        classmethod(
            lambda cls, name: {
                "name": name,
                "is_banned": False,
                "is_immortal": False,
                "is_permit": False,
            }
        ),
    )
    ban.ban_list.append(ban.Ban("127.0.0.1", 10, {ban.BAN_NEWBIES}))

    d = _client(monkeypatch)
    d.command_list = ["Oldtimer"]
    d.cmd_ready = True

    nanny.con_get_name(d)

    assert d.active is True
    assert d in merc.descriptor_list
    assert "Password:" in d.send_buffer


# ---------------------------------------------------------------------------
# BAN_PERMIT, with and without is_permit from login.json
# ---------------------------------------------------------------------------


def _stub(name, is_permit):
    return {
        "name": name,
        "is_banned": False,
        "is_immortal": False,
        "is_permit": is_permit,
    }


def test_permit_ban_refuses_character_without_plr_permit(monkeypatch, booted_world):
    monkeypatch.setattr(
        handler_pc.Pc, "load_stub", classmethod(lambda cls, name: _stub(name, False))
    )
    ban.ban_list.append(ban.Ban("127.0.0.1", 10, {ban.BAN_PERMIT}))

    d = _client(monkeypatch)
    d.command_list = ["Grounded"]
    d.cmd_ready = True

    nanny.con_get_name(d)

    assert d.active is False
    assert d not in merc.descriptor_list
    sent = b"".join(d.sock.sent).decode("cp1252")
    assert "Your site has been banned from this mud." in sent


def test_permit_ban_allows_character_with_plr_permit(monkeypatch, booted_world):
    monkeypatch.setattr(
        handler_pc.Pc, "load_stub", classmethod(lambda cls, name: _stub(name, True))
    )
    ban.ban_list.append(ban.Ban("127.0.0.1", 10, {ban.BAN_PERMIT}))

    d = _client(monkeypatch)
    d.command_list = ["Permitted"]
    d.cmd_ready = True

    nanny.con_get_name(d)

    assert d.active is True
    assert d in merc.descriptor_list
    assert "Password:" in d.send_buffer


def test_old_stub_without_is_permit_key_treated_as_not_permitted(monkeypatch, booted_world):
    """An old stub saved before this task has no "is_permit" key at all --
    must read as not-permitted (False), not crash with a KeyError."""
    stub_without_key = {"name": "Legacystub", "is_banned": False, "is_immortal": False}
    monkeypatch.setattr(
        handler_pc.Pc, "load_stub", classmethod(lambda cls, name: dict(stub_without_key))
    )
    ban.ban_list.append(ban.Ban("127.0.0.1", 10, {ban.BAN_PERMIT}))

    d = _client(monkeypatch)
    d.command_list = ["Legacystub"]
    d.cmd_ready = True

    nanny.con_get_name(d)

    assert d.active is False
    assert d not in merc.descriptor_list
    sent = b"".join(d.sock.sent).decode("cp1252")
    assert "Your site has been banned from this mud." in sent


def test_save_stub_persists_is_permit_from_plr_permit_bit(booted_world):
    pc = make_pc(name="Permitholder")
    pc.act |= PlrFlag.PERMIT
    pc.save_stub()

    pathname = os.path.join(settings.PLAYER_DIR, "p", "Permitholder")
    with open(os.path.join(pathname, "login.json")) as fp:
        stub = json.load(fp)
    assert stub["is_permit"] is True


def test_save_stub_is_permit_false_without_the_bit(booted_world):
    pc = make_pc(name="Unpermitted")
    pc.save_stub()

    pathname = os.path.join(settings.PLAYER_DIR, "u", "Unpermitted")
    with open(os.path.join(pathname, "login.json")) as fp:
        stub = json.load(fp)
    assert stub["is_permit"] is False


# ---------------------------------------------------------------------------
# ban / permban / allow commands: listing, duplicates, trust override
# ---------------------------------------------------------------------------


def test_ban_with_no_sites_banned_says_so(booted_world):
    admin = make_pc(name="Warden1", level=merc.L2)
    out = run(admin, "ban")
    assert "No sites banned at this time." in out


def test_ban_lists_every_site_with_wildcards_and_type(booted_world):
    # L1 trust satisfies both the L2 "ban" gate and the L1 "permban" gate.
    admin = make_pc(name="Warden2", level=merc.L1)
    run(admin, "ban *.evil.com newbies")
    run(admin, "permban 1.2.3.4 permit")

    out = run(admin, "ban")
    assert "*.evil.com" in out
    assert "newbies" in out
    assert "temp" in out
    assert "1.2.3.4" in out
    assert "permit" in out
    assert "perm" in out


def test_ban_rejects_unknown_type(booted_world):
    admin = make_pc(name="Warden3", level=merc.L2)
    out = run(admin, "ban 1.2.3.4 bogus")
    assert "Acceptable ban types are all, newbies, and permit." in out
    assert ban.ban_list == []


def test_ban_replaces_same_name_ban(booted_world):
    admin = make_pc(name="Warden5", level=merc.L2)
    run(admin, "ban 1.2.3.4 all")
    assert len(ban.ban_list) == 1
    run(admin, "ban 1.2.3.4 newbies")
    assert len(ban.ban_list) == 1
    assert ban.BAN_NEWBIES in ban.ban_list[0].flags
    assert ban.BAN_ALL not in ban.ban_list[0].flags


def test_ban_by_lower_trust_than_existing_ban_is_refused(booted_world):
    high = make_pc(name="Archban", level=merc.L1)
    run(high, "ban 1.2.3.4 all")

    low = make_pc(name="Lowban", level=merc.L2)
    out = run(low, "ban 1.2.3.4 newbies")

    assert "That ban was set by a higher power." in out
    assert len(ban.ban_list) == 1
    assert ban.BAN_ALL in ban.ban_list[0].flags


def test_allow_lifts_a_ban(booted_world):
    admin = make_pc(name="Warden6", level=merc.L2)
    run(admin, "ban 1.2.3.4 all")
    out = run(admin, "allow 1.2.3.4")
    assert "Ban on 1.2.3.4 lifted." in out
    assert ban.ban_list == []


def test_allow_unknown_site_says_not_banned(booted_world):
    admin = make_pc(name="Warden7", level=merc.L2)
    out = run(admin, "allow 9.9.9.9")
    assert "Site is not banned." in out


def test_allow_by_lower_trust_than_existing_ban_is_refused(booted_world):
    high = make_pc(name="Archallow", level=merc.L1)
    run(high, "ban 1.2.3.4 all")

    low = make_pc(name="Lowallow", level=merc.L2)
    out = run(low, "allow 1.2.3.4")

    assert "You are not powerful enough to lift that ban." in out
    assert len(ban.ban_list) == 1


# ---------------------------------------------------------------------------
# Persistence: permanent-only, file removed when empty, round trip
# ---------------------------------------------------------------------------


def _bans_file():
    return os.path.join(settings.SYSTEM_DIR, "bans.json")


def test_permban_writes_bans_file(booted_world):
    admin = make_pc(name="Warden8", level=merc.L1)
    run(admin, "permban 1.2.3.4 all")

    assert os.path.isfile(_bans_file())
    with open(_bans_file()) as fp:
        data = json.load(fp)
    assert data == [{"name": "1.2.3.4", "level": merc.L1, "flags": ["all", "permanent"]}]


def test_plain_ban_does_not_write_bans_file(booted_world):
    admin = make_pc(name="Warden9", level=merc.L2)
    run(admin, "ban 1.2.3.4 all")

    assert not os.path.isfile(_bans_file())


def test_allow_rewrites_file_and_removes_it_when_empty(booted_world):
    admin = make_pc(name="Warden10", level=merc.L1)
    run(admin, "permban 1.2.3.4 all")
    assert os.path.isfile(_bans_file())

    run(admin, "allow 1.2.3.4")
    assert not os.path.isfile(_bans_file())


def test_allow_rewrites_file_keeping_other_permanent_bans(booted_world):
    admin = make_pc(name="Warden11", level=merc.L1)
    run(admin, "permban 1.2.3.4 all")
    run(admin, "permban 5.6.7.8 newbies")
    run(admin, "allow 1.2.3.4")

    assert os.path.isfile(_bans_file())
    with open(_bans_file()) as fp:
        data = json.load(fp)
    assert len(data) == 1
    assert data[0]["name"] == "5.6.7.8"


def test_load_bans_round_trips(booted_world):
    ban.ban_list.append(ban.Ban("1.2.3.4", merc.L1, {ban.BAN_ALL, "permanent"}))
    ban.save_bans()

    ban.ban_list.clear()
    ban.load_bans()

    assert len(ban.ban_list) == 1
    loaded = ban.ban_list[0]
    assert loaded.name == "1.2.3.4"
    assert loaded.level == merc.L1
    assert loaded.flags == {ban.BAN_ALL, "permanent"}


def test_load_bans_with_no_file_leaves_list_empty(booted_world):
    assert not os.path.isfile(_bans_file())
    ban.load_bans()
    assert ban.ban_list == []


# --- Final fix wave: a corrupt bans file is set aside, not overwritten. -------
# load_bans treated a file it could not parse like a missing one, and the
# next save overwrote it, so every permanent ban in it was lost for good.
# It now logs an error and renames the bad file to
# bans.json.corrupt-<epoch>, then continues with no bans.


@pytest.mark.parametrize("content", ["{not json", '{"a": 1}'])
def test_corrupt_bans_file_is_set_aside_and_logged(booted_world, monkeypatch, caplog, content):
    monkeypatch.setattr(time, "time", lambda: 1234567890.5)
    with open(_bans_file(), "w") as fp:
        fp.write(content)

    with caplog.at_level("ERROR", logger="rom24.ban"):
        ban.load_bans()

    assert ban.ban_list == []
    assert not os.path.exists(_bans_file())
    with open(_bans_file() + ".corrupt-1234567890") as fp:
        assert fp.read() == content
    assert any("bans.json.corrupt-1234567890" in r.getMessage() for r in caplog.records)


# --- Final fix wave: IP bans behind a proxy. ----------------------------------
# The port bans on d.host, the raw peer address. Behind the k8s TCP route
# (no PROXY protocol yet: an owner/infra decision) every player may show
# the proxy's address, so one `ban <ip>` or `permban` could lock everyone
# out, the immortal included, for good. Two guards (port additions, no
# stock counterpart):
#   (a) a ban that matches the banning immortal's own connection is refused;
#   (b) a ban that matches an address two or more live connections share
#       goes through with a warning.


class _Conn:
    """A live connection from `host`, not yet playing (wiznet skips it)."""

    def __init__(self, host):
        self.host = host

    def is_connected(self, state):
        return False


def _admin_on(monkeypatch, name, host, level=merc.L1):
    admin = make_pc(name=name, level=level)
    admin.desc.host = host
    monkeypatch.setattr(merc, "descriptor_list", [_Conn(host)])
    return admin


@pytest.mark.parametrize(
    "command",
    ["ban 10.9.8.7", "ban 10.9.8.* newbies", "ban *8.7 permit", "permban *9.8* all"],
)
def test_ban_matching_your_own_connection_is_refused(booted_world, monkeypatch, command):
    admin = _admin_on(monkeypatch, "Selfbanner", "10.9.8.7")

    out = run(admin, command)

    assert out == "That would ban your own connection.\n"
    assert ban.ban_list == []
    assert not os.path.isfile(_bans_file())


def test_ban_of_another_address_still_works(booted_world, monkeypatch):
    admin = _admin_on(monkeypatch, "Otherbanner", "10.9.8.7")

    out = run(admin, "ban 10.9.8.70")

    assert out == "10.9.8.70 has been banned.\n"
    assert [b.name for b in ban.ban_list] == ["10.9.8.70"]


def test_ban_of_a_shared_address_warns_and_still_bans(booted_world, monkeypatch):
    admin = _admin_on(monkeypatch, "Proxybanner", "192.168.1.2")
    merc.descriptor_list.extend(_Conn("10.0.0.1") for _ in range(3))
    merc.descriptor_list.append(_Conn("10.0.0.2"))

    out = run(admin, "ban 10.0.0.*")

    assert out == (
        "10.0.0. has been banned.\n"  # stock prints the bare name
        "Warning: 3 connections share that address (proxy?).\n"
    )
    assert [b.name for b in ban.ban_list] == ["10.0.0."]


def test_ban_of_a_single_connection_address_does_not_warn(booted_world, monkeypatch):
    admin = _admin_on(monkeypatch, "Singlebanner", "192.168.1.2")
    merc.descriptor_list.append(_Conn("10.0.0.3"))

    out = run(admin, "ban 10.0.0.3")

    assert out == "10.0.0.3 has been banned.\n"
