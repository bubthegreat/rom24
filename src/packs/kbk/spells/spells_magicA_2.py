"""KBK magic.c spells, part spells_magicA (2 of 6)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24 import fight as rom_fight
from rom24.flags import ActFlag, AffectFlag, ImmFlag, OffFlag, RoomFlag, WeaponFlag, WearFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 852-855.
MOB_VNUM_ARMOR, MOB_VNUM_WEAPON, MOB_VNUM_KEY, MOB_VNUM_SLAYER = 2917, 2918, 2919, 2920
# KBK magic.c 8202-8238: an animated weapon's material, by its kind (value[0]).
_MATERIALS = {
    "exotic": "exotic", "sword": "sword", "dagger": "dagger", "spear": "spear", "mace": "mace", "axe": "axe",
    "flail": "flail", "whip": "whip", "polearm": "polearm", "staff": "staff", "hand to hand": "hands",
}  # fmt: skip


def _alive(ch: Living) -> bool:
    """Whether ``ch`` is still in the game (a blow may have killed it)."""
    return ch.instance_id in instance.characters and ch.position > merc.POS_DEAD


def _undead(ch: Living) -> bool:
    """KBK IS_SET(ch->act, ACT_UNDEAD). On a player that bit is KBK's
    PLR_EMPOWERED (merc.h 944, 2045), which nothing here sets yet."""
    if ch.is_npc():
        return bool(ch.act & ActFlag.UNDEAD)
    state = api.pack_module("kbk/lib/state.py")
    return bool(ch.act & state.flag(api.PlrFlag, "empowered"))


def _shield(ctx: api.SpellCtx, own: str, other: str) -> None:
    """KBK magic.c spell_fireshield 7147-7177 and spell_iceshield 7179-7208:
    one shield, or the other's end in steam."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    fire = own == "fireshield"
    if ch.is_affected(own):
        ch.send(
            "You are already wreathed in a flaming halo.\n"
            if fire
            else "You are already surrounded by a frozen aura.\n"
        )
        return
    if ch.is_affected(other):
        ch.send("Your %s vaporises in a steaming explosion!\n" % other)
        handler_game.act("$n's %s vaporises in a blast of steam!" % other, ch, None, None, merc.TO_ROOM)
        ch.affect_strip(other)
        return
    ch.affect_add(handler.init_affect(own, ctx.level, 3 + game_utils.c_div(ch.level, 10), aftype=state.AFT_SPELL))
    if fire:
        ch.send("You are surrounded in a flaming halo of heat.\n")
        handler_game.act("$n is surrounded by a flaming halo of heat.", ch, None, None, merc.TO_ROOM)
    else:
        ch.send("You are surrounded by an aura of freezing air.\n")
        handler_game.act("$n is surrounded by a freezing aura of air.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "acid needles",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=20,
    beats=24,
    noun_damage="acidic needle",
    msg_off="!Acid Needles!",
    msg_obj="",
)
def spell_acidneedles(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1072-1156. KBK's act() with no actor shows nothing, so "The
    plague worsens!", "The poison becomes more potent!" and "You feel weaker
    as the acid melts away your muscle tissue." are never seen; only the
    affect's modifier changes (and, as in KBK, not the stat it applies to). A
    victim dead before the last needle takes no more; the draws stay."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if magic.check_spellcraft(ch, ctx.sn):
        dam = magic.spellcraft_dam(game_utils.c_div(level, 3), 5)
    else:
        dam = game_utils.dice(game_utils.c_div(level, 3), 5)
    if victim.is_affected("plague"):
        plague = state_checks.affect_find(victim.affected, "plague")
        if plague is not None and plague.modifier <= -4:
            handler_game.act(
                "You wince in agony as the acid needles penetrate your plague sores!", ch, None, victim, merc.TO_VICT
            )
            handler_game.act(
                "$N winces in agony as the acid needles penetrate $S plague sores!", ch, None, victim, merc.TO_NOTVICT
            )
            handler_game.act(
                "$N winces in agony as the acid needles penetrate $S plague sores!", ch, None, victim, merc.TO_CHAR
            )
            dam += 5 + game_utils.dice(-plague.modifier, 1)
            if game_utils.number_percent() < 30:
                plague.modifier -= 1
    elif victim.is_affected("poison"):
        poison = state_checks.affect_find(victim.affected, "poison")
        if poison is not None and poison.modifier <= -4:
            handler_game.act(
                "The acid needles exacerbate your poison as they sink into your flesh!", ch, None, victim, merc.TO_VICT
            )
            handler_game.act(
                "$N goes slightly pale as the acid needles sink into $S flesh!", ch, None, victim, merc.TO_NOTVICT
            )
            handler_game.act(
                "$N goes slightly pale as the acid needles sink into $S flesh!", ch, None, victim, merc.TO_CHAR
            )
            dam += 8 + game_utils.dice(-poison.modifier, 3)
            level += 2
            if game_utils.number_percent() < 50:
                poison.modifier -= 1
    elif victim.is_affected("weaken"):
        weaken = state_checks.affect_find(victim.affected, "weaken")
        if weaken is not None:
            handler_game.act(
                "The acid needles sizzle and burn your weakened muscles as they pierce your flesh!",
                ch,
                None,
                victim,
                merc.TO_VICT,
            )
            handler_game.act(
                "The acid needles sizzle and burn $N's weakened muscles as they pierce $S flesh!",
                ch,
                None,
                victim,
                merc.TO_NOTVICT,
            )
            handler_game.act(
                "The acid needles sizzle and burn $N's weakened muscles as they pierce $S flesh!",
                ch,
                None,
                victim,
                merc.TO_CHAR,
            )
            dam += 12 + game_utils.dice(-weaken.modifier, 5)
            level += 4
            if game_utils.number_percent() < 75:
                weaken.modifier -= 1
    if handler_magic.saves_spell(level, victim, merc.DAM_ACID):
        dam = game_utils.c_div(2 * dam, 3)
    for num in range(4):
        if game_utils.number_percent() < 100 - num * 5 and _alive(victim):
            fight.damage(ch, victim, dam, ctx.sn, merc.DAM_ACID, True)
        dam = dam - game_utils.c_div(dam, 5)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)


@api.spell(
    "deathspell",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=740,
    min_mana=150,
    beats=12,
    noun_damage="explosion of negative energy",
    msg_off="",
    msg_obj="",
)
def spell_deathspell(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8273-8330. As in KBK, one unaffected by the field still
    rolls its saves and may take the damage (the test only sets the bonus),
    and the bonus stays from the one before. KBK's raw_kill is the engine's
    (fight.raw_kill): a death with no experience, as KBK's."""
    state = api.pack_module("kbk/lib/state.py")
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    klevel = level - 7
    handler_game.act(
        "$n utters a word of power and the negative energy explodes in the room!", ch, None, None, merc.TO_ROOM
    )
    ch.send("You utter a word of power and negative energy explodes into the room!\n")
    bonus = 0
    dam = game_utils.dice(klevel, 4)
    room = ch.in_room
    for vch in state.people(room):
        if not magic.still_here(vch, room) or rom_fight.is_safe(ch, vch):
            continue
        magic.yell_at(ch, vch)
        if vch.level > klevel or _undead(vch) or vch.imm_flags & ImmFlag.NEGATIVE:
            handler_game.act("$n is unaffected by the negative energy field.", vch, None, None, merc.TO_ROOM)
            handler_game.act("You are unaffected by the negative energy field.", vch, None, None, merc.TO_CHAR)
        elif vch is ch:
            bonus = 6
        else:
            bonus = 0
        if handler_magic.saves_spell(klevel - bonus, vch, merc.DAM_NEGATIVE) or handler_magic.saves_spell(
            klevel, vch, merc.DAM_NEGATIVE
        ):
            if handler_magic.saves_spell(level - bonus, vch, merc.DAM_NEGATIVE):
                fight.damage(ch, vch, game_utils.c_div(dam, 2), ctx.sn, merc.DAM_NEGATIVE, True)
            else:
                fight.damage(ch, vch, dam, ctx.sn, merc.DAM_NEGATIVE, True)
        else:
            handler_game.act("$n gets a horrible look in $s eye's then keels over dead!", vch, None, None, merc.TO_ROOM)
            vch.send("You feel your an intense pain in your head as the energy ruptures your skull!\n")
            rom_fight.raw_kill(vch)


@api.spell(
    "animate object",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=741,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_animate_object(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8099-8271. KBK reckons an armor class for the object
    (ac, acm) and never uses it: left out. The object's limit is KBK's
    limtotal (the pack's object section, ``limit``)."""
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if any(
        mob.master == ch.instance_id and mob.vnum in (MOB_VNUM_ARMOR, MOB_VNUM_WEAPON, MOB_VNUM_KEY)
        for mob in instance.npcs.values()
    ):
        ch.send("You already have an animated object following you.\n")
        return
    if obj.equipped_to:
        ch.send("You can only animate objects you are carrying.\n")
        return
    ilevel = obj.level
    index = instance.item_templates.get(obj.vnum)
    limit = cast("int", index.packs["kbk"].limit) if index is not None else 0
    if limit > 0:
        level += game_utils.c_div(25, limit)
    kind = obj.item_type
    if kind not in (merc.ITEM_WEAPON, merc.ITEM_ARMOR, merc.ITEM_KEY, merc.ITEM_FURNITURE):
        ch.send("You can't animate that kind of object.\n")
        return
    if kind == merc.ITEM_ARMOR and not obj.wear_flags & (WearFlag.BODY | WearFlag.HANDS | WearFlag.SHIELD):
        ch.send("You can only animate armor that is body, hands, or shields.\n")
        return
    chance = max(2, min(state.learned(ch, ctx.sn) + (level - ilevel) * 3, 95))
    if game_utils.number_percent() > chance:
        handler_game.act("$p shudders for a moment then flares up and vaporises!", ch, obj, None, merc.TO_ROOM)
        handler_game.act("$p shudders for a moment then flares up and vaporises!", ch, obj, None, merc.TO_CHAR)
        obj.extract()
        return
    if kind in (merc.ITEM_ARMOR, merc.ITEM_FURNITURE):
        vnum = MOB_VNUM_ARMOR
    elif kind == merc.ITEM_WEAPON:
        vnum = MOB_VNUM_WEAPON
    else:
        vnum = MOB_VNUM_KEY
    mob = object_creator.create_mobile(instance.npc_templates[vnum])
    mob.short_descr = obj.short_descr
    mob.name = obj.name
    mob.long_descr = "%s is here awaiting it's orders.\n" % game_utils.capitalize(mob.short_descr)
    mob.level = ilevel
    if kind == merc.ITEM_ARMOR:
        hp, move, damroll = 50 * ilevel, ilevel * 10, game_utils.c_div(ilevel, 3)
        if obj.wear_flags & WearFlag.BODY:
            mob.off_flags |= OffFlag.BASH
        if obj.wear_flags & (WearFlag.HANDS | WearFlag.SHIELD):
            mob.off_flags |= OffFlag.PARRY
    elif kind == merc.ITEM_FURNITURE:
        hp, move, damroll = 40 * ilevel, ilevel, game_utils.c_div(ilevel, 4)
        mob.off_flags |= OffFlag.BASH
    elif kind == merc.ITEM_KEY:
        hp, move, damroll = ilevel, 400, 0
    else:
        hp, move, damroll = ilevel * 25, ilevel * 3, ilevel
        mob.dam_type = cast("int", obj.value[3])
        if obj.value[0] in _MATERIALS:
            mob.material = _MATERIALS[obj.value[0]]
        if obj.weapon_flags & WeaponFlag.TWO_HANDED:
            damroll = api.pack_module("kbk/lib/fight.py").times(damroll, 1.5)
    mob.max_move = mob.move = move
    mob.damroll = mob.hitroll = damroll
    mob.max_hit = mob.hit = hp
    mob.affected_by |= AffectFlag.CHARM
    cast("Room", ch.in_room).put(mob)  # Room: a caster stands somewhere
    handler_game.act("$p shudders and slowly rises into the air to follow $n!", ch, obj, None, merc.TO_ROOM)
    handler_game.act("$p shudders for a moment then slowly rises up beside you!", ch, obj, None, merc.TO_CHAR)
    handler_game.act("$N now follows you.", ch, None, mob, merc.TO_CHAR)
    obj.extract()
    mob.leader = mob.master = ch.instance_id


@api.spell(
    "lifebane",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=742,
    min_mana=45,
    beats=12,
    noun_damage="lifebane",
    msg_off="",
    msg_obj="",
)
def spell_lifebane(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8332-8384. KBK reckons half damage for the caster
    (tmp_dam) and never uses it: each takes the full ``dam``, or half on a
    save. Poison, weaken and curse are the spells of those names that are
    in the game (KBK's where ported)."""
    state = api.pack_module("kbk/lib/state.py")
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    inside = bool(room.room_flags & RoomFlag.INDOORS) or room.sector_type == merc.SECT_INSIDE
    dam = game_utils.dice(level, 4)
    for vch in state.people(room):
        if not magic.still_here(vch, room) or rom_fight.is_safe(ch, vch):
            continue
        if not inside and ch.is_same_group(vch):
            continue
        magic.yell_at(ch, vch)
        if handler_magic.saves_spell(level, vch, merc.DAM_NEGATIVE):
            fight.damage(ch, vch, game_utils.c_div(dam, 2), ctx.sn, merc.DAM_NEGATIVE, True)
        else:
            fight.damage(ch, vch, dam, ctx.sn, merc.DAM_NEGATIVE, True)
        for spell, minus in (("poison", 5), ("weaken", 5), ("curse", 8)):
            if _alive(vch):
                magic.cast_spell(spell, level - minus, ch, vch, ctx.target_type)


@api.spell(
    "call slaves",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=906,
    min_mana=25,
    beats=12,
    noun_damage="",
    msg_off="You feel as though you may call more slaves.",
    msg_obj="",
)
def spell_call_slaves(ctx: api.SpellCtx) -> None:
    """KBK magic.c 9703-9758. The outlaws' power may be down (lib/state.py
    cabal_down)."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if cabals.cabal_down(ch, "outlaw", True):
        return
    if ch.gold < 500:
        ch.send("You can't afford to buy slaves!\n")
        return
    for mob in instance.npcs.values():
        if mob.is_affected(AffectFlag.CHARM) and mob.master == ch.instance_id and mob.vnum == MOB_VNUM_SLAYER:
            ch.send("You cannot call more slaves yet!\n")
            return
    for _ in range(2):
        mob = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_SLAYER])
        cast("Room", ch.in_room).put(mob)  # Room: a caster stands somewhere
        mob.leader = mob.master = ch.instance_id
        mob.level = level
        mob.max_hit = mob.hit = level * 15
        mob.damroll = game_utils.c_div(level, 2)
        mob.armor = [-level * 5, -level * 5, -level * 5, -level * 3]
        mob.affected_by |= AffectFlag.CHARM
    ch.affect_add(handler.init_affect(ctx.sn, level, 5, aftype=state.AFT_POWER))
    handler_game.act("$n calls and two slaves appear.", ch, None, None, merc.TO_ROOM)
    ch.send("You pay the slaves for their services.\n")
    ch.gold -= 500


@api.spell(
    "firestream",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=565,
    min_mana=20,
    beats=12,
    noun_damage="firestream",
    msg_off="",
    msg_obj="",
)
def spell_firestream(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7089-7145."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    dice_sz = 4 if ch.level < 20 else 5 if ch.level < 30 else 6
    if game_utils.number_percent() < level:
        for number in victim.inventory[:]:
            obj_lose = instance.items[number]
            if game_utils.number_bits(2) != 0:
                continue
            if obj_lose.item_type == merc.ITEM_SCROLL:
                msg = "$p bursts into flames and turns to ash."
            elif obj_lose.item_type == merc.ITEM_POTION:
                msg = "$p bubbles and vaporises."
            else:
                continue
            handler_game.act(msg, victim, obj_lose, None, merc.TO_CHAR)
            obj_lose.extract()
    half = game_utils.c_div(level, 2)
    dam = game_utils.dice(half, dice_sz - 1) + game_utils.dice(half, dice_sz)
    if magic.check_spellcraft(ch, ctx.sn):
        dam = game_utils.c_div(dam * 3, 2)
    if handler_magic.saves_spell(level, victim, merc.DAM_FIRE):
        dam = game_utils.c_div(dam, 2)
    handler_game.act("$n clenches a fist and releases a stream of searing flames!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You gesture at $N and release a stream of searing fire!", ch, None, victim, merc.TO_CHAR)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_FIRE, True)


@api.spell(
    "fireshield",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=617,
    min_mana=60,
    beats=12,
    noun_damage="",
    msg_off="Your flaming shield dissipates.",
    msg_obj="",
)
def spell_fireshield(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7147-7177. KBK's fight.c reads the shield only in blitz
    (commands/skills_fight_e.py)."""
    _shield(ctx, "fireshield", "iceshield")


@api.spell(
    "iceshield",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=618,
    min_mana=60,
    beats=12,
    noun_damage="",
    msg_off="Your frost shield dissipates.",
    msg_obj="",
)
def spell_iceshield(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7179-7208. Nothing in KBK reads the shield but the
    fireshield's spell, which takes it away."""
    _shield(ctx, "iceshield", "fireshield")


@api.spell(
    "concatenate",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=568,
    min_mana=30,
    beats=12,
    noun_damage="blast of energy",
    msg_off="!Concatenate!",
    msg_obj="",
)
def spell_concatenate(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1858-1920. KBK rolls the save and ignores it (an empty
    ``if``): the damage is always halved. Blindness is the spell of that
    name in the game; it is not cast on a victim the blast killed."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    handler_game.act("$n points an arm at $N and releases a blast of pure energy.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n gestures at you and a blast of white light engulfs you!", ch, None, victim, merc.TO_VICT)
    handler_game.act(
        "You concatenate the magical energies around you and channel them at $N.", ch, None, victim, merc.TO_CHAR
    )
    size = 11 if level <= 35 else 12 if level <= 40 else 13
    if magic.check_spellcraft(ch, ctx.sn):
        dam = magic.spellcraft_dam(level, size)
    else:
        dam = game_utils.dice(level, size)
    if level > 48:
        dam += game_utils.number_range(0, level)
    if victim.is_npc():
        dam += level if level <= 35 else 3 * level if level <= 40 else 4 * level
    handler_magic.saves_spell(level, victim, merc.DAM_ENERGY)
    dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_ENERGY, True)
    if game_utils.number_bits(2) == 0 and _alive(victim):
        magic.cast_spell("blindness", game_utils.c_div(level * 3, 4), ch, victim, merc.TARGET_CHAR)
    ch.send("You stop channeling the energy and the beam of light dissipates.\n")
    handler_game.act("$n's beam of light dissipates.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "heavenly wrath",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_FIGHTING,
    slot=900,
    min_mana=0,
    beats=0,
    noun_damage="",
    msg_off="The heavenly wrath bestowed upon you fades away.",
    msg_obj="",
)
def spell_heavenly_sceptre_frenzy(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8703-8740. KBK then readies a third affect (saves, for
    one past level 40) and never adds it: left out."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_affected(ctx.sn) or (not state.is_good(ch) and not state.is_evil(ch)):
        handler_game.act("$n's sceptre hums softly but nothing seems to happen.", ch, None, None, merc.TO_ROOM)
        handler_game.act("Your sceptre hums softly but nothing seems to happen.", ch, None, None, merc.TO_CHAR)
        return
    af = handler.init_affect(ctx.sn, ctx.level, 10, merc.APPLY_DAMROLL, game_utils.c_div(ch.level, 7), aftype=state.AFT_SPELL)
    ch.affect_add(af)
    af.location = merc.APPLY_HITROLL
    ch.affect_add(af)
    if state.is_good(ch):
        handler_game.act(
            "$n's sceptre glows white and a look of righteous anger in $s eyes.", ch, None, None, merc.TO_ROOM
        )
        ch.send("Your sceptre glows white and you feel a surge of righteous anger!\n")
    elif state.is_evil(ch):
        handler_game.act(
            "$n's sceptre darkens and a look of righteous anger enters $s eyes.", ch, None, None, merc.TO_ROOM
        )
        ch.send("Your sceptre darkens and you feel a surge of righteous anger!\n")


@api.spell(
    "heavenly fire",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=901,
    min_mana=0,
    beats=0,
    noun_damage="heavenly fire",
    msg_off="You feel the power drained from you by the scetpre's heavenly fire return.",
    msg_obj="",
)
def spell_heavenly_sceptre_fire(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8743-8788. When the sceptre crumbles KBK extracts a
    NULL object (it never finds the sceptre): the message is shown and
    nothing is taken away here."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = ch.fighting
    if ch.is_affected(ctx.sn) or victim is None or ch.level < 30:
        handler_game.act("$n's sceptre hums softly but nothing seems to happen.", ch, None, None, merc.TO_ROOM)
        ch.send("Your sceptre hums softly but nothing seems to happen.\n")
        state_checks.WAIT_STATE(ch, 12)
        return
    dam = game_utils.dice(15, 20)
    if handler_magic.saves_spell(ch.level, victim, merc.DAM_HOLY):
        dam = game_utils.c_div(dam, 2)
    if handler_magic.saves_spell(65, victim, merc.DAM_OTHER):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_HOLY, True)
    if ch.is_npc():
        return
    if game_utils.number_percent() > ch.level * 2:
        handler_game.act("Your sceptre of heavenly orders crumbles to dust.", ch, None, None, merc.TO_ROOM)
        ch.send("Your sceptre of heavenly orders crumbles to dust.\n")
        return
    ch.affect_add(handler.init_affect(ctx.sn, ch.level, 1, aftype=state.AFT_SPELL))


@api.spell(
    "wrath",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=553,
    min_mana=20,
    beats=17,
    noun_damage="heavenly wrath",
    msg_off="!wrath!",
    msg_obj="",
)
def spell_wrath(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2076-2105. Curse is the spell of that name in the game."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if not state.is_evil(victim):
        handler_game.act("$N is unaffected by $n's heavenly wrath.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You are unaffected by $n's heavenly wrath.\n", ch, None, victim, merc.TO_VICT)
        ch.send("The Gods do not enhance your wrath and frown on your actions\n")
        return
    dam = game_utils.dice(level, 8)
    dam += game_utils.dice(level, 5)
    if handler_magic.saves_spell(level, victim, merc.DAM_HOLY) or handler_magic.saves_spell(
        level + 5, victim, merc.DAM_HOLY
    ):
        dam = game_utils.c_div(dam, 2)
    handler_game.act("You call down the wrath of god upon $N.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n calls down the wrath of god upon $N.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n calls down the wrath of god upon you.", ch, None, victim, merc.TO_VICT)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_HOLY, True)
    if game_utils.number_range(0, 3) != 0 or not _alive(victim):
        return
    magic.cast_spell("curse", level, ch, victim, merc.TARGET_CHAR)


@api.spell(
    "dark wrath",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=550,
    min_mana=20,
    beats=12,
    noun_damage="unholy dark wrath",
    msg_off="!DarkWrath!",
    msg_obj="",
)
def spell_dark_wrath(ctx: api.SpellCtx) -> None:
    """KBK magic.c 2467-2489. Curse is the spell of that name in the game."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if not state.is_good(victim):
        handler_game.act("$N is unaffected by $n's dark wrath.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$N is unaffected by your dark wrath.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("You are unaffected by $n's dark wrath.", ch, None, victim, merc.TO_VICT)
        return
    dam = game_utils.dice(level, 9)
    if handler_magic.saves_spell(level, victim, merc.DAM_NEGATIVE):
        dam = game_utils.c_div(dam, 2)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_NEGATIVE, True)
    if game_utils.number_range(0, 3) != 0 or not _alive(victim):
        return
    magic.cast_spell("curse", level, ch, victim, merc.TARGET_CHAR)


@api.spell(
    "power word stun",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=569,
    min_mana=100,
    beats=0,
    noun_damage="word of power",
    msg_off="You recover from the shock and stagger about slightly.",
    msg_obj="",
)
def spell_power_word_stun(ctx: api.SpellCtx) -> None:
    """KBK magic.c 4531-4579. KBK's last line to the victim has no line
    end."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected("power word stun"):
        ch.send("They are already stunned from another word of power.\n")
        return
    handler_game.act("$n gestures at $N and utters the word, 'Stun'.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n gestures at you and utters the word, 'Stun'.", ch, None, victim, merc.TO_VICT)
    handler_game.act("You gesture at $N and invoke a word of dark power.", ch, None, victim, merc.TO_CHAR)
    if handler_magic.saves_spell(level - 4, victim, merc.DAM_NEGATIVE):
        handler_game.act("$n reels from the dark energy but resists the power.", victim, None, None, merc.TO_ROOM)
        handler_game.act("You feel the power blast at you, but you resist the stun.", victim, None, None, merc.TO_CHAR)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)
        return
    af = handler.init_affect("power word stun", level, 0, merc.APPLY_HITROLL, -4, aftype=state.AFT_SPELL)
    victim.affect_add(af)
    af.location, af.modifier = merc.APPLY_DEX, -3
    victim.affect_add(af)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)
    handler_game.act("The word of power sends $N to the ground with stunning force!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$N is crushed to the floor by your word of power!", ch, None, victim, merc.TO_CHAR)
    victim.send("You are sent crashing to the ground as the word hits you!")
    victim.position = merc.POS_RESTING


@api.spell(
    "turn undead",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=552,
    min_mana=50,
    beats=24,
    noun_damage="turning of undead",
    msg_off="!TurnUndead!",
    msg_obj="",
)
def spell_turn_undead(ctx: api.SpellCtx) -> None:
    """KBK magic.c 5142-5243. As in KBK, a neutral caster's damage is 3/4 of
    the last one's, from 0: none. One the blow killed does not flee."""
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    room = ch.in_room
    if not state.is_evil(ch):
        handler_game.act(
            "$n raises $s hands and calls upon the gods to destroy the unholy.", ch, None, None, merc.TO_ROOM
        )
        handler_game.act(
            "You raise your hands and call upon the gods to destroy the unholy.", ch, None, None, merc.TO_CHAR
        )
        if not state.is_good(ch):
            level -= 3
    else:
        handler_game.act("$n turns $s unholy influence upon the room.", ch, None, None, merc.TO_ROOM)
        ch.send("You turn your unholy influence upon those in the room.\n")
    if not state.is_evil(ch):
        dam = 0
        for victim in state.people(room):
            if not magic.still_here(victim, room) or victim.is_same_group(ch) or not _undead(victim):
                continue
            value = max(1, level - victim.level + 10)
            value = max(13, value - 4)
            if state.is_good(ch):
                dam = game_utils.c_div(game_utils.dice(level, value), 2)
            else:
                dam = game_utils.c_div(3 * dam, 4)
            fight.damage(ch, victim, dam, "turn undead", merc.DAM_HOLY, True)
            if not _alive(victim) or state.cabal_guard(victim):
                continue
            if victim.master:
                master = victim.master
                victim.master = None
                victim.affected_by &= ~AffectFlag.CHARM
                victim.do_flee("")
                victim.master = master
                victim.affected_by |= AffectFlag.CHARM
            else:
                victim.do_flee("")
        return
    num = count = 0
    for follower in instance.characters.values():
        if follower.master == ch.instance_id and _undead(follower) and follower is not ch:
            num += 1
            count += follower.level
    for victim in state.people(room):
        if not magic.still_here(victim, room) or victim.is_same_group(ch) or not _undead(victim):
            continue
        if victim.is_affected(AffectFlag.CHARM):
            continue
        if (
            ch.level * 3 < count * 2
            or (ch.level < 20 and num > 0)
            or (ch.level < 40 and num > 1)
            or (ch.level < 51 and num > 1)
            or ch.level < victim.level + 3
            or handler_magic.saves_spell(ch.level, victim, merc.DAM_OTHER)
            or not victim.is_npc()
        ):
            handler_game.act("You attempt to control $N but do not have the influence.", ch, None, victim, merc.TO_CHAR)
            continue
        handler_game.act(
            "$n stares in hatred for a moment then suddenly becomes very subdued.", victim, None, None, merc.TO_NOTVICT
        )
        rom_fight.stop_fighting(victim, True)
        victim.master = victim.leader = ch.instance_id
        victim.affected_by |= AffectFlag.CHARM
        victim.act &= ~ActFlag.AGGRESSIVE
        handler_game.act("$N now follows you.", ch, None, victim, merc.TO_CHAR)
        num += 1
        count += victim.level


@api.spell(
    "undead drain",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=809,
    min_mana=60,
    beats=12,
    noun_damage="undead drain",
    msg_off="You feel your body and mind restored to normal.",
    msg_obj="",
)
def spell_undead_drain(ctx: api.SpellCtx) -> None:
    """KBK magic.c 9526-9529: KBK's spell does nothing."""
    return


@api.spell(
    "team spirit",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=703,
    min_mana=5,
    beats=12,
    noun_damage="energy transference",
    msg_off="",
    msg_obj="",
)
def spell_team_spirit(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7554-7586. Only one of KBK's cabal Arcana may take the
    mana; nobody is in a cabal yet (the cabals are not here). As in KBK, the
    first sum is drawn and thrown away, and the amount is dice(level, 2)
    (C's 3 / 2 is 1)."""
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if victim is ch:
        ch.send("That isn't possible with yourself.\n")
        return
    if state.char(victim).cabal != "arcana":
        ch.send("You can only team up with Cabal Arcana members.\n")
        return
    game_utils.dice(4, 5)  # KBK's first amount, never used: the draw stays
    amount = game_utils.dice(ch.level, 2)
    fight.damage(ch, ch, 60, ctx.sn, merc.DAM_ENERGY, True)
    victim.mana = min(victim.mana + amount, victim.max_mana)
    victim.send("You feel energy surge through you!\n")
