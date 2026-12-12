from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import api
from rom24 import merc
from rom24 import interp
from rom24 import instance
from rom24.miniboa import terminal
from rom24.flags import CommFlag


def do_smote(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_smote (343-434), letter for letter, except the
    per-listener match-count reset (owner ruling 2026-10-12, backlog item
    15; see the comment in the loop below)."""
    ch = ctx.ch
    argument = ctx.arg
    if not ch.is_npc() and ch.comm & CommFlag.NOEMOTE:
        ch.send("You can't show your emotions.\n")
        return
    if not argument:
        ch.send("Emote what?\n")
        return
    if ch.name not in argument:
        ch.send("You must include your name in an smote.\n")
        return
    # Stock act_wiz.c 368, 378 and 432 send the text as typed.
    ch.send(terminal.as_typed(argument) + "\n")
    for vch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_smote (act_wiz.c 371) walks the NULL in_room's people
        vch = instance.characters[vch_id]
        if vch.desc is None or vch == ch:
            continue
        # Owner ruling 2026-10-12 (wave-4 backlog item 15): stock act_wiz.c
        # do_smote (343-434) sets `matches` once, before this loop, and only
        # the letter loop resets it, so a listener's pass starts with the
        # count the last one ended with. Stock plainly meant each listener's
        # pass to start fresh; the port does what was meant.
        matches = 0
        start = argument.find(vch.name)
        if start < 0:
            vch.send(terminal.as_typed(argument) + "\n")
            continue
        # temp is the text before the name; `name` walks vch->name.
        temp = argument[:start]
        last = ""
        name_len = len(vch.name)
        name = 0
        for letter in argument[start:]:
            if letter == "'" and matches == name_len:
                temp += "r"
                continue
            if letter == "s" and matches == name_len:
                matches = 0
                continue
            if matches == name_len:
                matches = 0
            # *letter == *name: past the end of the name, *name is '\0'.
            if name < name_len and letter == vch.name[name]:
                matches += 1
                name += 1
                if matches == name_len:
                    temp += "you"
                    last = ""
                    name = 0
                    continue
                last += letter
                continue
            matches = 0
            temp += last + letter
            last = ""
            name = 0
        vch.send(terminal.as_typed(temp) + "\n")
    return


api.register("smote", do_smote, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
