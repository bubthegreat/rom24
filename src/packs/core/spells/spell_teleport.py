from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, handler_magic, handler_room, merc
from rom24.flags import ImmFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "teleport",
    skill_level={"mage": 13, "cleric": 22, "thief": 25, "warrior": 36},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(2),
    min_mana=35,
    beats=12,
    noun_damage="",
    msg_off="!Teleport!",
    msg_obj="",
)
def spell_teleport(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_teleport: send the target to a random room. Fails in no-recall rooms, on a
    fighting target (for players), or when another target saves.
    """
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if (
        victim.in_room is None
        or victim.in_room.room_flags & RoomFlag.NO_RECALL
        or (victim != ch and victim.imm_flags & ImmFlag.SUMMON)
        or (not ch.is_npc() and victim.fighting is not None)
        or (
            victim != ch
            and (handler_magic.saves_spell(level - 5, victim, merc.DAM_OTHER))
        )
    ):
        ch.send("You failed.\n")
        return

    random_room = handler_room.get_random_room(victim)

    if victim != ch:
        victim.send("You have been teleported!\n")

    handler_game.act("$n vanishes!", victim, None, None, merc.TO_ROOM)
    victim.in_room.get(victim)
    random_room.put(victim)
    handler_game.act(
        "$n slowly fades into existence.", victim, None, None, merc.TO_ROOM
    )
    victim.do_look("auto")
