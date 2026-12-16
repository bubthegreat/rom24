from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, handler_game, handler_magic, hooks, instance, merc
from rom24.flags import ImmFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room


@api.spell(
    "gate",
    skill_level={"mage": 27, "cleric": 17, "thief": 32, "warrior": 28},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(83),
    min_mana=80,
    beats=12,
    noun_damage="",
    msg_off="!Gate!",
    msg_obj="",
)
def spell_gate(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_gate: step through to a named character anywhere, and take your pet along if it
    is in the room. Fails on safe, private, solitary or no-recall rooms, on targets 3 or more levels
    above you, and on other clans or heroes.
    """
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    # RT ROM-style gate */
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
        or ch.in_room.room_flags & RoomFlag.NO_RECALL  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_gate (magic.c 2895) reads the NULL in_room's room_flags
        or victim.level >= level + 3
        or (victim.is_clan() and not ch.is_same_clan(victim))
        or (not victim.is_npc() and victim.level >= merc.LEVEL_HERO)
        or (victim.is_npc() and victim.imm_flags & ImmFlag.SUMMON)
        or (
            victim.is_npc() and handler_magic.saves_spell(level, victim, merc.DAM_OTHER)
        )
    ):
        ch.send("You failed.\n")
        return
    if hooks.refused(ch, "cast", victim):
        return

    if ch.pet and ch.in_room == instance.characters[ch.pet].in_room:
        gate_pet = True
    else:
        gate_pet = False

    handler_game.act(
        "$n steps through a gate and vanishes.", ch, None, None, merc.TO_ROOM
    )
    ch.send("You step through a gate and vanish.\n")
    cast("Room", ch.in_room).get(ch)  # Room: the ROOM_NO_RECALL test above read ch.in_room, which raises AttributeError for None
    victim.in_room.put(ch)

    handler_game.act("$n has arrived through a gate.", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")

    if gate_pet:
        pet = instance.characters[cast("int", ch.pet)]  # int: gate_pet is True only when ch.pet is set (the test above)
        handler_game.act(
            "$n steps through a gate and vanishes.", pet, None, None, merc.TO_ROOM
        )
        pet.send("You step through a gate and vanish.\n")
        cast("Room", pet.in_room).get(pet)  # Room: gate_pet holds, so the pet was in ch's room, which the ROOM_NO_RECALL test above read (it raises AttributeError for None)
        cast("Room", ch.in_room).put(pet)  # Room: victim.in_room.put(ch) above put ch in a room
        handler_game.act(
            "$n has arrived through a gate.", pet, None, None, merc.TO_ROOM
        )
        pet.do_look("auto")
