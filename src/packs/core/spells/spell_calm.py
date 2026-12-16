from __future__ import annotations

from typing import TYPE_CHECKING, cast

# RT calm spell stops all fighting in the room */
from rom24 import api, const, fight, game_utils, handler_game, hooks, instance, merc
from rom24.flags import ActFlag, AffectFlag, ImmFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room


@api.spell(
    "calm",
    skill_level={"mage": 48, "cleric": 16, "thief": 50, "warrior": 20},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(509),
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="You have lost your peace of mind.",
    msg_obj="",
)
def spell_calm(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_calm: end the fights in the room and give everyone there a calm. A big fight is
    harder to stop. Hitroll and damroll fall by 5 (2 on mobs) for level / 4 hours. Skips undead and
    magic-proof mobs.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    # get sum of all mobile levels in the room */
    count = 0
    mlevel = 0
    high_level = 0
    for vch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_calm (magic.c 960) reads the NULL in_room's people
        vch = instance.characters[vch_id]
        # Stock only sums count/mlevel/high_level over characters who are
        # actually fighting (magic.c spell_calm: the whole body is inside
        # `if (vch->position == POS_FIGHTING)`), not every room occupant.
        if vch.position == merc.POS_FIGHTING:
            count = count + 1
            if vch.is_npc():
                mlevel += vch.level
            else:
                mlevel += game_utils.c_div(vch.level, 2)
            high_level = max(high_level, vch.level)

    # compute chance of stopping combat */
    chance = 4 * level - high_level + 2 * count

    if ch.is_immortal():  # always works */
        mlevel = 0

    # Stock number_range(0, chance) returns 0 outright when chance <= 0
    # (its "to - from + 1 <= 1" guard), instead of raising like
    # random.randint(0, chance) would for a negative chance (a weak caster
    # facing a much higher-level fight drives chance negative).
    roll = game_utils.number_range(0, chance)
    if roll >= mlevel:  # hard to stop large fights */
        for vch_id in cast("Room", ch.in_room).people:  # Room: the first walk above read ch.in_room.people, which raises AttributeError for None
            vch = instance.characters[vch_id]
            if vch != ch and hooks.refusal(ch, "cast", vch):
                continue
            if vch.is_npc() and (
                vch.imm_flags & ImmFlag.MAGIC or vch.act & ActFlag.UNDEAD
            ):
                return

            if (
                vch.is_affected(AffectFlag.CALM)
                or vch.is_affected(AffectFlag.BERSERK)
                or vch.is_affected("frenzy")
            ):
                return

            vch.send("A wave of calm passes over you.\n")

            if vch.fighting or vch.position == merc.POS_FIGHTING:
                fight.stop_fighting(vch, False)
            af = handler_game.AFFECT_DATA()
            af.where = merc.TO_AFFECTS
            af.type = sn
            af.level = level
            af.duration = game_utils.c_div(level, 4)
            af.location = merc.APPLY_HITROLL
            if not vch.is_npc():
                af.modifier = -5
            else:
                af.modifier = -2
            af.bitvector = AffectFlag.CALM
            ctx.put_affect(vch, af)

            af.location = merc.APPLY_DAMROLL
            ctx.put_affect(vch, af)
