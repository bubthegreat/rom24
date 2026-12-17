from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, merc

if TYPE_CHECKING:
    from rom24.handler_item import Items


def _stock_sn(spell: int | str) -> int:
    """The stock sn (skill_table index) of a wand's or staff's spell.

    Stock value[3] holds the sn (db2.c load_objects: skill_lookup, -1 when
    unknown). The port holds the spell's name. skill_table is in stock
    order (const.sort_skill_table), so a name's index is its stock sn.
    """
    if isinstance(spell, int):
        return spell
    try:
        return list(const.skill_table).index(spell)
    except ValueError:
        return -1


@api.spell(
    "recharge",
    skill_level={"mage": 9, "cleric": 53, "thief": 53, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(517),
    min_mana=60,
    beats=24,
    noun_damage="",
    msg_off="!Recharge!",
    msg_obj="",
)
def spell_recharge(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_recharge: try to refill a wand or staff once. It can refill, partly refill, do
    nothing and lose a max charge, or explode. It fails at once for a spell above 3/2 of your level.
    """
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    obj = cast("Items", victim)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.item_type != merc.ITEM_WAND and obj.item_type != merc.ITEM_STAFF:
        ch.send("That item does not carry charges.\n")
        return

    # Stock magic.c spell_recharge (3984, 3998) compares and subtracts
    # value[3], the spell's sn. Kept on purpose: Global Constraints,
    # "Stock quirks kept as stock" (ruled 2026-10-13, Task 13).
    spell_sn = _stock_sn(obj.value[3])
    if spell_sn >= game_utils.c_div(3 * level, 2):
        ch.send("Your skills are not great enough for that.\n")
        return
    if obj.value[1] == 0:
        ch.send("That item has already been recharged once.\n")
        return

    chance = 40 + 2 * level

    chance -= spell_sn  # harder to do high-level spells */
    chance -= (cast("int", obj.value[1]) - cast("int", obj.value[2])) * (
        cast("int", obj.value[1]) - cast("int", obj.value[2])
    )  # a wand or staff (item type tested above): value[1] is its maximum charges, value[2] its charges, numbers

    chance = max(game_utils.c_div(level, 2), chance)

    percent = game_utils.number_percent()

    if percent < game_utils.c_div(chance, 2):
        handler_game.act("$p glows softly.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows softly.", ch, obj, None, merc.TO_ROOM)
        obj.value[2] = max(obj.value[1], obj.value[2])
        obj.value[1] = 0
        return
    elif percent <= chance:
        handler_game.act("$p glows softly.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows softly.", ch, obj, None, merc.TO_CHAR)

        chargemax = cast("int", obj.value[1]) - cast(
            "int", obj.value[2]
        )  # a wand or staff (item type tested above): value[1] is its maximum charges, value[2] its charges, numbers
        chargeback = 0
        if chargemax > 0:
            chargeback = max(1, game_utils.c_div(chargemax * percent, 100))
        obj.value[2] += chargeback  # ty: ignore[unsupported-operator] a wand or staff (item type tested above): value[2] is its charges, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
        obj.value[1] = 0
        return
    elif percent <= min(95, game_utils.c_div(3 * chance, 2)):
        ch.send("Nothing seems to happen.\n")
        if (
            cast("int", obj.value[1]) > 1
        ):  # a wand or staff (item type tested above): value[1] is its maximum charges, a number
            obj.value[1] -= 1  # ty: ignore[unsupported-operator] a wand or staff (item type tested above): value[1] is its maximum charges, a number; an augmented assignment cannot take a cast; a name raises TypeError, as before
        return
    else:  # whoops!  */
        handler_game.act("$p glows brightly and explodes!", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows brightly and explodes!", ch, obj, None, merc.TO_ROOM)
        obj.extract()
