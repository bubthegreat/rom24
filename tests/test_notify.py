"""Discord notifier: message format, dedup, delivery safety. No network."""
import threading
import urllib.error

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


def test_a_syntax_error_is_fingerprinted_by_its_own_file_and_line(discord):
    """A SyntaxError from compiling a file has no frame in that file. Every
    one the pack loader raised got the loader's own line, so only the
    first bad file reached Discord (wave-6 backlog Robustness 2). Now it
    is fingerprinted by the file and line it names, so two bad files are
    two reports."""
    first = _raise_from(lambda: compile("x = (\n", "/packs/core/commands/do_aaa.py", "exec"))
    second = _raise_from(
        lambda: compile("x = 1\ndef f(:\n", "/packs/core/commands/do_bbb.py", "exec")
    )
    indent = _raise_from(lambda: compile("if x:\nx = 1\n", "/packs/core/spells/sp_c.py", "exec"))
    assert notify.fingerprint(first) == "SyntaxError@do_aaa.py:1"
    assert notify.fingerprint(second) == "SyntaxError@do_bbb.py:2"
    assert notify.fingerprint(indent) == "IndentationError@sp_c.py:2"
    for exc in (first, second, indent):
        discord.notifier.report_exception(exc)
    assert len(discord.drain()) == 3


def _frame_fingerprint(exc):
    """The fingerprint rule for every exception but a SyntaxError that
    names its file: the type and the deepest frame in our code. A frame
    outside PACKS_DIR is named by its base name, as here; one under it
    by its path there (test_wave7_boot_reporting.py)."""
    import os
    import traceback

    frames = traceback.extract_tb(exc.__traceback__)
    ours = [f for f in frames if os.path.abspath(f.filename).startswith(notify._our_dirs())]
    frame = (ours or frames)[-1]
    return "%s@%s:%d" % (type(exc).__name__, os.path.basename(frame.filename), frame.lineno)


def test_other_exceptions_keep_the_frame_fingerprint(discord, tmp_path):
    """Only a SyntaxError with a file and a line changes. An OSError also
    has a filename attribute, and a hand-raised SyntaxError has none:
    both keep the frame rule, and so does every other exception."""
    in_ours = _raise_from(lambda: discord.notifier.report_lifecycle("no-such-event"))
    missing = _raise_from(lambda: open(str(tmp_path / "no-such-file")))
    bare = _raise(SyntaxError("no file named"))
    plain = _raise(ValueError("x"))
    assert isinstance(missing, FileNotFoundError) and missing.filename
    for exc in (in_ours, missing, bare, plain):
        assert notify.fingerprint(exc) == _frame_fingerprint(exc)
    assert notify.fingerprint(in_ours).startswith("KeyError@notify.py:")
    assert notify.fingerprint(missing).startswith("FileNotFoundError@test_notify.py:")
    assert notify.fingerprint(bare).startswith("SyntaxError@test_notify.py:")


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


def test_unset_webhook_is_a_noop_and_starts_no_thread():
    before = {t.name for t in threading.enumerate()}
    notify.report_exception(_raise(KeyError("x")))
    notify.report_lifecycle("boot")
    assert notify.flush(0.1) is True
    assert notify._get() is None
    assert "notify" not in {t.name for t in threading.enumerate()} - before


def test_empty_webhook_is_a_noop(monkeypatch):
    monkeypatch.setenv(notify.WEBHOOK_ENV, "")
    notify.reset()
    assert notify._get() is None


def test_module_facade_routes_to_configured_notifier(discord):
    notify.report_exception(_raise(KeyError("via facade")), subsystem="x")
    notify.report_lifecycle("shutdown", "test")
    assert len(discord.drain()) == 2


def test_payload_disables_mentions(discord):
    # Review Focus 2: a player's "@everyone" must not ping the server.
    discord.notifier.report_exception(_raise(KeyError("k")), cmd="say @everyone hi")
    discord.drain()
    assert discord.payloads[0]["allowed_mentions"] == {"parse": []}
    assert discord.payloads[0]["flags"] == 4  # SUPPRESS_EMBEDS: no link previews
    assert "@everyone" in discord.payloads[0]["content"]


def test_full_queue_drops_without_blocking_and_reports_the_count(discord):
    for i in range(notify.QUEUE_MAX + 5):
        discord.notifier.report_lifecycle("boot", str(i))
    assert discord.notifier.dropped == 5
    posts = discord.drain()
    assert len(posts) == notify.QUEUE_MAX
    assert posts[0].startswith("⚠ 5 reports dropped (queue full)\n")
    assert not posts[1].startswith("⚠")


def test_http_error_is_swallowed_and_next_post_works(discord, caplog):
    # Review Focus 4: Discord answers 429; delivery logs and moves on.
    calls = []

    def flaky(url, payload):
        calls.append(payload)
        if len(calls) == 1:
            raise urllib.error.HTTPError(url, 429, "Too Many Requests", {}, None)

    discord.notifier._poster = flaky
    discord.notifier.report_lifecycle("boot", "one")
    discord.notifier.report_lifecycle("boot", "two")
    discord.notifier.drain()
    assert len(calls) == 2
    assert "Discord notify failed" in caplog.text


def test_thread_delivers_and_flush_waits():
    posted = []
    done = threading.Event()

    def poster(url, payload):
        posted.append(payload["content"])
        done.set()

    n = notify.Notifier("https://discord.invalid/hook", poster=poster, version="1", env="t")
    n.report_lifecycle("boot", "threaded")
    assert n.flush(2) is True
    assert done.is_set()
    assert posted == ["🟢 pyrom 1 (t) ready — threaded"]


def test_flush_gives_up_after_timeout():
    release = threading.Event()

    def slow(url, payload):
        release.wait(5)

    n = notify.Notifier("https://discord.invalid/hook", poster=slow, version="1")
    n.report_lifecycle("boot")
    try:
        assert n.flush(0.2) is False
    finally:
        release.set()


class _Unprintable(Exception):  # noqa: N818
    def __str__(self):
        raise RuntimeError("broken __str__")


def test_unprintable_exception_does_not_silence_its_fingerprint(discord):
    # The raise reaches guard(), which survives a failing notifier. It must not
    # first mark the fingerprint as seen, or the next 10 minutes go silent.
    exc = _raise(_Unprintable())
    with pytest.raises(RuntimeError, match="broken __str__"):
        discord.notifier.report_exception(exc)
    assert notify.fingerprint(exc) not in discord.notifier._seen


def test_dropped_count_survives_a_failed_post(discord):
    calls = []

    def flaky(url, payload):
        calls.append(payload["content"])
        if len(calls) == 1:
            raise OSError("network down")

    discord.notifier._poster = flaky
    discord.notifier.dropped = 3
    discord.notifier.report_lifecycle("boot", "one")
    discord.notifier.report_lifecycle("boot", "two")
    discord.notifier.drain()
    assert calls[0].startswith("⚠ 3 reports dropped (queue full)\n")
    assert calls[1].startswith("⚠ 3 reports dropped (queue full)\n")  # not lost
    assert discord.notifier.dropped == 0
