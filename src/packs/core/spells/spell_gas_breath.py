from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api
from rom24 import const
from rom24 import effects
from rom24 import fight
from rom24 import game_utils
from rom24 import handler_game
from rom24 import handler_magic
from rom24 import merc
from rom24 import instance

if TYPE_CHECKING:
    from rom24.handler_room import Room


@api.spell(
    "gas breath",
    skill_level={"mage": 39, "cleric": 43, "thief": 47, "warrior": 50},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(203),
    min_mana=175,
    beats=24,
    noun_damage="blast of gas",
    msg_off="!Gas Breath!",
    msg_obj="",
)
def spell_gas_breath(ctx: api.SpellCtx) -> None:
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    handler_game.act(
        "$n breathes out a cloud of poisonous gas!", ch, None, None, merc.TO_ROOM
    )
    handler_game.act(
        "You breath out a cloud of poisonous gas.", ch, None, None, merc.TO_CHAR
    )

    hpch = max(16, ch.hit)
    # Stock number_range(hpch/15+1, 8): once hpch >= 120 the low bound (9+)
    # exceeds the fixed upper bound of 8, which random.randint would raise
    # on; number_range returns the low bound outright instead.
    hp_dam = game_utils.number_range(game_utils.c_div(hpch, 15) + 1, 8)
    dice_dam = game_utils.dice(level, 12)

    dam = max(hp_dam + game_utils.c_div(dice_dam, 10), dice_dam + game_utils.c_div(hp_dam, 10))
    effects.poison_effect(ch.in_room, level, dam, merc.TARGET_ROOM)  # ty: ignore[invalid-argument-type] a caster in no room: poison_effect raises AttributeError on the None room, as before: stock spell_gas_breath (magic.c 4622) passes the NULL in_room to poison_effect, which reads it

    for vch_id in cast("Room", ch.in_room).people:  # Room: poison_effect above read ch.in_room's items, which raises AttributeError for None

        vch = instance.characters.get(vch_id)
        if vch is None:  # extracted by an earlier hit in this loop
            continue
        if fight.is_safe_spell(ch, vch, True) or (
            ch.is_npc() and vch.is_npc() and (ch.fighting == vch or vch.fighting == ch)
        ):
            continue

        breathed = ctx.roll_damage(vch, level, lambda: dam)  # one roll for all; a pack may change each
        if handler_magic.saves_spell(level, vch, merc.DAM_POISON):
            effects.poison_effect(vch, game_utils.c_div(level, 2), game_utils.c_div(breathed, 4), merc.TARGET_CHAR)
            fight.damage(ch, vch, game_utils.c_div(breathed, 2), sn, merc.DAM_POISON, True)
        else:
            effects.poison_effect(vch, level, breathed, merc.TARGET_CHAR)
            fight.damage(ch, vch, breathed, sn, merc.DAM_POISON, True)
