"""Wave 2 Task 12: notes and boards (stock note.c).

Five spools share one dispatcher: note (14-day expiry), idea (28-day expiry),
penalty/news/changes (never expire). Expiry is pruned only at boot load.
Storage is one JSON file per board under settings.SYSTEM_DIR/notes/, rewritten
atomically on every post/remove.

Owner decision (a documented fix over stock): a recipient-only ``note
remove`` is persisted here, where stock forgets to save it.
"""

import json
import os
import time

import pytest
from helpers import make_pc, run

from rom24 import atomic_file, comm, merc, notes, settings

ROM_CLAN = "rom"


@pytest.fixture(autouse=True)
def _live_clock(monkeypatch):
    """merc.current_time defaults to 0 outside the game loop. A note's
    date_stamp posted at 0 would tie a fresh reader's last_* stamp (also 0),
    making hide_note call it already-read. Stamp the clock from the wall
    clock first, the way comm's game loop does every pass. monkeypatch puts
    the clock back after the test, so the stamp never leaks into others."""
    monkeypatch.setattr(merc, "current_time", int(time.time()))


def _post(sender, to, subject, lines, board="note"):
    """Drive the full post flow through the command interpreter and return
    the sending pc's captured output (joined)."""
    out = ""
    out += run(sender, "%s to %s" % (board, to))
    out += run(sender, "%s subject %s" % (board, subject))
    for line in lines:
        out += run(sender, "%s + %s" % (board, line))
    out += run(sender, "%s post" % board)
    return out


# ---------------------------------------------------------------------------
# is_note_to
# ---------------------------------------------------------------------------


def test_is_note_to_sender_always_sees_own_note(booted_world):
    pc = make_pc(name="Author1")
    note = notes.Note(notes.NOTE_NOTE, sender="Author1", to_list="nobody")
    assert notes.is_note_to(pc, note)


def test_is_note_to_all(booted_world):
    pc = make_pc(name="Reader1")
    note = notes.Note(notes.NOTE_NOTE, sender="Other", to_list="all")
    assert notes.is_note_to(pc, note)


def test_is_note_to_immortal_only_for_immortals(booted_world):
    mortal = make_pc(name="Mortal1", level=10)
    immortal = make_pc(name="Immie1", level=merc.LEVEL_IMMORTAL)
    note = notes.Note(notes.NOTE_NOTE, sender="Other", to_list="immortal")
    assert not notes.is_note_to(mortal, note)
    assert notes.is_note_to(immortal, note)


def test_is_note_to_clan(booted_world):
    clanner = make_pc(name="Clanner1")
    clanner.clan = ROM_CLAN
    outsider = make_pc(name="Outsider1")
    note = notes.Note(notes.NOTE_NOTE, sender="Other", to_list=ROM_CLAN)
    assert notes.is_note_to(clanner, note)
    assert not notes.is_note_to(outsider, note)


def test_is_note_to_name_is_whole_word(booted_world):
    bobby = make_pc(name="Bobby")
    # "Bob" must not match "Bobby" -- is_exact_name is whole-word, not prefix.
    partial = notes.Note(notes.NOTE_NOTE, sender="Other", to_list="Bob")
    assert not notes.is_note_to(bobby, partial)
    whole = notes.Note(notes.NOTE_NOTE, sender="Other", to_list="Someone Bobby")
    assert notes.is_note_to(bobby, whole)


def test_is_note_to_unaddressed_player_is_excluded(booted_world):
    bob = make_pc(name="Bobnotseen")
    carol = make_pc(name="Carolnotseen")
    note = notes.Note(notes.NOTE_NOTE, sender="Dave", to_list="Bobnotseen")
    assert notes.is_note_to(bob, note)
    assert not notes.is_note_to(carol, note)


# ---------------------------------------------------------------------------
# unread counting, stamps, and the login unread call
# ---------------------------------------------------------------------------


def test_unread_counts_and_advances_on_read(booted_world):
    sender = make_pc(name="Poster1")
    reader = make_pc(name="Reader2")

    _post(sender, "all", "Hi", ["Line One"])

    out = run(reader, "unread")
    assert "You have 1 new note waiting." in out

    out = run(reader, "note")  # read next (empty argument)
    assert "Line One" in out

    out = run(reader, "unread")
    assert "You have no unread notes." in out


def test_reading_advances_the_last_read_stamp(booted_world):
    sender = make_pc(name="Poster2")
    reader = make_pc(name="Reader3")

    _post(sender, "all", "Subject A", ["Body A"])
    assert reader.last_note == 0

    run(reader, "note")

    note = notes.boards[notes.NOTE_NOTE][0]
    assert reader.last_note == note.date_stamp


def test_login_unread_call(booted_world):
    """con_read_motd ends with ch.do_unread(""); exercise the bound method
    directly the way nanny.py calls it."""
    sender = make_pc(name="Poster3")
    reader = make_pc(name="Reader4")
    _post(sender, "all", "Hi", ["Body"])

    reader.captured = []
    reader.do_unread("")
    out = "".join(reader.captured)
    assert "You have 1 new note waiting." in out


# ---------------------------------------------------------------------------
# read next / N / all
# ---------------------------------------------------------------------------


def test_read_next_with_no_unread_notes(booted_world):
    reader = make_pc(name="Reader5")
    out = run(reader, "note")
    assert "You have no unread notes." in out


def test_read_by_number_and_all(booted_world):
    sender = make_pc(name="Poster4")
    reader = make_pc(name="Reader6")

    _post(sender, "all", "First", ["Body First"])
    _post(sender, "all", "Second", ["Body Second"])

    out = run(reader, "note read 1")
    assert "Second" in out
    assert "Body Second" in out

    out = run(reader, "note read all")
    assert "First" in out
    assert "Body First" in out

    out = run(reader, "note read 5")
    assert "There aren't that many notes." in out


# ---------------------------------------------------------------------------
# list markers
# ---------------------------------------------------------------------------


def test_list_marks_unread_with_capital_n(booted_world):
    sender = make_pc(name="Poster5")
    reader = make_pc(name="Reader7")

    _post(sender, "all", "Marked", ["Body"])

    out = run(reader, "note list")
    assert "[  0N]" in out

    run(reader, "note")  # read it

    out = run(reader, "note list")
    assert "[  0 ]" in out


def test_list_with_no_notes_for_you(booted_world):
    reader = make_pc(name="Reader8")
    out = run(reader, "note list")
    assert "There are no notes for you." in out


# ---------------------------------------------------------------------------
# remove / delete
# ---------------------------------------------------------------------------


def test_recipient_remove_strips_only_own_name_and_persists(booted_world):
    sender = make_pc(name="Poster6")
    bob = make_pc(name="Bobremove")
    carol = make_pc(name="Carolremove")

    _post(sender, "Bobremove Carolremove", "Shared", ["Body"])
    note = notes.boards[notes.NOTE_NOTE][0]

    out = run(bob, "note remove 0")
    assert "Ok." in out
    # Stock note.c 344-357 rebuilds the list from one_argument's words,
    # which it lowercases (Task 17, tests/gameplay/test_diff_notes.py).
    assert note.to_list == "carolremove"
    # The note itself is not deleted; Carol can still see it.
    assert notes.is_note_to(carol, note)

    # Persisted (a fix over stock): reload from disk and the name stays gone.
    notes.load_board(notes.NOTE_NOTE)
    reloaded = notes.boards[notes.NOTE_NOTE][0]
    assert reloaded.to_list == "carolremove"


def test_sender_remove_deletes_the_whole_note(booted_world):
    sender = make_pc(name="Poster7")
    make_pc(name="Bobremove2")

    _post(sender, "Bobremove2", "ToDelete", ["Body"])
    assert len(notes.boards[notes.NOTE_NOTE]) == 1

    out = run(sender, "note remove 0")
    assert "Ok." in out
    assert len(notes.boards[notes.NOTE_NOTE]) == 0


def test_delete_requires_creator_trust(booted_world):
    sender = make_pc(name="Poster8")
    mortal = make_pc(name="Mortal2", level=10)
    creator = make_pc(name="Creator1", level=merc.L1)

    _post(sender, "all", "DeleteMe", ["Body"])

    out = run(mortal, "note delete 0")
    # Insufficient trust: stock falls through every remaining branch and
    # lands on the final "You can't do that." -- the note survives.
    assert "You can't do that." in out
    assert len(notes.boards[notes.NOTE_NOTE]) == 1

    out = run(creator, "note delete 0")
    assert "Ok." in out
    assert len(notes.boards[notes.NOTE_NOTE]) == 0


# ---------------------------------------------------------------------------
# catchup
# ---------------------------------------------------------------------------


def test_catchup_clears_unread_count(booted_world):
    sender = make_pc(name="Poster9")
    reader = make_pc(name="Reader9")

    _post(sender, "all", "Catch", ["Body"])

    out = run(reader, "unread")
    assert "1 new note" in out

    run(reader, "note catchup")

    out = run(reader, "unread")
    assert "You have no unread notes." in out


# ---------------------------------------------------------------------------
# editing flow: +, -, subject, to, clear, show, post
# ---------------------------------------------------------------------------


def test_editing_flow_show_and_clear(booted_world):
    pc = make_pc(name="Editor1")

    out = run(pc, "note to all")
    assert "Ok." in out
    out = run(pc, "note subject Hello World")
    assert "Ok." in out
    out = run(pc, "note + Line One")
    assert "Ok." in out
    out = run(pc, "note + Line Two")
    assert "Ok." in out

    out = run(pc, "note show")
    assert "Hello World" in out
    assert "Line One" in out
    assert "Line Two" in out

    out = run(pc, "note -")
    assert "Line Two" not in (pc.pnote.text if pc.pnote else "")

    out = run(pc, "note clear")
    assert "Ok." in out
    assert pc.pnote is None


def test_minus_with_no_lines_left(booted_world):
    pc = make_pc(name="Editor2")
    run(pc, "note to all")
    out = run(pc, "note -")
    assert "No lines left to remove." in out


def test_note_too_long(booted_world):
    pc = make_pc(name="Editor3")
    run(pc, "note to all")
    run(pc, "note subject Big")
    out = run(pc, "note + %s" % ("x" * 4096))
    assert "Note too long." in out


def test_post_needs_recipient_and_subject(booted_world):
    pc = make_pc(name="Editor4")

    out = run(pc, "note post")
    assert "You have no note in progress." in out

    run(pc, "note + Body")
    out = run(pc, "note post")
    assert "You need to provide a recipient" in out

    run(pc, "note to all")
    out = run(pc, "note post")
    assert "You need to provide a subject" in out

    run(pc, "note subject Finally")
    out = run(pc, "note post")
    # Posted: pnote is cleared, and no error this time.
    assert pc.pnote is None
    assert "You need to provide" not in out


def test_different_note_type_in_progress(booted_world):
    pc = make_pc(name="Editor5")
    run(pc, "note to all")
    out = run(pc, "idea subject Switch")
    assert "You already have a different note in progress." in out


# ---------------------------------------------------------------------------
# news / changes write trust
# ---------------------------------------------------------------------------


def test_news_write_requires_angel_trust(booted_world):
    mortal = make_pc(name="Newsmortal", level=10)
    angel = make_pc(name="Newsangel", level=merc.L7)

    out = run(mortal, "news to all")
    assert "You aren't high enough level to write news." in out

    out = run(angel, "news to all")
    assert "Ok." in out


def test_changes_write_requires_creator_trust(booted_world):
    angel = make_pc(name="Changesangel", level=merc.L7)
    creator = make_pc(name="Changescreator", level=merc.L1)

    out = run(angel, "changes to all")
    assert "You aren't high enough level to write changes." in out

    out = run(creator, "changes to all")
    assert "Ok." in out


# ---------------------------------------------------------------------------
# penalty
# ---------------------------------------------------------------------------


def test_penalty_command_requires_angel_level(booted_world, monkeypatch):
    mortal = make_pc(name="Penaltymortal", level=10)
    angel = make_pc(name="Penaltyangel", level=merc.L7)
    # Stock's plain refusal; the port's detailed one is a setting.
    monkeypatch.setattr(settings, "DETAILED_INVALID_COMMANDS", False)

    out = run(mortal, "penalty Penaltymortal")
    # Below the command's own registered level: the interpreter itself
    # refuses it before parse_note ever runs (stock interp.c: no command
    # found, no social, send_to_char("Huh?\n\r")).
    assert out == "Huh?\n"

    out = run(angel, "penalty to Penaltymortal")
    assert "Ok." in out


def test_penalties_counted_in_unread_only_for_angel_and_above(booted_world):
    angel_sender = make_pc(name="Penaltyangel2", level=merc.L7)
    victim_mortal = make_pc(name="Penaltyvictim1", level=10)
    victim_angel = make_pc(name="Penaltyvictim2", level=merc.L7)

    _post(angel_sender, "Penaltyvictim1 Penaltyvictim2", "Bad", ["You did a bad thing."], board="penalty")

    out = run(victim_mortal, "unread")
    assert "penalty" not in out.lower()

    out = run(victim_angel, "unread")
    assert "1 penalty has been added." in out


# ---------------------------------------------------------------------------
# expiry, pruned at load
# ---------------------------------------------------------------------------


def test_expiry_pruned_at_load_for_note_and_idea_but_never_for_others(booted_world, monkeypatch):
    now = 10_000_000
    monkeypatch.setattr(merc, "current_time", now)

    old_note = notes.Note(
        notes.NOTE_NOTE, sender="X", date_stamp=now - 15 * 24 * 60 * 60, to_list="all", subject="s", text="t"
    )
    fresh_idea = notes.Note(
        notes.NOTE_IDEA, sender="X", date_stamp=now - 27 * 24 * 60 * 60, to_list="all", subject="s", text="t"
    )
    old_news = notes.Note(
        notes.NOTE_NEWS, sender="X", date_stamp=now - 365 * 24 * 60 * 60, to_list="all", subject="s", text="t"
    )

    notes.boards[notes.NOTE_NOTE] = [old_note]
    notes.save_board(notes.NOTE_NOTE)
    notes.boards[notes.NOTE_IDEA] = [fresh_idea]
    notes.save_board(notes.NOTE_IDEA)
    notes.boards[notes.NOTE_NEWS] = [old_news]
    notes.save_board(notes.NOTE_NEWS)

    notes.boards[notes.NOTE_NOTE] = []
    notes.boards[notes.NOTE_IDEA] = []
    notes.boards[notes.NOTE_NEWS] = []

    notes.load_notes()

    assert notes.boards[notes.NOTE_NOTE] == []  # 15 days old: pruned
    assert len(notes.boards[notes.NOTE_IDEA]) == 1  # 27 days old: kept (< 28)
    assert len(notes.boards[notes.NOTE_NEWS]) == 1  # news never expires


def test_game_loop_boot_prunes_a_400_day_old_note(booted_world, monkeypatch):
    """Stock main() stamps current_time (comm.c gettimeofday) before
    boot_db. The port's game_loop called boot_db first, so load_notes saw
    the clock at 0, the expiry cutoff went negative, and a live server
    never pruned a note. The clock here is what a fresh process has: 0."""
    from types import SimpleNamespace

    monkeypatch.setattr(merc, "current_time", 0)
    now = int(time.time())
    old = notes.Note(
        notes.NOTE_NOTE, sender="X", date_stamp=now - 400 * 24 * 60 * 60, to_list="all", subject="old", text="t"
    )
    fresh = notes.Note(notes.NOTE_NOTE, sender="X", date_stamp=now, to_list="all", subject="fresh", text="t")
    atomic_file.write_json(notes._board_path(notes.NOTE_NOTE), [old.to_dict(), fresh.to_dict()])

    # boot_db is not idempotent: stand in its note load, the step under
    # test. The loop itself never runs (done), and nothing writes outside
    # the test's tmp dirs.
    monkeypatch.setattr(comm.db, "boot_db", notes.load_notes)
    monkeypatch.setattr(comm, "done", True)
    monkeypatch.setattr(comm.instance, "save", lambda: None)
    monkeypatch.setattr(comm.lifecycle, "on_boot", lambda *a, **k: None)
    monkeypatch.setattr(comm.lifecycle, "on_shutdown", lambda *a, **k: None)

    comm.boot_game(SimpleNamespace(port=4000))
    comm.game_loop(SimpleNamespace(port=4000))

    assert [n.subject for n in notes.boards[notes.NOTE_NOTE]] == ["fresh"]


# ---------------------------------------------------------------------------
# JSON round trip, atomic rewrite
# ---------------------------------------------------------------------------


def test_json_round_trip_and_atomic_rewrite(booted_world):
    note = notes.Note(
        notes.NOTE_NOTE,
        sender="Round1",
        date="some date",
        date_stamp=merc.current_time,
        to_list="all",
        subject="Mixed Case Subject",
        text="Mixed Case Body\nSecond Line\n",
    )
    notes.boards[notes.NOTE_NOTE] = [note]
    notes.save_board(notes.NOTE_NOTE)

    board_dir = os.path.join(settings.SYSTEM_DIR, "notes")
    files = os.listdir(board_dir)
    assert "notes.json" in files
    assert not any(name.endswith(".tmp") for name in files)

    with open(os.path.join(board_dir, "notes.json")) as fp:
        raw = json.load(fp)
    assert raw == [note.to_dict()]

    notes.boards[notes.NOTE_NOTE] = []
    notes.load_board(notes.NOTE_NOTE)
    reloaded = notes.boards[notes.NOTE_NOTE][0]
    assert reloaded.sender == "Round1"
    assert reloaded.subject == "Mixed Case Subject"
    assert reloaded.text == "Mixed Case Body\nSecond Line\n"
    assert reloaded.date_stamp == note.date_stamp


# ---------------------------------------------------------------------------
# case preservation
# ---------------------------------------------------------------------------


def test_case_preserved_in_subject_and_text(booted_world):
    pc = make_pc(name="Caser1")
    run(pc, "note to all")
    run(pc, "note subject My Subject")
    run(pc, "note + Hello World")

    assert pc.pnote.subject == "My Subject"
    assert pc.pnote.text == "Hello World\n"

    run(pc, "note post")
    posted = notes.boards[notes.NOTE_NOTE][0]
    assert posted.subject == "My Subject"
    assert posted.text == "Hello World\n"


# ---------------------------------------------------------------------------
# a corrupt board file is set aside, not overwritten
# ---------------------------------------------------------------------------
# load_board treated a file it could not parse like a missing one, and the
# next post overwrote it, so every note in it was lost for good. It now
# logs an error and renames the bad file to <name>.corrupt-<epoch>, then
# continues with an empty board.


@pytest.mark.parametrize("content", ["[{not json", '{"a": 1}'])
def test_corrupt_board_file_is_set_aside_and_logged(booted_world, monkeypatch, caplog, content):
    monkeypatch.setattr(time, "time", lambda: 1234567890.5)
    path = notes._board_path(notes.NOTE_IDEA)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fp:
        fp.write(content)

    with caplog.at_level("ERROR", logger="rom24.notes"):
        notes.load_board(notes.NOTE_IDEA)

    assert notes.boards[notes.NOTE_IDEA] == []
    assert not os.path.exists(path)
    with open(path + ".corrupt-1234567890") as fp:
        assert fp.read() == content
    assert any("ideas.json.corrupt-1234567890" in r.getMessage() for r in caplog.records)


def test_missing_board_file_is_just_empty(booted_world, caplog):
    path = notes._board_path(notes.NOTE_NEWS)
    assert not os.path.exists(path)

    with caplog.at_level("ERROR", logger="rom24.notes"):
        notes.load_board(notes.NOTE_NEWS)

    assert notes.boards[notes.NOTE_NEWS] == []
    assert not [r for r in caplog.records if r.levelname == "ERROR"]
