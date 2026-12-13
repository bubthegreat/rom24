"""KBK's rules of the boards (note.c, sqlite.c): who a note is to, which is
unread, and how a note is kept. Shared code of the pack (README, "Shared
code"): get it with ``api.pack_module("kbk/lib/notes_helpers.py")`` inside
the function that uses it.

KBK keeps its notes in sqlite. Here they stay on the engine's boards
(``rom24.notes``). What KBK's table does to a note that a player sees is
copied: the INSERT's quoting (``append_note``), its primary key, the DELETE
by second and sender (``delete_note``) and the boot's 30 days (``prune``).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, merc, notes, state_checks

if TYPE_CHECKING:
    from rom24.living import Living

PLR_HEROIMM = 1 << 12  # KBK merc.h 2043: PLR_HEROIMM (M)
EMPIRE_SLEADER = 4  # KBK merc.h 763
KEEP_SECONDS = 2592000  # KBK sqlite.c 745: 30 days


def is_note_to(ch: Living, sender: str, to_list: str) -> bool:
    """KBK note.c is_note_to 128-149: by one's own name (original_name) and
    by KBK's is_name (a name's start is enough; the engine's is_name is KBK's
    in this game, hooks/remainder_handler.py), with heroimm and the cabal in
    place of the clan."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    own = api.pack_module("kbk/lib/state.py").original_name(ch)
    cabal = "" if ch.is_npc() else cast("str", cabals.of(ch))
    return bool(
        own.lower() == sender.lower()
        or game_utils.is_name("all", to_list)
        or (state_checks.IS_IMMORTAL(ch) and game_utils.is_name("immortal", to_list))
        or (bool(ch.act & PLR_HEROIMM) and game_utils.is_name("heroimm", to_list))
        or (bool(cabal) and game_utils.is_name(cabal, to_list))
        or game_utils.is_name(own, to_list)
    )


def hide_note(ch: Living, note: notes.Note) -> bool:
    """KBK note.c hide_note 171-209: read already, one's own (by the name
    shown, ch->name, where is_note_to takes one's own), or not to one."""
    if ch.is_npc():
        return True
    if note.date_stamp <= cast("int", getattr(ch, notes._LAST_READ_ATTR[note.type])):
        return True
    if ch.name.lower() == note.sender.lower():
        return True
    return not is_note_to(ch, note.sender, note.to_list)


def count_spool(ch: Living, kind: str) -> int:
    """KBK note.c count_spool 48-67."""
    return sum(1 for note in notes.boards[kind] if not hide_note(ch, note))


def may_write_to_all(ch: Living) -> bool:
    """KBK note.c 542-546: an immortal, a heroimm, a cabal's leader or an
    empire's high one (pcdata->empire >= EMPIRE_SLEADER)."""
    held = api.pack_module("kbk/lib/state.py").char(ch)
    return bool(
        state_checks.IS_IMMORTAL(ch)
        or bool(ch.act & PLR_HEROIMM)
        or api.pack_module("kbk/lib/cabals_helpers.py").is_leader(ch)
        or cast("int", held.empire) >= EMPIRE_SLEADER
    )


def _quoted(value: str) -> str | None:
    """What sqlite keeps of ``"value"`` after sqlite.c's escape (110-133):
    each ' becomes '' and stays so in a double-quoted value; "" is one ".
    None: a lone " ends the value, and the INSERT fails."""
    value = value.replace("'", "''")
    if value.replace('""', "").count('"'):
        return None
    return value.replace('""', '"')


def append_note(note: notes.Note) -> None:
    """KBK note.c append_note 122-126: the INSERT of note.c, with what sqlite
    does to it. The sender, list, subject and text are in double quotes: a '
    is kept doubled, and a lone " fails the INSERT, so the note is lost (the
    player is told "Note sent." all the same). The table's PRIMARY KEY (type,
    sender, to_list, timestamp; KBK data/init_sqlite.sql 27-35) keeps no
    second note of the same second to the same list."""
    kept = [_quoted(value) for value in (note.sender, note.to_list, note.subject, note.text)]
    fields = [value for value in kept if value is not None]
    if len(fields) < len(kept):
        return
    note.sender, note.to_list, note.subject, note.text = fields
    key = (note.sender, note.to_list, note.date_stamp)
    if any((n.sender, n.to_list, n.date_stamp) == key for n in notes.boards[note.type]):
        return
    notes.append_note(note)


def delete_note(note: notes.Note) -> None:
    """KBK note.c 413 and 442: ``DELETE FROM notes WHERE timestamp=.. AND
    sender=..``, of every type: a note of another board, of the same second
    by the same sender, goes too."""
    for kind in notes.ALL_TYPES:
        kept = [n for n in notes.boards[kind] if (n.date_stamp, n.sender) != (note.date_stamp, note.sender)]
        if len(kept) != len(notes.boards[kind]):
            notes.boards[kind] = kept
            notes.save_board(kind)


def prune() -> None:
    """KBK sqlite.c pruneDatabase 742-752, at the boot (db.c 1092): every
    note older than 30 days goes, of every board. The engine's boot keeps
    stock's days; KBK's are read again from the files."""
    import logging

    from rom24 import atomic_file

    for kind in notes.ALL_TYPES:
        raw = atomic_file.load_json_list(notes._board_path(kind), logging.getLogger(__name__))
        old = [notes.Note.from_dict(kind, entry) for entry in raw]
        notes.boards[kind] = [n for n in old if n.date_stamp + KEEP_SECONDS >= merc.current_time]
        if len(notes.boards[kind]) != len(old):
            notes.save_board(kind)
