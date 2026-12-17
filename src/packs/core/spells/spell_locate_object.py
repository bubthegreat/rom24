from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, comm, const, game_utils, handler_magic, instance, merc, state_checks
from rom24.flags import ExtraFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_room import Room


@api.spell(
    "locate object",
    skill_level={"mage": 9, "cleric": 15, "thief": 11, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(31),
    min_mana=20,
    beats=18,
    noun_damage="",
    msg_off="!Locate Object!",
    msg_obj="",
)
def spell_locate_object(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_locate_object: list objects whose name matches, each with its holder or room.
    Each object shows only on a roll of 2 x level percent, up to 2 x level lines (200 for immortals).
    Skips no-locate items.
    """
    level = ctx.level
    ch = ctx.ch
    found = False
    number = 0
    max_found = 200 if ch.is_immortal() else 2 * level
    output = game_utils.Buffer()  # stock magic.c 3597, one add a line (3629)

    # Stock walks object_list, which is newest first (create_object
    # prepends); instance.items keeps creation order, so walk it reversed.
    for item in reversed(list(instance.items.values())):
        if (
            not ch.can_see_item(item)
            or not game_utils.is_name(handler_magic.target_name, item.name)
            or item.extra_flags & ExtraFlag.NO_LOCATE
            or game_utils.number_percent() > 2 * level
            or ch.level < item.level
        ):
            continue

        found = True
        number += 1
        in_item = item
        while in_item.in_item:
            in_item = in_item.in_item

        # Stock in_obj->in_room is set only by obj_to_room (handler.c
        # 1773-1781), so it is NULL for an object a character carries; the
        # port's in_room walks up through the carrier to its room.
        holder = in_item.environment
        room = cast(
            "Room | None", holder if holder is not None and holder.is_room else None
        )  # Room: only a Room sets is_room (the test on this line)
        if in_item.in_living and ch.can_see(in_item.in_living):
            # Stock magic.c 3614-3615: the name as typed.
            buf = "one is carried by %s\n" % terminal.as_typed(state_checks.PERS(in_item.in_living, ch))
        else:
            # Stock prints in_room->vnum ("[[" / "]]" are the port's colour
            # escapes for "[" / "]").
            if ch.is_immortal() and room is not None:
                buf = "one is in %s [[Room %d]]\n" % (room.name, room.vnum)
            else:
                # magic.c 3622-3625
                buf = "one is in %s\n" % ("somewhere" if room is None else room.name)
        # Stock: buf[0] = UPPER(buf[0]).
        output.add(buf[:1].upper() + buf[1:])

        if number >= max_found:
            break

    if not found:
        ch.send("Nothing like that in heaven or earth.\n")
    else:
        comm.page_to_char(output.string, ch)
