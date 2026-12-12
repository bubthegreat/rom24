"""rom24.passwords: what a pfile keeps for a password."""
import base64
import hashlib

import pytest

from rom24 import passwords


def _sha512(text):
    """A pfile password from before the cleanup wave."""
    return hashlib.sha512(text.encode("utf8")).hexdigest()


def _scrypt(text, n):
    salt = b"0123456789abcdef"
    key = hashlib.scrypt(text.encode("utf8"), salt=salt, n=n, r=8, p=1, dklen=32)
    return "scrypt$%d$8$1$%s$%s" % (n, base64.b64encode(salt).decode(), base64.b64encode(key).decode())


def test_a_hash_accepts_its_own_password_only():
    stored = passwords.hash_password("Sécret 1")
    assert stored.startswith("scrypt$16384$8$1$")
    assert passwords.verify("Sécret 1", stored)
    assert not passwords.verify("sécret 1", stored)
    assert not passwords.verify("", stored)


def test_the_same_password_never_hashes_the_same_twice():
    assert passwords.hash_password("secret1") != passwords.hash_password("secret1")


def test_a_new_hash_needs_no_upgrade():
    assert not passwords.needs_upgrade(passwords.hash_password("secret1"))


def test_an_old_sha512_hash_still_works_and_needs_an_upgrade():
    stored = _sha512("secret1")
    assert passwords.verify("secret1", stored)
    assert not passwords.verify("secret2", stored)
    assert passwords.needs_upgrade(stored)


def test_a_hash_made_with_other_settings_works_and_needs_an_upgrade():
    stored = _scrypt("secret1", 2**13)
    assert passwords.verify("secret1", stored)
    assert not passwords.verify("secret2", stored)
    assert passwords.needs_upgrade(stored)


@pytest.mark.parametrize(
    "stored",
    [
        None,
        "",
        "plain",
        "scrypt$x",
        "scrypt$16384$8$1$!!$!!",
        "scrypt$16384$8$1$$",
        "scrypt$3$8$1$AAAA$AAAA",
        "scrypt$16384$8$1$AAAA$é",
        "scrypt$1073741824$8$1$AAAA$AAAA",
    ],
)
def test_a_damaged_or_missing_hash_matches_nothing(stored):
    for typed in ("", "plain", "secret1", stored or ""):
        assert not passwords.verify(typed, stored)
