from __future__ import annotations

import logging
from typing import TYPE_CHECKING

from rom24 import api, game_utils, handler_game, instance, merc, state_checks
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)


distance = [
    "right here.",
    "nearby to the %s.",
    "not far %s.",
    "off in the distance %s.",
]

# Thanks to Zrin for auto-exit part.
def do_scan(ctx: api.CommandCtx) -> None:
    """Stock scan.c do_scan: with no direction list who is in the room and in each neighbor room. With a
    direction, look that way (see scan_list).
    """
    ch = ctx.ch
    argument = ctx.arg
    argument, arg1 = game_utils.read_word(argument)

    if not arg1:
        handler_game.act("$n looks all around.", ch, None, None, merc.TO_ROOM)
        ch.send("Looking around you see:\n")
        scan_list(ch.in_room, ch, 0, -1)

        for door, pexit in enumerate(ch.in_room.exit):  # ty: ignore[missing-union-attribute] a scanner in no room raises AttributeError here, as before: stock do_scan (scan.c 66) reads the NULL in_room's exits
            if pexit is not None and pexit.to_room:
                scan_room = instance.rooms[pexit.to_room]
                scan_list(scan_room, ch, 1, door)
        return

    # Stock scan.c 70-76: str_cmp with the letter or the whole word only.
    if arg1 in ("n", "north"):
        door = 0
    elif arg1 in ("e", "east"):
        door = 1
    elif arg1 in ("s", "south"):
        door = 2
    elif arg1 in ("w", "west"):
        door = 3
    elif arg1 in ("u", "up"):
        door = 4
    elif arg1 in ("d", "down"):
        door = 5
    else:
        ch.send("Which way do you want to scan?\n")
        return

    handler_game.act(
        "You peer intently $T.", ch, None, merc.dir_name[door], merc.TO_CHAR
    )
    handler_game.act(
        "$n peers intently $T.", ch, None, merc.dir_name[door], merc.TO_ROOM
    )

    scan_room = ch.in_room

    for depth in range(1, 4):
        pexit = scan_room.exit[door]  # ty: ignore[missing-union-attribute] scan_room is None for a scanner in no room, or past an exit to no room at depth 1 or 2; it raises AttributeError here, where stock's NULL read (scan.c 87) crashes
        if pexit:
            # Stock scan.c 89-90: scan_room = pExit->u1.to_room, NULL for an
            # exit to no room. scan_list(NULL) returns, and the next pass
            # reads NULL->exit (scan.c 87): past depth 3 the loop just ends.
            # An unknown room id still raises KeyError, as before wave 7.
            scan_room = instance.rooms[pexit.to_room] if pexit.to_room else None
            scan_list(scan_room, ch, depth, door)

    return


def scan_list(scan_room: Room | None, ch: Living, depth: int, door: int) -> None:
    """Stock scan.c scan_list: tell ch of each other character in scan_room that ch can see. Skips ch, and
    wizinvis players above ch's trust.
    """
    if not scan_room:
        return

    for person_id in scan_room.people:
        person = instance.characters[person_id]
        if person == ch:
            continue
        if person.is_pc and person.invis_level > ch.trust:
            continue
        if ch.can_see(person):
            scan_ch(person, ch, depth, door)
    return


def scan_ch(victim: Living, ch: Living, depth: int, door: int) -> None:
    """Stock scan.c scan_char: tell ch one line for victim, with how far away it is (depth) and the
    direction (door, -1 for here).
    """
    buf = terminal.as_typed(state_checks.PERS(victim, ch))
    buf = buf + ", "
    if door != -1:
        buf2 = distance[depth] % (merc.dir_name[door])
    else:
        buf2 = distance[depth]
    buf = buf + buf2 + "\n"
    ch.send(buf)
    return


api.register("scan", do_scan, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
