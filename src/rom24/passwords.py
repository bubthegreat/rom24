"""What a pfile keeps for a password: a salted scrypt hash.

A hash reads ``scrypt$n$r$p$salt$key`` (salt and key in base64), so each one
carries the settings it was made with. Pfiles from before the cleanup wave
keep an unsalted SHA-512 hash. Those still work, and a good login replaces
them (nanny.con_get_old_password).

One check takes about 30 ms and runs on the game loop, whose pulse is 250 ms.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import os
import re

_SCHEME = "scrypt"
_N, _R, _P = 2**14, 8, 1
_SALT_BYTES = 16
_KEY_BYTES = 32
# hashlib.scrypt stops at 32 MiB by default, which n=2**15 passes. This
# leaves room to raise the settings, and still bounds a damaged hash.
_MAX_MEMORY = 256 * 1024 * 1024
_SETTINGS = "%s$%d$%d$%d$" % (_SCHEME, _N, _R, _P)
_SHA512 = re.compile(r"[0-9a-f]{128}")


def _key(text: str, salt: bytes, n: int, r: int, p: int) -> bytes:
    return hashlib.scrypt(text.encode("utf8"), salt=salt, n=n, r=r, p=p, dklen=_KEY_BYTES, maxmem=_MAX_MEMORY)


def hash_password(text: str) -> str:
    """A new hash of the password text, with a new salt."""
    salt = os.urandom(_SALT_BYTES)
    key = _key(text, salt, _N, _R, _P)
    return _SETTINGS + "%s$%s" % (base64.b64encode(salt).decode(), base64.b64encode(key).decode())


def verify(text: str, stored: str | None) -> bool:
    """Whether the password text is the one stored. A missing, damaged or
    unknown hash matches nothing (a hand-edited pfile can hold a number)."""
    if not isinstance(stored, str):
        return False
    if _SHA512.fullmatch(stored):
        return hmac.compare_digest(hashlib.sha512(text.encode("utf8")).hexdigest(), stored)
    try:
        scheme, n, r, p, salt, key = stored.split("$")
        if scheme != _SCHEME:
            return False
        want = base64.b64decode(key, validate=True)
        have = _key(text, base64.b64decode(salt, validate=True), int(n), int(r), int(p))
    except (ValueError, OverflowError):
        return False
    return hmac.compare_digest(have, want)


def needs_upgrade(stored: str | None) -> bool:
    """Whether a hash is of an older kind than hash_password makes."""
    if not isinstance(stored, str):
        return False
    if _SHA512.fullmatch(stored):
        return True
    return stored.startswith(_SCHEME + "$") and not stored.startswith(_SETTINGS)
