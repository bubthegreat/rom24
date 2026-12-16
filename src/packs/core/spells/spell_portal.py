from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, hooks, instance, merc, object_creator
from rom24.flags import ImmFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room


@api.spell(
    "portal",
    skill_level={"mage": 35, "cleric": 30, "thief": 45, "warrior": 40},
    rating={"mage": 2, "cleric": 2, "thief": 4, "warrior": 4},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(519),
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="!Portal!",
    msg_obj="",
)
def spell_portal(ctx: api.SpellCtx) -> None:
    """Stock magic2.c spell_portal: make a portal to a character the caster can see anywhere.
    Needs a warp stone and a target below level + 3 who is not in a safe, private, solitary or no-recall room."""
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    victim = ch.get_char_world(handler_magic.target_name)

    if (
        not victim
        or victim == ch
        or victim.in_room is None
        or not ch.can_see_room(victim.in_room.instance_id)
        or victim.in_room.room_flags & RoomFlag.SAFE
        or victim.in_room.room_flags & RoomFlag.PRIVATE
        or victim.in_room.room_flags & RoomFlag.SOLITARY
        or victim.in_room.room_flags & RoomFlag.NO_RECALL
        or ch.in_room.room_flags & RoomFlag.NO_RECALL  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_portal (magic2.c 69) reads the NULL in_room's room_flags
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

    portal = object_creator.create_item(
        instance.item_templates[merc.OBJ_VNUM_PORTAL], 0
    )
    portal.timer = 2 + game_utils.c_div(level, 25)
    # Stock magic2.c spell_portal: value[3] = the room's vnum, which
    # do_enter reads with get_room_index.
    portal.value[3] = victim.in_room.vnum

    cast("Room", ch.in_room).put(portal)  # Room: the ROOM_NO_RECALL test above read ch.in_room, which raises AttributeError for None
    hooks.brought(ch, portal)

    handler_game.act("$p rises up from the ground.", ch, portal, None, merc.TO_ROOM)
    handler_game.act("$p rises up before you.", ch, portal, None, merc.TO_CHAR)
