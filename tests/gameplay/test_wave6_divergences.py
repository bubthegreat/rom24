"""Parity wave 6 Task 3b: two small divergences from stock ROM 2.4b6
(.superpowers/ref/rom24b6/src), found by earlier wave-6 tasks.

1. The `play list` header goes through stock capitalize() (music.c
   261-262): every letter lowered, then the first raised (db.c 3241-3251).
2. A client whose read fails in a poll gets no write in that poll. Stock
   clears it from out_set (FD_CLR) and zeroes its output (comm.c
   739-746). The socket stays open until the game closes the descriptor
   (Task 2).
"""

import socket

from helpers import _room, make_pc, run, spawn_item
from test_wave5_lost_link import _gone, _play, _read
from test_wave6_socket_lifetime import ROOM, net  # noqa: F401  (fixture)

from rom24 import comm, merc

JUKEBOX_VNUM = 3200
MUSIC_ROOM = 3001


def test_play_list_header_goes_through_stock_capitalize(booted_world):
    """music.c 260-262: capitalize(buf). Capitals after the first letter
    are lowered. The length is unchanged."""
    pc = make_pc(name="Lister", room_vnum=MUSIC_ROOM)
    juke = spawn_item(JUKEBOX_VNUM, _room(MUSIC_ROOM))
    old = juke.short_descr
    try:
        juke.short_descr = "a SHINY Jukebox"
        out = run(pc, "play list")
        assert "A shiny jukebox has the following songs available:" in out
        assert "SHINY" not in out
        assert "a SHINY" not in out
    finally:
        juke.short_descr = old
        juke.extract()


def test_a_failed_read_gets_no_write_in_the_same_poll(net, discord):  # noqa: F811
    """The peer half-closes (it stops sending but still reads). The poll
    selects the socket as readable and writable, reads end of file, and
    must not write the waiting output (comm.c 741, 744). The socket stays
    open and the game closes the descriptor in the input pass."""
    server, dial, poll_until, disconnects = net
    pc = make_pc(name="Halfclose", room_vnum=ROOM)
    try:
        peer, d = dial()
        _play(d, pc)
        _read(peer)
        d.send("waiting output\n")
        assert d.send_pending
        peer.shutdown(socket.SHUT_WR)
        server.timeout = 0.2
        server.poll()
        assert not d.active and d.input_lost
        assert _read(peer, wait=0.1) == b"", "the poll wrote to a failed read"
        # Task 2's behavior is kept: the socket stays open for the game.
        assert d.sock.fileno() != -1
        assert d in merc.descriptor_list
        comm.game_pulse()  # the input pass closes it
        assert d not in merc.descriptor_list
        assert _read(peer, wait=0.1) == b""
        assert discord.drain() == []
    finally:
        _gone(pc)
