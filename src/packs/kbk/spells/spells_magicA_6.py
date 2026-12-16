"""KBK magic.c spells, part spells_magicA (6 of 6)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, hooks, instance, merc
from rom24 import fight as rom_fight
from rom24.flags import AffectFlag, ExtraFlag
from rom24.handler_game import AFFECT_DATA

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.living import Living

AC_PER_ONE_PERCENT_DECREASE_DAMAGE = -75.0  # KBK merc.h 1244
# KBK merc.h 982: a damage type of KBK's own, which KBK's check_immune
# reckons as bash (hooks/spells_more_immune.py).
DAM_EARTH = 21
# KBK magic.c spell_dispel_magic 10562-10703: what it may unravel, in its
# order. skill_lookup's prefixes are written out: "chill" is chill touch,
# "invis" invisibility, "protection" protection evil.
_DISPELLED = (
    "armor", "bless", "blindness", "calm", "change sex", "chill touch", "curse", "detect evil", "detect good",
    "detect hidden", "detect invis", "detect magic", "faerie fire", "fly", "frenzy", "giant strength", "haste",
    "infravision", "invisibility", "protective shield", "mass invis", "pass door", "protection evil", "sanctuary",
    "shield", "sleep", "slow", "stone skin", "wraithform", "weaken", "righteousness", "water breathing",
    "shield of flames", "shield of lightning", "shield of bubbles", "shield of dust", "shield of frost",
    "shield of wind", "absorb", "enlarge", "reduce", "shield of wind", "ward of diminution",
)  # fmt: skip
# KBK's gsn_camouflage, gsn_invis, gsn_mass_invis, gsn_sneak, gsn_earthfade, gsn_duo.
_CONCEALMENTS = ("camouflage", "invisibility", "mass invis", "sneak", "earthfade", "duo dimension")


def _unhide(victim: Living) -> None:
    """KBK magic.c 3337-3346 (and 3393-3402): out of every way of hiding."""
    state = api.pack_module("kbk/lib/state.py")
    for name in _CONCEALMENTS:
        victim.affect_strip(name)
    victim.affected_by &= ~(
        AffectFlag.HIDE | AffectFlag.INVISIBLE | AffectFlag.SNEAK | state.flag(AffectFlag, "camouflage")
    )


def _all_affects(obj: Items) -> list[AFFECT_DATA]:
    """What an enchantment reckons with: the index's affects while the object
    is not enchanted, then the object's own (KBK magic.c 2828-2853)."""
    own = list(obj.affected)
    if obj.enchanted:
        return own
    return list(instance.item_templates[obj.vnum].affected) + own


def _disenchant(obj: Items) -> None:
    """KBK magic.c 2879-2898: an enchantment gone wrong takes every affect,
    and glow, hum, magic, invis, nodrop and noremove."""
    obj.enchanted = True
    obj.affected[:] = []
    obj.extra_flags &= ~(
        ExtraFlag.GLOW | ExtraFlag.HUM | ExtraFlag.MAGIC | ExtraFlag.INVIS | ExtraFlag.NO_DROP | ExtraFlag.NO_REMOVE
    )


def _own_affects(obj: Items) -> None:
    """KBK magic.c 2907-2927: the index's affects become the object's own."""
    if obj.enchanted:
        return
    obj.enchanted = True
    for paf in instance.item_templates[obj.vnum].affected:
        af_new = AFFECT_DATA()
        af_new.where = paf.where
        af_new.type = max(0, paf.type) if isinstance(paf.type, int) else paf.type
        af_new.level = paf.level
        af_new.duration = paf.duration
        af_new.location = paf.location
        af_new.modifier = paf.modifier
        af_new.bitvector = paf.bitvector
        obj.affected.insert(0, af_new)


def _hum_or_glow(obj: Items) -> None:
    """KBK magic.c 2945-2951: a quarter of the time a hum (in place of a
    glow), and a quarter of the time a glow."""
    if game_utils.number_percent() <= 25 and not obj.extra_flags & ExtraFlag.HUM:
        obj.extra_flags |= ExtraFlag.HUM
        obj.extra_flags &= ~ExtraFlag.GLOW
    if game_utils.number_percent() <= 25 and not obj.extra_flags & ExtraFlag.GLOW:
        obj.extra_flags |= ExtraFlag.GLOW


def _add(obj: Items, sn: str, level: int, location: int, added: int, found: bool, where: int) -> None:
    """KBK magic.c 2956-2986: the bonus goes on each affect of that location,
    or on a new, lasting one at the head of the list."""
    if found:
        for paf in obj.affected:
            if paf.location == location:
                paf.type = sn
                paf.modifier += added
                paf.level = max(paf.level, level)
        return
    paf = AFFECT_DATA(where=where, type=sn, level=level, duration=-1, location=location, modifier=added, bitvector=0)
    obj.affected.insert(0, paf)


@api.spell(
    "demonfire",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=505,
    min_mana=40,
    beats=12,
    noun_damage="torments",
    msg_off="!Demonfire!",
    msg_obj="",
    override=True,
)
def spell_demonfire(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2493-2513: plain damage, then KBK's curse at 3/4 of the
    level (KBK left out stock's alignment rules). The curse is not cast on one
    the blow killed and the game let go."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    dam = game_utils.dice(level, 7)
    if victim is not ch:
        handler_game.act("$n calls forth the demons of Hell upon $N!", ch, None, victim, merc.TO_ROOM)
        handler_game.act("$n has assailed you with the demons of Hell!", ch, None, victim, merc.TO_VICT)
        ch.send("You conjure forth the demons of hell!\n")
    if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_NEGATIVE, True)
    if victim.instance_id in instance.characters:
        magic.cast_spell("curse", game_utils.c_div(3 * level, 4), ch, victim)


@api.spell(
    "detect evil",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=18,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="The red in your vision disappears.",
    msg_obj="",
    override=True,
)
def spell_detect_evil(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2515-2543: its aftype is always AFT_COMMUNE."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.DETECT_EVIL):
        if victim is ch:
            ch.send("You can already sense evil.\n")
        else:
            handler_game.act("$N can already detect evil.", ch, None, victim, merc.TO_CHAR)
        return
    af = handler.init_affect(
        ctx.sn,
        ctx.level,
        ctx.level,
        bitvector=AffectFlag.DETECT_EVIL,
        aftype=state.AFT_COMMUNE,
        msg="allows you to distinguish evil hearts",
    )
    victim.affect_add(af)
    victim.send("Your eyes tingle.\n")
    if ch is not victim:
        ch.send("Ok.\n")


@api.spell(
    "detect good",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=513,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="The gold in your vision disappears.",
    msg_obj="",
    override=True,
)
def spell_detect_good(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2545-2573."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.DETECT_GOOD):
        if victim is ch:
            ch.send("You can already sense good.\n")
        else:
            handler_game.act("$N can already detect good.", ch, None, victim, merc.TO_CHAR)
        return
    af = handler.init_affect(
        ctx.sn,
        ctx.level,
        ctx.level,
        bitvector=AffectFlag.DETECT_GOOD,
        aftype=magic.spell_aftype(ch),
        msg="allows you to distinguish light-hearts",
    )
    victim.affect_add(af)
    victim.send("Your eyes tingle.\n")
    if ch is not victim:
        ch.send("Ok.\n")


@api.spell(
    "detect invis",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=19,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="You no longer see invisible objects.",
    msg_obj="",
    override=True,
)
def spell_detect_invis(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2615-2644."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.DETECT_INVIS):
        if victim is ch:
            ch.send("You can already see invisible.\n")
        else:
            handler_game.act("$N can already see invisible things.", ch, None, victim, merc.TO_CHAR)
        return
    af = handler.init_affect(
        ctx.sn,
        ctx.level,
        ctx.level,
        bitvector=AffectFlag.DETECT_INVIS,
        aftype=magic.spell_aftype(ch),
        msg="grants the ability to detect the invisible",
    )
    victim.affect_add(af)
    victim.send("Your eyes tingle.\n")
    if ch is not victim:
        ch.send("Ok.\n")


@api.spell(
    "detect magic",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=20,
    min_mana=5,
    beats=12,
    noun_damage="",
    msg_off="The detect magic wears off.",
    msg_obj="",
    override=True,
)
def spell_detect_magic(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2646-2675."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.DETECT_MAGIC):
        if victim is ch:
            ch.send("You can already sense magical auras.\n")
        else:
            handler_game.act("$N can already detect magic.", ch, None, victim, merc.TO_CHAR)
        return
    af = handler.init_affect(
        ctx.sn,
        ctx.level,
        ctx.level,
        bitvector=AffectFlag.DETECT_MAGIC,
        aftype=magic.spell_aftype(ch),
        msg="grants the ability to detect magical auras",
    )
    victim.affect_add(af)
    victim.send("Your eyes tingle.\n")
    if ch is not victim:
        ch.send("Ok.\n")


@api.spell(
    "dispel evil",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=22,
    min_mana=15,
    beats=12,
    noun_damage="dispel evil",
    msg_off="!Dispel Evil!",
    msg_obj="",
    override=True,
)
def spell_dispel_evil(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2696-2724. KBK's IS_GOOD and IS_EVIL: any alignment past 0;
    neutral is 0 alone. "$N is protected" goes to the room, as KBK's."""
    state = api.pack_module("kbk/lib/state.py")
    fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if not ch.is_npc() and state.is_evil(ch):
        victim = ch
    if state.is_good(victim):
        handler_game.act("$N is protected.", ch, None, victim, merc.TO_ROOM)
        return
    if not state.is_good(victim) and not state.is_evil(victim):
        handler_game.act("$N does not seem to be affected.", ch, None, victim, merc.TO_CHAR)
        return
    if victim.hit > ch.level * 4:
        dam = game_utils.dice(level, 4)
    else:
        dam = max(victim.hit, game_utils.dice(level, 4))
    if handler_magic.saves_spell(level, victim, merc.DAM_HOLY):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_HOLY, True)


@api.spell(
    "dispel good",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=512,
    min_mana=15,
    beats=12,
    noun_damage="dispel good",
    msg_off="!Dispel Good!",
    msg_obj="",
    override=True,
)
def spell_dispel_good(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2726-2754. KBK's IS_GOOD and IS_EVIL: any alignment past 0;
    neutral is 0 alone. "$N is protected" goes to the room, as KBK's."""
    state = api.pack_module("kbk/lib/state.py")
    fight = api.pack_module("kbk/lib/fight.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if not ch.is_npc() and state.is_good(ch):
        victim = ch
    if state.is_evil(victim):
        handler_game.act("$N is protected by $S evil.", ch, None, victim, merc.TO_ROOM)
        return
    if not state.is_good(victim) and not state.is_evil(victim):
        handler_game.act("$N does not seem to be affected.", ch, None, victim, merc.TO_CHAR)
        return
    if victim.hit > ch.level * 4:
        dam = game_utils.dice(level, 4)
    else:
        dam = max(victim.hit, game_utils.dice(level, 4))
    if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_NEGATIVE, True)


@api.spell(
    "dispel magic",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=59,
    min_mana=15,
    beats=12,
    noun_damage="",
    msg_off="!Dispel Magic!",
    msg_obj="",
    override=True,
)
def spell_dispel_magic(ctx: api.SpellCtx) -> None:
    """KBK magic.c 10562-10703: each affect of a spell (of a supplication too,
    for a communer) may unravel. KBK's skill_lookup finds a name by its start:
    "chill" is chill touch, "invis" invisibility, "protection" protection
    evil. KBK tries shield of wind twice."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    commune = magic.class_kind(ctx.ch) == "communer"
    for name in _DISPELLED:
        magic.check_dispel_cancellation(ctx.level, victim, ctx.ch, name, commune)


@api.spell(
    "earthquake",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=23,
    min_mana=15,
    beats=12,
    noun_damage="earthquake",
    msg_off="!Earthquake!",
    msg_obj="",
    override=True,
)
def spell_earthquake(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2756-2802. One the engine's rules keep out of the spell (a
    ghost: hooks "cast") is passed over, as in core's room spells."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    room = ch.in_room
    ch.send("The earth trembles beneath your feet!\n")
    handler_game.act("$n makes the earth tremble and shiver.", ch, None, None, merc.TO_ROOM)
    for vch in list(instance.characters.values()):
        if vch.instance_id not in instance.characters or vch.in_room is None:
            continue
        if vch.in_room is room:
            if vch is not ch and not rom_fight.is_safe_spell(ch, vch, True) and not hooks.refusal(ch, "cast", vch):
                magic.yell_at(ch, vch)
                if vch.is_affected(AffectFlag.FLYING):
                    fight.damage(ch, vch, 0, ctx.sn, DAM_EARTH, True)
                else:
                    fight.damage(ch, vch, level + game_utils.dice(2, 8), ctx.sn, DAM_EARTH, True)
            continue
        if room is not None and vch.in_room.area == room.area:
            vch.send("The earth trembles and shivers.\n")


@api.spell(
    "enchant armor",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=510,
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="!Enchant Armor!",
    msg_obj="",
    override=True,
)
def spell_enchant_armor(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2804-2987. KBK differs from stock where it fails (it takes
    off only glow, hum, magic, invis, nodrop and noremove), in an exceptional
    enchant (25 points of armor, AC_PER_ONE_PERCENT_DECREASE_DAMAGE / 3, and
    no glow) and in its chance of a hum or a glow."""
    ch, level = ctx.ch, ctx.level
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.item_type != merc.ITEM_ARMOR:
        ch.send("That isn't an armor.\n")
        return
    if obj.equipped_to is not None:
        ch.send("The item must be carried to be enchanted.\n")
        return
    ac_found = False
    fail = 25
    for paf in _all_affects(obj):
        if paf.location == merc.APPLY_AC:
            ac_found = True
            fail += 5 * (paf.modifier * paf.modifier)
        else:
            fail += 20
    fail -= level
    if obj.extra_flags & ExtraFlag.BLESS:
        fail -= 15
    if obj.extra_flags & ExtraFlag.GLOW:
        fail -= 5
    fail = max(5, min(fail, 85))
    result = game_utils.number_percent()
    if result < game_utils.c_div(fail, 5):
        handler_game.act("$p flares blindingly... and evaporates!", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p flares blindingly... and evaporates!", ch, obj, None, merc.TO_ROOM)
        obj.extract()
        return
    if result < game_utils.c_div(fail, 3):
        handler_game.act("$p glows brightly, then fades...oops.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows brightly, then fades.", ch, obj, None, merc.TO_ROOM)
        _disenchant(obj)
        return
    if result <= fail:
        ch.send("Nothing seemed to happen.\n")
        return
    _own_affects(obj)
    if result <= 90 - game_utils.c_div(level, 5):
        handler_game.act("$p shimmers with a gold aura.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p shimmers with a gold aura.", ch, obj, None, merc.TO_ROOM)
        added = -1
    else:
        handler_game.act("$p glows a brillant gold!", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows a brillant gold!", ch, obj, None, merc.TO_ROOM)
        added = int(AC_PER_ONE_PERCENT_DECREASE_DAMAGE / 3)
    obj.extra_flags |= ExtraFlag.MAGIC
    _hum_or_glow(obj)
    if obj.level < merc.LEVEL_HERO:
        obj.level = min(merc.LEVEL_HERO - 1, obj.level + 1)
    _add(obj, ctx.sn, level, merc.APPLY_AC, added, ac_found, merc.TO_OBJECT)


@api.spell(
    "enchant weapon",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=24,
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="!Enchant Weapon!",
    msg_obj="",
    override=True,
)
def spell_enchant_weapon(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2989-3220. KBK differs from stock: an unholy blessed weapon
    cannot be enchanted, it fails as KBK's enchant armor does, and an
    exceptional enchant adds no glow."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.item_type != merc.ITEM_WEAPON:
        ch.send("That isn't a weapon.\n")
        return
    if obj.equipped_to is not None:
        ch.send("The item must be carried to be enchanted.\n")
        return
    if magic.is_affected_obj(obj, "unholy bless"):
        ch.send("The unholy aura surrounding that prevents you.\n")
        return
    hit_found = dam_found = False
    fail = 25
    for paf in _all_affects(obj):
        if paf.location == merc.APPLY_HITROLL:
            hit_found = True
            fail += 2 * (paf.modifier * paf.modifier)
        elif paf.location == merc.APPLY_DAMROLL:
            dam_found = True
            fail += 2 * (paf.modifier * paf.modifier)
        else:
            fail += 25
    fail -= game_utils.c_div(3 * level, 2)
    if obj.extra_flags & ExtraFlag.BLESS:
        fail -= 15
    if obj.extra_flags & ExtraFlag.GLOW:
        fail -= 5
    fail = max(5, min(fail, 95))
    result = game_utils.number_percent()
    if result < game_utils.c_div(fail, 5):
        handler_game.act("$p shivers violently and explodes!", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p shivers violently and explodeds!", ch, obj, None, merc.TO_ROOM)
        obj.extract()
        return
    if result < game_utils.c_div(fail, 2):
        handler_game.act("$p glows brightly, then fades...oops.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows brightly, then fades.", ch, obj, None, merc.TO_ROOM)
        _disenchant(obj)
        return
    if result <= fail:
        ch.send("Nothing seemed to happen.\n")
        return
    _own_affects(obj)
    if result <= 100 - game_utils.c_div(level, 5):
        handler_game.act("$p glows blue.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows blue.", ch, obj, None, merc.TO_ROOM)
        added = 1
    else:
        handler_game.act("$p glows a brillant blue!", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows a brillant blue!", ch, obj, None, merc.TO_ROOM)
        added = 2
    obj.extra_flags |= ExtraFlag.MAGIC
    _hum_or_glow(obj)
    if level >= 100:
        obj.extra_flags |= ExtraFlag.ROT_DEATH
    if obj.level < merc.LEVEL_HERO - 1:
        obj.level = min(merc.LEVEL_HERO - 1, obj.level + 1)
    _add(obj, ctx.sn, level, merc.APPLY_DAMROLL, added, dam_found, merc.TO_OBJECT)
    # KBK leaves the hitroll's new affect's where at new_affect's 0, TO_AFFECTS.
    _add(obj, ctx.sn, level, merc.APPLY_HITROLL, added, hit_found, merc.TO_AFFECTS)


@api.spell(
    "energy drain",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=25,
    min_mana=50,
    beats=12,
    noun_damage="energy drain",
    msg_off="The cold chill in your body fades away.",
    msg_obj="",
    override=True,
)
def spell_energy_drain(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7926-8031. In the drain of moves KBK sets the location to
    strength and then to moves at once: only the moves count, as there."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    fight = api.pack_module("kbk/lib/fight.py")
    ch, level, sn = ctx.ch, ctx.level, ctx.sn
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if victim is ch:
        ch.send("You can't drain your own life force.\n")
        return
    kind = game_utils.number_range(0, 3)
    if kind in (0, 1):
        kind, amount = 1, game_utils.dice(level, 4)
    else:
        amount = game_utils.dice(level, 3)
    amounthp = game_utils.dice(level, 2)
    victim.send("You feel an icy hand brush against your soul.\n")
    if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
        handler_game.act("$n turns pale and shivers briefly.", victim, None, None, merc.TO_ROOM)
        fight.damage(ch, victim, amounthp, sn, merc.DAM_NEGATIVE, True)
        return
    handler_game.act(
        "$n gets a horrible look of pain in $s face and shudders in shock.", victim, None, None, merc.TO_ROOM
    )
    duration = game_utils.c_div(level, 2)

    def drain(location: int, modifier: int) -> None:
        victim.affect_add(handler.init_affect(sn, level, duration, location, modifier, aftype=state.AFT_SPELL))

    if kind == 1:
        handler_game.act("You drain $N's vitality with vampiric magic.", ch, None, victim, merc.TO_CHAR)
        victim.send("You feel your body being mercilessly drained.\n")
        ch.hit = max(0, min(ch.hit + game_utils.c_div(amount, 3), ch.max_hit))
        if not victim.is_affected(sn):
            drain(merc.APPLY_STR, -2)
            drain(merc.APPLY_CON, -3)
    elif kind == 2:
        ch.send("Your energy draining invigorates you!\n")
        victim.move = max(0, min(victim.move - amount, victim.max_move))
        ch.move = max(0, min(ch.move + game_utils.c_div(amount, 2), ch.max_move))
        victim.send("You feel tired and weakened.\n")
        if not victim.is_affected(sn):
            drain(merc.APPLY_DEX, -2)
            drain(merc.APPLY_MOVE, game_utils.c_div(-amount, 2))
    else:
        victim.mana = max(0, min(victim.mana - amount, victim.max_mana))
        ch.send("Your draining sends warm energy through you!\n")
        ch.mana = max(0, min(ch.mana + game_utils.c_div(amount, 3), ch.max_mana))
        victim.send("You feel part of your mind being savagely drained.\n")
        if not victim.is_affected(sn):
            drain(merc.APPLY_INT, -3)
            drain(merc.APPLY_WIS, -2)
    fight.damage(ch, victim, game_utils.dice(level, 3) + amounthp, sn, merc.DAM_NEGATIVE, True)


@api.spell(
    "faerie fire",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=72,
    min_mana=5,
    beats=12,
    noun_damage="faerie fire",
    msg_off="The pink aura around you fades away.",
    msg_obj="",
    override=True,
)
def spell_faerie_fire(ctx: api.SpellCtx) -> None:
    """KBK magic.c 3308-3363: it takes one out of hiding, and armor of 375
    worse (-5 * AC_PER_ONE_PERCENT_DECREASE_DAMAGE). KBK's gsn_invis is the
    spell "invisibility"."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected(AffectFlag.FAERIE_FIRE):
        victim.send("You are already glowing.\n")
        if ch is not victim:
            handler_game.act("$N is already glowing.", ch, None, victim, merc.TO_CHAR)
            handler_game.act("$N is already glowing.", ch, None, victim, merc.TO_ROOM)
        return
    if handler_magic.saves_spell(level + 15, victim, merc.DAM_OTHER):
        if ch is victim:
            victim.send("You resist your faerie fire.\n")
        else:
            handler_game.act("$N resists your faerie fire.", ch, None, victim, merc.TO_CHAR)
            handler_game.act("$N resists $n's faerie fire.", ch, None, victim, merc.TO_ROOM)
            handler_game.act("You resist $n's faerie fire.", ch, None, victim, merc.TO_VICT)
        return
    _unhide(victim)
    modifier = int(-5 * AC_PER_ONE_PERCENT_DECREASE_DAMAGE)
    af = handler.init_affect(ctx.sn, level, 5, merc.APPLY_AC, modifier, AffectFlag.FAERIE_FIRE, aftype=magic.spell_aftype(ch))
    victim.affect_add(af)
    victim.send("You are surrounded by a pink outline.\n")
    handler_game.act("$n is surrounded by a pink outline.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "faerie fog",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=73,
    min_mana=12,
    beats=12,
    noun_damage="faerie fog",
    msg_off="The fog on your body fades away.",
    msg_obj="",
    override=True,
)
def spell_faerie_fog(ctx: api.SpellCtx) -> None:
    """KBK magic.c 3365-3411. An immortal (trust past 51) and one the
    engine's rules keep out of the spell (hooks "cast", as core's) stay
    hidden."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    handler_game.act("$n conjures a cloud of purple smoke.", ch, None, None, merc.TO_ROOM)
    ch.send("You conjure a cloud of purple smoke.\n")
    aftype = magic.spell_aftype(ch)
    for ich in magic.people(ch.in_room):
        if ich.invis_level > 0 or ich.trust > 51:
            continue
        if ich is ch or hooks.refusal(ch, "cast", ich) or handler_magic.saves_spell(level, ich, merc.DAM_OTHER):
            continue
        af = handler.init_affect(
            ctx.sn, level, 4 + game_utils.c_div(level, 8), aftype=aftype, msg="unable to conceal yourself"
        )
        ich.affect_add(af)
        _unhide(ich)
        handler_game.act("$n is revealed!", ich, None, None, merc.TO_ROOM)
        ich.send("You are revealed!\n")


@api.spell(
    "fireball",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=26,
    min_mana=15,
    beats=12,
    noun_damage="fireball",
    msg_off="!Fireball!",
    msg_obj="",
    override=True,
)
def spell_fireball(ctx: api.SpellCtx) -> None:
    """KBK magic.c 3222-3264: everyone in the room but one's group (unless
    one fights it), an immortal and one's cabal. KBK draws the words of a
    yell and never yells them; the draw stays. The damage halves for good at
    each save, as KBK's. KBK asks no is_safe; one the engine's rules keep out
    of the spell (hooks "cast") is passed over, as in core's room spells."""
    state = api.pack_module("kbk/lib/state.py")
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    room = ch.in_room
    dam = game_utils.number_range(125, 135)
    if magic.check_spellcraft(ch, ctx.sn):
        dam += magic.spellcraft_dam(level, 3)
    else:
        dam += game_utils.dice(level, 3)
    handler_game.act("$n conjures a fireball into the room!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You conjure a fireball into the room!", ch, None, None, merc.TO_CHAR)
    cabal = state.char(ch).cabal
    for vch in magic.people(room):
        if not magic.still_here(vch, room):
            continue
        if (vch.is_same_group(ch) or vch.is_immortal()) and ch.fighting is not vch:
            continue
        if cabal and state.char(vch).cabal == cabal:
            continue
        if hooks.refusal(ch, "cast", vch):
            continue
        handler_game.act("You are engulfed by $n's fireball!", ch, None, vch, merc.TO_VICT)
        game_utils.number_range(0, 2)  # KBK's words of a yell, never yelled
        if handler_magic.saves_spell(level, vch, merc.DAM_FIRE):
            dam = game_utils.c_div(dam, 2)
        fight.damage(ch, vch, dam, ctx.sn, merc.DAM_FIRE, True)


@api.spell(
    "fireproof",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=523,
    min_mana=10,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="$p's protective aura fades.",
    override=True,
)
def spell_fireproof(ctx: api.SpellCtx) -> None:
    """KBK magic.c 3266-3291."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.extra_flags & ExtraFlag.BURN_PROOF:
        handler_game.act("$p is already protected from burning.", ch, obj, None, merc.TO_CHAR)
        return
    duration = game_utils.number_fuzzy(game_utils.c_div(level, 4))
    af = handler.init_affect(
        ctx.sn, level, duration, bitvector=ExtraFlag.BURN_PROOF, where=merc.TO_OBJECT, aftype=state.AFT_SPELL
    )
    obj.affect_add(af)
    handler_game.act("You protect $p from fire.", ch, obj, None, merc.TO_CHAR)
    handler_game.act("$p is surrounded by a protective aura.", ch, obj, None, merc.TO_ROOM)


@api.spell(
    "flamestrike",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=65,
    min_mana=20,
    beats=12,
    noun_damage="flamestrike",
    msg_off="!Flamestrike!",
    msg_obj="",
    override=True,
)
def spell_flamestrike(ctx: api.SpellCtx) -> None:
    """KBK magic.c 3293-3306."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    dice = 6 + game_utils.c_div(level, 2)
    if magic.check_spellcraft(ch, ctx.sn):
        dam = magic.spellcraft_dam(dice, 8)
    else:
        dam = game_utils.dice(dice, 8)
    if handler_magic.saves_spell(level, victim, merc.DAM_FIRE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_FIRE, True)
