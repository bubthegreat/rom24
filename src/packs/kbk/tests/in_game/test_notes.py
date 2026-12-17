"""KBK's note, idea, news and changes (KBK note.c; commands/notes.py,
lib/notes_helpers.py, hooks/notes.py)."""

import re
import time

import pytest
from helpers import run

from rom24 import api, atomic_file, hooks, merc, notes

DAY = 24 * 60 * 60


@pytest.fixture(autouse=True)
def _boards(monkeypatch):
    """Empty boards, and a live clock (a note at 0 would count as read)."""
    monkeypatch.setattr(merc, "current_time", int(time.time()))
    for kind in notes.ALL_TYPES:
        monkeypatch.setitem(notes.boards, kind, [])


def cabals():
    return api.pack_module("kbk/lib/cabals_helpers.py")


def kbk(ch):
    return api.pack_module("kbk/lib/state.py").char(ch)


def put(kind, sender, to, subject="subj", stamp=None, text=""):
    note = notes.Note(
        kind,
        sender=sender,
        to_list=to,
        subject=subject,
        text=text,
        date="Mon",
        date_stamp=merc.current_time if stamp is None else stamp,
    )
    notes.boards[kind].append(note)
    return note


def write(ch, to, subject, *lines, board="note"):
    out = run(ch, "%s to %s" % (board, to)) + run(ch, "%s subject %s" % (board, subject))
    for line in lines:
        out += run(ch, "%s + %s" % (board, line))
    return out + run(ch, "%s post" % board)


# --- the command table ---------------------------------------------------------------------


def test_note_works_while_stunned(players):
    """KBK interp.c 434: note is POS_DEAD (stock: POS_SLEEPING)."""
    ch = players("Stunreader")
    ch.position = merc.POS_STUNNED
    assert run(ch, "note list") == "There are no notes for you.\n"


def test_note_and_changes_are_not_listed(players):
    """KBK interp.c 433-434: note and changes have show 0; idea and news 1."""
    out = run(players("Lister", level=10), "commands")
    assert not re.search(r"\bnote\b", out) and not re.search(r"\bchanges\b", out)
    assert re.search(r"\bidea\b", out) and re.search(r"\bnews\b", out)


def test_penalty_is_no_command(players):
    """KBK interp.c has no penalty (note.c 106-110: do_penalty returns)."""
    imm = players("Penimm", level=60)
    assert run(imm, "penalty list") == "Huh?\n"


# --- catchup is gone -----------------------------------------------------------------------


def test_catchup_is_gone(players):
    """KBK note.c 455-614 has no catchup: the word falls to "You can't do
    that." and "c" finds clear (557)."""
    ch = players("Catcher")
    put(notes.NOTE_NOTE, "Writer", "all")
    assert run(ch, "note catchup") == "You can't do that.\n"
    assert ch.last_note == 0
    run(ch, "note subject kept?")
    assert run(ch, "note c") == "Ok.\n" and ch.pnote is None


# --- is_note_to ----------------------------------------------------------------------------


def test_a_name_is_found_by_its_start(players):
    """KBK note.c 145: is_name, so "Bo" reads what is to "Bobby" (stock:
    is_exact_name)."""
    ch = players("Bo")
    put(notes.NOTE_NOTE, "Writer", "Bobby", subject="for bobby")
    assert run(ch, "note list") == "[  0N] Writer: for bobby\n"


def test_a_note_to_the_cabal(players):
    """KBK note.c 142: the cabal's name in the list (stock: the clan's)."""
    ch, out = players("Knightreader"), players("Outsider")
    cabals().set_cabal(ch, "knight")
    put(notes.NOTE_NOTE, "Writer", "knight", subject="the order")
    assert run(ch, "note list") == "[  0N] Writer: the order\n"
    assert run(out, "note list") == "There are no notes for you.\n"


def test_a_note_to_the_heroimms(players):
    """KBK note.c 139: one with heroimm reads what is to "heroimm"."""
    from rom24 import flags

    ch = players("Heroreader")
    put(notes.NOTE_NOTE, "Writer", "heroimm", subject="heroes")
    assert run(ch, "note list") == "There are no notes for you.\n"
    ch.act |= flags.lookup(flags.PlrFlag, "heroimm")
    assert run(ch, "note list") == "[  0N] Writer: heroes\n"


def test_own_name_and_shown_name(players):
    """KBK note.c 130, 145, 161: the sender and the list are by one's own
    name (original_name); 202: hide_note's own-note test is by the shown
    name (ch->name)."""
    ch = players("Ownname")
    ch.true_name, ch.name = "Ownname", "Masked"
    put(notes.NOTE_NOTE, "Masked", "all", subject="from the mask", stamp=merc.current_time - 5)
    put(notes.NOTE_NOTE, "Writer", "ownname", subject="to me", stamp=merc.current_time - 4)
    assert run(ch, "note list") == "[  0 ] Masked: from the mask\n[  1N] Writer: to me\n"
    write(ch, "bob", "hello", "a line")
    assert notes.boards[notes.NOTE_NOTE][-1].sender == "Ownname"


# --- writing -------------------------------------------------------------------------------


def test_only_some_write_to_all(players):
    """KBK note.c 542-550: "all" (by is_name: "allan" too) only from an
    immortal, a heroimm, a cabal's leader or an empire's high one."""
    ch = players("Mortalwriter", level=30)
    assert run(ch, "note to all") == "Sorry, you can't do that!\n"
    assert run(ch, "note to allan") == "Sorry, you can't do that!\n"
    assert run(ch, "note to bob") == "Ok.\n"
    kbk(ch).induct = cabals().CABAL_LEADER
    assert run(ch, "note to all") == "Ok.\n"
    kbk(ch).induct = 0
    kbk(ch).empire = 4
    assert run(ch, "note to all") == "Ok.\n"


def test_post_says_sent_and_names_the_cabal(players):
    """KBK note.c 597 and 610."""
    ch = players("Poster")
    run(ch, "note subject hi")
    assert run(ch, "note post") == "You need to provide a recipient (name, all, cabal, or immortal).\n"
    run(ch, "note to bob")
    assert run(ch, "note post") == "Note sent.\n"


def test_a_quote_is_kept_as_typed(players):
    """KBK note.c 124 with sqlite.c 110-133 doubles a ' in the stored note.
    Ruling: that is KBK's database, not its game; the port keeps the text as
    the player typed it."""
    ch, reader = players("Quoter"), players("Quotereader")
    write(ch, "quotereader", "don't", "it's here")
    out = run(reader, "note read")
    assert "Quoter: don't\n" in out and "it's here" in out


def test_a_double_quote_keeps_the_note(players):
    """KBK note.c 124: a " breaks KBK's INSERT, and the note is lost while the
    player is told "Note sent.". Ruling: the port keeps the note."""
    ch = players("Dquoter")
    assert write(ch, "bob", 'say "hi"', "line").endswith("Note sent.\n")
    assert [n.subject for n in notes.boards[notes.NOTE_NOTE]] == ['say "hi"']


def test_the_same_key_twice_is_kept(players):
    """KBK init_sqlite.sql's PRIMARY KEY (type, sender, to_list, timestamp)
    drops a second note of the same second to the same list. Ruling: the port
    keeps both."""
    ch = players("Twicer")
    write(ch, "bob", "one", "a")
    write(ch, "bob", "two", "b")
    write(ch, "sue", "three", "c")
    assert [n.subject for n in notes.boards[notes.NOTE_NOTE]] == ["one", "two", "three"]


# --- remove and delete ---------------------------------------------------------------------


def test_remove_counts_only_ones_own(players):
    """KBK note.c 396-423: remove counts the notes one wrote, and takes the
    whole note (stock: counts what is to one, and takes one's name off)."""
    ch = players("Remover")
    put(notes.NOTE_NOTE, "Writer", "all", subject="theirs", stamp=merc.current_time - 3)
    put(notes.NOTE_NOTE, "Remover", "bob", subject="mine", stamp=merc.current_time - 2)
    assert run(ch, "note remove 1") == "You must provide the number of a note you have written to remove.\n"
    assert run(ch, "note remove 0") == "Ok.\n"
    assert [n.subject for n in notes.boards[notes.NOTE_NOTE]] == ["theirs"]


def test_remove_takes_that_second_on_every_board(players):
    """KBK note.c 413: DELETE by timestamp and sender, of any type."""
    ch = players("Sweeper")
    put(notes.NOTE_NOTE, "Sweeper", "bob", stamp=100)
    put(notes.NOTE_IDEA, "Sweeper", "all", stamp=100)
    put(notes.NOTE_IDEA, "Sweeper", "all", stamp=101)
    assert run(ch, "note remove 0") == "Ok.\n"
    assert notes.boards[notes.NOTE_NOTE] == []
    assert [n.date_stamp for n in notes.boards[notes.NOTE_IDEA]] == [101]


def test_delete_from_trust_58(players):
    """KBK note.c 425: delete at MAX_LEVEL - 2 (stock: - 1); the whole note."""
    low, imm = players("Lowdel", level=57), players("Deleter", level=58)
    put(notes.NOTE_NOTE, "Writer", "deleter lowdel")
    assert run(low, "note delete 0") == "You can't do that.\n"
    assert run(imm, "note delete 0") == "Ok.\n"
    assert notes.boards[notes.NOTE_NOTE] == []


def test_removes_are_saved(players, tmp_path):
    """The board on disk follows (KBK keeps them in its database)."""
    ch = players("Saver")
    write(ch, "bob", "kept", "x")
    assert run(ch, "note remove 0") == "Ok.\n"
    notes.load_board(notes.NOTE_NOTE)
    assert notes.boards[notes.NOTE_NOTE] == []


# --- the boot ------------------------------------------------------------------------------


def test_the_boot_keeps_thirty_days_of_every_board():
    """KBK db.c 1092, sqlite.c 742-752: at the boot, every note older than
    30 days goes, of every board (stock: notes 14 days, ideas 28, the rest
    never)."""
    now = merc.current_time
    put(notes.NOTE_NOTE, "Old", "all", subject="20 days", stamp=now - 20 * DAY)
    put(notes.NOTE_NEWS, "Old", "all", subject="31 days", stamp=now - 31 * DAY)
    put(notes.NOTE_NEWS, "Old", "all", subject="29 days", stamp=now - 29 * DAY)
    for kind in notes.ALL_TYPES:
        notes.save_board(kind)
    notes.load_notes()  # the engine's boot: stock's rule
    hooks.boot_finished(4000, 5, 1.0)
    assert [n.subject for n in notes.boards[notes.NOTE_NOTE]] == ["20 days"]
    assert [n.subject for n in notes.boards[notes.NOTE_NEWS]] == ["29 days"]
    path = notes._board_path(notes.NOTE_NEWS)
    assert [n["subject"] for n in atomic_file.load_json_list(path, notes.logger)] == ["29 days"]


# --- unread --------------------------------------------------------------------------------


def test_unread_counts_by_kbk_is_note_to(players):
    """KBK note.c 48-67 count_spool by hide_note: a note to one's cabal counts."""
    ch = players("Cabalunread")
    cabals().set_cabal(ch, "arcana")
    put(notes.NOTE_NOTE, "Writer", "arcana")
    assert run(ch, "unread") == "\nYou have 1 new note waiting.\n"
