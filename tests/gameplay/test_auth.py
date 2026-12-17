"""Task 22: the authenticator (TOTP) counter must be an int.

``auth.TwoFactorAuth.time_code`` divided the moment by 30 with ``//``, which
on a float ``moment`` (every real call: ``time.time()`` returns a float)
stays a float. ``struct.pack(">q", moment)`` then raises ``struct.error``,
so every login with the authenticator turned on fails. See the Task 22
brief.
"""

from rom24 import auth

# RFC 6238 Appendix B test vectors (SHA1). The RFC's reference secret is the
# raw ASCII bytes "12345678901234567890" used directly as the HMAC key, not
# base32-decoded, so the vectors are checked straight against a
# TwoFactorAuth whose ``_secret`` is set to that byte string -- the public
# constructor only accepts a base32-encoded key. The RFC's 8-digit TOTP
# values are truncated to the port's 6 digits (e.g. 94287082 -> 287082).
#
# The task-22 brief gives 2000000000 -> 279052; RFC 6238 Appendix B's table
# gives 69279037 (last 6 digits 279037) for that time. Verified against the
# RFC text itself, so this test uses the RFC's value, not the brief's typo.
_RFC_6238_VECTORS = [
    (59, "287082"),
    (1111111109, "081804"),
    (1111111111, "050471"),
    (1234567890, "005924"),
    (2000000000, "279037"),
]


def _rfc_secret_auth():
    totp = auth.TwoFactorAuth()
    totp._secret = b"12345678901234567890"
    return totp


def test_time_code_matches_rfc6238_sha1_vectors():
    """Moments are floats, like every real caller's ``time.time()``.
    Pre-fix, ``moment // 30`` stays a float and ``struct.pack(">q", moment)``
    raises ``struct.error`` for every one of these."""
    totp = _rfc_secret_auth()
    for moment, expected in _RFC_6238_VECTORS:
        assert totp.time_code(float(moment)) == expected, moment


# --- Final fix wave: verify() compares in constant time. ---------------------
# `token in trials` is an early-exit string compare, which leaks through
# timing how much of a code was right. hmac.compare_digest takes the same
# time however much matches; verify() runs it against every trial.


def test_verify_compares_every_trial_with_compare_digest(monkeypatch):
    totp = auth.TwoFactorAuth(auth.random_base32_token())
    monkeypatch.setattr(auth.time, "time", lambda: 1234567890.0)
    right = totp.time_code(1234567890.0)
    calls = []
    real = auth.hmac.compare_digest

    def spy(a, b):
        calls.append((a, b))
        return real(a, b)

    monkeypatch.setattr(auth.hmac, "compare_digest", spy)

    assert totp.verify(right) is True
    assert len(calls) == 3  # previous, current and next code, no early exit
    calls.clear()
    assert totp.verify("000000" if right != "000000" else "111111") is False
    assert len(calls) == 3


def test_verify_refuses_a_non_ascii_token_without_raising(monkeypatch):
    totp = auth.TwoFactorAuth(auth.random_base32_token())
    assert totp.verify("12345é") is False
    assert totp.verify(int(totp.time_code(auth.time.time()))) is True
