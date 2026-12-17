"""Notes and boards: stock note.c.

Five spools ("boards"): note (expires after 14 days), idea (28 days),
penalty, news and changes (these three never expire). Expired notes are
dropped only when the boards load at boot (``load_notes``, called from
``db.boot_db``), never afterwards.

Each note has a sender, a display date string, a ``date_stamp`` (epoch
seconds, stamped from ``merc.current_time``), a space-separated ``to_list``,
a subject and a text body. A note is visible to a reader ("is_note_to") when
the reader is the sender, ``to_list`` names "all", the reader is immortal and
``to_list`` names "immortal", ``to_list`` names the reader's clan, or
``to_list`` names the reader.

Storage: one JSON file per board under ``settings.SYSTEM_DIR/notes/``. Each
write (post or remove) rewrites the whole file atomically: a temp file is
written, then ``os.replace``d over the real file, so a crash mid-write never
leaves a half-written board.

Owner decision (a documented fix over stock): stock's note_remove forgets to
save a recipient-only ``remove`` (the name silently comes back after a
reboot). This port persists it instead -- ``note_remove`` saves the board in
both the "strip one name" and the "delete the whole note" branches.

``note forward`` (not part of stock 2.4b6; a pack's feature) is out of
scope here, left for a later pack.
"""

from __future__ import annotations

import logging
import os
from typing import TYPE_CHECKING, Any, Self

from rom24 import atomic_file, game_utils, merc, settings

if TYPE_CHECKING:
    from rom24.living import Living

logger = logging.getLogger(__name__)

NOTE_NOTE = "note"
NOTE_IDEA = "idea"
NOTE_PENALTY = "penalty"
NOTE_NEWS = "news"
NOTE_CHANGES = "changes"

ALL_TYPES = (NOTE_NOTE, NOTE_IDEA, NOTE_PENALTY, NOTE_NEWS, NOTE_CHANGES)

_DAY = 24 * 60 * 60

# (file name, expiry in seconds (0 = never), the plural noun used in messages)
_BOARD_SPECS = {
    NOTE_NOTE: ("notes.json", 14 * _DAY, "notes"),
    NOTE_IDEA: ("ideas.json", 28 * _DAY, "ideas"),
    NOTE_PENALTY: ("penalties.json", 0, "penalties"),
    NOTE_NEWS: ("news.json", 0, "news"),
    NOTE_CHANGES: ("changes.json", 0, "changes"),
}

# Attribute on Pc holding the last-read stamp for each board (Pc already
# defines these; see handler_pc.Pc.__init__).
_LAST_READ_ATTR = {
    NOTE_NOTE: "last_note",
    NOTE_IDEA: "last_idea",
    NOTE_PENALTY: "last_penalty",
    NOTE_NEWS: "last_news",
    NOTE_CHANGES: "last_changes",
}

# In-memory board state: type -> list[Note], oldest first (append order).
boards: dict[str, list[Note]] = {t: [] for t in ALL_TYPES}


class Note:
    """One note/idea/penalty/news/changes entry."""

    type: str
    sender: str
    date: str
    date_stamp: int
    to_list: str
    subject: str
    text: str

    def __init__(
        self,
        type: str,
        sender: str = "",
        date: str = "",
        date_stamp: int = 0,
        to_list: str = "",
        subject: str = "",
        text: str = "",
    ) -> None:
        self.type = type
        self.sender = sender
        self.date = date
        self.date_stamp = date_stamp
        self.to_list = to_list
        self.subject = subject
        self.text = text

    def to_dict(self) -> dict[str, str | int]:
        """The note as a dict, for the board's JSON file."""
        return {
            "sender": self.sender,
            "date": self.date,
            "date_stamp": self.date_stamp,
            "to_list": self.to_list,
            "subject": self.subject,
            "text": self.text,
        }

    @classmethod
    def from_dict(cls, type: str, data: dict[str, Any]) -> Self:
        """Make a note of the given board type from a saved dict. A missing field is "" or 0."""
        return cls(
            type,
            sender=data.get("sender", ""),
            date=data.get("date", ""),
            date_stamp=data.get("date_stamp", 0),
            to_list=data.get("to_list", ""),
            subject=data.get("subject", ""),
            text=data.get("text", ""),
        )


def list_name(type: str) -> str:
    """The name of the note's board's recipient list, as the board spec has it."""
    return _BOARD_SPECS[type][2]


def _board_dir() -> str:
    # Read settings.SYSTEM_DIR at call time (not import time) so a test's
    # monkeypatch of it takes effect.
    return os.path.join(settings.SYSTEM_DIR, "notes")


def _board_path(type: str) -> str:
    filename, _, _ = _BOARD_SPECS[type]
    return os.path.join(_board_dir(), filename)


def load_board(type: str) -> None:
    """Load one board's JSON file into `boards[type]`, pruning expired notes.

    Expiry (stock load_thread's `free_time` check) is applied only here, at
    load time -- never while the board sits in memory during a session.
    """
    path = _board_path(type)
    _, expire_seconds, _ = _BOARD_SPECS[type]

    # A missing file is an empty board. A corrupt one is logged and set
    # aside, so the next post cannot overwrite the notes in it.
    raw = atomic_file.load_json_list(path, logger)
    notes = [Note.from_dict(type, entry) for entry in raw]
    if expire_seconds:
        cutoff = merc.current_time - expire_seconds
        notes = [n for n in notes if n.date_stamp >= cutoff]
    boards[type] = notes


def load_notes() -> None:
    """Load all five boards, in stock boot_db order."""
    for type in ALL_TYPES:
        load_board(type)


def save_board(type: str) -> None:
    """Write one board to its JSON file."""
    atomic_file.write_json(_board_path(type), [n.to_dict() for n in boards[type]])


def append_note(note: Note) -> None:
    """Add a note to the end of its board and save the board."""
    boards[note.type].append(note)
    save_board(note.type)


def is_note_to(ch: Living, note: Note) -> bool:
    """Stock note.c is_note_to: is `note` addressed to `ch`?"""
    if ch.name.lower() == note.sender.lower():
        return True
    if game_utils.is_exact_name("all", note.to_list):
        return True
    if ch.is_immortal() and game_utils.is_exact_name("immortal", note.to_list):
        return True
    if ch.is_clan() and game_utils.is_exact_name(ch.clan.name, note.to_list):
        return True
    if game_utils.is_exact_name(ch.name, note.to_list):
        return True
    return False


def hide_note(ch: Living, note: Note) -> bool:
    """Stock note.c hide_note: should `note` be hidden from `ch` (already
    read, ch's own note, or not addressed to ch)?"""
    if ch.is_npc():
        return True

    last_read = getattr(ch, _LAST_READ_ATTR[note.type])
    if note.date_stamp <= last_read:
        return True

    if ch.name.lower() == note.sender.lower():
        return True

    if not is_note_to(ch, note):
        return True

    return False


def update_read(ch: Living, note: Note) -> None:
    """Stock note.c update_read: advance ch's last-read stamp for this board."""
    if ch.is_npc():
        return
    attr = _LAST_READ_ATTR[note.type]
    setattr(ch, attr, max(getattr(ch, attr), note.date_stamp))


def catchup(ch: Living, type: str) -> None:
    """Stock note.c catchup: set ch's last-read stamp for this board to now."""
    setattr(ch, _LAST_READ_ATTR[type], merc.current_time)


def count_spool(ch: Living, type: str) -> int:
    """Stock note.c count_spool: how many notes on this board are unread?"""
    return sum(1 for note in boards[type] if not hide_note(ch, note))


def note_remove(ch: Living, note: Note, delete: bool) -> None:
    """Stock note.c note_remove, with a documented fix: a recipient-only
    removal (delete=False, ch is not the sender) is persisted to disk, where
    stock forgets to save it (the name silently reappears after a reboot).
    """
    if not delete:
        # Stock note.c 395-416 builds the new list from one_argument's
        # words, which it lowercases (and a quoted group is one word),
        # leaving out each word that is ch's name.
        words: list[str] = []
        rest = note.to_list
        while rest:
            rest, word = game_utils.read_word(rest)
            if word and word != ch.name.lower():
                words.append(word)
        if ch.name.lower() != note.sender.lower() and words:
            note.to_list = " ".join(words)
            save_board(note.type)
            return

    # Nuke the whole note.
    try:
        boards[note.type].remove(note)
    except ValueError:
        logger.error("Note_remove: pnote not found.")
        return
    save_board(note.type)
