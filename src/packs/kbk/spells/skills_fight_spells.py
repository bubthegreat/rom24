"""KBK's spells of fight.c (part B of skills_fight): evil eye and power word
kill. A kill outright is KBK's raw_kill (commands/skills_fight_b.py has the
same small function; pack files cannot import each other)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, merc, state_checks
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.living import Living


def _raw_kill(ch: Living, victim: Living) -> None:
    """KBK fight.c raw_kill 4362: ``victim`` dies at once, with no experience
    given. KBK's raw_kill_new when the pack has it (lib/fight.py raw_kill);
    until then the engine's death: the death's hooks, then the corpse."""
    lib = api.pack_module("kbk/lib/fight.py")
    kbk_kill = getattr(lib, "raw_kill", None)
    if kbk_kill is not None:
        kbk_kill(ch, victim)
        return
    if fight.is_saved(victim, ch):
        return
    api.hooks.character_died(victim, ch)
    if victim.in_room is not None:
        fight.raw_kill(victim)


@api.spell(
    "evil eye",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=559,
    min_mana=150,
    beats=24,
    noun_damage="deathly gaze",
)
def spell_evil_eye(ctx: api.SpellCtx) -> None:
    """KBK fight.c spell_evil_eye 6389-6434. KBK counts the saves from 1, so
    its kill outright (no save at all) never comes: as KBK."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if victim is ch:
        ch.send("You can't do such a thing.\n")
        return
    handler_game.act("$n's eyes turn pitch-black and a surging darkness erupts at $N.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act(
        "Your eyes turn pitch-black and a stream of pure negative energy streams out at $N.", ch, None, victim, merc.TO_CHAR
    )
    victim.send("You feel a sudden intense agony burning into your skull.\n")
    if victim.affected_by & AffectFlag.BLIND:
        dam = game_utils.dice(level, 8)
        if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
            dam = game_utils.c_div(dam, 2)
        fight_lib.damage(ch, victim, dam, ctx.sn, merc.DAM_NEGATIVE, True)
        return
    saves = 1
    for _modify in range(4):
        if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
            saves += 1
    if saves == 0:
        handler_game.act("$n's surging darkness devestates $N's skull, killing $M instantly!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("Your darkness slays $N!", ch, None, victim, merc.TO_CHAR)
        victim.send("With a violent burning sensation your mind vaporises.\n")
        _raw_kill(ch, victim)
        return
    dam = game_utils.c_div(game_utils.dice(level, 16), saves + 1)
    fight_lib.damage(ch, victim, dam, ctx.sn, merc.DAM_NEGATIVE, True)


@api.spell(
    "power word kill",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=557,
    min_mana=150,
    beats=24,
    noun_damage="word of power",
)
def spell_power_word_kill(ctx: api.SpellCtx) -> None:
    """KBK fight.c spell_power_word_kill 6436-6470: five saves at a level
    less; none, and the victim's heart bursts. An immortal's word on a lower
    one is never saved."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    saves = 0
    handler_game.act("$n points a finger at $N and utters the word, 'Die'.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n points a finger at you and utters the word, 'Die'.", ch, None, victim, merc.TO_VICT)
    ch.send("You intone a word of unholy power.\n")
    for _modify in range(5):
        if handler_magic.saves_spell(level - 1, victim, merc.DAM_NEGATIVE):
            saves += 1
    if state_checks.IS_IMMORTAL(ch) and victim.level < ch.level:
        saves = 0
    if saves == 0:
        handler_game.act("$N shudders in shock as $S heart explodes!", ch, None, victim, merc.TO_NOTVICT)
        victim.send("You feel your heart rupture in a violent explosion of pain!\n")
        handler_game.act("Your word of power vaporises $N's heart, killing $M instantly!", ch, None, victim, merc.TO_CHAR)
        _raw_kill(ch, victim)
        return
    dam = game_utils.c_div(game_utils.dice(level, 14), saves)
    fight_lib.damage(ch, victim, dam, ctx.sn, merc.DAM_NEGATIVE, True)
