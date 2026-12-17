"""KBK magic.c spells that stock also has, whose KBK body differs (fly to
poison). Each takes the place of core's (override=True); with the pack off,
core's is back."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    comm,
    const,
    fight as engine_fight,
    flags,
    game_utils,
    handler_game,
    handler_magic,
    hooks,
    instance,
    merc,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ContainerFlag, ExtraFlag, ImmFlag, OffFlag, PlrFlag, RoomFlag, WeaponFlag
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_room import Room
    from rom24.living import Living

MOB_VNUM_RAGER = 5700  # KBK merc.h 869


@api.spell(
    "gate",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=83,
    min_mana=80,
    beats=12,
    noun_damage="",
    msg_off="!Gate!",
    msg_obj="",
    override=True,  # KBK: not in a fight, cabal rooms, pk and nosummon, saves for players, no pet goes along
)
def spell_gate(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_gate 3506-3550."""
    world = api.pack_module("kbk/lib/sys_world.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if ch.fighting is not None:
        ch.send("You can't concentrate enough.\n")
        return
    here = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    victim = ch.get_char_world(handler_magic.target_name)
    if victim is not None and victim.is_npc():
        if victim.res_flags & ImmFlag.SUMMON:
            level -= 5
        if victim.vuln_flags & ImmFlag.SUMMON:
            level += 5
    there = victim.in_room if victim is not None else None
    if (
        victim is None
        or victim is ch
        or there is None
        or not ch.can_see_room(there)
        or there.room_flags & state.flag(RoomFlag, "no_gate")
        or there.room_flags & RoomFlag.PRIVATE
        or (there.packs["kbk"].cabal and there.packs["kbk"].cabal != state.char(ch).cabal)
        or there.room_flags & RoomFlag.SOLITARY
        or here.room_flags & RoomFlag.NO_RECALL
        or victim.level >= level + 4
        or (not victim.is_npc() and not handler.can_pk(ch, victim) and victim.act & PlrFlag.NOSUMMON)
        or (not victim.is_npc() and handler_magic.saves_spell(level, victim, merc.DAM_OTHER))
        or (not victim.is_npc() and victim.level > merc.LEVEL_HERO)
        or (victim.is_npc() and victim.imm_flags & ImmFlag.SUMMON)
        or (victim.is_npc() and handler_magic.saves_spell(level, victim, merc.DAM_OTHER))
    ):
        ch.send("You failed.\n")
        return
    if there.packs["kbk"].cabal and there.packs["kbk"].cabal != state.char(victim).cabal:
        victim.send("You failed.\n")  # KBK tells the one sought, not the caster
        return
    if hooks.refused(ch, "cast", victim):
        return
    handler_game.act("$n steps through a gate and vanishes.", ch, None, None, merc.TO_ROOM)
    ch.send("You step through a gate and vanish.\n")
    here.get(ch)
    there.put(ch)
    handler_game.act("$n has arrived through a gate.", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")
    world.un_camouflage(ch)
    world.un_earthfade(ch)
    world.un_hide(ch)
    world.un_sneak(ch)


@api.spell(
    "haste",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=502,
    min_mana=30,
    beats=12,
    noun_damage="",
    msg_off="You feel yourself slow down.",
    msg_obj="",
    override=True,  # KBK: a monk hastes only itself, slow is only taken off, a duration of level/2
)
def spell_haste(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_haste 3599-3647."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if ch.is_pc and ch.guild is not None and ch.guild.name == "monk" and victim is not ch:
        ch.send("You are only able to enhance your own physical abilities.\n")
        return
    if (
        victim.is_affected(sn)
        or victim.is_affected(AffectFlag.HASTE)
        or (victim.is_npc() and cast("Npc", victim).off_flags & OffFlag.FAST)  # Npc: is_npc() on the line
    ):
        if victim is ch:
            ch.send("You can't move any faster!\n")
        else:
            handler_game.act("$N is already moving as fast as $E can.", ch, None, victim, merc.TO_CHAR)
        return
    if victim.is_affected(AffectFlag.SLOW):
        victim.send("You start moving at normal speed again.\n")
        handler_game.act("$n starts moving at normal speed again.", victim, None, None, merc.TO_ROOM)
        victim.affect_strip("slow")
        return
    modifier = 1 + (level >= 18) + (level >= 25) + (level >= 32)
    victim.affect_add(
        handler.init_affect(
            sn,
            level,
            level // 2,
            location=merc.APPLY_DEX,
            modifier=modifier,
            bitvector=AffectFlag.HASTE,
            aftype=state.AFT_SPELL,
            msg="increases likelihood of attacks and dexterity by %d" % modifier,
        )
    )
    victim.send("You feel yourself moving more quickly.\n")
    handler_game.act("$n is moving more quickly.", victim, None, None, merc.TO_ROOM)
    if ch is not victim:
        ch.send("Ok.\n")


@api.spell(
    "heat metal",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=516,
    min_mana=25,
    beats=18,
    noun_damage="spell",
    msg_off="!Heat Metal!",
    msg_obj="",
    override=True,  # KBK: the spell returns at once and does nothing
)
def spell_heat_metal(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_heat_metal 3662-3786. Its first statement is a bare
    ``return;``: the rest of the body (stock's) never runs, so the spell
    takes its mana and does nothing, and so it does here."""
    return


# KBK magic.c spell_identify 3878-3912: each weapon class's words.
_WEAPON_TYPES = {
    "exotic": "exotic",
    "sword": "sword",
    "dagger": "dagger",
    "spear": "spear/staff",
    "mace": "mace/club",
    "axe": "axe",
    "flail": "flail",
    "whip": "whip",
    "polearm": "polearm",
    "staff": "staff",
}


def _spell_name(value: int | str) -> str | None:
    """The spell a scroll, a potion, a pill, a wand or a staff holds
    (skill_table[value].name for 0 <= value < MAX_SKILL)."""
    if isinstance(value, str):
        return const.skill_table[value].name if value in const.skill_table else None
    if isinstance(value, int) and 0 <= value < len(const.skill_table):
        return list(const.skill_table.values())[value].name
    return None


@api.spell(
    "identify",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=53,
    min_mana=12,
    beats=18,
    noun_damage="",
    msg_off="!Identify!",
    msg_obj="",
    override=True,  # KBK: the weight whole, the material, the restrict flags, a staff of its own, no weight multiplier
)
def spell_identify(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_identify 3790-4037. ``buf`` is C's buffer: an
    object's affect at a location named "none" sends it again as it was."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    item = cast("Items", ctx.target)  # Items: a TAR_OBJ_INV spell's target is an object
    index = instance.item_templates[item.vnum]
    buf = "Object '%s' is type %s, extra flags %s.\nWeight is %d, value is %d, level is %d.\nMaterial is %s.\n" % (
        terminal.as_typed(item.name),
        item.item_type,
        flags.text(item.extra_flags),
        item.weight,
        item.cost,
        item.level,
        item.material,
    )
    ch.send(buf)
    buf = "restrict flags %s.\n" % api.pack_module("kbk/lib/remainder_helpers.py").restrict_bit_name(
        index.packs["kbk"].restrict
    )
    ch.send(buf)
    if item.item_type in (merc.ITEM_SCROLL, merc.ITEM_POTION, merc.ITEM_PILL):
        buf = "Level %d spells of:" % item.value[0]
        ch.send(buf)
        for value in item.value[1:5]:
            name = _spell_name(value)
            if name is not None:
                ch.send(" '%s'" % name)
        ch.send(".\n")
    elif item.item_type in (merc.ITEM_WAND, merc.ITEM_STAFF):
        buf = "Has %d charges of level %d" % (item.value[2], item.value[0])
        ch.send(buf)
        name = _spell_name(item.value[3])
        if name is not None:
            ch.send(" '%s'" % name)
        ch.send(".\n")
    elif item.item_type == merc.ITEM_DRINK_CON:
        liquid = const.liq_table.get(item.value[2])
        if liquid is not None:
            buf = "It holds %s-colored %s.\n" % (liquid.color, liquid.name)
            ch.send(buf)
    elif item.item_type == merc.ITEM_CONTAINER:
        buf = "Capacity: %d#  Maximum weight: %d#  flags: %s\n" % (
            item.value[0],
            item.value[3],
            flags.text(ContainerFlag(cast("int", item.value[1]))),  # a container: value[1] is its flags
        )
        ch.send(buf)
    elif item.item_type == merc.ITEM_WEAPON:
        ch.send("Weapon type is %s.\n" % _WEAPON_TYPES.get(cast("str", item.value[0]), "unknown"))
        number, size = cast("int", item.value[1]), cast("int", item.value[2])  # a weapon: its dice
        if index.new_format:
            buf = "Damage is %dd%d (average %d).\n" % (number, size, (1 + size) * number // 2)
        else:
            buf = "Damage is %d to %d (average %d).\n" % (number, size, (number + size) // 2)
        ch.send(buf)
        if item.weapon_flags:
            buf = "Weapons flags: %s\n" % flags.text(item.weapon_flags)
            ch.send(buf)
    elif item.item_type == merc.ITEM_ARMOR:
        buf = "Armor class is %d pierce, %d bash, %d slash, and %d vs. magic.\n" % (
            item.value[0],
            item.value[1],
            item.value[2],
            item.value[3],
        )
        ch.send(buf)

    def where(location: int) -> str:
        return cast("str", state.APPLY_NAMES.get(location, "(unknown)"))  # KBK handler.c affect_loc_name 3215-3223

    if not item.enchanted:
        for paf in index.affected:
            if paf.location != merc.APPLY_NONE and paf.modifier != 0:
                buf = "Affects %s by %d.\n" % (where(paf.location), paf.modifier)
                ch.send(buf)
                if paf.bitvector:
                    buf = handler_game.bit_line(paf, weapon_case=False)
                    ch.send(buf)
    for paf in item.affected:
        if paf.location != merc.APPLY_NONE and paf.modifier != 0:
            if where(paf.location) != "none":
                buf = "Affects %s by %d" % (where(paf.location), paf.modifier)
            ch.send(buf)
            buf = ", %d hours.\n" % paf.duration if paf.duration > -1 else ".\n"
            ch.send(buf)
            if paf.bitvector:
                buf = handler_game.bit_line(paf, weapon_case=True)
                ch.send(buf)


@api.spell(
    "infravision",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=77,
    min_mana=5,
    beats=18,
    noun_damage="",
    msg_off="You no longer see in the dark.",
    msg_obj="",
    override=True,  # KBK: KBK's affect (its line in `affects`); the room sees the glow first
)
def spell_infravision(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_infravision 4039-4068."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    if victim.is_affected(AffectFlag.INFRARED):
        if victim is ch:
            ch.send("You can already see in the dark.\n")
        else:
            handler_game.act("$N already has infravision.\n", ch, None, victim, merc.TO_CHAR)
        return
    handler_game.act("$n's eyes glow red.\n", victim, None, None, merc.TO_ROOM)
    victim.affect_add(
        handler.init_affect(
            ctx.sn, level, 2 * level, bitvector=AffectFlag.INFRARED, aftype=state.AFT_SPELL, msg="grants dark vision"
        )
    )
    victim.send("Your eyes glow red.\n")


@api.spell(
    "know alignment",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=58,
    min_mana=9,
    beats=12,
    noun_damage="",
    msg_off="!Know Alignment!",
    msg_obj="",
    override=True,  # KBK: three kinds of alignment, and a player's ethos too
)
def spell_know_alignment(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_know_alignment 4111-4138."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_DEFENSIVE spell's target is a character
    ap = victim.alignment
    if ap > 0:
        msg = "$N has a pure and good aura."
    elif ap == 0:
        msg = "$N doesn't have a firm moral commitment."
    else:
        msg = "$N is the embodiment of pure evil!."
    handler_game.act(msg, ch, None, victim, merc.TO_CHAR)
    if not victim.is_npc():
        ap = cast("int", state.char(victim).ethos)
    if ap > 0:
        msg = "$N abides by the law of the land."
    elif ap == 0:
        msg = "$N doesn't know what to think about the law"
    else:
        msg = "$N has absolutely no cares for the law."
    handler_game.act(msg, ch, None, victim, merc.TO_CHAR)


@api.spell(
    "locate object",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=31,
    min_mana=20,
    beats=18,
    noun_damage="",
    msg_off="!Locate Object!",
    msg_obj="",
    override=True,  # KBK: names the thing, not "one"; cloak form hides what one carries; no "somewhere"
)
def spell_locate_object(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_locate_object 4205-4273."""
    ch, level = ctx.ch, ctx.level
    found = False
    number = 0
    max_found = 200 if ch.is_immortal() else 2 * level
    output = game_utils.Buffer()
    # KBK walks object_list, newest first; instance.items keeps creation order.
    for item in reversed(list(instance.items.values())):
        if (
            not ch.can_see_item(item)
            or not game_utils.is_name(handler_magic.target_name, item.name)
            or item.extra_flags & ExtraFlag.NO_LOCATE
            or game_utils.number_percent() > 2 * level
            or ch.level < item.level
        ):
            continue
        found = True
        number += 1
        in_item = item
        while in_item.in_item:
            in_item = in_item.in_item
        carrier = in_item.in_living
        if carrier is None or not carrier.is_affected("cloak"):
            holder = in_item.environment
            room = cast(
                "Room | None", holder if holder is not None and holder.is_room else None
            )  # Room: only a Room sets is_room
            if carrier is not None and ch.can_see(carrier):
                buf = "%s is carried by %s\n" % (item.short_descr, terminal.as_typed(state_checks.PERS(carrier, ch)))
            elif ch.is_immortal() and room is not None:
                buf = "%s is in %s [[Room %d]]\n" % (item.short_descr, room.name, room.vnum)
            else:
                number -= 1
                if number == 0:
                    found = False
                continue
            output.add(buf[:1].upper() + buf[1:])
            if number >= max_found:
                break
        else:
            found = False
            number -= 1
    if not found:
        ch.send("Nothing like that in heaven or earth.\n")
    else:
        comm.page_to_char(output.string, ch)


def _heal(level: int, ch: Living, victim: Living) -> None:
    """KBK magic.c spell_heal 3651-3660, as spell_mass_healing calls it."""
    victim.hit = min(victim.hit + 100, victim.max_hit)
    engine_fight.update_pos(victim)
    victim.send("A warm feeling fills your body.\n")
    if ch is not victim:
        ch.send("Ok.\n")


def _refresh(level: int, ch: Living, victim: Living) -> None:
    """KBK magic.c spell_refresh 4771-4782, as spell_mass_healing calls it."""
    victim.move = min(victim.move + level, victim.max_move)
    if victim.max_move == victim.move:
        victim.send("You feel fully refreshed!\n")
    else:
        victim.send("You feel less tired.\n")
    if ch is not victim:
        ch.send("Ok.\n")


@api.spell(
    "mass healing",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=508,
    min_mana=100,
    beats=36,
    noun_damage="",
    msg_off="!Mass Healing!",
    msg_obj="",
    override=True,  # KBK: only one's group, by KBK's heal (100) and refresh
)
def spell_mass_healing(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_mass_healing 4300-4316."""
    ch = ctx.ch
    for gch_id in list(cast("Room", ch.in_room).people):  # Room: a caster stands somewhere
        gch = instance.characters[gch_id]
        if ch.is_npc() == gch.is_npc() and ch.is_same_group(gch):
            _heal(ctx.level, ch, gch)
            _refresh(ctx.level, ch, gch)


@api.spell(
    "mass invis",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=69,
    min_mana=20,
    beats=24,
    noun_damage="",
    msg_off="You are no longer invisible.",
    msg_obj="",
    override=True,  # KBK: not while the caster is revealed by faerie fire or fog; KBK's affect
)
def spell_mass_invis(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_mass_invis 4320-4355."""
    state = api.pack_module("kbk/lib/state.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch, level = ctx.ch, ctx.level
    for gch_id in list(cast("Room", ch.in_room).people):  # Room: a caster stands somewhere
        gch = instance.characters[gch_id]
        if not gch.is_same_group(ch) or gch.is_affected(AffectFlag.INVISIBLE):
            continue
        if ch.is_affected("faerie fog") or ch.is_affected("faerie fire"):
            gch.send("You can't turn invisible while revealed.\n")
            continue
        handler_game.act("$n slowly fades out of existence.", gch, None, None, merc.TO_ROOM)
        gch.send("You slowly fade out of existence.\n")
        gch.affect_add(
            handler.init_affect(
                ctx.sn,
                level // 2,
                24,
                bitvector=AffectFlag.INVISIBLE,
                aftype=state.spell_aftype(ch),
                msg="grants invisibility",
            )
        )
    ch.send("Ok.\n")


@api.spell(
    "plague",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=503,
    min_mana=20,
    beats=12,
    noun_damage="sickness",
    msg_off="Your sores vanish.",
    msg_obj="",
    override=True,  # KBK: a rager shrugs it off, a malady of 12 hours owned by the caster
)
def spell_plague(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_plague 4396-4434. KBK first tests the victim's
    class against class_lookup("lich"); no class has that name (-1), so the
    test is never true, and it is left out."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_OFFENSIVE spell's target is a character
    if (
        handler_magic.saves_spell(level, victim, merc.DAM_DISEASE)
        or (victim.is_npc() and victim.act & ActFlag.UNDEAD)
        or state.mob_vnum(victim) == MOB_VNUM_RAGER
    ):
        if ch is victim:
            ch.send("You feel momentarily ill, but it passes.\n")
        else:
            handler_game.act("$N seems to be unaffected.", ch, None, victim, merc.TO_CHAR)
        return
    victim.affect_join(
        handler.init_affect(
            ctx.sn,
            level * 3 // 4,
            12,
            location=merc.APPLY_STR,
            modifier=-2,
            bitvector=AffectFlag.PLAGUE,
            aftype=state.AFT_MALADY,
            owner=state.original_name(ch),
        )
    )
    victim.send("You scream in agony as plague sores erupt from your skin.\n")
    handler_game.act("$n screams in agony as plague sores erupt from $s skin.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "poison",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=33,
    min_mana=10,
    beats=12,
    noun_damage="poison",
    msg_off="You feel less sick.",
    msg_obj="The poison on $p dries up.",
    override=True,  # KBK: a duration of level/8, owned by the caster, a rager shrugs it off
)
def spell_poison(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_poison 4438-4528. KBK's object case asks for
    ``target == TAR_OBJ_INV`` (4), which no caller passes for a spell of
    TAR_CHAR_OFFENSIVE; it is kept as KBK writes it."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if ctx.target_type == merc.TAR_OBJ_INV:
        obj = cast("Items", ctx.target)  # Items: the object case
        if obj.item_type in (merc.ITEM_FOOD, merc.ITEM_DRINK_CON):
            if obj.extra_flags & (ExtraFlag.BLESS | ExtraFlag.BURN_PROOF):
                handler_game.act("Your spell fails to corrupt $p.", ch, obj, None, merc.TO_CHAR)
                return
            obj.value[3] = 1
            handler_game.act("$p is infused with poisonous vapors.", ch, obj, None, merc.TO_ALL)
            return
        if obj.item_type == merc.ITEM_WEAPON:
            if obj.weapon_flags & (
                WeaponFlag.FLAMING
                | WeaponFlag.FROST
                | WeaponFlag.VAMPIRIC
                | WeaponFlag.SHARP
                | WeaponFlag.VORPAL
                | WeaponFlag.SHOCKING
            ) or obj.extra_flags & (ExtraFlag.BLESS | ExtraFlag.BURN_PROOF):
                handler_game.act("You can't seem to envenom $p.", ch, obj, None, merc.TO_CHAR)
                return
            if obj.weapon_flags & WeaponFlag.POISON:
                handler_game.act("$p is already envenomed.", ch, obj, None, merc.TO_CHAR)
                return
            obj.affect_add(
                handler.init_affect(
                    sn,
                    level // 2,
                    level // 8,
                    bitvector=WeaponFlag.POISON,
                    where=merc.TO_WEAPON,
                    aftype=state.spell_aftype(ch),
                )
            )
            handler_game.act("$p is coated with deadly venom.", ch, obj, None, merc.TO_ALL)
            return
        handler_game.act("You can't poison $p.", ch, obj, None, merc.TO_CHAR)
        return
    victim = cast("Living", ctx.target)  # Living: the object case returned
    # KBK: victim->race == race_lookup("lich"); the lich race says it (races.py).
    if victim.race.shrugs_off(victim, sn):
        return
    if handler_magic.saves_spell(level, victim, merc.DAM_POISON):
        handler_game.act("$n turns slightly green, but it passes.", victim, None, None, merc.TO_ROOM)
        victim.send("You feel momentarily ill, but it passes.\n")
        return
    if state.mob_vnum(victim) == MOB_VNUM_RAGER:
        handler_game.act("$n turns slightly green, but it passes.", victim, None, None, merc.TO_ROOM)
        return
    # KBK sets af.type to the aftype, then to sn: the aftype stays 0, a spell's.
    victim.affect_join(
        handler.init_affect(
            sn,
            level,
            level // 8,
            location=merc.APPLY_STR,
            modifier=-2,
            bitvector=AffectFlag.POISON,
            aftype=state.AFT_SPELL,
            owner=state.original_name(ch),
        )
    )
    victim.send("You feel very sick.\n")
    handler_game.act("$n looks very ill.", victim, None, None, merc.TO_ROOM)
