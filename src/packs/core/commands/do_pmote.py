from __future__ import annotations

import logging

from rom24 import api, channels, handler_game, hooks, instance, merc
from rom24.flags import CommFlag

logger = logging.getLogger(__name__)


def _pmote_splice(argument: str, name: str, matches: int = 0) -> tuple[str | None, int]:
    """Stock act_comm.c do_pmote's character-by-character splice.

    Finds the first occurrence of `name` in `argument` and replaces it with
    "you"; a following "'s" becomes "r" (apostrophe) plus a dropped "s" --
    "Bob's" -> "your". Ported literally, stock quirks included: it matches
    `name` as a bare substring with no word-boundary check, so a name that
    is a prefix of a longer word (e.g. "Bob" inside "Bobby") still gets
    spliced mid-word. And stock declares `matches` once for the whole
    command (act_comm.c 1032), so the count left by one listener carries
    into the next: the caller passes it in and gets it back.

    Returns (temp, matches). temp is None if `name` does not occur in
    `argument` at all (the caller falls back to the plain, unspliced
    act()); matches is then unchanged.
    """
    idx = argument.find(name)
    if idx == -1:
        return None, matches
    name_len = len(name)
    temp = argument[:idx]
    last = ""
    name_ptr = 0
    i = idx
    n = len(argument)
    while i < n:
        letter = argument[i]
        if letter == "'" and matches == name_len:
            temp += "r"
            i += 1
            continue
        if letter == "s" and matches == name_len:
            matches = 0
            i += 1
            continue
        if matches == name_len:
            matches = 0
        # Past the end of the name, stock's *name is the '\0' that ends
        # it, which matches no letter (a carried count can get there).
        if name_ptr < name_len and letter == name[name_ptr]:
            matches += 1
            name_ptr += 1
            if matches == name_len:
                temp += "you"
                last = ""
                name_ptr = 0
                i += 1
                continue
            last += letter
            i += 1
            continue
        matches = 0
        temp += last
        temp += letter
        last = ""
        name_ptr = 0
        i += 1
    return temp, matches


def do_pmote(ctx: api.CommandCtx) -> None:
    """Stock act_comm.c do_pmote: show an action to the room; each listener's own name in the text reads as
    "you".
    """
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_npc() and ch.comm & CommFlag.NOEMOTE:
        ch.send("You can't show your emotions.\n")
        return
    if not argument:
        ch.send("Emote what?\n")
        return
    said = channels.words(ch, argument, "pmote")
    if said is None:
        return
    handler_game.act("$n $t", ch, said, None, merc.TO_CHAR)
    matches = 0
    for vch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] an emoter in no room raises AttributeError here, as before: stock do_pmote (act_comm.c 1048) walks the NULL in_room's people (act above returns for a NULL room)
        vch = instance.characters[vch_id]
        if vch.desc is None or vch == ch:
            continue
        heard = hooks.speech(ch, said, "pmote")
        temp, matches = _pmote_splice(heard, vch.name, matches)
        channels.hear(ch, vch, heard if temp is None else temp, "$n $t", "pmote")
    hooks.spoke(ch, said, "pmote")


api.register("pmote", do_pmote, pos=merc.POS_RESTING, level=0, log=merc.LOG_NORMAL, show=1)
