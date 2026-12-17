from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, const, fight, game_utils, handler_game, handler_magic, instance, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_room import Room


@api.spell(
    "call lightning",
    skill_level={"mage": 26, "cleric": 18, "thief": 31, "warrior": 22},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=const.SLOT(6),
    min_mana=15,
    beats=12,
    noun_damage="lightning bolt",
    msg_off="!Call Lightning!",
    msg_obj="",
)
def spell_call_lightning(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_call_lightning: outdoors in rainy weather only. Hits every enemy in the room
    for level/2 d8 lightning damage (a save halves it). Awake outdoor characters in the area see the flashes."""
    sn = ctx.sn
    level = ctx.level
    ch = ctx.ch
    if not state_checks.IS_OUTSIDE(ch):
        ch.send("You must be out of doors.\n")
        return

    if handler_game.weather_info.sky < merc.SKY_RAINING:
        ch.send("You need bad weather.\n")
        return

    dam = game_utils.dice(game_utils.c_div(level, 2), 8)

    ch.send("Mota's lightning strikes your foes!\n")
    handler_game.act("$n calls Mota's lightning to strike $s foes!", ch, None, None, merc.TO_ROOM)

    # Stock walks char_list (newest first) and saves vch_next before
    # damage(), so a kill does not break the walk: walk a copy of the ids
    # and skip anyone already extracted.
    for vch_id in fight._char_list_ids():
        vch = instance.characters.get(vch_id)
        if vch is None:
            continue
        if vch.in_room is None:
            continue
        if vch.in_room == ch.in_room:
            if vch is not ch and (not vch.is_npc() if ch.is_npc() else vch.is_npc()):
                struck = ctx.roll_damage(vch, level, lambda: dam)  # one roll for all; a pack may change each
                fight.damage(
                    ch,
                    vch,
                    game_utils.c_div(struck, 2)
                    if handler_magic.saves_spell(level, vch, merc.DAM_LIGHTNING)
                    else struck,
                    sn,
                    merc.DAM_LIGHTNING,
                    True,
                )
            continue

        if (
            vch.in_room.area
            == cast(
                "Room", ch.in_room
            ).area  # Room: IS_OUTSIDE(ch) above read ch.in_room, which raises AttributeError for None
            and state_checks.IS_OUTSIDE(vch)
            and vch.is_awake()
        ):
            vch.send("Lightning flashes in the sky.\n")
