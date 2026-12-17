"""Parity wave 5 Task 3: an append to the send queue costs only the
appended text (backlog Robustness 2; src/rom24/miniboa/telnet.py).

Before this fix, TelnetClient.send_buffer was a str, and ``send_buffer +=
text`` copied the whole pending string on every append. A client that
stops reading while game output keeps arriving (channels, other players)
made each append cost more and more: at 16 MB queued, one 300-byte
message cost about 5 ms, and building 16 MB from 300-byte messages cost
about 127 s of CPU in total. The fix keeps the queue as chunks (a
deque), so an append copies only the appended text.
"""

import time

from rom24 import comm
from rom24.miniboa.telnet import OUTPUT_HOLD, TelnetClient


class _Sock:
    def __init__(self, take=None):
        self.sent = bytearray()
        self.take = take

    def fileno(self):
        return 7

    def send(self, data):
        n = len(data) if self.take is None else min(self.take, len(data))
        self.sent += data[:n]
        return n

    def close(self):
        pass


def _client(take=None):
    d = TelnetClient(_Sock(take), ("127.0.0.1", 4000))
    d.send_buffer = ""
    return d


def test_a_big_queue_takes_appends_in_constant_time():
    d = _client()
    line = "x" * 299 + "\n"
    start = time.perf_counter()
    for _ in range(16 * 1024 * 1024 // 300):
        d.queue_output(line)
    assert time.perf_counter() - start < 5.0  # today: about 127 s
    assert d.queued_output() == (16 * 1024 * 1024 // 300) * 300


def test_bytes_leave_in_order_across_partial_sends():
    d = _client(take=7)
    for part in ("hello ", "brave ", "new ", "world"):
        d.queue_output(part)
    while d.queued_output():
        d.socket_send()
    assert bytes(d.sock.sent) == b"hello brave new world"


def test_the_send_buffer_property_still_reads_and_resets():
    d = _client()
    d.queue_output("ab")
    d.queue_output("cd")
    assert d.send_buffer == "abcd"
    d.send_buffer = ""
    assert d.queued_output() == 0


def test_send_still_turns_lf_into_crlf():
    d = _client()
    d.send("one\ntwo")
    assert d.send_buffer == "one\r\ntwo"


def test_wants_input_holds_back_once_past_output_hold():
    d = _client()
    d.queue_output("x" * OUTPUT_HOLD)
    assert d.wants_input()
    d.queue_output("x")
    assert not d.wants_input()


def test_comm_queued_output_reads_a_real_client_without_joining_its_queue():
    """comm._queued_output(d) must take the queued_output() path for a
    real TelnetClient, not the len(send_buffer) fallback: reading the
    send_buffer property joins every chunk into one, which is exactly
    the whole-queue copy this task removes from the hot path. The
    fallback is only for a test double that has no queued_output and
    sets send_buffer by hand."""
    d = _client()
    d.queue_output("ab")
    d.queue_output("cd")
    assert len(d._out) == 2  # still two chunks: no join has happened yet

    assert comm._queued_output(d) == 4

    # Still two chunks: _queued_output used queued_output() (O(1)), not
    # the send_buffer property (which would have joined them into one).
    assert len(d._out) == 2


class _NoQueueOutputDesc:
    """A descriptor stand-in with no queue_output()/queued_output(), the
    shape of the test doubles in test_error_boundaries.py and
    test_wave3_small.py that set send_buffer directly."""

    def __init__(self, text):
        self.send_buffer = text


def test_comm_queued_output_falls_back_for_a_descriptor_without_one():
    d = _NoQueueOutputDesc("hello")
    assert comm._queued_output(d) == 5
