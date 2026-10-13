"""Characters on real TelnetClients, for tests that read the bytes the
colour pass sends (parity wave 4, Task 12).

``on_the_wire`` gives each character a real ``TelnetClient`` on a fake
socket. ``comm.init_descriptor`` adds each client to
``merc.descriptor_list``, so the list is swapped for an empty one first
(monkeypatch puts the real one back). Channels and wiznet walk that list,
so a test sees only its own players, and no descriptor is left behind for
later tests. On exit each character loses its descriptor and leaves the
world.
"""

import contextlib

from rom24 import comm, instance, merc, nanny
from rom24.miniboa.telnet import TelnetClient


class FakeSock:
    def __init__(self, fileno=-1):
        self.sent = []
        self._fileno = fileno

    def fileno(self):
        return self._fileno

    def send(self, data):
        self.sent.append(data)
        return len(data)

    def close(self):
        pass


@contextlib.contextmanager
def on_the_wire(monkeypatch, *pcs, first_fileno=40):
    """Yield one playing TelnetClient per character, in order."""
    monkeypatch.setattr(merc, "descriptor_list", [])
    descriptors = []
    try:
        for offset, pc in enumerate(pcs):
            fileno = first_fileno + offset
            d = TelnetClient(FakeSock(fileno), ("127.0.0.1", 4000 + fileno))
            comm.init_descriptor(d)
            d.send_buffer = ""
            d.character = pc
            pc.desc = d
            pc.send = d.send
            d.set_connected(nanny.con_playing)
            descriptors.append(d)
        yield descriptors
    finally:
        for d in descriptors:
            if d in merc.descriptor_list:
                merc.descriptor_list.remove(d)
        for pc in pcs:
            pc.desc = None
            if pc.instance_id in instance.characters:
                pc.extract(True)


def wire_text(d, pc, command):
    """What ``command`` sends to ``d``'s socket queue, as text."""
    d.send_buffer = ""
    pc.interpret(command)
    return d.send_buffer
