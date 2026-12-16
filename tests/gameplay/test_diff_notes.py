"""Divergences the notes sweep found (parity wave 4, Task 17;
docs/superpowers/audits/2026-10-12-diff-notes.md).

- parse_note smashes the tildes in everything after the subcommand word
  (note.c 580-581: smash_tilde(argument)), so a subject, a recipient
  list and a text line show "-" where the player typed "~".
- A recipient's `note remove` rebuilds the recipient list from
  one_argument's words (note.c note_remove 395-416), and one_argument
  lowercases each word: "Perusa Witnessa" becomes "witnessa".
- "Note too long." (note.c 785-789) counts the text as stock holds it,
  with "\\n\\r" after every line: two characters, where the port's text
  holds one ("\\n").
"""

import time

import pytest
from helpers import make_pc, run

from rom24 import merc, notes


@pytest.fixture(autouse=True)
def _live_clock(monkeypatch):
    """A posted note's stamp is merc.current_time; at 0 it would tie a new
    reader's last-read stamp (see tests/gameplay/test_notes.py)."""
    monkeypatch.setattr(merc, "current_time", int(time.time()))


def test_a_tilde_after_the_subcommand_becomes_a_dash(booted_world):
    pc = make_pc(name="Tildewriter")
    run(pc, "note to Tildereader~x")
    run(pc, "note subject Plans for the~weekend")
    run(pc, "note + A tilde~here.")
    assert pc.pnote.to_list == "Tildereader-x"
    assert pc.pnote.subject == "Plans for the-weekend"
    assert pc.pnote.text == "A tilde-here.\n"
    out = run(pc, "note show")
    assert "Tildewriter: Plans for the-weekend" in out
    assert "~" not in out


def test_a_recipients_remove_keeps_the_other_names_as_one_argument_reads_them(booted_world):
    sender = make_pc(name="Quillsend")
    perusa = make_pc(name="Perusarm")
    make_pc(name="Witnessrm")
    run(sender, "note to Perusarm Witnessrm 'Two Words'")
    run(sender, "note subject Shared")
    run(sender, "note + Body")
    run(sender, "note post")
    note = notes.boards[notes.NOTE_NOTE][-1]
    assert "Ok." in run(perusa, "note remove 0")
    assert note.to_list == "witnessrm two words"


def test_a_line_that_brings_stocks_text_to_4096_is_too_long(booted_world):
    """26 lines of 150 characters hold 3952 in stock (152 a line), so a
    27th line of 150 makes 4102 >= 4096. The port's text holds 3926."""
    pc = make_pc(name="Longwriter")
    run(pc, "note to all")
    run(pc, "note subject Long")
    line = "x" * 150
    for _ in range(26):
        assert "Ok." in run(pc, "note + %s" % line)
    out = run(pc, "note + %s" % line)
    assert "Note too long." in out
    assert pc.pnote.text.count("\n") == 26


def test_a_line_that_keeps_stocks_text_under_4096_is_added(booted_world):
    pc = make_pc(name="Longwriter2")
    run(pc, "note to all")
    run(pc, "note subject Long")
    for _ in range(26):
        run(pc, "note + %s" % ("x" * 150))
    # 3952 + 143 = 4095 < 4096
    assert "Ok." in run(pc, "note + %s" % ("y" * 143))
    assert pc.pnote.text.count("\n") == 27


def _two_notes(sender):
    for subject, body in (("First", "body one"), ("Second", "body two")):
        run(sender, "note to all")
        run(sender, "note subject %s" % subject)
        run(sender, "note + %s" % body)
        run(sender, "note post")


@pytest.mark.parametrize("word", ["-", "+", "~"])
def test_a_bare_sign_reads_note_zero(booted_world, word):
    """Stock is_number (interp.c 640-656) takes a lone "+" or "-", and atoi
    reads it as 0, so `note read -` reads note 0 (note.c 620-623).
    A "~" is smashed to "-" first (note.c 581). Task 17 fix round 1, I1."""
    sender = make_pc(name="Signposter")
    reader = make_pc(name="Signreader")
    _two_notes(sender)
    out = run(reader, "note read %s" % word)
    assert "Read which number?" not in out
    assert "Signposter: First" in out


def test_a_bare_sign_removes_note_zero(booted_world):
    """note.c 695-701: `note remove -` passes is_number, atoi gives 0."""
    sender = make_pc(name="Signremover")
    _two_notes(sender)
    assert "Ok." in run(sender, "note remove -")
    subjects = [n.subject for n in notes.boards[notes.NOTE_NOTE] if n.sender == "Signremover"]
    assert subjects == ["Second"]


def test_a_number_with_a_trailing_space_is_not_a_number(booted_world):
    """Stock is_number reads the whole argument, trailing spaces too
    (one_argument skips only the spaces before the rest), so "0 " is not
    a number: "Read which number?"."""
    sender = make_pc(name="Spaceposter")
    reader = make_pc(name="Spacereader")
    _two_notes(sender)
    assert "Read which number?" in run(reader, "note read 0 ")
    assert "Note remove which number?" in run(sender, "note remove 0 ")
