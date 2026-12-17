"""Notes and boards: stock note.c's parse_note, split one command per board.

note/idea/penalty/news/changes all share one dispatcher (``_parse_note``),
parameterized by board type -- exactly like stock's ``parse_note(ch,
argument, type)``, called from five one-line ``do_<board>`` wrappers.

Subcommands: read [next|N|all] (empty means "read next"), list, remove N,
delete N (trust >= L1), catchup, then (gated: news needs L7, changes needs
L1) +, -, subject, to, clear, show, post/send.

Two stock message strings are missing their line terminator in note.c ("There
aren't that many %s." in the remove/delete branches, and "You aren't high
enough level to write %s." in the write-trust gate) -- kept verbatim here for
parity; it is a cosmetic stock bug, not a behavior difference.
"""

from __future__ import annotations

import time
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, game_utils, merc, notes
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living


def _prefix(abbrev: str, full: str) -> bool:
    """stock str_prefix(abbrev, full), inverted to a plain bool: True when
    `abbrev` is a (possibly empty) prefix of `full`."""
    return full.startswith(abbrev)


def _no_notes_message(type: str) -> str:
    return {
        notes.NOTE_NOTE: "There are no notes for you.\n",
        notes.NOTE_IDEA: "There are no ideas for you.\n",
        notes.NOTE_PENALTY: "There are no penalties for you.\n",
        notes.NOTE_NEWS: "There is no news for you.\n",
        notes.NOTE_CHANGES: "There are no changes for you.\n",
    }[type]


def _send_note(ch: Living, note: notes.Note, index: int) -> None:
    # Stock note.c 601-608 and 636-644 show the subject, the recipients and
    # the text as typed.
    ch.send(
        "[%3d] %s: %s\n%s\nTo: %s\n"
        % (index, note.sender, terminal.as_typed(note.subject), note.date, terminal.as_typed(note.to_list))
    )
    comm.page_to_char(terminal.as_typed(note.text), ch)


def _attach(ch: Pc, type: str) -> None:
    """stock note_attach: start a new in-progress note, if there isn't one
    already (of any type -- a second attach while one is in progress is a
    no-op, same as stock)."""
    if ch.pnote is None:
        ch.pnote = notes.Note(type, sender=ch.name, date="", date_stamp=0, to_list="", subject="", text="")


def _read_next(ch: Living, type: str, name: str) -> None:
    pos = 0
    for note in notes.boards[type]:
        if not notes.hide_note(ch, note):
            _send_note(ch, note, pos)
            notes.update_read(ch, note)
            return
        if notes.is_note_to(ch, note):
            pos += 1
    ch.send("You have no unread %s.\n" % name)


def _read_numbered(ch: Living, type: str, name: str, anum: int, fAll: bool) -> None:
    pos = 0
    for note in notes.boards[type]:
        if notes.is_note_to(ch, note):
            if pos == anum or fAll:
                _send_note(ch, note, pos)
                notes.update_read(ch, note)
                return
            pos += 1
    ch.send("There aren't that many %s.\n" % name)


def _do_read(ch: Living, type: str, name: str, remainder: str) -> None:
    # Stock note.c 587-623 tests the rest of the line as it is (one_argument
    # skipped only the spaces before it): str_cmp "all", str_prefix "next",
    # then is_number and atoi (interp.c 640-656: a lone "+" or "-" is a
    # number, and atoi reads it as 0).
    if remainder.lower() == "all":
        _read_numbered(ch, type, name, 0, True)
        return
    if remainder == "" or _prefix(remainder.lower(), "next"):
        _read_next(ch, type, name)
        return
    if game_utils.is_number(remainder):
        _read_numbered(ch, type, name, game_utils.atoi(remainder), False)
        return
    ch.send("Read which number?\n")


def _do_list(ch: Living, type: str, name: str) -> None:
    pos = 0
    out = ""
    for note in notes.boards[type]:
        if notes.is_note_to(ch, note):
            marker = " " if notes.hide_note(ch, note) else "N"
            # Stock note.c 662: the subject as typed.
            out += "[%3d%s] %s: %s\n" % (pos, marker, note.sender, terminal.as_typed(note.subject))
            pos += 1
    if pos == 0:
        ch.send(_no_notes_message(type))
    else:
        ch.send(out)


def _do_remove_or_delete(ch: Living, type: str, name: str, remainder: str, delete: bool) -> None:
    # Stock note.c 695-701 and 720-726: is_number and atoi, as in read.
    if not game_utils.is_number(remainder):
        ch.send("Note %s which number?\n" % ("delete" if delete else "remove"))
        return
    anum = game_utils.atoi(remainder)
    pos = 0
    for note in notes.boards[type]:
        if notes.is_note_to(ch, note):
            if pos == anum:
                notes.note_remove(ch, note, delete)
                ch.send("Ok.\n")
                return
            pos += 1
    # Stock bug kept verbatim: no newline on this message.
    ch.send("There aren't that many %s." % name)


def _parse_note(ch: Living, argument: str, type: str) -> None:
    if ch.is_npc():
        return
    ch = cast("Pc", ch)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)

    name = notes.list_name(type)
    remainder, arg = game_utils.read_word(argument)
    # Stock note.c 580-581: smash_tilde(argument) on all that follows the
    # subcommand word, so a subject, a list or a line never holds a "~".
    remainder = game_utils.smash_tilde(remainder)

    if _prefix(arg, "read"):
        _do_read(ch, type, name, remainder)
        return

    if _prefix(arg, "list"):
        _do_list(ch, type, name)
        return

    if _prefix(arg, "remove"):
        _do_remove_or_delete(ch, type, name, remainder, False)
        return

    if _prefix(arg, "delete") and ch.trust >= merc.L1:
        _do_remove_or_delete(ch, type, name, remainder, True)
        return

    if _prefix(arg, "catchup"):
        notes.catchup(ch, type)
        return

    # Below this point only certain people can edit notes. Stock checks this
    # unconditionally once the subcommand wasn't one of the above -- so an
    # unrecognized word on a news/changes board hits this gate too, before
    # ever reaching the final "You can't do that." fallback.
    if (type == notes.NOTE_NEWS and ch.trust < merc.L7) or (type == notes.NOTE_CHANGES and ch.trust < merc.L1):
        # Stock bug kept verbatim: no newline on this message.
        ch.send("You aren't high enough level to write %s." % name)
        return

    if arg == "+":
        _attach(ch, type)
        if cast("notes.Note", ch.pnote).type != type:  # notes.Note: _attach above made one when there was none
            ch.send("You already have a different note in progress.\n")
            return
        # Stock note.c 785: strlen(text) + strlen(argument) >= 4096, where
        # the text ends each line with "\n\r": two characters, the port's
        # "\n" one. Count each line end as stock holds it.
        if (
            len(cast("notes.Note", ch.pnote).text) + cast("notes.Note", ch.pnote).text.count("\n") + len(remainder)
            >= 4096
        ):  # notes.Note: _attach above made one when there was none
            ch.send("Note too long.\n")
            return
        # Stock note.c 791-797: the new text is built in a BUFFER.
        buffer = game_utils.Buffer()
        buffer.add(cast("notes.Note", ch.pnote).text)  # notes.Note: _attach above made one when there was none
        buffer.add(remainder)
        buffer.add("\n")
        cast("notes.Note", ch.pnote).text = buffer.string  # notes.Note: _attach above made one when there was none
        ch.send("Ok.\n")
        return

    if arg == "-":
        _attach(ch, type)
        if cast("notes.Note", ch.pnote).type != type:  # notes.Note: _attach above made one when there was none
            ch.send("You already have a different note in progress.\n")
            return
        if not cast("notes.Note", ch.pnote).text:  # notes.Note: _attach above made one when there was none
            ch.send("No lines left to remove.\n")
            return
        lines = cast("notes.Note", ch.pnote).text.splitlines(
            True
        )  # notes.Note: _attach above made one when there was none
        lines.pop()
        cast("notes.Note", ch.pnote).text = "".join(lines)  # notes.Note: _attach above made one when there was none
        return

    if _prefix(arg, "subject"):
        _attach(ch, type)
        if cast("notes.Note", ch.pnote).type != type:  # notes.Note: _attach above made one when there was none
            ch.send("You already have a different note in progress.\n")
            return
        cast("notes.Note", ch.pnote).subject = remainder  # notes.Note: _attach above made one when there was none
        ch.send("Ok.\n")
        return

    if _prefix(arg, "to"):
        _attach(ch, type)
        if cast("notes.Note", ch.pnote).type != type:  # notes.Note: _attach above made one when there was none
            ch.send("You already have a different note in progress.\n")
            return
        cast("notes.Note", ch.pnote).to_list = remainder  # notes.Note: _attach above made one when there was none
        ch.send("Ok.\n")
        return

    if _prefix(arg, "clear"):
        ch.pnote = None
        ch.send("Ok.\n")
        return

    if _prefix(arg, "show"):
        if ch.pnote is None:
            ch.send("You have no note in progress.\n")
            return
        if ch.pnote.type != type:
            ch.send("You aren't working on that kind of note.\n")
            return
        # Stock note.c 906-912: the note in progress, as typed.
        ch.send(
            "%s: %s\nTo: %s\n"
            % (ch.pnote.sender, terminal.as_typed(ch.pnote.subject), terminal.as_typed(ch.pnote.to_list))
        )
        ch.send(terminal.as_typed(ch.pnote.text))
        return

    if _prefix(arg, "post") or _prefix(arg, "send"):
        if ch.pnote is None:
            ch.send("You have no note in progress.\n")
            return
        if ch.pnote.type != type:
            ch.send("You aren't working on that kind of note.\n")
            return
        if ch.pnote.to_list == "":
            ch.send("You need to provide a recipient (name, all, or immortal).\n")
            return
        if ch.pnote.subject == "":
            ch.send("You need to provide a subject.\n")
            return
        ch.pnote.date = time.ctime(merc.current_time)
        ch.pnote.date_stamp = merc.current_time
        notes.append_note(ch.pnote)
        ch.pnote = None
        return

    ch.send("You can't do that.\n")


def do_note(ctx: api.CommandCtx) -> None:
    """Stock note.c do_note: read, write or manage notes on the personal note board."""
    _parse_note(ctx.ch, ctx.arg, notes.NOTE_NOTE)


def do_idea(ctx: api.CommandCtx) -> None:
    """Stock note.c do_idea: read, write or manage notes on the idea board."""
    _parse_note(ctx.ch, ctx.arg, notes.NOTE_IDEA)


def do_penalty(ctx: api.CommandCtx) -> None:
    """Stock note.c do_penalty: read, write or manage notes on the penalty board."""
    _parse_note(ctx.ch, ctx.arg, notes.NOTE_PENALTY)


def do_news(ctx: api.CommandCtx) -> None:
    """Stock note.c do_news: read, write or manage notes on the news board."""
    _parse_note(ctx.ch, ctx.arg, notes.NOTE_NEWS)


def do_changes(ctx: api.CommandCtx) -> None:
    """Stock note.c do_changes: read, write or manage notes on the changes board."""
    _parse_note(ctx.ch, ctx.arg, notes.NOTE_CHANGES)


api.register("note", do_note, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("idea", do_idea, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
api.register("penalty", do_penalty, pos=merc.POS_DEAD, level=merc.L7, log=merc.LOG_NORMAL, show=1)
api.register("news", do_news, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
api.register("changes", do_changes, pos=merc.POS_DEAD, level=0, log=merc.LOG_NORMAL, show=1)
