"""KBK morecabal.c's spells: the powers of the cabals. None of them is a
stock spell.

A ghost (hooks/ghosts.py) has no part in the cabals: it is told so, and its
power does nothing (``_ghost``).

Two are stubs past their first checks: wall of thorns and hallow cry each
put an affect on a room, and the engine has no affects on rooms yet.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ImmFlag, PlrFlag, WeaponFlag

if TYPE_CHECKING:
    from rom24.const import SpellFun
    from rom24.handler_room import Room
    from rom24.living import Living

MOB_VNUM_STALKER, MOB_VNUM_ENFORCER = 2925, 4524  # KBK merc.h 861, 864
OBJ_VNUM_ANCIENT_WHIP, OBJ_VNUM_ANCIENT_SWORD, OBJ_VNUM_ANCIENT_DAGGER = 3810, 3811, 3812  # KBK merc.h 1303-1305
OBJ_VNUM_DRAGON_WEAPON, OBJ_VNUM_SHIELD_ORDER = 9, 4523  # KBK merc.h 1449, 1453


def _ghost(ch: Living) -> bool:
    """A ghost has no part in the cabals' powers: told so, it does nothing."""
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    if helpers.is_ghost(ch):
        ch.send(helpers.GHOST_REFUSAL + "\n")
        return True
    return False


def _affect(
    sn: str,
    level: int,
    duration: int,
    location: int = merc.APPLY_NONE,
    modifier: int = 0,
    bitvector: int = 0,
    where: int = merc.TO_AFFECTS,
    msg: str = "",
    owner: str = "",
) -> object:
    """KBK init_affect and a power's fields: aftype AFT_POWER."""
    state = api.pack_module("kbk/lib/state.py")
    return api.pack_module("kbk/lib/spells_magicA_helpers.py").affect(
        sn, level, duration, location, modifier, bitvector, where, state.AFT_POWER, msg, owner
    )


def _to_char(ch: Living, af: object) -> None:
    ch.affect_add(cast("handler_game.AFFECT_DATA", af))


def _run(ch: Living, name: str, argument: str) -> None:
    """KBK do_<name>(ch, argument): the command as the game has it."""
    api.pack_module("kbk/lib/progs_helpers.py").command(ch, name, argument)


def _not_yet(ch: Living, sn: str) -> None:
    api.pack_module("kbk/lib/spells_magicA_helpers.py").not_yet(ch, sn, "KBK's room affects")


def _attack_lookup(word: str) -> int:
    """KBK lookup.c attack_lookup: the first attack whose name ``word`` starts
    (with the same first letter); 0 for none."""
    for number, attack in const.attack_table.items():
        if attack.name and attack.name[0].lower() == word[0].lower() and attack.name.lower().startswith(word.lower()):
            return number
    return 0


def _capitalize(text: str) -> str:
    """KBK db.c capitalize 4304-4314: all lowercase, the first letter upper."""
    lowered = "".join(c.lower() if "A" <= c <= "Z" else c for c in text)
    return lowered[:1].upper() + lowered[1:]


def _people(room: Room | None) -> list[Living]:
    return cast("list[Living]", api.pack_module("kbk/lib/cabals_helpers.py").in_room(room))


@api.spell(
    "bloodthirst",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=0,
    beats=12,
    noun_damage="",
    msg_off="Your bloody rage fades away.",
    msg_obj="",
)
def spell_bloodthirst(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_bloodthirst 72-154 (rager's)."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if _ghost(ch):
        return
    chance = state.skill(ch, "bloodthirst")
    if chance == 0:
        ch.send("Huh?\n")
        return
    if ch.is_affected("bloodthirst"):
        ch.send("Your thirst for blood continues.\n")
        return
    if ch.is_affected(AffectFlag.CALM):
        ch.send("You're feeling too mellow to be bloodthirsty.\n")
        return
    if ch.is_affected(AffectFlag.SLOW):
        ch.send("You're moving too slowly to build up a bloodthirsty rage.\n")
        return
    if ch.is_affected("fatigue"):
        ch.send("You're too tired to be bloodthirsty.\n")
        return
    if state.cabal_down(ch, "rager", True):
        return
    hp_percent = 100 * ch.hit // ch.max_hit
    chance += 35 - hp_percent // 2
    if game_utils.number_percent() < chance:
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        ch.send("You hunger for blood!\n")
        handler_game.act("$n gets a bloodthirsty look in $s eyes.", ch, None, None, merc.TO_ROOM)
        state.improve(ch, "bloodthirst", True, 2)
        duration = ch.level // 5
        _to_char(ch, _affect("bloodthirst", ch.level, duration, merc.APPLY_HITROLL, 20))
        _to_char(ch, _affect("bloodthirst", ch.level, duration, merc.APPLY_DAMROLL, 20))
        _to_char(ch, _affect("bloodthirst", ch.level, duration, merc.APPLY_AC, ch.level * 2))
        _to_char(ch, _affect("bloodthirst", ch.level, duration, merc.APPLY_DEX, 4, AffectFlag.HASTE))
    else:
        ch.send("You feel bloodthirsty for a moment, but it passes.\n")
        state.improve(ch, "bloodthirst", False, 2)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)


@api.spell(
    "stalker",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=200,
    beats=12,
    noun_damage="",
    msg_off="You feel up to summoning another stalker.",
    msg_obj="",
)
def spell_stalker(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_stalker 537-618 (enforcer's): a stalker as strong
    as a criminal hunts it down. It shackles the criminal (do_shackles, the
    command of this pack's cabal commands) and attacks."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if _ghost(ch) or state.cabal_down(ch, "enforcer", True):
        return
    if ch.is_affected(sn):
        ch.send("This power was used too recently.\n")
        return
    ch.send("You attempt to summon a stalker.\n")
    handler_game.act("$n attempts to summon a stalker.", ch, None, None, merc.TO_ROOM)
    victim = ch.get_char_world(handler_magic.target_name)
    if victim is None or victim is ch or victim.in_room is None or victim.is_npc():
        ch.send("You failed.\n")
        return
    if not victim.act & state.flag(PlrFlag, "criminal"):
        handler_game.act("You can't do that.", ch, None, None, merc.TO_CHAR)
        return
    stalker = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_STALKER])
    _to_char(ch, _affect(sn, level, 24, msg="prevents usage of stalker"))
    stalker.perm_stat = list(victim.perm_stat)
    stalker.max_hit = min(20000, victim.max_hit)
    stalker.hit = stalker.max_hit
    stalker.max_mana = victim.max_mana
    stalker.mana = stalker.max_mana
    stalker.level = victim.level
    stalker.damroll = int(victim.level * 1.5)
    stalker.hitroll = int(victim.level * 1.5)
    stalker.damage[merc.DICE_NUMBER] = game_utils.number_range(victim.level // 18, victim.level // 14)
    stalker.damage[merc.DICE_TYPE] = game_utils.number_range(victim.level // 4, victim.level // 3)
    stalker.damage[merc.DICE_BONUS] = game_utils.number_range(victim.level // 10, victim.level // 8)
    for i in range(3):
        stalker.armor[i] = game_utils.interpolate(stalker.level, 100, -100)
    stalker.armor[3] = game_utils.interpolate(stalker.level, 100, 0)
    stalker.gold = 0
    stalker.invis_level = merc.LEVEL_HERO
    stalker.act |= ActFlag(int(PlrFlag.HOLYLIGHT))  # KBK sets PLR_HOLYLIGHT's bit in a mob's act
    victim.in_room.put(stalker)
    state.char(stalker).last_fought = victim.instance_id
    victim.send("An invisible stalker arrives to stalk you!\n")
    handler_game.act("An invisible stalker arrives to stalk $n!\n", victim, None, None, merc.TO_ROOM)
    ch.send("An invisible stalker has been sent to destroy the criminal!\n")
    _run(stalker, "shackles", victim.name)
    _run(stalker, "murder", victim.name)


@api.spell(
    "divine aura",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=755,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your aura of the divine slowly fades away.",
    msg_obj="",
)
def spell_divine_aura(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_divine_aura 678-717. KBK's check of the
    enforcers' power is commented out."""
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if _ghost(ch):
        return
    if ch.is_affected(sn):
        ch.send("You already have an aura.\n")
        return
    _to_char(ch, _affect(sn, level, level, merc.APPLY_AC, -150))
    _to_char(ch, _affect(sn, level, level, merc.APPLY_HITROLL, 15))
    _to_char(ch, _affect(sn, level, level, merc.APPLY_SAVING_SPELL, -15))
    _to_char(ch, _affect("fly", level, level, merc.APPLY_NONE, 0, AffectFlag.FLYING, msg="grants flight"))
    ch.send("You feel an aura surround you and lift you from the ground.\n")


@api.spell(
    "shield of the onyx vanguard",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="The now-hardened black ooze covering your skin cracks and crumbles into dust.",
    msg_obj="",
)
def spell_shield_onyx(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_shield_onyx 1545-1577 (ancient's). As in KBK the
    second affect keeps the first's bit (RES_HOLY, bit N) as an affect's
    bit: AFF_PROTECT_EVIL."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if _ghost(ch) or state.cabal_down(ch, "ancient", True):
        return
    if ch.is_affected(sn):
        ch.send("The power of the vanguard already protects you.\n")
        return
    _to_char(ch, _affect(sn, level, level // 5, merc.APPLY_NONE, 0, ImmFlag.HOLY, where=merc.TO_RESIST))
    _to_char(ch, _affect(sn, level, level // 5, merc.APPLY_SAVES, -8, ImmFlag.HOLY))
    ch.send("You bow your head, uttering blasphemies under your breath as you draw your arms together.\n")
    ch.send("A putrid black ooze begins to seep from your pores, covering your body in a second, shadowy skin.\n")


@api.spell(
    "mantle of maehslin",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=601,
    min_mana=100,
    beats=12,
    noun_damage="",
    msg_off="The fitful violet aura around you dissipates into nothingness.",
    msg_obj="",
)
def spell_maehslin(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_maehslin 1579-1605 (ancient's)."""
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target)  # Living: a TAR_CHAR_SELF spell's target is a character
    if _ghost(ch):
        return
    if victim.is_affected("mantle of maehslin"):
        ch.send("You already have it.\n")
        return
    _to_char(victim, _affect("mantle of maehslin", level, level // 6, 0, 0, msg="grants a chance to deliver an additional attack"))
    handler_game.act("A fitful violet glow begins to surround $n.", victim, None, None, merc.TO_ROOM)
    victim.send("A fitful violet glow begins to surround you, radiating a chill wind.\n")


# KBK morecabal.c 1622-1710: each weapon darkforge makes, its vnum and its gsn.
DARKFORGED = {
    "sword": (OBJ_VNUM_ANCIENT_SWORD, "dark sword", "a sword"),
    "dagger": (OBJ_VNUM_ANCIENT_DAGGER, "dark dagger", "a dagger"),
    "whip": (OBJ_VNUM_ANCIENT_WHIP, "dark whip", "a sword"),  # KBK tells the room of a sword
}


@api.spell(
    "darkforge",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=30,
    beats=0,
    noun_damage="",
    msg_off="!darkforge!",
    msg_obj="",
)
def spell_darkforge(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_darkforge 1607-1711 (ancient's): a sword, a
    dagger or a whip. A word that is none of them does nothing, as in KBK."""
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if _ghost(ch):
        return
    if ch.mana < 25:
        ch.send("You don't have the mana.\n")
        return
    rest, arg1 = game_utils.read_word(handler_magic.target_name)
    handler_magic.target_name = rest
    if not arg1:
        ch.send("You must choose either a sword, dagger or whip.\n")
        return
    if arg1 not in DARKFORGED:
        return
    vnum, gsn, told = DARKFORGED[arg1]
    if ch.is_affected(gsn):
        ch.send("You cannot darkforge another %s yet.\n" % arg1)
        return
    ch.send("You master the unholy and darkforge yourself a %s.\n" % arg1)
    handler_game.act("$n conjures and darkforges %s!" % told, ch, None, None, merc.TO_ROOM)
    ch.mana -= 30
    shadow = object_creator.create_item(instance.item_templates[vnum], level)
    shadow.timer = 60
    ch.put(shadow)
    _to_char(ch, _affect(gsn, ch.level, 60, 0, 0, msg="prevents usage of darkforge %s" % arg1))
    state.improve(ch, "darkforge", True, 1)


@api.spell(
    "pandemonium",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=15,
    beats=12,
    noun_damage="pandemonium",
    msg_off="You feel ready to perpetrate more pandemonium",
    msg_obj="",
)
def spell_pandemonium(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_pandemonium 1714-1816 (outlaw's): each player
    here but the caster and the outlaws is confused, garbled, blinded and
    changed in sex unless each saves, and is sent somewhere else. As in
    KBK the caster gets an affect for each one it reaches."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    ch, sn = ctx.ch, ctx.sn
    if _ghost(ch):
        return
    if ch.is_affected(sn):
        ch.send("You haven't regained enough energy to cause such great pandemonium.\n")
        return
    if state.cabal_down(ch, "outlaw", True):
        return
    level = ch.level
    spell = state.AFT_SPELL
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    for vch in _people(ch.in_room):
        if vch.is_npc() or vch is ch or helpers.of(vch) == "outlaw":
            continue
        _to_char(ch, _affect(sn, 30, 48, 0, 0, msg="prevents usage of pandemonium"))
        vch.send("Pandemonium has been perpetrated.\n")
        if not vch.is_affected("confuse") and not handler_magic.saves_spell(level, vch, merc.DAM_NONE):
            vch.affect_add(magic.affect("confuse", level, level // 10, aftype=spell, msg="inflicts confusion"))
        if not vch.is_affected("garble") and not handler_magic.saves_spell(level, vch, merc.DAM_NONE):
            vch.affect_add(
                magic.affect("garble", level, level // 5, aftype=spell, msg="prevents casting and inflicts a deafened state")
            )
        if not vch.is_affected("blindness") and not handler_magic.saves_spell(level, vch, merc.DAM_ENERGY):
            vch.send("Swirling mass of chaotic energy blinds you")
            vch.affect_add(
                magic.affect("blindness", level, level // 10, bitvector=AffectFlag.BLIND, aftype=spell, msg="inflicts blindness")
            )
        if not vch.is_affected("change sex") and not handler_magic.saves_spell(level, vch, merc.DAM_NONE):
            vch.affect_add(magic.affect("change sex", level, level // 2, merc.APPLY_SEX, -1, aftype=spell))
        vch.send("The world spins around ou and you find yourself somewhere else!\n")
        handler_game.act("$n disappears!", vch, None, None, merc.TO_ROOM)
        there = api.pack_module("kbk/lib/progs_helpers.py").random_room(vch)
        cast("Room", vch.in_room).get(vch)
        there.put(vch)
        handler_game.act("$n appears!", vch, None, None, merc.TO_ROOM)
        vch.do_look("auto")


# KBK morecabal.c 1833-2014: each dragonweapon's word, its name, its class,
# its attack, whether it takes two hands, and its weight.
DRAGONWEAPONS = {
    "dagger": ("a gleaming dagger named 'Light'", "dagger", "pierce", False, 10),
    "spear": ("a finely-sharpened golden pike named 'Hope'", "spear", "pierce", True, 30),
    "polearm": ("a finely-sharpened golden poleaxe named 'Hope'", "polearm", "slice", True, 30),
    "mace": ("a pulsing mace named 'Light'", "mace", "crush", False, 20),
    "flail": ("a golden flail named 'Virtue'", "flail", "pound", False, 15),
    "whip": ("a glowing whip named 'Honor'", "whip", "whip", False, 15),
    "sword": ("a finely-crafted sword named 'Virtue'", "sword", "slash", False, 17),
    "two-handed sword": ("a two-handed bastard sword named 'Virtue'", "sword", "slash", True, 17),
    "axe": ("a fine battle axe named 'Honor'", "axe", "cleave", False, 23),
    "two-handed axe": ("a two-handed battle axe named 'Honor'", "axe", "cleave", True, 23),
    "staff": ("a glowing staff named 'Honor'", "staff", "smash", True, 26),
}


@api.spell(
    "dragonweapon",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=80,
    beats=18,
    noun_damage="",
    msg_off="!DragonWeapon!",
    msg_obj="",
)
def spell_dragonweapon(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_dragonweapon 1818-2064 (knight's): a weapon of the
    kind one names; a cabal's leader gets 'Shadowbane', which never fades.
    Only the dagger's description goes through KBK's capitalize (which
    lowers the rest); the others only raise the first letter."""
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if _ghost(ch):
        return
    rest, arg = game_utils.read_word(handler_magic.target_name)
    rest, _arg2 = game_utils.read_word(rest)
    handler_magic.target_name = rest
    if not arg:
        ch.send("Syntax: call 'dragonweapon' <type>\n")
        return
    obj = object_creator.create_item(instance.item_templates[OBJ_VNUM_DRAGON_WEAPON], level)
    if arg not in DRAGONWEAPONS:
        obj.extract()  # KBK leaves it in no place; here it is not kept
        ch.send("You can't make a dragonweapon like that!\n")
        ch.send("Possible weapon choices: dagger, sword, axe, mace, staff, polearm, spear\n")
        ch.send("      whip,flail, two-handed axe, two-handed sword\n")
        return
    name, kind, attack, two_hands, weight = DRAGONWEAPONS[arg]
    obj.name = obj.short_descr = name
    described = name + " is here."
    obj.description = _capitalize(described) if arg == "dagger" else described[0].upper() + described[1:]
    obj.value[0] = kind
    obj.value[3] = _attack_lookup(attack)
    if two_hands:
        obj.weapon_flags = obj.weapon_flags ^ WeaponFlag.TWO_HANDED
    obj.weight = weight
    obj.value[1] = ch.level // 10
    obj.value[2] = ch.level // 4
    obj.level = level
    obj.timer = 24
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    for location in (merc.APPLY_HITROLL, merc.APPLY_DAMROLL):
        obj.affect_add(magic.affect(sn, level, -1, location, level // 10, where=merc.TO_OBJECT))
    if helpers.is_leader(ch):
        obj.name = obj.short_descr = "'Shadowbane' the Bringer of Light"
        obj.description = "'Shadowbane' the Bringer of Light is here."
        obj.timer = 0
        obj.value[1] = 9
        obj.value[2] = 5
    ch.put(obj)
    handler_game.act("You create $p.", ch, obj, None, merc.TO_CHAR)
    handler_game.act("$n creates $p.", ch, obj, None, merc.TO_ROOM)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)


@api.spell(
    "scourge",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=75,
    beats=12,
    noun_damage="scourge",
    msg_off="!Scourge!",
    msg_obj="",
)
def spell_scourge(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_scourge 2277-2294 (arcana's): blindness, poison
    and weaken (each at 70%) on each foe here, then a fireball named for
    the scourge. As in KBK, one of no cabal spares all others of none
    (handler.c is_same_cabal)."""
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if _ghost(ch):
        return
    room = ch.in_room
    for vch in _people(room):
        if vch.in_room is not room or vch.instance_id not in instance.characters:
            continue
        if vch.is_same_group(ch) or fight.is_safe(ch, vch) or helpers.same(ch, vch):
            continue
        for name in ("blindness", "poison", "weaken"):
            if game_utils.number_percent() > 30:
                spell = cast("SpellFun", const.skill_table[name].spell_fun)  # SpellFun: KBK's own, coded here
                spell(name, level - 4, ch, vch, merc.TARGET_CHAR)
    fireball = cast("SpellFun", const.skill_table["fireball"].spell_fun)  # SpellFun: KBK's fireball, coded here
    fireball(sn, level - 2, ch, None, merc.TARGET_CHAR)


@api.spell(
    "wall of thorns",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=600,
    min_mana=150,
    beats=48,
    noun_damage="A wall of thorns's thorns",
    msg_off="You feel ready to create another wall of thorns.",
    msg_obj="",
)
def spell_wall_of_thorns(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_wall_of_thorns 2498-2552 (sylvan's). STUB past
    its first checks: the wall is an affect on the room
    (AFF_ROOM_WALL_THORNS), and the engine has no affects on rooms."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sn = ctx.ch, ctx.sn
    if _ghost(ch):
        return
    if state.cabal_down(ch, "sylvan", True) and not ch.is_immortal():
        return
    if ch.is_affected(sn):
        ch.send("It's too soon to make another wall of thorns.\n")
        return
    if not api.pack_module("kbk/commands/cmds_world_move2.py").is_in_wilderness(ch):
        ch.send("There isn't enough foliage here to call a wall of thorns.\n")
        return
    _not_yet(ch, sn)


@api.spell(
    "eavesdrop",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_eavesdrop(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_eavesdrop 2628-2664 (ancient's): one hears
    another cabal's channel. ``eavesdrop`` keeps the cabal's number, as KBK."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    ch = ctx.ch
    if _ghost(ch) or state.cabal_down(ch, "ancient", True):
        return
    held = state.char(ch)
    if handler_magic.target_name.lower() == "none":
        if held.eavesdrop == 0:
            ch.send("You are not currently eavesdropping on any cabal.\n")
        else:
            ch.send("You close your spy network to the %s cabal.\n" % helpers.name(held.eavesdrop))
            held.eavesdrop = 0
        return
    cabal = helpers.lookup(handler_magic.target_name)
    if not cabal:
        ch.send("Syntax: call eavesdrop <cabal>\n")
        return
    if cabal == "ancient":
        ch.send("You cannot eavesdrop on yourself.\n")
        return
    held.eavesdrop = helpers.number(cabal)
    ch.send("You open your spy network with the %s cabal.\n" % helpers.name(held.eavesdrop))


@api.spell(
    "hallow cry",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=250,
    beats=24,
    noun_damage="",
    msg_off="You are ready to cry out again.",
    msg_obj="",
)
def spell_hallow_cry(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_hallow_cry 2666-2709 (rager's). STUB past its
    first checks: the hallowed ground is an affect on the room
    (APPLY_ROOM_MANA), and the engine has no affects on rooms."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sn = ctx.ch, ctx.sn
    if _ghost(ch) or state.cabal_down(ch, "rager", True):
        return
    if ch.is_affected(sn):
        ch.send("You aren't ready to call upon this sacred power again.\n")
        return
    _not_yet(ch, sn)


@api.spell(
    "guard call",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=611,
    min_mana=35,
    beats=12,
    noun_damage="",
    msg_off="You can commandeer a guard contingent once again.",
    msg_obj="",
)
def spell_guard_call(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_guard_call 2711-2787 (enforcer's): three guards
    in a lawful place. Each guard's armor against magic is set from its
    own level before it takes the caster's, as in KBK."""
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/cabals_helpers.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if _ghost(ch) or state.cabal_down(ch, "enforcer", True):
        return
    if ch.is_affected(sn):
        ch.send("You can't call more guard's yet.\n")
        return
    for check in helpers.characters():
        if check.is_npc() and check.master == ch.instance_id and state.mob_vnum(check) == MOB_VNUM_ENFORCER:
            ch.send("You still have guards under your command!\n")
            return
    room = cast("Room", ch.in_room)  # Room: a caster stands somewhere
    if helpers.of(room) == "outlaw":
        ch.send("There are no guards available within this place of outlaws!\n")
        return
    if not room.room_flags & api.RoomFlag.LAW:
        ch.send("You cannot call guards outside of protected areas!\n")
        return
    _to_char(ch, _affect(sn, level, 6, 0, 0, msg="prohibits summoning of guards"))
    _run(ch, "yell", "Guards! Guards!")
    ch.send("You shout out for guards!\n")
    ch.send("A guard contingent arrives to aid you.\n")
    for _ in range(3):
        guard = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_ENFORCER])
        guard.perm_stat = [min(25, ch.level // 10 + 17)] * len(guard.perm_stat)
        guard.armor[3] = game_utils.interpolate(guard.level, 100, 0)
        guard.level = ch.level
        guard.hitroll = (ch.level // 10) * 2 + 3
        guard.damroll = (ch.level // 5) * 2
        guard.damage[merc.DICE_NUMBER] = ch.level // 5
        guard.damage[merc.DICE_TYPE] = 5
        guard.alignment = ch.alignment
        guard.max_hit = ch.max_hit // 2
        guard.hit = guard.max_hit
        guard.max_move = ch.max_move
        guard.move = guard.max_move
        room.put(guard)
        handler_ch.add_follower(guard, ch)
        guard.leader = ch.instance_id
        guard.affected_by |= AffectFlag.CHARM
    handler_game.act("A guard contingent arrives to $n's call.", ch, None, None, merc.TO_ROOM)


@api.spell(
    "vigilance",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=35,
    beats=12,
    noun_damage="",
    msg_off="You feel less vigilant.",
    msg_obj="",
)
def spell_vigilance(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_vigilance 2863-2886 (enforcer's)."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if _ghost(ch) or state.cabal_down(ch, "enforcer", True):
        return
    if ch.is_affected(sn):
        ch.send("You are already vigilant.\n")
        return
    bits = AffectFlag.DETECT_INVIS | AffectFlag.DETECT_HIDDEN
    _to_char(ch, _affect(sn, level, ch.level // 2, 0, 0, bits, msg="grants the ability to detect the hidden and the invisible"))
    ch.send("You become more alert.\n")


@api.spell(
    "shield of order",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=150,
    beats=12,
    noun_damage="",
    msg_off="The immortal dieties of Enforcer are willing to provide you with another shield.",
    msg_obj="",
)
def spell_shield_order(ctx: api.SpellCtx) -> None:
    """KBK morecabal.c spell_shield_order 2888-2918 (enforcer's): a shield for
    one's own, for a day or so. KBK's affect has init_affect's level, 0."""
    state = api.pack_module("kbk/lib/state.py")
    ch, sn = ctx.ch, ctx.sn
    if _ghost(ch):
        return
    if ch.is_affected(sn):
        ch.send("You aren't ready to create another shield of order yet.\n")
        return
    template = instance.item_templates.get(OBJ_VNUM_SHIELD_ORDER)
    if template is None:
        return
    shield = object_creator.create_item(template, 0)
    timer = game_utils.number_range(24, 36)
    shield.timer = timer
    ch.put(shield)
    _to_char(ch, _affect(sn, 0, timer + 2, msg="prevents creation of another shield of order"))
    shield.owner = state.original_name(ch)
    handler_game.act("The Immortal lords of Enforcer provide you with $p.", ch, shield, None, merc.TO_CHAR)
