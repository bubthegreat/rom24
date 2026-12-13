"""KBK moremagic.c spells, part 1 (part spells_more): the elemental shields,
self immolation and the attack spells of moremagic.c 36-1006. Each is
KBK's own; stock has none of them."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, handler_magic, instance, merc, state_checks
from rom24.flags import AffectFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_room import Room
    from rom24.living import Living

ROOM_FORCE_DUEL = 4510  # KBK merc.h 1767
ROOM_NO_FLICKER = 23610  # KBK moremagic.c 403
ROOM_VNUM_1212 = 1212  # KBK moremagic.c 418: no flicker into it nor out of it


def _victim(ctx: api.SpellCtx) -> Living:
    """A TAR_CHAR_* spell's target is a character (see SpellCtx.target)."""
    return cast("Living", ctx.target)


def _room(ch: Living) -> Room:
    """A caster stands somewhere."""
    return cast("Room", ch.in_room)


# --- self immolation and the elemental shields ----------------------------------------


@api.spell(
    "self immolation",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=219,
    min_mana=100,
    beats=12,
    noun_damage="self immolation",
    msg_off="You cease to immolate.",
    msg_obj="",
)
def spell_self_immolation(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_self_immolation 36-60. The caster burns (the
    burn of each tick is KBK update.c 1329-1340, not here yet); a blow at
    the caster sears the striker (lib/fight.py). KBK never sets the
    affect's level: it is 0."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_affected(ctx.sn):
        ch.send("You are already immolating.\n")
        return
    af = magic.affect(
        ctx.sn,
        0,
        game_utils.c_div(ch.level, 4),
        location=0,
        aftype=state.AFT_SPELL,
        msg="sears you and opponents who strike at you",
        owner=state.original_name(ch),
    )
    ch.affect_add(af)
    handler_game.act("$n suddenly bursts into flames!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You suddenly burst into flames!", ch, None, None, merc.TO_CHAR)


# KBK moremagic.c 62-264, each elemental shield: what it makes one immune to,
# what the room and the one shielded see, and its word.
_SHIELDS = {
    "shield of bubbles": (
        "drowning attacks",
        "A protective shield of bubbles envelops $n.",
        "A protective shield of bubbles envelops you.",
        "bubbles",
    ),
    "shield of flames": (
        "fire and heat attacks",
        "A shield of flames flares into existence around $n.",
        "A shield of flames flares into existence around you.",
        "flames",
    ),
    "shield of frost": (
        "cold attacks",
        "The temperature around $n drops suddenly and forms a shield of frost about $m.",
        "The temperature around you drops suddenly and forms a shield of frost about you.",
        "frost",
    ),
    "shield of lightning": (
        "lightning attacks",
        "A shield of lightning crackles into existence around $n.",
        "A shield of lightning crackles into existence around you.",
        "lightning",
    ),
    "shield of wind": (
        "wind attacks",
        "Strong winds coalesce about $n in a shield of wind.",
        "Strong winds coalesce about you in a shield of wind.",
        "wind",
    ),
    "shield of dust": (
        "dirt and dust attacks",
        "The dust picks up from the earth, forming a shield of dust around $n.",
        "The dust picks up from the earth, forming a shield of dust around you.",
        "dust",
    ),
}


def _shield(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_* 62-264: two affects, the first 3%
    less damage taken (APPLY_DAM_MOD) with the words of the immunity, the
    second with the words of the 3%. The immunity itself is KBK handler.c
    check_immune (hooks/spells_more_immune.py)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim, sn = ctx.ch, _victim(ctx), ctx.sn
    immunity, to_room, to_victim, word = _SHIELDS[sn]
    if victim.is_affected(sn):
        if victim is ch:
            ch.send("You are already surrounded in a shield of %s.\n" % word)
        else:
            handler_game.act("$N is already surrounded by a shield of %s." % word, ch, None, victim, merc.TO_CHAR)
        return
    af = magic.affect(
        sn, ctx.level, 18, state.APPLY_DAM_MOD, -3, aftype=state.AFT_SPELL, msg="grants immunity to %s" % immunity
    )
    victim.affect_add(af)
    af.location, af.modifier = 0, 0
    state.affect(af).affect_list_msg = "reduces damage taken by 3%"
    victim.affect_add(af)
    handler_game.act(to_room, victim, None, None, merc.TO_ROOM)
    victim.send(to_victim + "\n")


@api.spell(
    "shield of bubbles",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=225,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your shield of bubbles pops.",
    msg_obj="",
)
def spell_shield_of_bubbles(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_bubbles 62-94."""
    _shield(ctx)


@api.spell(
    "shield of flames",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=222,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your shield of flames flickers and vanishes.",
    msg_obj="",
)
def spell_shield_of_flames(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_flames 96-128."""
    _shield(ctx)


@api.spell(
    "shield of frost",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=223,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your shield of frost melts.",
    msg_obj="",
)
def spell_shield_of_frost(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_frost 130-162."""
    _shield(ctx)


@api.spell(
    "shield of lightning",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=224,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your shield of lightning vanishes.",
    msg_obj="",
)
def spell_shield_of_lightning(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_lightning 164-196."""
    _shield(ctx)


@api.spell(
    "shield of wind",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=220,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your shield of winds disperses.",
    msg_obj="",
)
def spell_shield_of_wind(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_wind 198-230."""
    _shield(ctx)


@api.spell(
    "shield of dust",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=221,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your shield of dust crumbles.",
    msg_obj="",
)
def spell_shield_of_dust(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shield_of_dust 232-264."""
    _shield(ctx)


# --- the attack spells -----------------------------------------------------------------


@api.spell(
    "hydrolic ram",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=226,
    min_mana=40,
    beats=24,
    noun_damage="hydrolic ram",
    msg_off="",
    msg_obj="",
)
def spell_hydrolic_ram(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_hydrolic_ram 266-294: a jet of water, and by
    one's skill the foe is knocked down (a round's wait)."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    victim = cast("Living", ctx.target or ch.fighting)  # Living: KBK takes the foe when there is no target
    dam = game_utils.dice(level, 3) + level
    handler_game.act("You fire a concentrated jet of water at $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n fires a concentrated jet of water at $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n fires a concentrated jet of water at you!", ch, None, victim, merc.TO_VICT)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_DROWNING, True)
    chance = state.skill(ch, ctx.sn)
    if game_utils.number_percent() > chance:
        return
    handler_game.act("Your hydrolic ram blasts $N off $S feet!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n's hydrolic ram blasts you off your feet!", ch, None, victim, merc.TO_VICT)
    handler_game.act("$n's hydrolic ram knocks $N off $S feet!", ch, None, victim, merc.TO_NOTVICT)
    state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE)


@api.spell(
    "spontanious combustion",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=227,
    min_mana=100,
    beats=24,
    noun_damage="spontanious combustion",
    msg_off="",
    msg_obj="",
)
def spell_spontanious_combustion(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_spontanious_combustion 296-306."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    handler_game.act("$n screams in agony as flames engulf $s body.", victim, None, None, merc.TO_ROOM)
    victim.send("You feel a sudden intense pain throughout your body as you are engulfed in flames!\n")
    dam = game_utils.dice(level, 10) + 3 * ch.level
    if handler_magic.saves_spell(level, victim, merc.DAM_FIRE):
        dam = game_utils.c_div(dam, 2)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_FIRE, True)


@api.spell(
    "shockwave",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=228,
    min_mana=30,
    beats=24,
    noun_damage="shockwave",
    msg_off="",
    msg_obj="",
)
def spell_shockwave(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_shockwave 308-357: all but one's group fight the
    caster, and most are knocked down for 1 to 3 rounds. It deals no
    damage."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    ch = ctx.ch
    state_checks.WAIT_STATE(ch, 2 * merc.PULSE_VIOLENCE)
    handler_game.act("$n stomps $s foot and the ground begins to shake!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You stomp your foot and the ground begins to shake!", ch, None, None, merc.TO_CHAR)
    room = ch.in_room
    for vch in magic.people(room):
        if not magic.still_here(vch, room) or more.is_same_group(vch, ch):
            continue
        magic.yell_at(ch, vch)
        if vch.position != merc.POS_FIGHTING:
            vch.position = merc.POS_FIGHTING
            vch.fighting = ch
        if ch.position != merc.POS_FIGHTING:
            ch.position = merc.POS_FIGHTING
            ch.fighting = vch
        lag = game_utils.number_range(0, 3)
        if lag and not vch.is_affected(AffectFlag.FLYING):
            handler_game.act("$n is knocked of $s feet by the shockwave!", vch, None, None, merc.TO_ROOM)
            handler_game.act("You are knocked off your feet by the shockwave!", vch, None, None, merc.TO_CHAR)
            state_checks.WAIT_STATE(vch, lag * merc.PULSE_VIOLENCE)


@api.spell(
    "static charge",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_STANDING,
    slot=229,
    min_mana=150,
    beats=24,
    noun_damage="static shock",
    msg_off="Your charge disipates.",
    msg_obj="$p's hair stops standing on end.",
)
def spell_static_charge(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_static_charge 359-384: the next blow at the
    caster shocks the striker (lib/fight.py)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    victim = _victim(ctx)
    if victim.is_affected(ctx.sn):
        victim.send("You are already fully charged!\n")
        return
    af = magic.affect(
        ctx.sn,
        ctx.level,
        game_utils.number_range(1, 5),
        location=0,
        aftype=state.AFT_SPELL,
        msg="charges you with static for one attack",
    )
    victim.affect_add(af)
    victim.send("You charge yourself with static electricity!\n")
    handler_game.act("$n begins to glow softly as $s hair begins to stand on end.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "flicker",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_FIGHTING,
    slot=230,
    min_mana=35,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_flicker(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_flicker 386-432: to a random room of the same
    area. KBK draws a vnum from 0 to 30000 until one fits, 30000 times at
    most."""
    state = api.pack_module("kbk/lib/state.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    ch = ctx.ch
    chance = state.skill(ch, ctx.sn) - 10
    if ch.position == merc.POS_FIGHTING:
        chance -= 50
    if game_utils.number_percent() > chance:
        ch.send("You begin to flicker but nothing happens.\n")
        handler_game.act("$n seems to flicker for a moment but nothing happens.", ch, None, None, merc.TO_ROOM)
        return
    here = _room(ch)
    if here.vnum in (ROOM_NO_FLICKER, ROOM_FORCE_DUEL):
        ch.send("You fail.\n")
        return
    count = 0
    while True:
        count += 1
        if count > 30000:
            ch.send("you fail.\n")
            return
        room = more.room_of(game_utils.number_range(0, 30000))
        if (
            room is not None
            and room.area == here.area
            and not room.room_flags & RoomFlag.PRIVATE
            and not room.room_flags & RoomFlag.NO_RECALL
            and not more.guild_room(room)
            and ch.can_see_room(room)
            and not room.room_flags & RoomFlag.SOLITARY
            and here.vnum != ROOM_VNUM_1212
            and room.vnum != ROOM_VNUM_1212
        ):
            break
    handler_game.act("$n begins to flicker and suddenly dissapears!", ch, None, None, merc.TO_ROOM)
    ch.send("You begin to flicker and suddenly find yourself somewhere else!\n")
    here.get(ch)
    room.put(ch)
    handler_game.act("The likeness of $n flickers into being.", ch, None, None, merc.TO_ROOM)
    ch.do_look("auto")


@api.spell(
    "smoke",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=231,
    min_mana=15,
    beats=12,
    noun_damage="",
    msg_off="The smoke clears your eyes",
    msg_obj="blinks $s and wipes out the smoke",
)
def spell_smoke(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_smoke 434-476: a round of blindness."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if victim.is_affected(AffectFlag.BLIND):
        ch.send("They are already blind.\n")
        return
    handler_game.act("$n breathes a puff of smoke into $N's face!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n breaths a puff of smoke into your face!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You breath a puff of smoke into $N's face!", ch, None, victim, merc.TO_CHAR)
    if handler_magic.saves_spell(ctx.level, victim, merc.DAM_OTHER):
        handler_game.act("$n manages to keep the smoke out of their eyes.", victim, None, None, merc.TO_ROOM)
        handler_game.act("You manage to keep the smoke out of your eyes.", victim, None, None, merc.TO_CHAR)
        return
    if victim.race.name == "lich":
        handler_game.act("$n doesn't seem to be affected by the smoke.", victim, None, None, merc.TO_ROOM)
        handler_game.act("The smoke doesn't seem to affect you.", victim, None, None, merc.TO_CHAR)
        return
    af = magic.affect(
        ctx.sn, ctx.level, 1, merc.APPLY_HITROLL, -4, bitvector=AffectFlag.BLIND, aftype=state.AFT_SPELL
    )
    victim.affect_add(af)
    victim.send("The smoke gets in your eyes and blinds you!\n")
    handler_game.act("$n is blinded by the smoke.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "nullify sound",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=232,
    min_mana=35,
    beats=12,
    noun_damage="",
    msg_off="The world no longer seems so quiet.",
    msg_obj="",
)
def spell_nullify_sound(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_nullify_sound 478-511. What the silence keeps
    one from (KBK's speech and casting) is not here yet: the affect only
    lasts its 3 hours."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if ch is victim:
        ch.send("That would not be wise.\n")
        return
    if victim.is_affected(ctx.sn):
        handler_game.act("$N cannot hear anything already.", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(ctx.level, victim, merc.DAM_NONE):
        return
    victim.affect_add(magic.affect(ctx.sn, ctx.level, 3, location=0, aftype=state.AFT_SPELL))
    handler_game.act("You have destroyed all sound near $N!", ch, None, victim, merc.TO_CHAR)
    victim.send("The world suddenly grows very silent!\n")


@api.spell(
    "displacement",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=234,
    min_mana=120,
    beats=12,
    noun_damage="",
    msg_off="You no longer mask your true location.",
    msg_obj="",
)
def spell_displacement(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_displacement 513-543: a chance that a blow
    misses outright (lib/fight.py faded)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if ch is not victim:
        ch.send("You can only cast this spell on yourself.\n")
        return
    if ch.is_affected(ctx.sn):
        handler_game.act("Your true location is already masked.", ch, None, None, merc.TO_CHAR)
        return
    af = magic.affect(
        ctx.sn, ctx.level, 10, location=0, aftype=state.AFT_SPELL, msg="grants a chance to avoid attacks completely"
    )
    victim.affect_add(af)
    handler_game.act("Your body begins to flicker with translucency.", ch, None, victim, merc.TO_CHAR)


@api.spell(
    "detect illusion",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=233,
    min_mana=10,
    beats=12,
    noun_damage="",
    msg_off="Your senses return to normal.",
    msg_obj="",
)
def spell_detect_illusion(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_detect_illusion 545-573. As in KBK, it asks
    whether the caster (not the target) has it already. What it reveals is
    not here yet: the affect only lasts."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    dur = game_utils.c_div(ch.level, 3)
    if victim is not ch:
        dur = game_utils.c_div(dur, 2)
    if ch.is_affected(ctx.sn):
        handler_game.act("Your senses are already enhanced.", ch, None, None, merc.TO_CHAR)
        return
    victim.affect_add(magic.affect(ctx.sn, ctx.level, dur, location=0, aftype=state.AFT_SPELL))
    handler_game.act("Your eyes gleam with a heightened awareness of illusion.", victim, None, None, merc.TO_CHAR)


@api.spell(
    "ice slick",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=235,
    min_mana=150,
    beats=48,
    noun_damage="fall",
    msg_off="You feel ready to create another ice slick.",
    msg_obj="",
)
def spell_ice_slick(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_ice_slick 575-621. Port stub: the spell lays
    an affect on the room (AFF_ROOM_ICE_SLICK), and the engine has no
    affects on rooms yet. It does nothing."""
    api.pack_module("kbk/lib/spells_magicA_helpers.py").not_yet(ctx.ch, ctx.sn, "KBK's room affects")


@api.spell(
    "create vacume",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=236,
    min_mana=300,
    beats=120,
    noun_damage="asphyxiation",
    msg_off="You can create another vacume now.",
    msg_obj="",
)
def spell_create_vacume(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_create_vacume 623-669. Port stub: the spell
    lays an affect on the room (AFF_ROOM_VACUME), and the engine has no
    affects on rooms yet. It does nothing."""
    api.pack_module("kbk/lib/spells_magicA_helpers.py").not_yet(ctx.ch, ctx.sn, "KBK's room affects")


@api.spell(
    "hellfire",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=237,
    min_mana=80,
    beats=36,
    noun_damage="hellfire",
    msg_off="The hellfire subsides",
    msg_obj="The hellfire consuming $n subsides",
)
def spell_hellfire(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_hellfire 671-706: a great burn, and burns that
    last 4 hours (their damage each tick is KBK update.c 1341-1352, not here
    yet)."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    dambase = 320
    if not ch.is_npc() and magic.check_spellcraft(ch, ctx.sn):
        dambase = 350
        level += 2
    dam = dambase + game_utils.number_percent()
    if handler_magic.saves_spell(level + 1, victim, merc.DAM_FIRE):
        dam -= 200
    handler_game.act("$N is consumed by hellish flames.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You are consumed by hellish flames.", ch, None, victim, merc.TO_VICT)
    handler_game.act("$N is consumed by hellish flames.", ch, None, victim, merc.TO_CHAR)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_FIRE, True)
    if victim.is_affected(ctx.sn):
        return
    af = magic.affect(
        ctx.sn, level, 4, location=0, aftype=state.AFT_SPELL, msg="induces major burns", owner=state.original_name(ch)
    )
    victim.affect_add(af)


@api.spell(
    "pyrotechnics",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=238,
    min_mana=90,
    beats=24,
    noun_damage="pyrotechnics",
    msg_off="",
    msg_obj="",
)
def spell_pyrotechnics(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_pyrotechnics 708-743: fire at all in the room
    but one's group and cabal. As in KBK, every player struck out of a
    fight yells, whoever casts."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    dambase = 150
    if not ch.is_npc() and magic.check_spellcraft(ch, ctx.sn):
        dambase = 350
        level += 2
    handler_game.act("Sparks and flames begin to spew forth from $n's outstreched hands.", ch, None, None, merc.TO_ROOM)
    handler_game.act("The air fills with sparks and fire scorching everything in sight!", ch, None, None, merc.TO_ROOM)
    room = ch.in_room
    cabal = state.char(ch).cabal
    for vch in magic.people(room):
        if not magic.still_here(vch, room):
            continue
        if more.is_same_group(vch, ch) or fight.is_safe(ch, vch):
            continue
        if cabal and cabal == state.char(vch).cabal:
            continue
        if not vch.is_npc() and (ch.fighting is None or vch.fighting is None):
            magic.myell(vch, "Die, %s, you sorcerous dog!" % state_checks.PERS(ch, vch))
        dam = dambase + game_utils.number_percent()
        dam = int(dam + game_utils.number_percent() * 1.3)
        if handler_magic.saves_spell(level + 1, vch, merc.DAM_FIRE):
            dam = int(dam * 0.66)
        kbk_fight.damage(ch, vch, dam, ctx.sn, merc.DAM_FIRE, True)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


@api.spell(
    "ball lightning",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=239,
    min_mana=30,
    beats=12,
    noun_damage="ball lightning",
    msg_off="",
    msg_obj="",
)
def spell_ball_lightning(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_ball_lightning 745-790: the foe takes the most,
    each of its group the rest."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    more = api.pack_module("kbk/lib/spells_more_helpers.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    target_dam = 225 + game_utils.number_range(10, 20)
    offtarget_dam = 185 + game_utils.number_range(5, 15)
    if victim is ch:
        ch.send("Logic prevails and prevents you from doing that.\n")
        return
    if magic.check_spellcraft(ch, "ball lightning"):
        target_dam += magic.spellcraft_dam(20, 5)
        offtarget_dam += magic.spellcraft_dam(20, 7)
    handler_game.act("You release a ball of lightning towards $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n releases a ball of lightning towards $N!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n releases a ball of lightning towards you!", ch, None, victim, merc.TO_VICT)
    room = victim.in_room
    for rch in magic.people(room):
        if not magic.still_here(rch, room):
            continue
        if more.is_same_group(rch, victim) and rch is not victim:
            handler_game.act("The ball of lightning explodes into a dazzling array of light near you!", ch, None, rch, merc.TO_VICT)
            handler_game.act("Your ball of lightning explodes into a dazzling array of light near $N!", ch, None, rch, merc.TO_CHAR)
            handler_game.act("$n's ball of lightning explodes into a dazzling array of light near $N!", ch, None, rch, merc.TO_NOTVICT)
            dam = offtarget_dam
            if handler_magic.saves_spell(level, rch, merc.DAM_LIGHTNING):
                dam = int(dam * 0.66)
            _ball(ch, rch, dam)
        if rch is victim:
            handler_game.act(
                "The ball of lightning slams directly into you, exploding into an array of dazzling light!", ch, None, rch, merc.TO_VICT
            )
            handler_game.act(
                "Your ball of lightning slams directly into $N, exploding into an array of dazzling light!", ch, None, rch, merc.TO_CHAR
            )
            handler_game.act(
                "$n's ball of lightning slams directly into $N, exploding into an array of dazzling light!!",
                ch,
                None,
                rch,
                merc.TO_NOTVICT,
            )
            dam = target_dam
            if handler_magic.saves_spell(level, rch, merc.DAM_LIGHTNING):
                dam = int(dam * 0.66)
            _ball(ch, rch, dam)


def _ball(ch: Living, rch: Living, dam: int) -> None:
    """KBK moremagic.c 773 and 783: the blast of a ball of lightning."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    kbk_fight.damage_newer(
        ch, rch, dam, "ball lightning", merc.DAM_LIGHTNING, True, kbk_fight.HIT_UNBLOCKABLE, kbk_fight.HIT_NOADD,
        kbk_fight.HIT_NOMULT, "ball of lightning", kbk_fight.PLURAL, kbk_fight.DAM_POSSESSIVE, None, False,
    )


@api.spell(
    "fatigue",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=50,
    beats=12,
    noun_damage="fatigue",
    msg_off="",
    msg_obj="",
)
def spell_fatigue(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_fatigue 792-810: a mental blow that, unsaved,
    takes moves too."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    dam = game_utils.number_range(100, 150)
    saved = False
    if handler_magic.saves_spell(level, victim, merc.DAM_MENTAL):
        dam -= 40
        saved = True
    if not saved:
        handler_game.act("$n looks fatigued.", victim, None, None, merc.TO_ROOM)
        handler_game.act("You feel very fatigued.", victim, None, None, merc.TO_CHAR)
        victim.move -= game_utils.dice(level, 3)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_MENTAL, True)


@api.spell(
    "rot",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=804,
    min_mana=50,
    beats=12,
    noun_damage="decomposition",
    msg_off="Your body stops decomposing.",
    msg_obj="",
)
def spell_rot(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_rot 972-1005: the body decomposes, a point of
    constitution at first (the rest of the rot each tick is KBK update.c
    1287-1316, not here yet)."""
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if victim.is_affected(ctx.sn):
        handler_game.act("$N is already decomposing.", ch, None, victim, merc.TO_CHAR)
        return
    if handler_magic.saves_spell(ctx.level, victim, merc.DAM_DISEASE) or (
        victim.is_npc() and victim.act & api.ActFlag.UNDEAD
    ):
        handler_game.act("$N's body resists the decomposition.", ch, None, victim, merc.TO_CHAR)
        return
    af = magic.affect(
        ctx.sn,
        ctx.level,
        game_utils.c_div(victim.stat(merc.STAT_CON) * 6, 5),
        merc.APPLY_CON,
        -1,
        aftype=state.AFT_MALADY,
        owner=state.original_name(ch),
    )
    victim.affect_add(af)
    victim.send("You feel your body begin to decompose.\n")
    handler_game.act("$n looks like $e is decomposing.", victim, None, None, merc.TO_ROOM)


@api.spell(
    "psionic blast",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=816,
    min_mana=50,
    beats=12,
    noun_damage="psionic blast",
    msg_off="You can once again assault minds.",
    msg_obj="",
)
def spell_psi_blast(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_psi_blast 1393-1433: the illithids' blast of
    the mind, and the caster rests 10 hours. As in KBK, two of its lines end
    with no new line."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    if ch.is_affected(ctx.sn):
        ch.send("Your mind hasn't regained strength enough to assault minds.")
        return
    if handler_magic.saves_spell(level - 4, victim, merc.DAM_NEGATIVE):
        handler_game.act("$n reels but is not over come by your mind.", victim, None, None, merc.TO_ROOM)
        handler_game.act("Your mind is brutally assaulted, but you resist.", victim, None, None, merc.TO_CHAR)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 1)
        return
    if magic.check_spellcraft(ch, ctx.sn):
        dam = magic.spellcraft_dam(int(6 + level / 1.5), 9)
    else:
        dam = game_utils.dice(6 + game_utils.c_div(level, 2), 8)
    if handler_magic.saves_spell(level, victim, merc.DAM_MENTAL):
        dam = game_utils.c_div(dam, 2)
    kbk_fight.damage(ch, victim, dam, ctx.sn, merc.DAM_MENTAL, True)
    handler_game.act("$N reels as their mind is brutally assaulted!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$N reels from your mental blast!", ch, None, victim, merc.TO_CHAR)
    victim.send("Your reels from the brutal assault.")
    ch.affect_add(magic.affect(ctx.sn, level, 10, aftype=state.AFT_SPELL))
    state_checks.WAIT_STATE(victim, merc.PULSE_VIOLENCE * 3)


@api.spell(
    "haunting",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=654,
    min_mana=75,
    beats=12,
    noun_damage="haunting",
    msg_off="Your mind eases as the haunting images fade.",
    msg_obj="",
)
def spell_haunting(ctx: api.SpellCtx) -> None:
    """KBK moremagic.c spell_haunting 1864-1908: a mental blow, and haunting
    thoughts that weaken one's saves for 10 hours (their pain each tick is
    KBK update.c 1125-1136, not here yet)."""
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    magic = api.pack_module("kbk/lib/spells_magicA_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    if victim is ch:
        ch.send("Now thats just stupid talk.\n")
        return
    if handler_magic.saves_spell(level + 15, victim, merc.DAM_NEGATIVE):
        ch.send("You failed to invoke haunting thoughts.\n")
        return
    dam = game_utils.dice(game_utils.c_div(level, 3), 7)
    kbk_fight.damage(ch, victim, dam, "haunting", merc.DAM_MENTAL, True)
    handler_game.act("$n narrows $s eyes and plagues $N's mind with haunting images!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n plagues your mind with haunting images!", ch, None, victim, merc.TO_VICT)
    handler_game.act("You plague $N's mind with haunting images!", ch, None, victim, merc.TO_CHAR)
    if victim.instance_id not in instance.characters or victim.is_affected("haunting"):
        return
    af = magic.affect(
        "haunting",
        level,
        10,
        location=0,
        aftype=state.AFT_MALADY,
        msg="induces painful, haunting thoughts",
        owner=state.original_name(ch),
    )
    victim.affect_add(af)
    af.location = merc.APPLY_SAVES
    af.modifier = 10 + game_utils.number_range(5, 12)
    victim.affect_add(af)
