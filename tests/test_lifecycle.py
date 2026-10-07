"""Boot / shutdown notices, the run marker, and shutdown reasons."""
import json
import signal

import pytest

from rom24 import comm, lifecycle, merc


def _boot(path):
    lifecycle.on_boot(str(path), port=1337, area_count=49, boot_seconds=4.24, now=lambda: 0)


def test_clean_boot_writes_marker_and_posts_ready(tmp_path, discord):
    marker = tmp_path / "running.marker"
    _boot(marker)
    data = json.loads(marker.read_text())
    assert data["started"] == "1970-01-01T00:00:00Z"
    assert data["version"] and data["pid"]
    assert discord.drain() == ["🟢 pyrom 9.9.9 (test) ready — port 1337, 49 areas, boot 4.2 s"]


def test_stale_marker_reports_recovery_first(tmp_path, discord):
    marker = tmp_path / "running.marker"
    marker.write_text(json.dumps({"started": "2026-10-06T12:00:00Z"}))
    _boot(marker)
    posts = discord.drain()
    assert posts[0] == (
        "🟠 pyrom 9.9.9 (test) recovered from an unclean exit"
        " — previous run started 2026-10-06T12:00:00Z"
    )
    assert posts[1].startswith("🟢")


def test_corrupt_marker_still_reports_recovery(tmp_path, discord):
    # Review Focus 5: pod killed mid-write leaves a truncated marker.
    marker = tmp_path / "running.marker"
    marker.write_text('{"started": "2026-')
    _boot(marker)
    posts = discord.drain()
    assert posts[0].endswith("previous run started at an unknown time")
    assert json.loads(marker.read_text())["started"] == "1970-01-01T00:00:00Z"


def test_unwritable_marker_does_not_stop_boot(tmp_path, discord):
    marker = tmp_path / "no-such-dir" / "running.marker"
    _boot(marker)
    assert discord.drain()[0].startswith("🟢")


def test_shutdown_removes_marker_and_posts_reason(tmp_path, discord):
    marker = tmp_path / "running.marker"
    marker.write_text("{}")
    lifecycle.on_shutdown(str(marker), "SIGTERM")
    assert not marker.exists()
    assert discord.posts == ["⚪ pyrom 9.9.9 (test) shutting down — SIGTERM"]


def test_shutdown_without_marker_is_fine(tmp_path, discord):
    lifecycle.on_shutdown(str(tmp_path / "running.marker"), "loop exited")
    assert discord.posts[0].endswith("— loop exited")


def test_marker_lives_in_system_dir():
    from rom24 import settings

    assert lifecycle.marker_path().startswith(settings.SYSTEM_DIR)


@pytest.mark.parametrize("signum, name", [(signal.SIGTERM, "SIGTERM"), (signal.SIGINT, "SIGINT")])
def test_signal_handler_stops_the_loop_with_reason(monkeypatch, signum, name):
    from rom24 import pyom

    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    saved = signal.getsignal(signal.SIGINT)
    try:
        signal.signal(signal.SIGINT, pyom.on_signal)  # as pyom() installs it
        pyom.on_signal(signum, None)
        assert comm.done is True
        assert comm.shutdown_reason == name
        # After the first Ctrl-C, a second one forces exit.
        expected = signal.default_int_handler if signum == signal.SIGINT else pyom.on_signal
        assert signal.getsignal(signal.SIGINT) is expected
    finally:
        signal.signal(signal.SIGINT, saved)


@pytest.mark.parametrize("command", ["shutdown", "reboot"])
def test_shutdown_commands_record_who(booted_world, monkeypatch, command):
    from helpers import make_pc, run

    monkeypatch.setattr(comm, "done", False)
    monkeypatch.setattr(comm, "shutdown_reason", None)
    monkeypatch.setattr(merc, "descriptor_list", [])
    imm = make_pc(name="Admin", level=60)
    run(imm, command)
    assert comm.done is True
    assert comm.shutdown_reason == "%s by Admin" % command
