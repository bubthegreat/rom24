from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, comm, game_utils, handler_game, hooks, instance, merc
from rom24.flags import ActFlag, ExtraFlag

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.miniboa.telnet import TelnetClient

logger = logging.getLogger(__name__)


def do_purge(ctx: api.CommandCtx) -> None:
    """Stock act_wiz.c do_purge: with no argument, remove every mob and object in the room that is not marked no-purge.
    With a name, remove that mob. A player of lower trust is saved and disconnected."""
    ch = ctx.ch
    argument = ctx.arg
    argument, arg = game_utils.read_word(argument)
    if not arg:
        for victim_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a purger in no room raises AttributeError here, as before: stock do_purge (act_wiz.c 2561) walks the NULL in_room's people
            victim = instance.characters.get(victim_id)
            if victim is None:  # extracted by an earlier purge in this loop
                continue
            if victim.is_npc() and not victim.act & ActFlag.NOPURGE and victim != ch:  # safety precaution
                victim.extract(True)
        for item_id in cast(
            "Room", ch.in_room
        ).items:  # Room: the people loop above read ch.in_room, which raises AttributeError for None
            item = instance.items[item_id]
            if not item.extra_flags & ExtraFlag.NO_PURGE:
                cast("Room", ch.in_room).get(
                    item
                )  # Room: the people loop above read ch.in_room, which raises AttributeError for None
                item.extract()
        handler_game.act("$n purges the room!", ch, None, None, merc.TO_ROOM)
        ch.send("Ok.\n")
        return
    victim = ch.get_char_world(arg)
    if not victim:
        ch.send("They aren't here.\n")
        return
    if not victim.is_npc():
        if ch == victim:
            ch.send("Ho ho ho.\n")
            return
        if ch.trust <= victim.trust:
            ch.send("Maybe that wasn't a good idea...\n")
            victim.send("%s tried to purge you!\n" % ch.name)
            return
        handler_game.act("$n disintegrates $N.", ch, None, victim, merc.TO_NOTVICT)

        hooks.logged_out(cast("Pc", victim))  # Pc: the not is_npc() test above (see Living.is_npc)
        if victim.level > 1:
            cast("Pc", victim).save(logout=True, force=True)  # Pc: the not is_npc() test above (see Living.is_npc)
        d = cast(
            "TelnetClient | None", victim.desc
        )  # a character's desc is the TelnetClient it plays on (Descriptor is the part of that client a character reads; comm.page_to_char)
        victim.extract(True)  # extract_char takes it out of the room itself
        if d:
            comm.close_socket(d)
        return
    handler_game.act("$n purges $N.", ch, None, victim, merc.TO_NOTVICT)
    victim.extract(True)
    return


api.register("purge", do_purge, pos=merc.POS_DEAD, level=merc.L4, log=merc.LOG_ALWAYS, show=1)
