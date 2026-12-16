from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_ch, handler_game, handler_magic, merc
from rom24.flags import AffectFlag, ImmFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.living import Living


@api.spell(
    "charm person",
    skill_level={"mage": 20, "cleric": 53, "thief": 25, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(7),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You feel more self-confident.",
    msg_obj="",
)
def spell_charm_person(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_charm_person: make the target your follower for about level / 4 hours. Not
    yourself, not a higher level, not in a law room, and a save or charm immunity stops it.
    """
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if fight.is_safe(ch, victim):
        return

    if victim == ch:
        ch.send("You like yourself even better!\n")
        return

    if (
        victim.is_affected(AffectFlag.CHARM)
        or ch.is_affected(AffectFlag.CHARM)
        or level < victim.level
        or victim.imm_flags & ImmFlag.CHARM
        or handler_magic.saves_spell(level, victim, merc.DAM_CHARM)
    ):
        return

    if victim.in_room.room_flags & RoomFlag.LAW:  # ty: ignore[missing-union-attribute] a victim in no room raises AttributeError here, as before: stock spell_charm_person (magic.c 1334) reads the NULL in_room's room_flags
        ch.send("The mayor does not allow charming in the city limits.\n")
        return

    if victim.master:
        handler_ch.stop_follower(victim)
    handler_ch.add_follower(victim, ch)
    victim.leader = ch.instance_id
    af = handler_game.AFFECT_DATA()
    af.where = merc.TO_AFFECTS
    af.type = sn
    af.level = level
    af.duration = game_utils.number_fuzzy(game_utils.c_div(level, 4))
    af.location = 0
    af.modifier = 0
    af.bitvector = AffectFlag.CHARM
    ctx.put_affect(victim, af)
    handler_game.act("Isn't $n just so nice?", ch, None, victim, merc.TO_VICT)
    if ch is not victim:
        handler_game.act(
            "$N looks at you with adoring eyes.", ch, None, victim, merc.TO_CHAR
        )
