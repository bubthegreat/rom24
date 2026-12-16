from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_room, hooks, instance, merc, state_checks
from rom24.flags import ActFlag, AffectFlag, ExitFlag, GateFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room

logger = logging.getLogger(__name__)


# RT Enter portals
def do_enter(ctx: api.CommandCtx) -> None:
    """Stock act_enter.c do_enter: step through a portal in the room.
    Checks curse, no-recall, charges and the target room. Followers who stand follow the leader.
    A portal with no charges left fades out."""
    ch = ctx.ch
    argument = ctx.arg
    if ch.fighting:
        return
    # nifty portal stuff
    if argument:
        old_room = ch.in_room
        portal = ch.get_item_list(argument, ch.in_room.items)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock do_enter (act_enter.c 80) reads the NULL in_room's contents
        if not portal:
            ch.send("You don't see that here.\n")
            return
        if portal.item_type != merc.ITEM_PORTAL or (
            cast("int", portal.value[1]) & ExitFlag.CLOSED  # a portal (item type tested first): value[1] is its exit flags, a number
            and not state_checks.IS_TRUSTED(ch, merc.L7)
        ):
            ch.send("You can't seem to find a way in.\n")
            return
        if hooks.refused(ch, "use", portal):
            return
        if (
            not state_checks.IS_TRUSTED(ch, merc.L7)
            and not cast("int", portal.value[2]) & GateFlag.NOCURSE  # a portal (item type tested above): value[2] is its gate flags, a number
            and (
                ch.is_affected(AffectFlag.CURSE)
                or cast("Room", old_room).room_flags & RoomFlag.NO_RECALL  # Room: old_room is the room whose items the get_item_list call above read (it raises AttributeError for None)
            )
        ):
            ch.send("Something prevents you from leaving...\n")
            return
        location = None
        if (
            cast("int", portal.value[2]) & GateFlag.RANDOM  # a portal (item type tested above): value[2] is its gate flags, a number
            or portal.value[3] == -1
        ):
            location = handler_room.get_random_room(ch)
            portal.value[3] = location.vnum  # for record keeping :)
        elif cast("int", portal.value[2]) & GateFlag.BUGGY and (  # a portal (item type tested above): value[2] is its gate flags, a number
            game_utils.number_percent() < 5
        ):
            location = handler_room.get_random_room(ch)
        else:
            # Stock act_enter.c do_enter (111): get_room_index(value[3]),
            # a room vnum (NULL when no such room). spell_portal and
            # spell_nexus store the vnum too.
            room_ids = instance.instances_by_room.get(portal.value[3])
            location = instance.rooms.get(room_ids[0]) if room_ids else None
        if (
            not location
            or location == old_room
            or not ch.can_see_room(location.instance_id)
            or (
                location.is_private()
                and not state_checks.IS_TRUSTED(ch, merc.MAX_LEVEL)
            )
        ):
            handler_game.act(
                "$p doesn't seem to go anywhere.", ch, portal, None, merc.TO_CHAR
            )
            return
        if (
            ch.is_npc()
            and ch.act & ActFlag.AGGRESSIVE
            and location.room_flags & RoomFlag.LAW
        ):
            ch.send("Something prevents you from leaving...\n")
            return
        handler_game.act("$n steps into $p.", ch, portal, None, merc.TO_ROOM)

        if cast("int", portal.value[2]) & GateFlag.NORMAL_EXIT:  # a portal (item type tested above): value[2] is its gate flags, a number
            handler_game.act("You enter $p.", ch, portal, None, merc.TO_CHAR)
        else:
            handler_game.act(
                "You walk through $p and find yourself somewhere else...",
                ch,
                portal,
                None,
                merc.TO_CHAR,
            )
        cast("Room", ch.in_room).get(ch)  # Room: get_item_list above read ch.in_room (it raises AttributeError for None), and ch has not moved
        location.put(ch)
        if cast("int", portal.value[2]) & GateFlag.GOWITH:  # a portal (item type tested above): value[2] is its gate flags, a number
            # take the gate along (stock obj_from_room, obj_to_room)
            cast("Room", old_room).get(portal)  # Room: old_room is the room whose items the get_item_list call above read (it raises AttributeError for None)
            location.put(portal)
        if cast("int", portal.value[2]) & GateFlag.NORMAL_EXIT:  # a portal (item type tested above): value[2] is its gate flags, a number
            handler_game.act("$n has arrived.", ch, portal, None, merc.TO_ROOM)
        else:
            handler_game.act(
                "$n has arrived through $p.", ch, portal, None, merc.TO_ROOM
            )

        ch.do_look("auto")
        # charges
        if cast("int", portal.value[0]) > 0:  # a portal (item type tested above): value[0] is its charges, a number
            portal.value[0] -= 1  # ty: ignore[unsupported-operator] a portal (item type tested above): value[0] is its charges, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
            if portal.value[0] == 0:
                portal.value[0] = -1
        # protect against circular follows
        if old_room == location:
            return
        for fch_id in cast("Room", old_room).people[:]:  # Room: old_room is the room whose items the get_item_list call above read (it raises AttributeError for None)
            fch = instance.characters.get(fch_id)
            if fch is None:
                continue  # extracted while an earlier follower entered
            if not portal or portal.value[0] == -1:
                # no following through dead portals
                continue
            if (
                fch.master == ch.instance_id
                and fch.affected_by & AffectFlag.CHARM
                and fch.position < merc.POS_STANDING
            ):
                fch.do_stand("")
            if fch.master == ch.instance_id and fch.position == merc.POS_STANDING:
                if cast("Room", ch.in_room).room_flags & RoomFlag.LAW and (  # Room: location.put(ch) above put ch in location
                    state_checks.IS_NPC(fch) and fch.act & ActFlag.AGGRESSIVE
                ):
                    handler_game.act(
                        "You can't bring $N into the city.", ch, None, fch, merc.TO_CHAR
                    )
                    handler_game.act(
                        "You aren't allowed in the city.", fch, None, None, merc.TO_CHAR
                    )
                    continue
                handler_game.act("You follow $N.", fch, None, ch, merc.TO_CHAR)
                fch.do_enter(argument)
        if portal and portal.value[0] == -1:
            handler_game.act(
                "$p fades out of existence.", ch, portal, None, merc.TO_CHAR
            )
            if ch.in_room == old_room:
                handler_game.act(
                    "$p fades out of existence.", ch, portal, None, merc.TO_ROOM
                )
            elif cast("Room", old_room).people:  # Room: old_room is the room whose items the get_item_list call above read (it raises AttributeError for None)
                # Stock acts as old_room->people, the first character there.
                first = instance.characters[cast("Room", old_room).people[0]]  # Room: old_room is the room whose items the get_item_list call above read (it raises AttributeError for None)
                handler_game.act(
                    "$p fades out of existence.",
                    first,
                    portal,
                    None,
                    merc.TO_CHAR,
                )
                handler_game.act(
                    "$p fades out of existence.",
                    first,
                    portal,
                    None,
                    merc.TO_ROOM,
                )
            portal.extract()
        return
    ch.send("Nope, can't do it.\n")
    return


api.register("enter", do_enter, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=1)
api.register("go", do_enter, pos=merc.POS_STANDING, level=0, log=merc.LOG_NORMAL, show=0)
