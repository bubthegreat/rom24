"""KBK magic.c spells, part spells_magicA (3 of 6)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, ExtraFlag, ImmFlag, PlrFlag, RoomFlag, WeaponFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 838-855, 1297, 1422-1425, 1766, 2015.
MOB_VNUM_FIRE_ELEMENTAL, MOB_VNUM_WATER_ELEMENTAL, MOB_VNUM_AIR_ELEMENTAL, MOB_VNUM_EARTH_ELEMENTAL = (
    2902,
    2903,
    2904,
    2905,
)
ELEMENTALS = (MOB_VNUM_FIRE_ELEMENTAL, MOB_VNUM_AIR_ELEMENTAL, MOB_VNUM_EARTH_ELEMENTAL, MOB_VNUM_WATER_ELEMENTAL)
MOB_VNUM_DRAGON = 2913
OBJ_VNUM_AVENGER = 2906
OBJ_VNUM_ARCPOTION, OBJ_VNUM_ARCSCROLL, OBJ_VNUM_ARCWAND, OBJ_VNUM_ARCSTAFF = 2920, 2921, 2922, 2923
ROOM_VNUM_VENUEPORT = 9302
MIN_LEVEL_TO_PK = 10
LIBRARY_GUARDIAN = 4406  # an object that bites back (magic.c 6672)


def _can_pk(ch: Living, victim: Living) -> bool:
    """KBK handler.c can_pk 1089-1108 (as commands/cmds_info_who.py can_pk,
    which a spell file cannot import). KBK's ghost is this pack's ghost."""
    if ch is victim:
        return True
    state = api.pack_module("kbk/lib/state.py")
    if ch.is_npc() or victim.is_npc() or state.char(ch).ghost or state.char(victim).ghost:
        return False
    if ch.level < MIN_LEVEL_TO_PK or victim.level < MIN_LEVEL_TO_PK:
        return False
    return not state.char(victim).newbie and not state.char(ch).newbie


def _guild_room(room: Room) -> bool:
    """KBK room->guild != 0: a class's guild room. The area converter keeps
    no room's guild, so a room counts when a class lists it among its
    guild_rooms (KBK's class_table rooms)."""
    return any(room.vnum in guild.guild_rooms for guild in const.guild_table.values())


def _un_earthfade(ch: Living) -> None:
    """KBK act_move.c un_earthfade 2351-2364."""
    if ch.is_affected("earthfade"):
        ch.affect_strip("earthfade")
        handler_game.act("$n slowly emerges from the ground.", ch, None, None, merc.TO_ROOM)
        ch.send("You slowly emerge from the ground.\n")
        state_checks.WAIT_STATE(ch, 8)


def _move(ch: Living, room: Room) -> None:
    """KBK char_from_room, then char_to_room."""
    cast("Room", ch.in_room).get(ch)
    room.put(ch)


@api.spell(
    "curse weapon",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=771,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_curse_weapon(ctx: api.SpellCtx) -> None:
    """KBK magic.c 8386-8644. KBK works out a chance to fail from the
    weapon's bonuses, then throws it away for number_range(5, 95); only
    whether it has this spell's hitroll and damroll is kept."""
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.item_type != merc.ITEM_WEAPON:
        ch.send("That isn't a weapon.\n")
        return
    if obj.equipped_to is not None:
        ch.send("You must be carrying the weapon to curse it.\n")
        return
    if magic.is_affected_obj(obj, "unholy bless"):
        ch.send("The unholy aura surrounding that prevents you.\n")
        return
    affected = list(obj.affected)
    if not obj.enchanted:
        affected = list(instance.item_templates[obj.vnum].affected) + affected
    hit_found = any(paf.location == merc.APPLY_HITROLL and paf.type == sn for paf in affected)
    dam_found = any(paf.location == merc.APPLY_DAMROLL and paf.type == sn for paf in affected)
    fail = game_utils.number_range(5, 95)
    result = game_utils.number_percent()
    if result < fail // 4:  # destroyed
        handler_game.act("$p shivers violently and explodes!", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p shivers violently and explodes!", ch, obj, None, merc.TO_ROOM)
        obj.extract()
        return
    if result < fail // 2:  # disenchanted
        handler_game.act("$p is surrounded in a sickly red aura, then fades.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p is surroudned in a sickly red aura, then fades.", ch, obj, None, merc.TO_ROOM)
        obj.enchanted = True
        obj.affected[:] = []
        obj.extra_flags &= ~(
            ExtraFlag.GLOW | ExtraFlag.HUM | ExtraFlag.MAGIC | ExtraFlag.INVIS | ExtraFlag.NO_DROP | ExtraFlag.NO_REMOVE
        )
        return
    if result <= fail:
        ch.send("Nothing seemed to happen.\n")
        return
    if not obj.enchanted:
        obj.enchanted = True
        for paf in instance.item_templates[obj.vnum].affected:
            obj.affected.insert(
                0,
                handler_game.AFFECT_DATA(
                    where=paf.where,
                    type=max(0, paf.type) if isinstance(paf.type, int) else paf.type,
                    level=paf.level,
                    duration=paf.duration,
                    location=paf.location,
                    modifier=paf.modifier,
                    bitvector=paf.bitvector,
                ),
            )
    af = magic.affect(sn, level, -1, modifier=-1, where=merc.TO_OBJECT)
    mod2 = game_utils.number_range(0, 6)
    if mod2 < 5:
        af.location = (merc.APPLY_STR, merc.APPLY_DEX, merc.APPLY_CON, merc.APPLY_INT, merc.APPLY_WIS)[mod2]
    elif mod2 == 5:
        af.modifier = -game_utils.number_range(5, 20)
        af.location = merc.APPLY_HIT
    else:
        af.location = merc.APPLY_MANA
        af.modifier = -game_utils.number_range(5, 20)
    if result <= 100 - level // 5:  # success
        handler_game.act("$p glows with a sickly green aura.", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows with a sickly green aura.", ch, obj, None, merc.TO_ROOM)
        if game_utils.number_percent() < 20:
            obj.affect_add(af)
        added = 2
    else:  # exceptional
        handler_game.act("$p burns a fierce red!", ch, obj, None, merc.TO_CHAR)
        handler_game.act("$p glows a brillant blue!", ch, obj, None, merc.TO_ROOM)
        obj.affect_add(af)
        obj.extra_flags |= ExtraFlag.NO_REMOVE
        added = 4
    if game_utils.number_percent() <= 25 and obj.extra_flags & ExtraFlag.HUM:
        obj.extra_flags &= ~(ExtraFlag.HUM | ExtraFlag.GLOW)
    if game_utils.number_percent() <= 25 and obj.extra_flags & ExtraFlag.GLOW:
        obj.extra_flags &= ~ExtraFlag.GLOW
    # KBK then sets the level to UMIN(LEVEL_HERO - 1, obj->level): no change.
    for location, found, where in (
        (merc.APPLY_DAMROLL, dam_found, merc.TO_OBJECT),
        (merc.APPLY_HITROLL, hit_found, merc.TO_AFFECTS),  # KBK's new_affect leaves this one's where at 0
    ):
        if found:
            for paf in obj.affected:
                if paf.location == location and paf.type == sn:
                    paf.modifier += added
                    paf.level = max(paf.level, level)
        else:
            obj.affected.insert(0, magic.affect(sn, level, -1, location, added, where=where))


@api.spell(
    "bless weapon",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=621,
    min_mana=150,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_bless_weapon(ctx: api.SpellCtx) -> None:
    """KBK magic.c 7350-7525. The sword becomes a holy avenger (2906) that
    its caster owns (KBK's weapon flags avenger, shadowbane and lightbringer:
    flags/spells_magicA_flags.py)."""
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if obj.item_type != merc.ITEM_WEAPON or obj.value[0] != "sword":
        ch.send("You can only bless a sword for divine empowerment.\n")
        return
    if state.weapon_stat(obj, "avenger"):
        ch.send("It is already empowered by holy blessing.\n")
        return
    two_hands = bool(obj.weapon_flags & WeaponFlag.TWO_HANDED)
    fail = 275 - magic.learned(ch, sn) - 3 * ch.level
    if obj.extra_flags & ExtraFlag.EVIL:
        fail += 200
    if obj.extra_flags & ExtraFlag.BLESS:
        fail -= 20
    if obj.extra_flags & ExtraFlag.GLOW:
        fail -= 10
    fail -= game_utils.c_div((int(obj.value[2]) + 1) * int(obj.value[1]), 2)
    result = game_utils.number_percent()
    if result < game_utils.c_div(fail, 3):
        handler_game.act("$p flares blindingly... and vaporises!", ch, obj, None, merc.TO_ROOM)
        handler_game.act("$p flares blindingly... and vaporises!", ch, obj, None, merc.TO_CHAR)
        obj.extract()
        return
    if result < fail:
        ch.send("Nothing seemed to happen.\n")
        return
    handler_game.act("$p flares blindingly and a divine power seems to flow into it!", ch, obj, None, merc.TO_CHAR)
    handler_game.act("$p flares a brilliant white and appears more perfect!", ch, obj, None, merc.TO_ROOM)
    if level < 46:
        number, size = 5, 9
    elif level < 47:
        number, size = 13, 3
    elif level < 48:
        number, size = 6, 8
    elif level < 50:
        number, size = 8, 6
    else:
        number, size = 6, 9
    dam_bonus = hit_bonus = ch.level // 8
    avenger = object_creator.create_item(instance.item_templates[OBJ_VNUM_AVENGER], 0)
    avenger.value[1] = number
    avenger.value[2] = size
    avenger.weight = obj.weight
    af = magic.affect(sn, level, -1, merc.APPLY_HITROLL, dam_bonus, where=merc.TO_OBJECT, aftype=state.AFT_SPELL)
    avenger.affect_add(af)
    af.location, af.modifier = merc.APPLY_DAMROLL, hit_bonus
    avenger.affect_add(af)
    type_name = ("Peacekeeper", "Lightbringer", "Shadowbane")[game_utils.number_range(0, 2)]
    kind = "a claymore" if two_hands else "a longsword"
    avenger.short_descr = "%s named '%s'" % (kind, type_name)
    if type_name == "Peacekeeper":
        af.location, af.modifier = merc.APPLY_AC, -20
        avenger.affect_add(af)
    if type_name == "Lightbringer":
        af.location, af.modifier = merc.APPLY_HIT, 25
        avenger.affect_add(af)
        avenger.weapon_flags |= state.flag(WeaponFlag, "lightbringer")
    if type_name == "Shadowbane":
        avenger.weapon_flags |= state.flag(WeaponFlag, "shadowbane")
    if two_hands:
        avenger.weapon_flags |= WeaponFlag.TWO_HANDED
    avenger.owner = ch.name
    ch.put(avenger)
    obj.extract()


@api.spell(
    "brew",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=598,
    min_mana=35,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_brew(ctx: api.SpellCtx) -> None:
    """KBK magic.c 6656-7016. A spell slot of the made item holds the spell's
    name, "" where KBK holds -1 (none); a wand's or staff's charges stay
    numbers."""
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    obj = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object (see SpellCtx.target)
    if ch.is_affected(sn):
        ch.send("You cannot brew another item so soon.\n")
        return
    if obj.equipped_to is not None:
        ch.send("You must carry your components.\n")
        return
    if obj.vnum == LIBRARY_GUARDIAN:
        handler_game.act("With a slight growl $p says, 'Hey, don't brew me!", ch, obj, None, merc.TO_ROOM)
        handler_game.act("With a slight growl $p says, 'Hey, don't brew me!", ch, obj, None, merc.TO_CHAR)
        mob = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_DRAGON])
        mob.max_hit = mob.hit = 400
        mob.damroll, mob.hitroll, mob.level = 14, 10, 20
        cast("Room", ch.in_room).put(mob)
        magic.myell(ch, "Help! I'm being attacked by the library guardian!")
        fight.multi_hit(mob, ch, merc.TYPE_UNDEFINED)
        return
    result = game_utils.number_percent()
    if result < 50 - level // 2:
        ch.send("Your alchemy process causes a small explosion!\n")
        handler_game.act("BANG!  A small explosion errupts in $N's face.", ch, None, ch, merc.TO_ROOM)
        obj.extract()
        return
    result -= obj.level // 2 + (ch.perm_stat[merc.STAT_INT] - 20) * 3

    def spell(name: str) -> str:
        return handler_magic.skill_lookup(name) or ""

    value: list[int | str] = [level, "", "", "", ""]
    success = 0  # FAIL, POTION, SCROLL, WAND, STAFF
    kind = obj.item_type
    if kind == merc.ITEM_LIGHT:
        success = 1
        if result > 60 or obj.level < 10:
            value[1:4] = [spell("detect evil"), spell("detect good"), spell("detect magic")]
        elif result > 40 or obj.level < 30:
            success = 3
            value[3] = spell("know alignment")
        else:
            value[1] = spell("detect invis")
    if kind == merc.ITEM_MAP:
        success = 2
        if result > 80 or obj.level < 5:
            value[1] = spell("infravision")
        elif result > 60 or obj.level < 15:
            value[1] = spell("teleport")
        elif result > 35:
            value[1] = spell("bless")
        else:
            value[1] = spell("word of recall")
    if kind == merc.ITEM_WEAPON:
        result += obj.level // 2
        if obj.level < 40:
            value[0] = level // 2 + obj.level // 2
        if result > 60 or obj.level < 25:
            success, value[3] = 3, spell("lightning bolt")
        elif result > 40 or obj.level < 10:
            success, value[3] = 3, spell("colour spray")
        elif result > 30:
            success, value[1] = 2, spell("fireball")
        else:
            success, value[1] = 1, spell("fireball")
    if kind == merc.ITEM_ARMOR:
        success = 1
        value[0] = level * 2 // 3
        if result > 80:
            value[1] = spell("armor")
        elif result > 60:
            value[1] = spell("shield")
        elif result > 40 or obj.level < 20:
            value[1], value[2] = spell("armor"), spell("shield")
        elif result > 20:
            if ch.alignment > 333:
                value[1] = spell("protection evil")
            elif ch.alignment < -333:
                value[1] = spell("protection good")
            elif result > 15:
                value[0] = level
                value[1:4] = [spell("armor"), spell("shield"), spell("stone skin")]
        else:
            value[1] = spell("sanctuary")
    if kind == merc.ITEM_KEY:
        success = 2 if result > 30 or obj.level < 5 else 1
        value[1] = spell("pass door")
    if kind == merc.ITEM_CONTAINER:
        if result > 70 or obj.level < 30:
            success = 2
            value[1:5] = [spell("create food")] * 4
        elif result > 40:
            success = 1
            value[1:5] = [spell("create food")] * 4
        else:
            success, value[3] = 4, spell("create food")
    if kind == merc.ITEM_DRINK_CON:
        success, value[1] = 1, spell("create spring")
    if kind == merc.ITEM_TRASH:
        success = 3
        if result > 80 or obj.level < 15:
            value[3] = spell("faerie fire")
        elif result > 60 or obj.level < 35:
            success, value[3] = 4, spell("faerie fog")
        elif result > 30:
            value[3] = spell("dispel magic")
        else:
            success, value[1] = 1, spell("cancellation")
    if kind == merc.ITEM_BOAT:
        success = 1
        value[1] = spell("refresh") if result > 50 or obj.level < 10 else spell("fly")
    if kind == merc.ITEM_TREASURE:
        success = 4
        if result > 60:
            value[3] = spell("giant strength")
        elif result > 45 or obj.level < 10:
            value[3] = spell("stone skin")
        elif result > 10 or obj.level < 15:
            value[3] = spell("frenzy")
        else:
            value[3] = spell("haste")
    if kind == merc.ITEM_CORPSE_NPC:
        result += obj.level // 2
        success = 3
        value[0] = level // 2 + obj.level // 3
        if result > 70 or obj.level < 20:
            value[3] = spell("chill touch")
        elif result > 55 or obj.level < 30:
            value[3] = spell("weaken")
        elif result > 40 or obj.level < 40:
            value[3] = spell("plague")
        elif result > 25 or obj.level < 55:
            value[3] = spell("energy drain")
        else:
            value[3] = spell("acid blast")
    if kind in (merc.ITEM_GEM, merc.ITEM_JEWELRY):
        success = 1
        result += obj.level // 2
        if result > 70:
            success = 0
        elif result > 40:
            value[1] = spell("cure disease")
        elif result > 25:
            value[1] = spell("cure poison")
        else:
            value[1] = spell("cure serious")
    made = {
        1: (OBJ_VNUM_ARCPOTION, "potion"),
        2: (OBJ_VNUM_ARCSCROLL, "scroll"),
        3: (OBJ_VNUM_ARCWAND, "wand"),
        4: (OBJ_VNUM_ARCSTAFF, "staff"),
    }
    if success in made:
        vnum, name = made[success]
        created = object_creator.create_item(instance.item_templates[vnum], 0)
        ch.send("You have created a %s.\n" % name)
        handler_game.act("$N has created a %s." % name, ch, None, ch, merc.TO_ROOM)
        if success >= 3:
            value[1] = value[2] = level // 5
        created.value[:] = value
        created.level = level
        created.value[0] = level
        ch.put(created)
    else:
        ch.send("Your alchemy process causes a small explosion!\n")
        handler_game.act("BANG!  A small explosion errupts in $N's face.", ch, None, ch, merc.TO_ROOM)
    ch.affect_add(magic.affect(sn, level, 8, aftype=state.AFT_POWER))
    obj.extract()


@api.spell(
    "venueport",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=558,
    min_mana=150,
    beats=12,
    noun_damage="",
    msg_off="You are once again ready to venueport.",
    msg_obj="",
)
def spell_venueport(ctx: api.SpellCtx) -> None:
    """KBK magic.c 1928-2022: the caster and the group with it go to another
    one. The group waits in the venueport room (9302) on the way, so the room
    it leaves and the room it comes to see it go and arrive. A room's guild is
    not kept by the area converter: a class's guild room (guild_rooms) counts
    as one. KBK's cabals are not here, so no cabal is down."""
    ch, level = ctx.ch, ctx.level
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    if ch.is_affected("insect swarm"):
        ch.send(
            "You attempt to transport yourself to safety but loose your concentration as you are bitten by yet "
            "another insect.\n"
        )
        return
    if state.cabal_down(ch, "arcana", True):
        return
    here = cast("Room", ch.in_room)
    victim = ch.get_char_world(handler_magic.target_name)
    if not _may_venue(ch, victim, level):
        ch.send("You failed.\n")
        return
    there = cast("Room", cast("Living", victim).in_room)  # _may_venue: a victim in a room
    if there is here:
        ch.send("You are already at that venue.\n")
        return
    venue = cast("Room", ctx.room_at(ROOM_VNUM_VENUEPORT))  # Room: KBK's skills area has it
    last_to_venue = ch
    numb = 1
    for group in magic.people(here):
        if not group.is_same_group(ch) or group.fighting is not None or group is ch:
            continue
        numb += 1
        group.affect_strip("ambush")
        group.send("You feel space and time rupture around you as everything shifts.\n")
        group.send("With a blinding flash of light you find yourself somewhere else!\n")
        group.send("\n")
        _move(group, there)
        handler_game.act("$n arrives suddenly!", group, None, None, merc.TO_ROOM)
        _move(group, venue)
        last_to_venue = group
        if group.is_affected("earthfade"):
            group.affect_strip("earthfade")
    handler_game.act("With a brilliant flash of light $n and $s friends disappear!", ch, None, None, merc.TO_ROOM)
    ch.send("You feel space and time rupture around you as everything shifts.\n")
    ch.send("With a blinding flash of light you find yourself somewhere else!\n")
    ch.send("\n")
    _move(ch, there)
    handler_game.act("$n arrives suddenly!", ch, None, None, merc.TO_ROOM)
    _un_earthfade(ch)
    if last_to_venue is ch:
        ch.do_look("auto")
        return
    for arrival in magic.people(last_to_venue.in_room):
        if arrival is not ch and arrival.is_same_group(ch):
            _move(arrival, there)
    for arrival in magic.people(ch.in_room):
        arrival.do_look("auto")
        numb -= 1
        if numb == 0:
            break


def _may_venue(ch: Living, victim: Living | None, level: int) -> bool:
    """KBK magic.c 1946: the tests of venueport, in KBK's order (a saving
    throw is rolled only when the tests before it pass)."""
    here = cast("Room", ch.in_room)
    if victim is None or victim is ch or victim.in_room is None:
        return False
    room = victim.in_room
    if here.room_flags & RoomFlag.NO_RECALL or not ch.can_see_room(room):
        return False
    if room.packs["kbk"].cabal not in ("", "arcana") or _guild_room(here) or _guild_room(room):
        return False
    if victim.is_npc() and victim.imm_flags & ImmFlag.SUMMON:
        return False
    if room.room_flags & (RoomFlag.SAFE | RoomFlag.PRIVATE | RoomFlag.SOLITARY | RoomFlag.NO_RECALL):
        return False
    if victim.level >= level + 9 or handler_magic.saves_spell(level, victim, merc.DAM_OTHER):
        return False
    return bool(victim.is_npc()) or _can_pk(ch, victim) or not bool(victim.act & PlrFlag.NOSUMMON)


@api.spell(
    "summon fire elemental",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=572,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You feel up to calling another fire elemental.",
    msg_obj="",
)
def spell_summon_fire_elemental(ctx: api.SpellCtx) -> None:
    """KBK magic.c 5709-5781."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch = ctx.ch
    if ch.is_affected(ctx.sn):
        ch.send("You can't call upon a fire elemental yet.\n")
        return
    if _too_many(ch, ch.level < 30, False, False):
        return
    room = cast("Room", ch.in_room)
    if room.sector_type in (merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM):
        ch.send("There is too much water here to summon a fire elemental.\n")
        return
    if handler_game.weather_info.sky > merc.SKY_CLOUDY and not room.room_flags & RoomFlag.INDOORS:
        ch.send("The weather is too wet to summon a fire elemental.\n")
        return
    elemental = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_FIRE_ELEMENTAL])
    elemental.max_hit = ch.max_hit - 1000
    elemental.damroll += 70
    _elemental_comes(
        ctx,
        elemental,
        "restricts the summoning of a fire elemental",
        "$n arrives in a column of searing flames.",
        "$n says, 'How dare you call me!?!",
        magic.learned(ch, ctx.sn),
    )


@api.spell(
    "summon earth elemental",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=573,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You feel up to calling another earth elemental.",
    msg_obj="",
)
def spell_summon_earth_elemental(ctx: api.SpellCtx) -> None:
    """KBK magic.c 5853-5922. At level 70 (a mob's or an object's casting)
    it obeys at 95% and only one may be called."""
    ch, level = ctx.ch, ctx.level
    state = api.pack_module("kbk/lib/state.py")
    slevel = state.skill(ch, ctx.sn)
    if level == 70:
        slevel = 95
    if ch.is_affected(ctx.sn):
        ch.send("You can't call upon an earth elemental yet.\n")
        return
    if _too_many(ch, ch.level < 30, level == 70, False):
        return
    if cast("Room", ch.in_room).sector_type in (merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM, merc.SECT_AIR):
        ch.send("You are not in an area with enough raw earth.\n")
        return
    elemental = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_EARTH_ELEMENTAL])
    elemental.max_hit = ch.max_hit + 2000
    elemental.damroll += 15
    _elemental_comes(
        ctx,
        elemental,
        "restricts the summoning of an earth elemental",
        "The earth rumbles and $n bursts out from the ground.",
        "You dare to call upon me!?!",
        slevel,
    )


@api.spell(
    "summon air elemental",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=574,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You feel up to calling another air elemental.",
    msg_obj="",
)
def spell_summon_air_elemental(ctx: api.SpellCtx) -> None:
    """KBK magic.c 5924-5992. KBK counts the elementals one leads here (the
    others: those one is master of)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    if ch.is_affected(ctx.sn):
        ch.send("You can't call upon an air elemental yet.\n")
        return
    if _too_many(ch, ch.level < 30, False, True):
        return
    elemental = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_AIR_ELEMENTAL])
    elemental.max_hit = ch.max_hit + game_utils.dice(level, 10)
    elemental.damroll += 45
    _elemental_comes(
        ctx,
        elemental,
        "restricts the summoning of an air elemental",
        "$n forms before you in a violent vortex of wind.",
        "$n says, 'You dare to call upon me!?!",
        magic.learned(ch, ctx.sn),
    )


@api.spell(
    "summon water elemental",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=575,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="You feel up to calling another water elemental.",
    msg_obj="",
)
def spell_summon_water_elemental(ctx: api.SpellCtx) -> None:
    """KBK magic.c 5783-5851."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    ch, level = ctx.ch, ctx.level
    if ch.is_affected(ctx.sn):
        ch.send("You can't call upon a water elemental yet.\n")
        return
    if _too_many(ch, ch.level < 30, False, False):
        return
    if cast("Room", ch.in_room).sector_type not in (merc.SECT_WATER_SWIM, merc.SECT_WATER_NOSWIM):
        ch.send("There is not enough water here to summon a water elemental.\n")
        return
    elemental = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_WATER_ELEMENTAL])
    elemental.max_hit = ch.max_hit + game_utils.dice(level, 10)
    elemental.damroll += 45
    _elemental_comes(
        ctx,
        elemental,
        "restricts the summoning of a water elemental",
        "Water surges around you as $n arrives.",
        "You dare to call upon me!?!",
        magic.learned(ch, ctx.sn),
    )


def _too_many(ch: Living, young: bool, only_one: bool, by_leader: bool) -> bool:
    """KBK magic.c 5719-5732 and the like: whether ``ch`` already controls
    as many elementals as it may (one below level 30, two below 37, else
    three). The air elemental counts those ``ch`` leads; the rest those it
    is master of."""
    count = 0
    for check in instance.characters.values():
        if check.is_npc() and cast("Npc", check).vnum in ELEMENTALS:
            if (check.leader if by_leader else check.master) == ch.instance_id:
                count += 1
    if (count == 1 and young) or (count == 2 and ch.level < 37) or count == 4 or (count == 1 and only_one):
        ch.send("You already control as many elementals as you can.\n")
        return True
    return False


def _elemental_comes(ctx: api.SpellCtx, elemental: Npc, msg: str, arrive: str, rebel: str, obeys: int) -> None:
    """KBK magic.c 5751-5780 and the like: the elemental's level, health and
    alignment, the caster's wait to call the next, and whether it obeys."""
    ch = ctx.ch
    state = api.pack_module("kbk/lib/state.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    fight = api.pack_module("kbk/lib/fight.py")
    elemental.level = 51
    elemental.hit = elemental.max_hit
    elemental.alignment = ch.alignment
    ch.affect_add(magic.affect(ctx.sn, ctx.level, 15, aftype=state.AFT_SPELL, msg=msg))
    cast("Room", ch.in_room).put(elemental)
    handler_game.act(arrive, elemental, None, None, merc.TO_ROOM)
    if game_utils.number_percent() > obeys:
        handler_game.act(rebel, elemental, None, None, merc.TO_ROOM)
        fight.multi_hit(elemental, ch, merc.TYPE_UNDEFINED)
        return
    handler_ch.add_follower(elemental, ch)
    elemental.leader = ch.instance_id
    elemental.affected_by |= AffectFlag.CHARM
