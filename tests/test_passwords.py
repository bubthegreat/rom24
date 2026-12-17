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
    key = hashlib.scrypt(text.encode("utf8"), salt=salt, n=n, r=8, p=1, dklen=32, maxmem=2**28)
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


@pytest.mark.parametrize("n", [2**13, 2**16])
def test_a_hash_made_with_other_settings_works_and_needs_an_upgrade(n):
    """2**16 passes hashlib.scrypt's default memory limit (32 MiB)."""
    stored = _scrypt("secret1", n)
    assert passwords.verify("secret1", stored)
    assert not passwords.verify("secret2", stored)
    assert passwords.needs_upgrade(stored)


def test_the_settings_can_be_raised(monkeypatch):
    monkeypatch.setattr(passwords, "_N", 2**16)
    monkeypatch.setattr(passwords, "_SETTINGS", "scrypt$65536$8$1$")
    stored = passwords.hash_password("secret1")
    assert stored.startswith("scrypt$65536$8$1$")
    assert passwords.verify("secret1", stored)
    assert not passwords.needs_upgrade(stored)


@pytest.mark.parametrize("stored", [123, True, ["scrypt"], {"a": 1}])
def test_a_stored_password_that_is_not_text_matches_nothing(stored):
    """A hand-edited pfile can hold any JSON value."""
    assert not passwords.verify("123", stored)
    assert not passwords.needs_upgrade(stored)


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
