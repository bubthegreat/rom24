"""Parity wave 7 Task 5: the output, network and text minors that wave 6
deferred (wave-7 backlog, "Deferred minors from wave 6": Tasks 1, 1b, 1c,
2 and 3b). Stock is ROM 2.4b6 (.superpowers/ref/rom24b6/src). Each test
names the stock lines it follows; the POLLNVAL tests are port-only
robustness, with no stock counterpart.

The port sends every line end as "\\r\\n" (ruled 2026-10-12, Task 8 fix
round 1). So stock's "\\n\\r" is "\\r\\n" in the bytes below.
"""

from test_wave6_output_cap import (  # noqa: F401  (wire and wired_pc are fixtures)
    wire,
    wired_pc,
)

from rom24.miniboa.telnet import TelnetClient


# --- Task 1: TelnetClient.send and write_to_buffer queue the same way -----


def test_send_and_write_to_buffer_queue_through_queue_encoded(wired_pc, monkeypatch):
    """Both queue the converted text with TelnetClient.queue_encoded, and
    mark output as due. write_to_buffer adds its leading line break first
    (comm.c 1471-1476)."""
    pc, d, _ = wired_pc
    seen = []
    real = TelnetClient.queue_encoded

    def spy(self, text):
        seen.append((self, text))
        real(self, text)

    monkeypatch.setattr(TelnetClient, "queue_encoded", spy)
    raw = TelnetClient(_NullSock(), ("127.0.0.1", 4998))
    raw.send_buffer = ""
    raw.send("a\n\rb[[x]]")
    assert seen == [(raw, "a\r\nb[x]")]
    assert raw.send_pending
    d.send_pending = False
    d.fcommand = False
    pc.send("a\n\rb[[x]]")
    assert seen[1:] == [(d, "\r\na\r\nb[x]")]
    assert d.send_buffer == "\r\na\r\nb[x]"
    assert d.send_pending


class _NullSock:
    def fileno(self):
        return 4999

    def send(self, data):
        return len(data)

    def close(self):
        pass
