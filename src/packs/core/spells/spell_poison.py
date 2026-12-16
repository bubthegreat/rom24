from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, game_utils, handler_game, handler_magic, merc
from rom24.flags import AffectFlag, ExtraFlag, WeaponFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living


@api.spell(
    "poison",
    skill_level={"mage": 17, "cleric": 12, "thief": 15, "warrior": 21},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_OBJ_CHAR_OFF,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(33),
    min_mana=10,
    beats=12,
    noun_damage="poison",
    msg_off="You feel less sick.",
    msg_obj="The poison on $p dries up.",
)
def spell_poison(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_poison: poison food or a drink container, or coat an edged weapon.
    On a character (save negates), take 2 strength and add poison for level ticks."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = ctx.target
    target = ctx.target_type
    if target == merc.TARGET_ITEM:
        obj = cast("Items", victim)  # Items: target is TARGET_ITEM, so the target is an object (see SpellCtx.target)

        if obj.item_type == merc.ITEM_FOOD or obj.item_type == merc.ITEM_DRINK_CON:
            if obj.extra_flags & ExtraFlag.BLESS or obj.extra_flags & ExtraFlag.BURN_PROOF:
                handler_game.act(
                    "Your spell fails to corrupt $p.", ch, obj, None, merc.TO_CHAR
                )
                return
            obj.value[3] = 1
            handler_game.act(
                "$p is infused with poisonous vapors.", ch, obj, None, merc.TO_ALL
            )
            return
        if obj.item_type == merc.ITEM_WEAPON:
            # Stock magic.c spell_poison (3810-3826) tests IS_WEAPON_STAT, the
            # value[4] bits that affect_to_obj keeps current. The port keeps
            # the live weapon flags in obj.flags (Items.affect_add sets them,
            # and value[4] too since Task 14); obj.flags is the copy read.
            if (
                obj.weapon_flags & WeaponFlag.FLAMING
                or obj.weapon_flags & WeaponFlag.FROST
                or obj.weapon_flags & WeaponFlag.VAMPIRIC
                or obj.weapon_flags & WeaponFlag.SHARP
                or obj.weapon_flags & WeaponFlag.VORPAL
                or obj.weapon_flags & WeaponFlag.SHOCKING
                or obj.extra_flags & ExtraFlag.BLESS
                or obj.extra_flags & ExtraFlag.BURN_PROOF
            ):
                handler_game.act(
                    "You can't seem to envenom $p.", ch, obj, None, merc.TO_CHAR
                )
                return
            if obj.weapon_flags & WeaponFlag.POISON:
                handler_game.act(
                    "$p is already envenomed.", ch, obj, None, merc.TO_CHAR
                )
                return
            af = handler_game.AFFECT_DATA()
            af.where = merc.TO_WEAPON
            af.type = sn
            af.level = game_utils.c_div(level, 2)
            af.duration = game_utils.c_div(level, 8)
            af.location = 0
            af.modifier = 0
            af.bitvector = WeaponFlag.POISON
            ctx.put_affect(obj, af)
            handler_game.act(
                "$p is coated with deadly venom.", ch, obj, None, merc.TO_ALL
            )
            return
        handler_game.act("You can't poison $p.", ch, obj, None, merc.TO_CHAR)
        return

    if cast("Living", victim).race.shrugs_off(cast("Living", victim), sn):  # Living: the TARGET_ITEM branch above returned
        return
    if handler_magic.saves_spell(level, cast("Living", victim), merc.DAM_POISON):  # Living: the TARGET_ITEM branch above returned, so the target is a character (see SpellCtx.target)
        handler_game.act(
            "$n turns slightly green, but it passes.", cast("Living", victim), None, None, merc.TO_ROOM  # Living: as above
        )
        cast("Living", victim).send("You feel momentarily ill, but it passes.\n")  # Living: as above
        return

    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = level
    af.location = merc.APPLY_STR
    af.modifier = -2
    af.bitvector = AffectFlag.POISON
    ctx.put_affect(cast("Living", victim), af, join=True)  # Living: as above
    cast("Living", victim).send("You feel very sick.\n")  # Living: as above
    handler_game.act("$n looks very ill.", cast("Living", victim), None, None, merc.TO_ROOM)  # Living: as above
