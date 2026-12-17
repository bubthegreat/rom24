from __future__ import annotations

from rom24 import api, const, fight, game_utils, handler_game, instance, merc
from rom24.flags import AffectFlag


@api.spell(
    "earthquake",
    skill_level={"mage": 53, "cleric": 10, "thief": 53, "warrior": 14},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(23),
    min_mana=15,
    beats=12,
    noun_damage="earthquake",
    msg_off="!Earthquake!",
    msg_obj="",
)
def spell_earthquake(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_earthquake: level + 2d8 bash damage to every non-safe character in the room.
    Flying characters take 0. People elsewhere in the area feel it."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    ch.send("The earth trembles beneath your feet!\n")
    handler_game.act("$n makes the earth tremble and shiver.", ch, None, None, merc.TO_ROOM)

    # Stock walks char_list, newest first (fight._char_list_ids). A kill
    # below can extract characters (a dead owner's pet), so walk a copy of
    # the ids and skip anyone an earlier iteration already removed.
    for vch_id in fight._char_list_ids():
        vch = instance.characters.get(vch_id)
        if vch is None:
            continue
        if not vch.in_room:
            continue
        if vch.in_room == ch.in_room:
            if vch != ch and not fight.is_safe_spell(ch, vch, True):
                if vch.affected_by & AffectFlag.FLYING:
                    fight.damage(ch, vch, 0, sn, merc.DAM_BASH, True)
                else:
                    fight.damage(
                        ch,
                        vch,
                        ctx.roll_damage(vch, level, lambda: level + game_utils.dice(2, 8)),
                        sn,
                        merc.DAM_BASH,
                        True,
                    )
            continue

        if vch.in_room.area == ch.in_room.area:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_earthquake (magic.c 2211) reads the NULL in_room's area
            vch.send("The earth trembles and shivers.\n")
