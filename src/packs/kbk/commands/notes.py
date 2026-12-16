"""KBK's note, idea, news and changes: note.c parse_note 238-616, one
dispatcher for each board, as stock's. The rules of who reads what are in
lib/notes_helpers.py.

What differs from stock (core's commands/do_note.py):

- the command table (interp.c 433-437): note is POS_DEAD; note and changes
  are not listed; there is no penalty (note.c 106-110 returns at once, and
  interp.c has no row for it);
- is_note_to by one's own name, KBK's is_name, heroimm and the cabal;
- no catchup: the word falls to "You can't do that.", and "c" finds clear;
- remove counts and takes only one's own notes, whole; delete is from trust
  58 and takes the whole note; both take every note of that second by that
  sender, of any board;
- "to all" only from some (542-550), "cabal" in post's line, "Note sent.";
- a note is kept as KBK's sqlite keeps it (lib/notes_helpers.py append_note).

"read all" is KBK's (279-283: fAll is commented out, anum is 0); it reads
note 0, as stock's does, so it is not set apart here.
"""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, game_utils, merc, notes
from rom24.miniboa import terminal

if TYPE_CHECKING:
    import types

    from rom24.handler_pc import Pc
    from rom24.living import Living

MAX_LEVEL = 60  # KBK merc.h 198
ANGEL, CREATOR = MAX_LEVEL - 7, MAX_LEVEL - 1  # KBK merc.h 221, 227

_NONE_FOR_YOU = {  # KBK note.c 373-390
    notes.NOTE_NOTE: "There are no notes for you.\n",
    notes.NOTE_IDEA: "There are no ideas for you.\n",
    notes.NOTE_PENALTY: "There are no penalties for you.\n",
    notes.NOTE_NEWS: "There is no news for you.\n",
    notes.NOTE_CHANGES: "There are no changes for you.\n",
}


def _helpers() -> types.ModuleType:
    return api.pack_module("kbk/lib/notes_helpers.py")


def _show(ch: Living, note: notes.Note, index: int) -> None:
    """KBK note.c 298-300 and 335-337: row[1] sender, row[4] subject, row[2]
    date, row[3] to_list, row[5] text (data/init_sqlite.sql 27-35: each the
    right column)."""
    ch.send(
        "[%3d] %s: %s\n%s\nTo: %s\n"
        % (index, note.sender, terminal.as_typed(note.subject), note.date, terminal.as_typed(note.to_list))
    )
    comm.page_to_char(terminal.as_typed(note.text), ch)


def _to(ch: Living, note: notes.Note) -> bool:
    return cast("bool", _helpers().is_note_to(ch, note.sender, note.to_list))


def _read(ch: Living, kind: str, name: str, rest: str) -> None:
    """KBK note.c 276-348."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    helpers = _helpers()
    if rest.lower() == "all":
        anum = 0  # 279-283: fAll is commented out
    elif rest == "" or extra.prefix(rest, "next"):
        vnum = 0
        for note in notes.boards[kind]:
            if not helpers.hide_note(ch, note):
                _show(ch, note, vnum)
                notes.update_read(ch, note)
                return
            if _to(ch, note):
                vnum += 1
        ch.send("You have no unread %s.\n" % name)
        return
    elif game_utils.is_number(rest):
        anum = game_utils.atoi(rest)
    else:
        ch.send("Read which number?\n")
        return
    vnum = 0
    for note in notes.boards[kind]:
        if _to(ch, note):
            if vnum == anum:
                _show(ch, note, anum)
                notes.update_read(ch, note)
                return
            vnum += 1
    ch.send("There aren't that many %s.\n" % name)


def _list(ch: Living, kind: str) -> None:
    """KBK note.c 350-394."""
    out = ""
    vnum = 0
    for note in notes.boards[kind]:
        if _to(ch, note):
            marker = " " if _helpers().hide_note(ch, note) else "N"
            out += "[%3d%s] %s: %s\n" % (vnum, marker, note.sender, terminal.as_typed(note.subject))
            vnum += 1
    ch.send(out or _NONE_FOR_YOU[kind])


def _remove(ch: Living, kind: str, rest: str) -> None:
    """KBK note.c 396-423: the number counts one's own notes only."""
    if not game_utils.is_number(rest):
        ch.send("Note remove which number?\n")
        return
    anum = game_utils.atoi(rest)
    own = api.pack_module("kbk/lib/state.py").original_name(ch).lower()
    mine = [note for note in notes.boards[kind] if note.sender.lower() == own]
    if 0 <= anum < len(mine):
        _helpers().delete_note(mine[anum])
        ch.send("Ok.\n")
        return
    ch.send("You must provide the number of a note you have written to remove.\n")


def _delete(ch: Living, kind: str, name: str, rest: str) -> None:
    """KBK note.c 425-453."""
    if not game_utils.is_number(rest):
        ch.send("Note delete which number?\n")
        return
    anum = game_utils.atoi(rest)
    seen = [note for note in notes.boards[kind] if _to(ch, note)]
    if 0 <= anum < len(seen):
        _helpers().delete_note(seen[anum])
        ch.send("Ok.\n")
        return
    ch.send("There aren't that many %s." % name)  # KBK's, no line end


def _in_progress(ch: Pc, kind: str) -> notes.Note | None:
    """KBK note.c note_attach 151-169 (the sender is one's own name), then
    "You already have a different note in progress." for another board."""
    if ch.pnote is None:
        own = api.pack_module("kbk/lib/state.py").original_name(ch)
        ch.pnote = notes.Note(kind, sender=own)
    if ch.pnote.type != kind:
        ch.send("You already have a different note in progress.\n")
        return None
    return ch.pnote


def _add_line(ch: Pc, kind: str, rest: str) -> None:
    """KBK note.c 464-483. The text ends each line with "\\n\\r" in C: two
    characters, here one; each line end counts as two."""
    note = _in_progress(ch, kind)
    if note is None:
        return
    if len(note.text) + note.text.count("\n") + len(rest) >= 4096:
        ch.send("Note too long.\n")
        return
    note.text += rest + "\n"
    ch.send("Ok.\n")


def _drop_line(ch: Pc, kind: str) -> None:
    """KBK note.c 485-522: the last line goes, without a word."""
    note = _in_progress(ch, kind)
    if note is None:
        return
    if not note.text:
        ch.send("No lines left to remove.\n")
        return
    lines = note.text.splitlines(True)
    lines.pop()
    note.text = "".join(lines)


def _post(ch: Pc, kind: str) -> None:
    """KBK note.c 586-612."""
    note = ch.pnote
    if note is None:
        ch.send("You have no note in progress.\n")
        return
    if note.type != kind:
        ch.send("You aren't working on that kind of note.\n")
        return
    if note.to_list == "":
        ch.send("You need to provide a recipient (name, all, cabal, or immortal).\n")
        return
    if note.subject == "":
        ch.send("You need to provide a subject.\n")
        return
    note.date = time.ctime(merc.current_time)
    note.date_stamp = merc.current_time
    _helpers().append_note(note)
    ch.pnote = None
    ch.send("Note sent.\n")


def parse_note(ch: Living, argument: str, kind: str) -> None:
    """KBK note.c parse_note 238-616."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    if ch.is_npc():
        return
    pc = cast("Pc", ch)  # Pc: the is_npc() test above returned for a mob
    name = notes.list_name(kind)
    rest, arg = game_utils.read_word(argument)
    rest = game_utils.smash_tilde(rest)

    if extra.prefix(arg, "read"):  # 276: "" too
        _read(pc, kind, name, rest)
    elif extra.prefix(arg, "list"):
        _list(pc, kind)
    elif extra.prefix(arg, "remove"):
        _remove(pc, kind, rest)
    elif extra.prefix(arg, "delete") and pc.trust >= MAX_LEVEL - 2:
        _delete(pc, kind, name, rest)
    elif (kind == notes.NOTE_NEWS and pc.trust < ANGEL) or (kind == notes.NOTE_CHANGES and pc.trust < CREATOR):
        pc.send("You aren't high enough level to write %s." % name)  # 456-462: no line end
    elif arg == "+":
        _add_line(pc, kind, rest)
    elif arg == "-":
        _drop_line(pc, kind)
    elif extra.prefix(arg, "subject"):
        if (note := _in_progress(pc, kind)) is not None:
            note.subject = rest
            pc.send("Ok.\n")
    elif extra.prefix(arg, "to"):
        if (note := _in_progress(pc, kind)) is None:
            return
        if game_utils.is_name("all", rest) and not _helpers().may_write_to_all(pc):
            pc.send("Sorry, you can't do that!\n")
            return
        note.to_list = rest
        pc.send("Ok.\n")
    elif extra.prefix(arg, "clear"):
        pc.pnote = None
        pc.send("Ok.\n")
    elif extra.prefix(arg, "show"):
        if pc.pnote is None:
            pc.send("You have no note in progress.\n")
        elif pc.pnote.type != kind:
            pc.send("You aren't working on that kind of note.\n")
        else:
            pc.send(
                "%s: %s\nTo: %s\n"
                % (pc.pnote.sender, terminal.as_typed(pc.pnote.subject), terminal.as_typed(pc.pnote.to_list))
            )
            pc.send(terminal.as_typed(pc.pnote.text))
    elif extra.prefix(arg, "post") or extra.prefix(arg, "send"):
        _post(pc, kind)
    else:
        pc.send("You can't do that.\n")


@api.command("changes", pos=merc.POS_DEAD, show=0, override=True)
def do_changes(ctx: api.CommandCtx) -> None:
    """KBK note.c 117-120; interp.c 433."""
    parse_note(ctx.ch, ctx.arg, notes.NOTE_CHANGES)


@api.command("note", pos=merc.POS_DEAD, show=0, override=True)
def do_note(ctx: api.CommandCtx) -> None:
    """KBK note.c 96-99; interp.c 434."""
    parse_note(ctx.ch, ctx.arg, notes.NOTE_NOTE)


@api.command("idea", pos=merc.POS_DEAD, override=True)
def do_idea(ctx: api.CommandCtx) -> None:
    """KBK note.c 101-104; interp.c 435."""
    parse_note(ctx.ch, ctx.arg, notes.NOTE_IDEA)


@api.command("news", pos=merc.POS_DEAD, override=True)
def do_news(ctx: api.CommandCtx) -> None:
    """KBK note.c 112-115; interp.c 437."""
    parse_note(ctx.ch, ctx.arg, notes.NOTE_NEWS)


@api.command("penalty", pos=merc.POS_DEAD, level=MAX_LEVEL + 1, show=0, override=True)
def do_penalty(ctx: api.CommandCtx) -> None:
    """KBK note.c 106-110: it returns at once, and interp.c has no row for
    it, so nobody can type it: the level is past every trust, and the word
    is "Huh?" as any unknown word."""
