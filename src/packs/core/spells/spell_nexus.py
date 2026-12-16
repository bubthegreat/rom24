from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, hooks, instance, merc, object_creator
from rom24.flags import ImmFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room


@api.spell(
    "nexus",
    skill_level={"mage": 40, "cleric": 35, "thief": 50, "warrior": 45},
    rating={"mage": 2, "cleric": 2, "thief": 4, "warrior": 4},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(520),
    min_mana=150,
    beats=36,
    noun_damage="",
    msg_off="!Nexus!",
    msg_obj="",
)
def spell_nexus(ctx: api.SpellCtx) -> None:
    """Stock magic2.c spell_nexus: make two linked portals, one here and one in the target's room.
    Needs a warp stone and a target below level + 3 who is not in a safe, private, solitary or no-recall room."""
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    from_room = ch.in_room
    victim = ch.get_char_world(handler_magic.target_name)
    # Stock reads victim->in_room only after the NULL test.
    to_room = victim.in_room if victim else None

    if (
        not victim
        or victim == ch
        or not to_room
        or not ch.can_see_room(to_room.instance_id)
        or not ch.can_see_room(from_room.instance_id)  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_nexus (magic2.c 116) passes the NULL from_room to can_see_room, which reads it
        or to_room.room_flags & RoomFlag.SAFE
        or cast("Room", from_room).room_flags & RoomFlag.SAFE  # Room: the can_see_room test above read from_room, which raises AttributeError for None
        or to_room.room_flags & RoomFlag.PRIVATE
        or to_room.room_flags & RoomFlag.SOLITARY
        or to_room.room_flags & RoomFlag.NO_RECALL
        or cast("Room", from_room).room_flags & RoomFlag.NO_RECALL  # Room: as above
        or victim.level >= level + 3
        or (not victim.is_npc() and victim.level >= merc.LEVEL_HERO)
        or (victim.is_npc() and victim.imm_flags & ImmFlag.SUMMON)
        or (victim.is_npc() and handler_magic.saves_spell(level, victim, merc.DAM_NONE))
        or (victim.is_clan() and not ch.is_same_clan(victim))
    ):
        ch.send("You failed.\n")
        return
    if hooks.refused(ch, "cast", victim):
        return

    stone = ch.slots.held
    if not ch.is_immortal() and (
        stone is None or stone.item_type != merc.ITEM_WARP_STONE
    ):
        ch.send("You lack the proper component for this spell.\n")
        return

    if stone and stone.item_type == merc.ITEM_WARP_STONE:
        handler_game.act(
            "You draw upon the power of $p.", ch, stone, None, merc.TO_CHAR
        )
        handler_game.act(
            "It flares brightly and vanishes!", ch, stone, None, merc.TO_CHAR
        )
        # Stock extract_obj: obj_from_char unequips the stone silently (no
        # "You stop using" line, and NOREMOVE does not hold it).
        stone.extract()

    # portal one */
    portal = object_creator.create_item(
        instance.item_templates[merc.OBJ_VNUM_PORTAL], 0
    )
    portal.timer = 1 + game_utils.c_div(level, 10)
    # Stock magic2.c spell_nexus: value[3] = the room's vnum (do_enter
    # reads it with get_room_index).
    portal.value[3] = to_room.vnum

    cast("Room", from_room).put(portal)  # Room: as above
    hooks.brought(ch, portal)

    handler_game.act("$p rises up from the ground.", ch, portal, None, merc.TO_ROOM)
    handler_game.act("$p rises up before you.", ch, portal, None, merc.TO_CHAR)

    # no second portal if rooms are the same */
    if to_room == from_room:
        return

    # portal two */
    portal = object_creator.create_item(
        instance.item_templates[merc.OBJ_VNUM_PORTAL], 0
    )
    portal.timer = 1 + game_utils.c_div(level, 10)
    portal.value[3] = cast("Room", from_room).vnum  # Room: as above

    to_room.put(portal)
    hooks.brought(ch, portal)

    if to_room.people:
        vch = instance.characters[to_room.people[0]]
        handler_game.act(
            "$p rises up from the ground.", vch, portal, None, merc.TO_ROOM
        )
        handler_game.act(
            "$p rises up from the ground.", vch, portal, None, merc.TO_CHAR
        )
