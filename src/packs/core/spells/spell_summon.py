from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api
from rom24 import const
from rom24 import handler_game
from rom24 import handler_magic
from rom24 import merc
from rom24 import state_checks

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
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    victim = ch.get_char_world(handler_magic.target_name)
    if (
        not victim
        or victim == ch
        or victim.in_room == None
        or state_checks.IS_SET(ch.in_room.room_flags, merc.ROOM_SAFE)  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_summon (magic.c 4321) reads the NULL in_room's room_flags
        or state_checks.IS_SET(victim.in_room.room_flags, merc.ROOM_SAFE)
        or state_checks.IS_SET(victim.in_room.room_flags, merc.ROOM_PRIVATE)
        or state_checks.IS_SET(victim.in_room.room_flags, merc.ROOM_SOLITARY)
        or state_checks.IS_SET(victim.in_room.room_flags, merc.ROOM_NO_RECALL)
        or (victim.is_npc() and victim.act.is_set(merc.ACT_AGGRESSIVE))
        or victim.level >= level + 3
        or (not victim.is_npc() and victim.level >= merc.LEVEL_IMMORTAL)
        or victim.fighting is not None
        or (victim.is_npc() and victim.imm_flags.is_set(merc.IMM_SUMMON))
        or (victim.is_npc() and cast("Npc", victim).pShop is not None)  # Npc: is_npc() on the line (see Living.is_npc)
        or (not victim.is_npc() and victim.act.is_set(merc.PLR_NOSUMMON))
        or (
            victim.is_npc() and handler_magic.saves_spell(level, victim, merc.DAM_OTHER)
        )
    ):
        ch.send("You failed.\n")
        return

    handler_game.act("$n disappears suddenly.", victim, None, None, merc.TO_ROOM)
    victim.in_room.get(victim)
    cast("Room", ch.in_room).put(victim)  # Room: the ROOM_SAFE test above read ch.in_room, which raises AttributeError for None
    handler_game.act("$n arrives suddenly.", victim, None, None, merc.TO_ROOM)
    handler_game.act("$n has summoned you!", ch, None, victim, merc.TO_VICT)
    victim.do_look("auto")
