"""The "Environment numbers" Allow forms (parity wave 4, Task 16 fix
round 1, finding I3 and minor M4).

The Global Constraints ruling "Environment numbers": `sockets` shows each
server's own OS socket descriptor numbers, and neither those nor the byte
sizes and free counts in `dump`'s mem.dmp are compared. Everything else
on those lines must still match.

- SocketsAllow covers a "changed" `sockets` hunk whose lines differ only
  in the descriptor number and in the host ("Hosts are IP addresses":
  127.0.0.1 on the port, localhost on stock). The connected state, the
  name, the order and the line count must match.
- DumpSizesAllow covers a "changed" mem.dmp hunk whose stock lines equal
  the port's once stock's "(N bytes)" and ", N free (N bytes)" fields
  are taken off. The counts must match.
"""

import pytest

from tools.difftest import allowlist
from tools.difftest.normalize import Hunk

ENV = 'Environment numbers: "shows each server\'s own OS socket descriptor numbers".'
HOSTS = "Hosts: \"the port shows a connection's host as the client's IP address\"."
DUMP = 'Environment numbers: "neither are the byte sizes and free counts in `dump`\'s mem.dmp".'


def _hunk(port, stock, kind="changed"):
    return Hunk(kind=kind, port=list(port), stock=list(stock))


def _sockets(step="Imp: sockets"):
    return allowlist.SocketsAllow("imm_*", ENV + " " + HOSTS, step=step)


SOCKETS_PORT = ["[ 10  0] Otherone@127.0.0.1", "[  9  0] Viewer@127.0.0.1", "[  7  0] Imp@127.0.0.1"]
SOCKETS_STOCK = ["[  8  0] Otherone@localhost", "[  7  0] Viewer@localhost", "[  5  0] Imp@localhost"]


def test_sockets_lines_that_differ_only_in_the_number_and_host_are_covered():
    allow = _sockets()
    assert allow.covers("imm_info", _hunk(SOCKETS_PORT, SOCKETS_STOCK), "Imp: sockets")


@pytest.mark.parametrize(
    "port, stock",
    [
        (["[ 10  5] Otherone@127.0.0.1"], ["[  8  0] Otherone@localhost"]),  # another connected state
        (["[ 10  0] Otherone@127.0.0.1"], ["[  8  0] Viewer@localhost"]),  # another name
        (["[ 10  0] Otherone@10.0.0.1"], ["[  8  0] Otherone@localhost"]),  # another host
        (["[ 10  0] Otherone@127.0.0.1"], ["[  8  0] Otherone@127.0.0.1"]),  # stock's host must be localhost
        (["[ 10  0] Otherone@127.0.0.1 x"], ["[  8  0] Otherone@localhost"]),  # more text
        (["10  0 Otherone@127.0.0.1"], ["8  0 Otherone@localhost"]),  # not a sockets line
        (SOCKETS_PORT[::-1], SOCKETS_STOCK),  # another order
        (SOCKETS_PORT, SOCKETS_STOCK[:2]),  # an extra line
        (SOCKETS_PORT[:2], SOCKETS_STOCK),  # a missing line
    ],
)
def test_any_other_sockets_difference_is_not_covered(port, stock):
    assert not _sockets().covers("imm_info", _hunk(port, stock), "Imp: sockets")


def test_a_sockets_allow_covers_only_its_own_step_and_a_changed_hunk():
    allow = _sockets()
    assert not allow.covers("imm_info", _hunk(SOCKETS_PORT, SOCKETS_STOCK), "Imp: look")
    assert not allow.covers("imm_info", _hunk(SOCKETS_PORT, SOCKETS_STOCK), None)
    assert not allow.covers("imm_info", _hunk(SOCKETS_PORT, [], kind="port only"), "Imp: sockets")
    assert not allow.covers("smoke", _hunk(SOCKETS_PORT, SOCKETS_STOCK), "Imp: sockets")


def test_a_sockets_allow_needs_a_step_and_both_rulings():
    with pytest.raises(ValueError):
        allowlist.SocketsAllow("imm_*", ENV + " " + HOSTS, step="*")
    with pytest.raises(ValueError):
        allowlist.SocketsAllow("imm_*", ENV, step="Imp: sockets")  # no hosts ruling
    with pytest.raises(ValueError):
        allowlist.SocketsAllow("imm_*", HOSTS, step="Imp: sockets")  # no environment ruling


DUMP_PORT = ["MobProt\t 986", "Mobs\t2181", "Descs\t   3", "Exits\t7320"]
DUMP_STOCK = [
    "MobProt\t 986 (  651746 bytes)",
    "Mobs\t2181 ( 1832040 bytes),  4 free (3360 bytes)",
    "Descs\t   3 (    1272 bytes),  0 free (0 bytes)",
    "Exits\t7320 (  292800 bytes)",
]


def _dump():
    return allowlist.DumpSizesAllow("imm_*", DUMP, step="files: *mem.dmp*")


def test_mem_dmp_lines_that_differ_only_in_sizes_and_free_counts_are_covered():
    assert _dump().covers("imm_world", _hunk(DUMP_PORT, DUMP_STOCK), "files: mem.dmp mob.dmp obj.dmp")


@pytest.mark.parametrize(
    "port, stock",
    [
        (["Mobs\t2180"], ["Mobs\t2181 ( 1832040 bytes),  4 free (3360 bytes)"]),  # another count
        (["Objs\t2181"], ["Mobs\t2181 ( 1832040 bytes),  4 free (3360 bytes)"]),  # another name
        (["Mobs\t2181"], ["Mobs\t2181"]),  # nothing to take off: not a size difference
        (["Mobs\t2181 x"], ["Mobs\t2181 ( 1832040 bytes)"]),  # more text
        (DUMP_PORT, DUMP_STOCK[:3]),  # a line count mismatch
    ],
)
def test_any_other_mem_dmp_difference_is_not_covered(port, stock):
    assert not _dump().covers("imm_world", _hunk(port, stock), "files: mem.dmp mob.dmp obj.dmp")


def test_a_dump_allow_covers_only_its_own_step_and_needs_its_ruling():
    assert not _dump().covers("imm_world", _hunk(DUMP_PORT, DUMP_STOCK), "Imp: memory")
    with pytest.raises(ValueError):
        allowlist.DumpSizesAllow("imm_*", HOSTS, step="files: *mem.dmp*")
    with pytest.raises(ValueError):
        allowlist.DumpSizesAllow("imm_*", DUMP, step="*")


def test_the_shipped_environment_allows_quote_real_rulings():
    for allow in allowlist.ALLOWS:
        if isinstance(allow, (allowlist.SocketsAllow, allowlist.DumpSizesAllow)):
            assert allow.step != "*"
