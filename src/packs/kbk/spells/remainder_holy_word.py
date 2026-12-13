"""KBK commune.c's holy word (part remainder): it takes the place of
stock's, which KBK changed."""

from __future__ import annotations

from rom24 import api, game_utils, handler_game, instance, merc
from rom24 import fight as rom_fight


@api.spell(
    "holy word",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=506,
    min_mana=200,
    beats=24,
    noun_damage="divine wrath",
    msg_off="!Holy Word!",
    msg_obj="",
    override=True,
)
def spell_holy_word(ctx: api.SpellCtx) -> None:
    """KBK commune.c spell_holy_word 678-738 (const.c 2583). Stock's blesses
    and frenzies at the caster's level and strikes for level d6. KBK's: an
    evil caster utters a word of unholy power; one of the caster's side
    gets frenzy, bless and sanctuary at level 60; one of the other side is
    cursed and struck by wrath (dark wrath for one not good) at twice the
    level; a neutral caster curses at half the level and strikes for level
    d8. A neutral one blesses only itself. Nobody above LEVEL_HERO's
    invisibility is touched. The caster keeps nine tenths of its moves,
    mana and health (stock: no moves and half its health)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    more = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    good, evil = state.is_good(ch), state.is_evil(ch)
    wrath = "wrath" if good else "dark wrath"
    if evil:
        handler_game.act("$n utters a word of unholy power!", ch, None, None, merc.TO_ROOM)
        ch.send("You utter a word of unholy power.\n")
    else:
        handler_game.act("$n utters a word of divine power!", ch, None, None, merc.TO_ROOM)
        ch.send("You utter a word of divine power.\n")
    for number in list(ch.in_room.people) if ch.in_room is not None else []:
        vch = instance.characters.get(number)
        if vch is None or vch.in_room != ch.in_room:
            continue  # gone, or moved by an earlier strike
        if vch.invis_level > merc.LEVEL_HERO:
            continue
        vgood, vevil = state.is_good(vch), state.is_evil(vch)
        if (good and vgood) or (evil and vevil) or (more.is_neutral(ch) and more.is_neutral(vch) and ch is vch):
            vch.send("You feel more powerful.\n")
            magic.cast_spell("frenzy", 60, ch, vch)
            magic.cast_spell("bless", 60, ch, vch)
            magic.cast_spell("sanctuary", 60, ch, vch)
        elif (good and vevil) or (evil and vgood):
            if not rom_fight.is_safe_spell(ch, vch, True):
                magic.cast_spell("curse", level * 2, ch, vch)
                vch.send("You are struck down!\n")
                magic.cast_spell(wrath, level * 2, ch, vch)
        elif more.is_neutral(ch):
            if not rom_fight.is_safe_spell(ch, vch, True):
                magic.cast_spell("curse", game_utils.c_div(level, 2), ch, vch)
                vch.send("You are struck down!\n")
                dam = game_utils.dice(level, 8)
                fight.damage(ch, vch, dam, ctx.sn, merc.DAM_ENERGY, True)
    ch.send("You feel drained.\n")
    ch.move = int(ch.move * 0.9)
    ch.mana = int(ch.mana * 0.9)
    ch.hit = int(ch.hit * 0.9)
