"""The spells of KBK's special.c: flame scorch (the hydra's), unholy fire (the
fallen angel's and Bane's) and acid spit (the troll's and the spitting
snake's). KBK gives them to no class below 53 (const.c)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living

MOB_VNUM_BONES = 13725  # KBK merc.h 880: the heap of bones that a blast shatters


@api.spell(
    "flame scorch",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=912,
    min_mana=50,
    beats=12,
    noun_damage="searing blue-green flame",
    msg_off="",
    msg_obj="",
)
def spell_flame_scorch(ctx: api.SpellCtx) -> None:
    """KBK special.c 2742-2775: blue-green fire on all in the room but the
    caster, of the caster's level (not the spell's). Each saves twice: half,
    then 50 less."""
    state = api.pack_module("kbk/lib/state.py")
    h = api.pack_module("kbk/lib/specials_helpers.py")
    kfight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    handler_game.act("$n strafes the room in a crossfire of searing blue-green fire!", ch, None, None, merc.TO_ROOM)
    dam = game_utils.dice(ch.level, 12)
    for vch in state.people(ch.in_room):
        if not h.present(vch) or fight.is_safe(vch, ch) or vch is ch:
            continue
        if state.mob_vnum(vch) == MOB_VNUM_BONES:
            handler_game.act("$n explodes into bits of shattered bone!", vch, None, None, merc.TO_ROOM)
            vch.extract(True)
            continue
        tmp_dam = game_utils.c_div(dam, 2) if handler_magic.saves_spell(level, vch, merc.DAM_ENERGY) else dam
        if handler_magic.saves_spell(level + 5, vch, merc.DAM_ENERGY):
            tmp_dam -= 50
        kfight.damage(ch, vch, tmp_dam, ctx.sn, merc.DAM_ENERGY, True)


@api.spell(
    "unholy fire",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=700,
    min_mana=50,
    beats=12,
    noun_damage="unholy fire",
    msg_off="",
    msg_obj="",
)
def spell_unholy_fire(ctx: api.SpellCtx) -> None:
    """KBK special.c 1407-1428: black flames on all in the room but the
    caster, its group, those of its own cabal (and so, while no one is in a
    cabal, everyone) and an immortal it does not fight. KBK rolls each one's
    save and halves a number it never uses: all take the whole."""
    state = api.pack_module("kbk/lib/state.py")
    h = api.pack_module("kbk/lib/specials_helpers.py")
    kfight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    handler_game.act("Black flames erupt from the ground to engulf the room!", ch, None, None, merc.TO_ROOM)
    ch.send("Black flames erupt from the ground to engulf the room!\n")
    dam = game_utils.dice(level, 6)
    for vch in state.people(ch.in_room):
        if not h.present(vch):
            continue
        if (
            vch is ch
            or vch.is_same_group(ch)
            or h.same_cabal(vch, ch)
            or (vch.is_immortal() and ch.fighting is not vch)
        ):
            continue
        handler_magic.saves_spell(level, vch, merc.DAM_NEGATIVE)
        kfight.damage(ch, vch, dam, ctx.sn, merc.DAM_NEGATIVE, True)


@api.spell(
    "acid spit",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=701,
    min_mana=15,
    beats=12,
    noun_damage="acidic spittle",
    msg_off="The acid in your eyes washes out.",
    msg_obj="",
)
def spell_acid_spit(ctx: api.SpellCtx) -> None:
    """KBK special.c 1491-1523: a spray of acid; one who does not save takes
    4d5 and, if not blind yet, is blinded for an hour (-2 hitroll, a
    malady)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    kfight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    handler_game.act("$n spits out a spray of burning acid!", ch, None, None, merc.TO_ROOM)
    ch.send("You spit forth a spray of acid!\n")
    if handler_magic.saves_spell(level, victim, merc.DAM_ACID):
        kfight.damage(ch, victim, 0, ctx.sn, merc.DAM_ACID, True)
        return
    kfight.damage(ch, victim, game_utils.dice(4, 5), ctx.sn, merc.DAM_ACID, True)
    if not victim.is_affected(AffectFlag.BLIND):
        victim.affect_add(
            handler.init_affect(
                ctx.sn,
                0,
                1,
                location=merc.APPLY_HITROLL,
                modifier=-2,
                bitvector=AffectFlag.BLIND,
                aftype=state.AFT_MALADY,
            )
        )
        victim.send("You are blinded by the searing acid!\n")
        handler_game.act("$n appears blinded by the acid.", victim, None, None, merc.TO_ROOM)
