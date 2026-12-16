"""stock note.c do_unread: a one-line summary of unread boards.

Order matches stock exactly: news, changes, note, idea, then penalty (only
shown, and only counted, for ANGEL (L7) and above).
"""
from __future__ import annotations

from rom24 import api, merc, notes


def do_unread(ctx: api.CommandCtx) -> None:
    """Stock note.c do_unread: tell you how many new news, changes, notes and ideas wait. Players only."""
    ch = ctx.ch
    if ch.is_npc():
        return

    found = False

    count = notes.count_spool(ch, notes.NOTE_NEWS)
    if count > 0:
        found = True
        ch.send(
            "There %s %d new news article%s waiting.\n"
            % ("are" if count > 1 else "is", count, "s" if count > 1 else "")
        )

    count = notes.count_spool(ch, notes.NOTE_CHANGES)
    if count > 0:
        found = True
        ch.send(
            "There %s %d change%s waiting to be read.\n"
            % ("are" if count > 1 else "is", count, "s" if count > 1 else "")
        )

    count = notes.count_spool(ch, notes.NOTE_NOTE)
    if count > 0:
        found = True
        ch.send("You have %d new note%s waiting.\n" % (count, "s" if count > 1 else ""))

    count = notes.count_spool(ch, notes.NOTE_IDEA)
    if count > 0:
        found = True
        ch.send("You have %d unread idea%s to peruse.\n" % (count, "s" if count > 1 else ""))

    if ch.trust >= merc.L7:
        count = notes.count_spool(ch, notes.NOTE_PENALTY)
        if count > 0:
            found = True
            ch.send(
                "%d %s been added.\n"
                % (count, "penalties have" if count > 1 else "penalty has")
            )

    if not found:
        ch.send("You have no unread notes.\n")


api.register("unread", do_unread, pos=merc.POS_SLEEPING, level=0, log=merc.LOG_NORMAL, show=1)
