"""Telnet client byte handling: odd bytes from one player must not raise. No real sockets."""
from rom24.miniboa.telnet import TelnetClient


class _FakeSock:
    """Just enough of a socket for TelnetClient: canned recv data, captured sends."""

    def __init__(self, incoming=b""):
        self.incoming = incoming
        self.sent = []

    def fileno(self):
        return -1

    def recv(self, size):
        data, self.incoming = self.incoming[:size], self.incoming[size:]
        return data

    def send(self, data):
        self.sent.append(data)
        return len(data)


def test_undecodable_byte_does_not_raise():
    # 0x81 has no cp1252 mapping: a strict decode raises UnicodeDecodeError.
    client = TelnetClient(_FakeSock(b"look\x81\n"), ("127.0.0.1", 4000))
    client.socket_recv()
    assert client.command_list == ["look�"]
    assert client.cmd_ready is True


def test_unencodable_character_does_not_raise():
    # "🙏" (and U+FFFD from a replaced decode) has no cp1252 byte.
    sock = _FakeSock()
    client = TelnetClient(sock, ("127.0.0.1", 4000))
    client.send_buffer = "hi 🙏�"
    client.socket_send()
    assert sock.sent == [b"hi ??"]
    assert client.send_buffer == ""
