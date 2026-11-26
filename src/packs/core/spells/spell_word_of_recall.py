from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api
from rom24 import const
from rom24 import fight
from rom24 import game_utils
from rom24 import handler_game
from rom24 import handler_room
from rom24 import merc
from rom24 import state_checks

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
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    target = ctx.target_type
    # RT recall spell is back */
    if victim.is_npc():
        return

    location = handler_room.get_room_by_vnum(merc.ROOM_VNUM_TEMPLE)
    if not location:
        victim.send("You are completely lost.\n")
        return

    if state_checks.IS_SET(
        victim.in_room.room_flags, merc.ROOM_NO_RECALL  # ty: ignore[missing-union-attribute] a target in no room raises AttributeError here, as before: stock spell_word_of_recall (magic.c 4445) reads the NULL in_room's room_flags
    ) or victim.is_affected(merc.AFF_CURSE):
        victim.send("Spell failed.\n")
        return

    if victim.fighting:
        fight.stop_fighting(victim, True)

    ch.move = game_utils.c_div(ch.move, 2)
    handler_game.act("$n disappears.", victim, None, None, merc.TO_ROOM)
    cast("Room", victim.in_room).get(victim)  # Room: the ROOM_NO_RECALL test above read victim.in_room, which raises AttributeError for None
    location.put(victim)
    handler_game.act("$n appears in the room.", victim, None, None, merc.TO_ROOM)
    victim.do_look("auto")
