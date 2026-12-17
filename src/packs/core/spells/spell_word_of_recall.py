from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, hooks, merc
from rom24.flags import AffectFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living


@api.spell(
    "word of recall",
    skill_level={"mage": 32, "cleric": 28, "thief": 40, "warrior": 30},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_RESTING,
    slot=const.SLOT(42),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="!Word of Recall!",
    msg_obj="",
)
def spell_word_of_recall(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_word_of_recall: send a player to the recall room and end its fight.
    Fails in a no-recall room or when cursed. Halves the caster's moves. Mobs are not moved."""
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    # RT recall spell is back */
    if victim.is_npc():
        return

    location = ctx.room_at(hooks.recall_room(victim))
    if not location:
        victim.send("You are completely lost.\n")
        return

    if victim.in_room.room_flags & RoomFlag.NO_RECALL or victim.is_affected(AffectFlag.CURSE):  # ty: ignore[missing-union-attribute] a target in no room raises AttributeError here, as before: stock spell_word_of_recall (magic.c 4445) reads the NULL in_room's room_flags
        victim.send("Spell failed.\n")
        return

    if victim.fighting:
        fight.stop_fighting(victim, True)

    ch.move = game_utils.c_div(ch.move, 2)
    handler_game.act("$n disappears.", victim, None, None, merc.TO_ROOM)
    cast("Room", victim.in_room).get(
        victim
    )  # Room: the ROOM_NO_RECALL test above read victim.in_room, which raises AttributeError for None
    location.put(victim)
    handler_game.act("$n appears in the room.", victim, None, None, merc.TO_ROOM)
    victim.do_look("auto")
