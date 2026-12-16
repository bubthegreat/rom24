from __future__ import annotations

from rom24 import api, const, game_utils, handler_magic, instance, merc, state_checks


@api.spell(
    "ventriloquate",
    skill_level={"mage": 1, "cleric": 53, "thief": 2, "warrior": 53},
    rating={"mage": 1, "cleric": 1, "thief": 2, "warrior": 2},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=const.SLOT(41),
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="!Ventriloquate!",
    msg_obj="",
)
def spell_ventriloquate(ctx: api.SpellCtx) -> None:
    """Stock magic.c spell_ventriloquate: make the room hear a named person say the text.
    Those who save are told that someone made the person say it."""
    level = ctx.level
    ch = ctx.ch
    # Stock reads the extern target_name global (the whole remainder do_cast
    # left behind), not vo/target -- ventriloquate is TAR_IGNORE, so ctx has
    # no real victim/target to offer.
    target_name, speaker = game_utils.read_word(handler_magic.target_name)
    # With no argument, stock prints "Someone makes  say ''." (magic.c
    # 4389-4399). Kept on purpose: Global Constraints, "Stock quirks kept
    # as stock" (ruled 2026-10-13, Task 13).
    buf1 = "%s says '%s'.\n" % (speaker, target_name)
    buf2 = "Someone makes %s say '%s'.\n" % (speaker, target_name)
    buf1 = buf1[:1].upper() + buf1[1:]  # stock: buf1[0] = UPPER(buf1[0])

    for vch_id in ch.in_room.people:  # ty: ignore[missing-union-attribute] a caster in no room raises AttributeError here, as before: stock spell_ventriloquate (magic.c 4395) reads the NULL in_room's people
        vch = instance.characters[vch_id]
        if not game_utils.is_exact_name(speaker, vch.name) and state_checks.IS_AWAKE(vch):
            vch.send(
                buf2 if handler_magic.saves_spell(level, vch, merc.DAM_OTHER) else buf1
            )
