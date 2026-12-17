from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items


@api.spell(
    "create water",
    skill_level={"mage": 8, "cleric": 3, "thief": 12, "warrior": 11},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(13),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="!Create Water!",
    msg_obj="",
)
def spell_create_water(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_create_water: fill a drink container with water, up to level x 2 units (x 4 if
    it is raining). Not into a container that holds another liquid.
    """
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    obj = cast("Items", victim)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.item_type != merc.ITEM_DRINK_CON:
        ch.send("It is unable to hold water.\n")
        return

    # Stock: obj->value[2] != LIQ_WATER. The port keeps the liquid's name.
    if obj.value[2] != "water" and obj.value[1] != 0:
        ch.send("It contains some other liquid.\n")
        return

    water = min(
        level * (4 if handler_game.weather_info.sky >= merc.SKY_RAINING else 2),
        cast("int", obj.value[0])
        - cast(
            "int", obj.value[1]
        ),  # a drink container (item type tested above): value[0] is its capacity, value[1] its amount, numbers
    )

    if water > 0:
        obj.value[2] = "water"
        obj.value[1] += water  # ty: ignore[unsupported-operator] a drink container (item type tested above): value[1] is its amount, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
        # Stock: if (!is_name("water", obj->name)) append " water".
        if not game_utils.is_name("water", obj.name):
            obj.name = "%s water" % obj.name

        handler_game.act("$p is filled.", ch, obj, None, merc.TO_CHAR)
