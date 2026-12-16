from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, handler_magic, hooks, merc
from rom24.flags import ActFlag, ImmFlag, PlrFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room


@api.spell(
    "summon",
    skill_level={"mage": 24, "cleric": 12, "thief": 29, "warrior": 22},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(40),
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="!Summon!",
    msg_obj="",
)
def spell_summon(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_summon: pull a named character to your room. Fails on safe, private, solitary or
    no-recall rooms, fighting or aggressive targets, shopkeepers, nosummon players, immortals, and
    targets 3 or more levels above you.
    """
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    victim = ch.get_char_world(handler_magic.target_name)
    if (
        not victim
        or victim == ch
        or victim.in_room is None
        or ch.in_room.room_flags & RoomFlag.SAFE  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_summon (magic.c 4321) reads the NULL in_room's room_flags
        or victim.in_room.room_flags & RoomFlag.SAFE
        or victim.in_room.room_flags & RoomFlag.PRIVATE
        or victim.in_room.room_flags & RoomFlag.SOLITARY
        or victim.in_room.room_flags & RoomFlag.NO_RECALL
        or (victim.is_npc() and victim.act & ActFlag.AGGRESSIVE)
        or victim.level >= level + 3
        or (not victim.is_npc() and victim.level >= merc.LEVEL_IMMORTAL)
        or victim.fighting is not None
        or (victim.is_npc() and victim.imm_flags & ImmFlag.SUMMON)
        or (victim.is_npc() and cast("Npc", victim).pShop is not None)  # Npc: is_npc() on the line (see Living.is_npc)
        or (not victim.is_npc() and victim.act & PlrFlag.NOSUMMON)
        or (
            victim.is_npc() and handler_magic.saves_spell(level, victim, merc.DAM_OTHER)
        )
    ):
        ch.send("You failed.\n")
        return

    if hooks.refused(ch, "cast", victim):
        return
    handler_game.act("$n disappears suddenly.", victim, None, None, merc.TO_ROOM)
    victim.in_room.get(victim)
    cast("Room", ch.in_room).put(victim)  # Room: the ROOM_SAFE test above read ch.in_room, which raises AttributeError for None
    handler_game.act("$n arrives suddenly.", victim, None, None, merc.TO_ROOM)
    handler_game.act("$n has summoned you!", ch, None, victim, merc.TO_VICT)
    victim.do_look("auto")
