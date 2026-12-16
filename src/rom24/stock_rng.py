"""glibc random()/srandom() (TYPE_3, the default 128-byte state), bit-exact.

Stock ROM 2.4b6 db.c number_mm() returns random() >> 6 (OLD_RAND is not
defined), and init_mm() seeds with srandom(time(NULL) ^ getpid()). The port
draws every game roll from this generator, so a port and a stock server
seeded alike make the same rolls for the same calls.
"""

from __future__ import annotations

_DEG = 31
_SEP = 3

_state: list[int] = [0] * _DEG
_f: int = _SEP
_r: int = 0
calls: int = 0


def _int32(x: int) -> int:
    x &= 0xFFFFFFFF
    return x - 0x100000000 if x & 0x80000000 else x


def srandom(seed: int) -> None:
    """glibc srandom: seed the generator. A seed of 0 is 1, as in glibc."""
    global _f, _r
    seed &= 0xFFFFFFFF
    if seed == 0:
        seed = 1
    word = _int32(seed)
    _state[0] = word
    for i in range(1, _DEG):
        # glibc: hi = word / 127773; lo = word % 127773 (C truncating)
        hi = int(word / 127773)
        lo = word - hi * 127773
        word = 16807 * lo - 2836 * hi
        if word < 0:
            word += 2147483647
        _state[i] = _int32(word)
    _f, _r = _SEP, 0
    for _ in range(_DEG * 10):
        _next()


def _next() -> int:
    global _f, _r
    val = (_state[_f] + _state[_r]) & 0xFFFFFFFF
    _state[_f] = _int32(val)
    _f = (_f + 1) % _DEG
    _r = (_r + 1) % _DEG
    return val >> 1


def random() -> int:
    """glibc random(): the next 31-bit number."""
    return _next()


srandom(1)
