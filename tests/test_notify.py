"""Discord notifier: message format, dedup, delivery safety. No network."""
import pytest

from rom24 import notify


def _raise(exc):
    try:
        raise exc
    except Exception as caught:  # noqa: BLE001
        return caught


class _Ch:
    name = "Bub"


def test_exception_post_has_title_fields_and_traceback(discord):
    exc = _raise(KeyError("pit"))
    discord.notifier.report_exception(
        exc, ch=_Ch(), cmd="get all pit", room=3001, subsystem="command"
    )
    [post] = discord.drain()
    assert post.startswith("🔴 **KeyError: 'pit'**")
    for field in ("env=test", "version=9.9.9", "player=Bub", "cmd=get all pit",
                  "room=3001", "subsystem=command"):
        assert field in post
    assert "```py\n" in post and post.endswith("\n```")
    assert "Traceback (most recent call last)" in post


def test_absent_fields_are_omitted(discord):
    discord.notifier.report_exception(_raise(ValueError("x")), subsystem="npc_update")
    [post] = discord.drain()
    assert "player=" not in post and "cmd=" not in post and "room=" not in post
    assert "subsystem=npc_update" in post


def test_same_fingerprint_inside_window_posts_once_then_counts(discord):
    def boom():
        raise RuntimeError("same line")

    for _ in range(4):
        discord.notifier.report_exception(_raise_from(boom))
    assert len(discord.drain()) == 1

    discord.clock.advance(notify.DEDUP_WINDOW + 1)
    discord.notifier.report_exception(_raise_from(boom))
    posts = discord.drain()
    assert len(posts) == 2
    assert "(×3 since last report)" in posts[1]


def _raise_from(fn):
    try:
        fn()
    except Exception as caught:  # noqa: BLE001
        return caught


def test_different_fingerprints_both_post(discord):
    discord.notifier.report_exception(_raise(KeyError("a")))
    discord.notifier.report_exception(_raise(ValueError("b")))
    assert len(discord.drain()) == 2


def test_long_traceback_keeps_the_innermost_frames(discord):
    # Two functions alternate, so CPython cannot collapse the frames
    # ("[Previous line repeated N times]" only folds identical ones).
    def ping(n):
        if n == 0:
            raise RuntimeError("deepest")
        pong(n - 1)

    def pong(n):
        ping(n - 1)

    exc = _raise_from(lambda: ping(200))
    discord.notifier.report_exception(exc)
    [post] = discord.drain()
    assert len(post) <= notify.DISCORD_LIMIT
    assert "RuntimeError: deepest" in post.split("```py")[1]  # tail kept
    assert "…" in post  # head trimmed


def test_huge_message_stays_under_limit_with_closed_fence(discord):
    # Review Focus 1: giant repr plus a triple backtick inside the traceback.
    exc = _raise(KeyError("```" + "x" * 10_000))
    discord.notifier.report_exception(exc, cmd="say " + "y" * 5000)
    [post] = discord.drain()
    assert len(post) <= notify.DISCORD_LIMIT
    assert post.endswith("\n```")
    assert post.count("```") == 2  # only our own fence: open + close


def test_fingerprint_prefers_the_deepest_frame_in_our_code(discord):
    # The KeyError is raised inside rom24/notify.py (unknown lifecycle event),
    # below a frame in this test file; the rom24 frame must win.
    exc = _raise_from(lambda: discord.notifier.report_lifecycle("no-such-event"))
    assert notify.fingerprint(exc).startswith("KeyError@notify.py:")


def test_fingerprint_falls_back_when_no_frame_is_ours():
    # Review Focus 3: every frame is stdlib (json), none in rom24 or packs.
    import json

    exc = _raise_from(lambda: json.loads("{not json"))
    fp = notify.fingerprint(exc)
    assert fp.startswith("JSONDecodeError@")
    assert ":" in fp


def test_lifecycle_lines(discord):
    discord.notifier.report_lifecycle("boot", "port 1337, 49 areas, boot 4.2 s")
    discord.notifier.report_lifecycle("shutdown", "SIGTERM")
    discord.notifier.report_lifecycle("crash_recovered", "previous run started 2026-10-06T12:00:00Z")
    assert discord.drain() == [
        "🟢 pyrom 9.9.9 (test) ready — port 1337, 49 areas, boot 4.2 s",
        "⚪ pyrom 9.9.9 (test) shutting down — SIGTERM",
        "🟠 pyrom 9.9.9 (test) recovered from an unclean exit — previous run started 2026-10-06T12:00:00Z",
    ]


def test_package_version_is_a_string():
    assert isinstance(notify.package_version(), str)
