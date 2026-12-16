"""KBK magic.c spells, part spells_magicA (4 of 6): tsunami, earthmaw,
windwall, drain, disenchant armor and weapon, cone of cold, protective
shield, timestop, consecrate, wither, shadowstrike, shadowself, nightwalk,
lightshield and wrath of purity."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import api, game_utils, handler_game, handler_magic, instance, merc, object_creator, state_checks
from rom24 import fight as fight_engine
from rom24.flags import AffectFlag, ExtraFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)

DAM_EARTH, DAM_WIND = 21, 22  # KBK merc.h 982-983: damage types the engine lacks
MOB_VNUM_SHADOW = 2914  # KBK merc.h 849
ROOM_VNUM_NIGHTWALK = 2900  # KBK merc.h 1760
AC_PER_ONE_PERCENT = -75.0  # KBK merc.h 1244 AC_PER_ONE_PERCENT_DECREASE_DAMAGE
# KBK magic.c spell_cone_of_cold 6347-6354: damage by level.
CONE_OF_COLD = (
    (0,) * 31 + (0, 90, 92, 94, 96, 98, 100, 102, 105, 130) + (132, 134, 136, 138, 150, 152, 154, 156, 158, 170, 172)
)


def _wind_immune(vch: Living) -> int:
    """KBK handler.c check_immune 262-293 for DAM_WIND: maelstrom makes one
    vulnerable, a shield of wind immune, and else wind is bash."""
    if vch.is_affected("maelstrom"):
        return merc.IS_VULNERABLE
    if vch.is_affected("shield of wind"):
        return merc.IS_IMMUNE
    return vch.check_immune(merc.DAM_BASH)


def _disenchant(ctx: api.SpellCtx, kind: str, wrong: str, armor: bool) -> None:
    """KBK magic.c spell_disenchant_weapon 6141-6191 and _armor 6193-6246."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch = ctx.ch
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.item_type != kind:
        ch.send(wrong)
        return
    if obj.equipped_to:
        ch.send("The item must be in your inventory.\n")
        return
    check = game_utils.number_percent()
    fail = max(5, min(25 + ctx.level * magic.learned(ch, ctx.sn), 95))
    if check > 3 // 2 * fail or check > 94:  # C's 3 / 2 is 1
        handler_game.act("$p shudders and explodes!", ch, obj, None, merc.TO_ROOM)
        handler_game.act("$p shudders and explodes!", ch, obj, None, merc.TO_CHAR)
        obj.extract()
        return
    if check > fail:
        handler_game.act("$p glows faintly but then fades.", ch, obj, None, merc.TO_ROOM)
        handler_game.act("$p glows faintly but nothing happens.", ch, obj, None, merc.TO_CHAR)
        return
    handler_game.act("$p glows brightly and then fades to a dull lustre.", ch, obj, None, merc.TO_ROOM)
    handler_game.act("$p glows brightly and then fades to a dull lustre.", ch, obj, None, merc.TO_CHAR)
    obj.affected = []
    obj.extra_flags &= ~(
        ExtraFlag.GLOW | ExtraFlag.HUM | ExtraFlag.MAGIC | ExtraFlag.INVIS | ExtraFlag.NO_DROP | ExtraFlag.NO_REMOVE
    )
    if armor:
        obj.enchanted = False


@api.spell(
    "tsunami",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=576,
    min_mana=30,
    beats=12,
    noun_damage="raging tidal wave",
    msg_off="!Tsunami!",
    msg_obj="",
)
def spell_tsunami(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6033-6063: a wave at all but one's group, on water only.
    KBK checks no is_safe here."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    room = ch.in_room
    if room is None or room.sector_type not in (merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM):
        ch.send("You need to be on water to do that.\n")
        return
    handler_game.act("$n raises $s arms and causes the waters to rise up in violence.", ch, None, None, merc.TO_ROOM)
    ch.send("You call upon the water around you to surge at your foes.\n")
    for vch in magic.people(room):
        if not magic.still_here(vch, room) or vch.is_same_group(ch):
            continue
        dam = game_utils.dice(level, 11)
        if handler_magic.saves_spell(level, vch, merc.DAM_DROWNING):
            dam //= 2
        if handler_magic.saves_spell(level, vch, merc.DAM_DROWNING):
            dam //= 2
        fight.damage(ch, vch, dam, ctx.sn, merc.DAM_DROWNING, True)
    handler_game.act("$n's tsunami washes past and subsides.", ch, None, None, merc.TO_ROOM)
    ch.send("Your tsunami washes past and subsides.\n")


@api.spell(
    "earthmaw",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=577,
    min_mana=30,
    beats=24,
    noun_damage="earthmaw",
    msg_off="!earthmaw!",
    msg_obj="",
)
def spell_earthmaw(ctx: api.SpellCtx) -> None:
    """KBK magic.c 5994-6031. DAM_EARTH is KBK's damage type 21, which the
    engine's check_immune does not know yet (KBK takes it as bash)."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    if room.sector_type in (merc.SECT_AIR, merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM):
        ch.send("You can't do that in this environment.\n")
        return
    handler_game.act("$n sunders the ground beneath $N.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n sunders the ground beneath you.", ch, None, victim, merc.TO_VICT)
    handler_game.act("You sunder the ground beneath $N.", ch, None, victim, merc.TO_CHAR)
    if magic.check_spellcraft(ch, ctx.sn):
        dam = magic.spellcraft_dam(level, 10)
    else:
        dam = game_utils.dice(level, 10)
    dam += game_utils.dice(level, 3)
    save_num = 1 if handler_magic.saves_spell(level + 5, victim, merc.DAM_BASH) else 0
    if save_num == 0:
        handler_game.act("$n cries out as $s is crushed savagely within the rift!", victim, None, None, merc.TO_ROOM)
        victim.send("You fall into the rift and scream in agony as it crushes you!\n")
        fight.damage(ch, victim, dam, ctx.sn, DAM_EARTH, True)
        return
    dam = game_utils.c_div(dam, save_num * 2)
    fight.damage(ch, victim, dam, ctx.sn, DAM_EARTH, True)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


@api.spell(
    "windwall",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=578,
    min_mana=20,
    beats=24,
    noun_damage="air blast",
    msg_off="You rub the dirt and dust from your eyes.",
    msg_obj="",
)
def spell_windwall(ctx: api.SpellCtx) -> None:
    """KBK magic.c 5643-5706. KBK spares one of the caster's cabal
    (is_same_cabal): cabal 0, none, is not independent in KBK's
    cabal_table, so a caster in no cabal spares all others in none, as in
    KBK. DAM_WIND is KBK's damage type 22 (see _wind_immune)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    room = ch.in_room
    af = handler.init_affect(
        ctx.sn, level, game_utils.number_range(0, 1), merc.APPLY_HITROLL, -3, AffectFlag.BLIND, aftype=state.AFT_SPELL
    )
    ch.send("You raise a violent wall of wind to strike your foes.\n")
    handler_game.act("$n raises a violent wall of wind, sending debri flying!", ch, None, None, merc.TO_ROOM)
    dam = game_utils.dice(level, 6)
    for vch in magic.people(room):
        if not magic.still_here(vch, room):
            continue
        if vch.is_same_group(ch) or fight_engine.is_safe(ch, vch):
            continue
        if state.char(ch).cabal == state.char(vch).cabal:  # KBK handler.c is_same_cabal 393-399
            continue
        if _wind_immune(vch) == merc.IS_IMMUNE:
            continue
        magic.yell_at(ch, vch)
        if (
            game_utils.number_range(0, 1) == 0
            and not handler_magic.saves_spell(level, vch, merc.DAM_BASH)
            and not vch.is_affected("windwall")
        ):
            handler_game.act("$n appears blinded by the debris.", vch, None, None, merc.TO_ROOM)
            vch.affect_add(af)
        fight.damage(ch, vch, dam, ctx.sn, DAM_WIND, True)
        thrown = game_utils.number_percent() > 50
        if thrown and magic.still_here(vch, room):
            handler_game.act("$n is thrown wildly to the ground by the air blast!", vch, None, None, merc.TO_ROOM)
            vch.send("You are thrown down by the air blast!\n")
            vch.affect_strip("fly")
            state_checks.WAIT_STATE(vch, merc.PULSE_VIOLENCE)


@api.spell(
    "drain",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=579,
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="!Drain!",
    msg_obj="",
)
def spell_drain(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6065-6139: a magic item gives its power as mana. As in
    KBK, the chance to fail is 95 times the skill (so only one with none
    fails), and one who fails is told both lines and still gains the mana;
    KBK frees the item twice there, here it goes once."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch = ctx.ch
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.equipped_to:
        ch.send("You can't do that on a worn object.\n")
        return
    if not obj.extra_flags & ExtraFlag.MAGIC:
        ch.send("That item is not magical.\n")
        return
    kind = obj.item_type
    if kind == merc.ITEM_LIGHT:
        drain = 9 if obj.value[2] == -1 else 4
    elif kind in (merc.ITEM_SCROLL, merc.ITEM_WAND, merc.ITEM_STAFF):
        drain = game_utils.c_div(int(obj.value[0]), 10)
    elif kind == merc.ITEM_WEAPON:
        drain = game_utils.c_div(int(obj.value[1]) + int(obj.value[2]), 3)
    elif kind == merc.ITEM_TREASURE:
        drain = 4
    elif kind == merc.ITEM_ARMOR:
        drain = 12
    elif kind == merc.ITEM_POTION:
        drain = 5
    else:
        logger.error("BUG: Invalid item drain type: %s.", kind)
        drain = 1
    for paf in obj.affected:
        if merc.APPLY_NONE < paf.location < merc.APPLY_SEX or paf.location in (merc.APPLY_HITROLL, merc.APPLY_DAMROLL):
            drain += paf.modifier
    drain *= game_utils.dice(3, 3)
    drain *= game_utils.c_div(obj.level, 2)
    drain = min(drain, 200)
    fail = 95 * magic.learned(ch, ctx.sn)
    handler_game.act("$p vaporises in a flash of light!", ch, obj, None, merc.TO_ROOM)
    if game_utils.number_percent() > fail:
        handler_game.act(
            "$p vaporises in a flash of light but you fail to channel the energy.", ch, obj, None, merc.TO_CHAR
        )
    handler_game.act(
        "$p vaporises in a flash of light and you feel the energy surge through you.", ch, obj, None, merc.TO_CHAR
    )
    obj.extract()
    ch.mana = min(ch.mana + drain, ch.max_mana)


@api.spell(
    "disenchant armor",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=580,
    min_mana=50,
    beats=36,
    noun_damage="",
    msg_off="!Disenchant!",
    msg_obj="",
)
def spell_disenchant_armor(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6193-6246. KBK's 3 / 2 is 1 in C, so a roll past the
    chance always explodes the armor; its "glows faintly" lines are never
    reached, as in KBK."""
    _disenchant(ctx, merc.ITEM_ARMOR, "But that item is not a piece of armor.\n", True)


@api.spell(
    "disenchant weapon",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=581,
    min_mana=50,
    beats=36,
    noun_damage="",
    msg_off="!Disenchant!",
    msg_obj="",
)
def spell_disenchant_weapon(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6141-6191: as disenchant armor (and as KBK, the weapon
    keeps its enchanted mark)."""
    _disenchant(ctx, merc.ITEM_WEAPON, "But that item is not a weapon.\n", False)


@api.spell(
    "cone of cold",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=585,
    min_mana=30,
    beats=12,
    noun_damage="blast of cold",
    msg_off="",
    msg_obj="",
)
def spell_cone_of_cold(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6340-6389: all but one's group; no is_safe, as KBK."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch = ctx.ch
    room = ch.in_room
    handler_game.act("$n creates a freezing blast of air!", ch, None, None, merc.TO_ROOM)
    ch.send("You draw heat from the room to create a blast of freezing air!\n")
    level = max(0, min(ctx.level, len(CONE_OF_COLD) - 1))
    dam = game_utils.number_range(CONE_OF_COLD[level] // 2, CONE_OF_COLD[level] * 2)
    for vch in magic.people(room):
        if not magic.still_here(vch, room) or vch.is_same_group(ch):
            continue
        magic.yell_at(ch, vch)
        tmp_dam = dam // 2 if handler_magic.saves_spell(level, vch, merc.DAM_COLD) else dam
        fight.damage(ch, vch, tmp_dam, ctx.sn, merc.DAM_COLD, True)


@api.spell(
    "protective shield",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=571,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="Your protective shield fades away.",
    msg_obj="",
)
def spell_protective_shield(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6391-6414. Bash and the other blows that knock one down
    read it (commands/skills_fight_b.py and others)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_affected(ctx.sn):
        ch.send("You are already protected by a protective shield.\n")
        return
    aftype = state.AFT_COMMUNE if magic.class_kind(ch) == "communer" else state.AFT_SPELL  # extra.c get_spell_aftype
    af = handler.init_affect(
        ctx.sn, ctx.level, 3 + ctx.level // 9, aftype=aftype, msg="grants immunity to most bashing attempts"
    )
    ch.affect_add(af)
    handler_game.act("$n is surrounded by a protective shield.", ch, None, None, merc.TO_ROOM)
    ch.send("You are surrounded by a protective shield.\n")


@api.spell(
    "timestop",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=586,
    min_mana=100,
    beats=48,
    noun_damage="",
    msg_off="Everything around you starts moving fast again.",
    msg_obj="",
)
@api.spell(
    "timestop spell",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=100,
    beats=48,
    noun_damage="",
    msg_off="You are once again able to interfere with time.",
    msg_obj="",
)
def spell_timestop(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6450-6503. KBK's gsn_timestop_done is "timestop spell":
    a day before one may stop time again. Who is frozen has "timestop" for a
    tick; what it stops is in the code that reads it."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if ch.is_affected("timestop spell"):
        ch.send("The Gods prevent you from rupturing the fabric of time in such periodic bursts.\n")
        return
    done = handler.init_affect("timestop spell", level, 24, aftype=state.AFT_SPELL, msg="restricts casting of Timestop")
    ch.affect_add(done)
    af = handler.init_affect("timestop", level, 1, aftype=state.AFT_SPELL, msg="restricts all movement")
    ch.send("You draw upon the essence of time, causing a temporal break!\n")
    handler_game.act(
        "The room shifts and warps as $n ruptures the flow of time within it!\n", ch, None, None, merc.TO_ROOM
    )
    ch.send("You feel a strange sensation as time flows in all directions around you.\n")
    room = ch.in_room
    for vch in magic.people(room):
        if vch is ch or not magic.still_here(vch, room) or fight_engine.is_safe(ch, vch):
            continue
        if vch.is_affected("timestop"):
            continue
        if handler_magic.saves_spell(level, vch, merc.DAM_OTHER):
            vch.send("You feel a strange sensation as time flows in all directions around you.\n")
        else:
            vch.send("You feel a strange sensation as everything around you freezes in time.\n")
            handler_game.act("$n appears to suddenly stop and freeze in time!", vch, None, None, merc.TO_ROOM)
            vch.send("You feel yourself suddenly slow down then everything stops.\n")
            vch.affect_add(af)


@api.spell(
    "consecrate",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=589,
    min_mana=90,
    beats=60,
    noun_damage="",
    msg_off="You feel holy enough to consecrate more ground.",
    msg_obj="",
)
def spell_consecrate(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6505-6581: a room without recall gets the consecrated
    flag. As in KBK, nothing takes the flag away again."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    if ch.is_affected("consecrate"):
        ch.send("You do not feel up to purging a room yet.\n")
        return
    consecrated = state.flag(RoomFlag, "consecrated")
    if room.room_flags & state.flag(RoomFlag, "no_consecrate"):
        ch.send("This room cannot be consecrated.\n")
        return
    if room.room_flags & consecrated:
        ch.send("This room is already consecrated.\n")
        return
    if not room.room_flags & RoomFlag.NO_RECALL:
        ch.send("This room is not in need of holy blessing.\n")
        return
    chance = ch.level + game_utils.c_div(magic.learned(ch, ctx.sn), 2)
    count = 0
    for door in range(6):
        pexit = room.exit[door]
        there = instance.rooms.get(pexit.to_room) if pexit is not None and pexit.to_room is not None else None
        if there is None or there is room:
            continue
        if there.room_flags & RoomFlag.NO_RECALL:
            count += 1
    chance -= count * 10
    handler_game.act("$n gestures around the room and utters a blessing of holy rights.", ch, None, None, merc.TO_ROOM)
    ch.send("You chant a blessing and give the divine somatic motions of consecration.\n")
    if game_utils.number_percent() > chance:
        handler_game.act("You feel the atmosphere lighten for a moment but it passes.", ch, None, None, merc.TO_ROOM)
        ch.send("Your holy rights are invoked but fail to affect the room's evil.\n")
        return
    handler_game.act("The atmosphere in the room lightens.", ch, None, None, merc.TO_ROOM)
    ch.send("You succeed in consecrating the ground for a brief period!\n")
    room.room_flags |= consecrated
    af = handler.init_affect(
        "consecrate", ctx.level, 12, modifier=room.vnum, aftype=state.AFT_COMMUNE, msg="restricts consecration"
    )
    ch.affect_add(af)


@api.spell(
    "wither",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=590,
    min_mana=40,
    beats=12,
    noun_damage="withering",
    msg_off="Your skin begins to heal.",
    msg_obj="",
)
def spell_wither(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6583-6616: five saves, each 30 less damage."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected(ctx.sn):
        ch.send("Their flesh is already withered.\n")
        return
    dam = game_utils.dice(level, 9)
    saves = sum(1 for _ in range(5) if handler_magic.saves_spell(level + 1, victim, merc.DAM_NEGATIVE))
    dam -= saves * 30
    handler_game.act("You wither the flesh of $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n withers the flesh of $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n withers your flesh!", ch, None, victim, merc.TO_VICT)
    af = handler.init_affect(
        ctx.sn, level, level // 4, merc.APPLY_STR, -5, aftype=state.AFT_MALADY, owner=state.original_name(ch)
    )
    victim.affect_add(af)
    fight.damage(ch, victim, dam, ctx.sn, merc.DAM_NEGATIVE, True)


@api.spell(
    "shadowstrike",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=563,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="The shadowy arms grasping you fade away in a smokey haze.",
    msg_obj="",
)
def spell_shadowstrike(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6618-6654: two affects, -2 dexterity and the hold.
    do_cast reads the hold (a cast may fail)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character (see SpellCtx.target)
    if victim.is_affected("shadowstrike"):
        ch.send("They are already held by shadowy arms.\n")
        return
    if handler_magic.saves_spell(level + 7, victim, merc.DAM_OTHER):
        handler_game.act(
            "A pair of misty arms fade into existence around $n, but fail to constrict him.",
            victim,
            None,
            None,
            merc.TO_ROOM,
        )
        handler_game.act(
            "A pair of misty arms fade into existence around you, but you deftly avoid them.",
            victim,
            None,
            None,
            merc.TO_CHAR,
        )
        return
    owner = state.original_name(ch)
    victim.affect_add(
        handler.init_affect("shadowstrike", level, level // 10, merc.APPLY_DEX, -2, aftype=state.AFT_SPELL, owner=owner)
    )
    victim.affect_add(
        handler.init_affect("shadowstrike", level, level // 10, aftype=state.AFT_SPELL, msg="restricts motion", owner=owner)
    )
    handler_game.act("A pair of intangible arms form beside $n and embrace him.", victim, None, None, merc.TO_ROOM)
    handler_game.act("A pair of intangible arms form beside you and embrace you!", victim, None, None, merc.TO_CHAR)
    ch.send("They have been trapped by shadowy arms.\n")


@api.spell(
    "shadowself",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=619,
    min_mana=20,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_shadowself(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7210-7245: one's shadow, a mob that bears one's name. Its
    master is set, and it follows nobody (KBK adds no follower)."""
    ch = ctx.ch
    for check in list(instance.npcs.values()):
        if check.vnum == MOB_VNUM_SHADOW and check.name.lower() == ch.name.lower():
            ch.send("Your shadow is already seperated from you.\n")
            return
    ch.send("You sever your shadow and give it substance.\n")
    handler_game.act("The shadows around $n seem to shift and take form....", ch, None, None, merc.TO_ROOM)
    shadow = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_SHADOW])
    shadow.alignment = -1000
    shadow.max_hit = 1
    shadow.hit = 1
    shadow.name = ch.name
    shadow.short_descr = ch.name
    shadow.long_descr = "%s is here.\n" % ch.name
    shadow.description = shadow.description.replace("%s", ch.name, 1)  # sprintf(buf, description, ch->name)
    cast("Room", ch.in_room).put(shadow)  # Room: a caster stands somewhere
    shadow.master = ch.instance_id


@api.spell(
    "nightwalk",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=561,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_nightwalk(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7731-7750: a step into the plane of night (room 2900)."""
    ch = ctx.ch
    ids = instance.instances_by_room.get(ROOM_VNUM_NIGHTWALK)
    there = instance.rooms[ids[0]] if ids else None
    chance = ctx.level + 30
    if game_utils.number_percent() > chance or there is None:
        ch.send("You fail to enter the planes of night.\n")
        return
    handler_game.act("$n is surrounded in shadows and disappears!.", ch, None, None, merc.TO_ROOM)
    ch.send("You overcome your ties to the material plane and step into the shadow world.\n")
    cast("Room", ch.in_room).get(ch)  # Room: a caster stands somewhere
    there.put(ch)
    handler_game.act("$n fades into existence.", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")


@api.spell(
    "lightshield",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=813,
    min_mana=20,
    beats=18,
    noun_damage="",
    msg_off="The glow of purity surrounding you fades.",
    msg_obj="",
)
def spell_lightshield(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8795-8836: armor 2 * AC_PER_ONE_PERCENT_DECREASE_DAMAGE
    (-150), and better saves with infravision. Only the good may have it
    (KBK's IS_GOOD: any alignment above 0)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast(
        "Living", ctx.target
    )  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character (see SpellCtx.target)
    if not state.is_good(victim):
        if victim is ch:
            ch.send("You are not pure enough to receive the gift of light.\n")
        else:
            handler_game.act("$N is not pure enough to receive the gift of light.", ch, None, victim, merc.TO_CHAR)
        return
    if victim.is_affected(ctx.sn):
        if victim is ch:
            ch.send("You are already protected.\n")
        else:
            handler_game.act("$N is already protected.", ch, None, victim, merc.TO_CHAR)
        return
    victim.affect_add(
        handler.init_affect(ctx.sn, level, level, merc.APPLY_AC, int(2 * AC_PER_ONE_PERCENT), aftype=state.AFT_SPELL)
    )
    victim.affect_add(
        handler.init_affect(
            ctx.sn,
            level,
            level,
            merc.APPLY_SAVING_SPELL,
            game_utils.c_div(-level, 10),
            AffectFlag.INFRARED,
            aftype=state.AFT_SPELL,
        )
    )
    victim.send("You are surrounded by a glowing afflatus of purity.\n")
    if ch is not victim:
        handler_game.act("$N is surrounded by a glowing afflatus of purity.", ch, None, victim, merc.TO_CHAR)


@api.spell(
    "wrath of purity",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=751,
    min_mana=30,
    beats=12,
    noun_damage="wrath of purity",
    msg_off="",
    msg_obj="",
)
def spell_wrath_of_purity(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8838-8874: holy damage to each evil one not of one's group.
    KBK draws number_range(0, 2) for the yell, whose two words are the same."""
    fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    room = ch.in_room
    dam = game_utils.dice(level, 18)
    for vch in magic.people(room):
        if not magic.still_here(vch, room) or vch.is_same_group(ch) or not state.is_evil(vch):
            continue
        if not ch.is_npc() and not vch.is_npc() and (ch.fighting is None or vch.fighting is None):
            game_utils.number_range(0, 2)
            buf = "Help! %s has called the wrath of purity upon me!" % state_checks.PERS(ch, vch)
            if vch is not ch:
                magic.myell(vch, buf)
        saved = handler_magic.saves_spell(level, vch, merc.DAM_HOLY)
        fight.damage(ch, vch, dam // 2 if saved else dam, ctx.sn, merc.DAM_HOLY, True)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)
