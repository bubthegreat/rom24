from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, effects, fight, game_utils, handler_game, handler_magic, instance, merc

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living


@api.spell(
    "frost breath",
    skill_level={"mage": 34, "cleric": 36, "thief": 38, "warrior": 40},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(202),
    min_mana=125,
    beats=24,
    noun_damage="blast of frost",
    msg_off="!Frost Breath!",
    msg_obj="",
)
def spell_frost_breath(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_frost_breath: a cone of cold. Hits the target and everyone in the room who is not
    an ally of the caster. A save cuts the damage. It can freeze potions in the room."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    handler_game.act("$n breathes out a freezing cone of frost!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act(
        "$n breathes a freezing cone of frost over you!",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    handler_game.act("You breath out a cone of frost.", ch, None, None, merc.TO_CHAR)

    hpch = max(12, ch.hit)

    def breath() -> int:
        hp_dam = game_utils.number_range(game_utils.c_div(hpch, 11) + 1, game_utils.c_div(hpch, 6))
        dice_dam = game_utils.dice(level, 16)
        return max(hp_dam + game_utils.c_div(dice_dam, 10), dice_dam + game_utils.c_div(hp_dam, 10))

    dam = ctx.roll_damage(victim, level, breath)
    effects.cold_effect(victim.in_room, level, game_utils.c_div(dam, 2), merc.TARGET_ROOM)  # ty: ignore[invalid-argument-type] a victim in no room: cold_effect raises AttributeError on the None room, as before: stock spell_frost_breath (magic.c 4567) passes the NULL in_room to cold_effect, which reads it

    for vch_id in cast("Room", victim.in_room).people[
        :
    ]:  # Room: cold_effect above read victim.in_room's items, which raises AttributeError for None
        vch = instance.characters.get(vch_id)
        if vch is None:  # extracted by an earlier hit in this loop
            continue
        if fight.is_safe_spell(ch, vch, True) or (
            vch.is_npc() and ch.is_npc() and (ch.fighting != vch or vch.fighting != ch)
        ):
            continue

        if vch == victim:  # full damage */
            if handler_magic.saves_spell(level, vch, merc.DAM_COLD):
                effects.cold_effect(vch, game_utils.c_div(level, 2), game_utils.c_div(dam, 4), merc.TARGET_CHAR)
                fight.damage(ch, vch, game_utils.c_div(dam, 2), sn, merc.DAM_COLD, True)
            else:
                effects.cold_effect(vch, level, dam, merc.TARGET_CHAR)
                fight.damage(ch, vch, dam, sn, merc.DAM_COLD, True)
        else:
            if handler_magic.saves_spell(level - 2, vch, merc.DAM_COLD):
                effects.cold_effect(vch, game_utils.c_div(level, 4), game_utils.c_div(dam, 8), merc.TARGET_CHAR)
                fight.damage(ch, vch, game_utils.c_div(dam, 4), sn, merc.DAM_COLD, True)
            else:
                effects.cold_effect(vch, game_utils.c_div(level, 2), game_utils.c_div(dam, 4), merc.TARGET_CHAR)
                fight.damage(ch, vch, game_utils.c_div(dam, 2), sn, merc.DAM_COLD, True)
