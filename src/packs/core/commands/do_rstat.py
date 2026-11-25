from __future__ import annotations

import logging

logger = logging.getLogger(__name__)

from rom24 import merc
from rom24 import interp
from rom24 import api
from rom24 import game_utils
from rom24 import state_checks
from rom24 import instance
from rom24.miniboa import terminal


def do_rstat(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_rstat (1101-1200)."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    location = ch.in_room if not arg else game_utils.find_location(ch, arg)
    if not location:
        ch.send("No such location.\n")
        return

    if (
        not ch.is_room_owner(location)
        and ch.in_room != location
        and location.is_private()
        and not state_checks.IS_TRUSTED(ch, merc.MAX_LEVEL)
    ):
        ch.send("That room is private right now.\n")
        return
    ch.send("Name: '%s'\nArea: '%s'\n" % (location.name, location.area))
    ch.send(
        "Vnum: %d  Sector: %d  Light: %d  Healing: %d  Mana: %d\n"
        % (
            location.vnum,
            location.sector_type,
            location.available_light,
            location.heal_rate,
            location.mana_rate,
        )
    )
    # Stock prints the description as it is; area text ends in its own
    # newline (db.c fread_string keeps it).
    ch.send(
        "Room flags: %d.\nDescription:\n%s"
        % (location.room_flags, location.description)
    )
    if location.extra_descr:
        # Stock: a space between the keywords, none after the last.
        ch.send("Extra description keywords: '")
        ch.send(" ".join(ed.keyword for ed in location.extra_descr))
        ch.send("'.\n")

    # Stock: " " and one_argument(name) -- the first word, lowercased --
    # for each visible character, then for each object in the room.
    ch.send("Characters:")
    for rch_id in location.people:
        rch = instance.characters[rch_id]
        if ch.can_see(rch):
            # Stock act_wiz.c 1165-1166 and 1174-1175 copy the first word
            # of each name as it is; `string` can set it: as typed.
            ch.send(" " + terminal.as_typed(game_utils.read_word(rch.name)[1]))
    ch.send(".\nObjects:   ")
    for obj_id in location.items:
        obj = instance.items[obj_id]
        ch.send(" " + terminal.as_typed(game_utils.read_word(obj.name)[1]))
    ch.send(".\n")
    for door, pexit in enumerate(location.exit):
        if pexit:
            ch.send(
                "Door: %d.  To: %d.  Key: %d.  Exit flags: %d.\nKeyword: '%s'.  Description: %s"
                % (
                    door,
                    -1 if pexit.to_room is None else instance.rooms[pexit.to_room].vnum,
                    -1 if pexit.key is None else pexit.key,
                    pexit.exit_info,
                    pexit.keyword,
                    pexit.description if pexit.description else "(none).\n",
                )
            )
    return


api.register("rstat", do_rstat, pos=merc.POS_DEAD, level=merc.IM, log=merc.LOG_NORMAL, show=1)
