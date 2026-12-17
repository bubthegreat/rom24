"""Parity wave 4, Task 11: when the server closes a connection.

The smoke sweep found `quit` closing the connection one pass later on the
port than on stock (docs/superpowers/audits/2026-10-12-diff-smoke.md,
hunk 3.1). Stock close_socket closes the OS socket itself (comm.c 1022,
`close(dclose->descriptor)`), in the pass that runs it. The port's
close_socket only marked the miniboa client inactive, and the next
poll (TelnetServer.poll, at the top of the next pass) closed the socket.

Each test runs a real TelnetServer and a real client socket (the "peer"),
as test_wave4_network.py does, and runs no poll after the pass under
test: the peer must read the end of the connection anyway.
"""

import os

from helpers import make_pc
from test_wave4_network import _gone, _pfile, _play, net, quiet_pulses  # noqa: F401 (fixtures)

from rom24 import ban, comm, merc, nanny

ROOM = 3008  # The Defunct Reception: empty, lit, not safe


def test_quit_closes_the_socket_in_the_pass_that_runs_it(net, quiet_pulses, discord):
    """Stock do_quit (act_comm.c 1423-1428): save, extract_char, then
    close_socket, which closes the socket at once."""
    pc = make_pc(name="Netquitter", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        peer.sendall(b"quit\r\n")
        net.poll(lambda: d.cmd_ready)
        comm.game_pulse()  # the pass that runs quit; no poll after it
        assert "Alas, all good things must come to an end." in net.read(peer)
        assert peer in net.closed, "the server closed the connection in the pass that ran quit"
        assert os.path.exists(_pfile("Netquitter"))
        # The next poll drops the client from miniboa's table, quietly.
        net.poll(lambda: d.fileno not in net.server.clients)
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_disconnected_player_is_cut_off_in_the_same_pass(net, quiet_pulses, discord):
    """Stock do_disconnect (act_wiz.c 641-660) calls close_socket."""
    imm = make_pc(name="Netcutter", room_vnum=3001, level=60)
    victim = make_pc(name="Netcutoff", room_vnum=ROOM)
    peer_i, di = net.accept()
    _play(di, imm)
    peer_v, dv = net.accept()
    _play(dv, victim)
    try:
        peer_i.sendall(b"disconnect Netcutoff\r\n")
        net.poll(lambda: di.cmd_ready)
        comm.game_pulse()
        net.read(peer_v)
        assert peer_v in net.closed
        assert "Ok." in net.read(peer_i)
        assert discord.drain() == []
    finally:
        _gone(imm, victim)


def test_a_banned_site_is_closed_in_the_accept_pass(net, quiet_pulses, monkeypatch, discord):
    """Stock new_descriptor: write_to_descriptor, then close(desc) and
    free_descriptor at once, for a BAN_ALL site."""
    monkeypatch.setattr(ban, "ban_list", [ban.Ban("127.0.0.1", 60, {ban.BAN_ALL})])
    peer, d = net.accept()  # polls until the accept, and no more
    assert "Your site has been banned from this mud." in net.read(peer)
    assert peer in net.closed
    assert d not in merc.descriptor_list
    net.poll(lambda: d.fileno not in net.server.clients)
    assert discord.drain() == []


def test_closing_a_paging_player_with_output_waiting_sends_the_pager_line(net, quiet_pulses, discord):
    """Stock close_socket (comm.c 966-967) runs process_output(dclose,
    FALSE) when output waits: with paged text pending, that writes
    "[Hit Return to continue]" (1224-1225) before the write, but no
    prompt."""
    pc = make_pc(name="Netpager", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        d.showstr_point = "the rest of a long text\n"
        d.send("You are about to be cut off.\n")
        comm.close_socket(d)
        heard = net.read(peer)
        assert heard.endswith("You are about to be cut off.\n[Hit Return to continue]\n"), heard
        assert peer in net.closed
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_second_close_of_a_closed_socket_writes_nothing(net, quiet_pulses, discord, caplog):
    """miniboa's poll hands the closed client to on_disconnect again
    (close_lost_socket). Its socket is gone, so nothing is written and no
    send error is logged."""
    pc = make_pc(name="Netclosedtwice", room_vnum=ROOM)
    peer, d = net.accept()
    _play(d, pc)
    try:
        comm.close_socket(d)
        d.send_buffer = "late text\r\n"  # something queued after the close
        net.poll(lambda: d.fileno not in net.server.clients)
        assert "SEND error" not in caplog.text
        assert discord.drain() == []
    finally:
        _gone(pc)


def test_a_player_who_hangs_up_mid_creation_is_closed_in_the_input_pass(net, quiet_pulses, discord):
    """Stock game_loop_unix 739-746: a failed read closes the socket in
    the input pass (close_socket). The port's poll sees the end of file
    and the input pass closes it: nothing is left open for a later pass."""
    peer, d = net.accept()
    net.read(peer)
    peer.sendall(b"Nethangupnew\r\n")
    net.poll(lambda: d.cmd_ready)
    comm.game_pulse()
    assert d.is_connected(nanny.con_confirm_new_name)
    peer.close()
    net.poll(lambda: not d.active)
    comm.game_pulse()
    assert d not in merc.descriptor_list
    assert d.sock.fileno() == -1, "the input pass closed the OS socket"
    assert discord.drain() == []
