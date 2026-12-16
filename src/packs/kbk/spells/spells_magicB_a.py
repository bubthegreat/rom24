"""KBK magic.c spells, second half, part A: fire and ice to prevent healing.
Each is KBK's own; stock has none of them."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, ExtraFlag, RoomFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

# KBK merc.h 864-871: mobs that no word of fear shakes.
FEARLESS = (3800, 8800, 5700, 9902, 4501, 5800, 4524)  # ANCIENT, BOUNTY, RAGER, OUTLAW, KNIGHT, ARCANA, ENFORCER
MOB_VNUM_DECOY = 2916  # KBK merc.h 851
OBJ_VNUM_PROTECTORATE = 2912  # KBK merc.h 1299
OBJ_VNUM_BADGE = 2913  # KBK merc.h 1300


def _victim(ctx: api.SpellCtx) -> Living:
    """A TAR_CHAR_* spell's target is a character (see SpellCtx.target)."""
    return cast("Living", ctx.target)


def _room(ch: Living) -> Room:
    """A caster stands somewhere."""
    return cast("Room", ch.in_room)




def _dice_f(level: int, factor: float, size: int) -> int:
    """KBK dice(level * f, size): C turns the double into an int first."""
    return game_utils.dice(int(level * factor), size)


@api.spell(
    "fire and ice",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=810,
    min_mana=16,
    beats=24,
    noun_damage="fire and ice",
    msg_off="",
    msg_obj="",
)
def spell_fire_and_ice(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_fire_and_ice 9565-9621: a blast of frost or fire,
    then one of the other."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, sn, level, victim = ctx.ch, ctx.sn, ctx.level, _victim(ctx)
    if "fire breath" not in const.skill_table or "frost breath" not in const.skill_table:
        ch.send("The elements fail to combine.\n")
        return
    if game_utils.number_percent() > 50:
        sn_type, d_type = "frost breath", merc.DAM_COLD
    else:
        sn_type, d_type = "fire breath", merc.DAM_FIRE
    if helpers.check_spellcraft(ch, sn):
        dam = helpers.spellcraft_dam(level * 3, 4)
    else:
        dam = _dice_f(level, 1.75, 4)
    handler_game.act("$n unleashes a blast of fire and ice!", ch, None, None, merc.TO_ROOM)
    ch.send("You unleash a blast of fire and ice!\n")
    if not ch.is_npc():
        dam //= 2
    kbk_fight.damage(ch, victim, dam, sn_type, d_type, True)
    if helpers.check_spellcraft(ch, sn):
        dam = helpers.spellcraft_dam(level * 3, 4)
    else:
        dam = _dice_f(level, 1.75, 4)
    if d_type == merc.DAM_COLD:
        d_type, sn_type = merc.DAM_FIRE, "fire breath"
    else:
        d_type, sn_type = merc.DAM_COLD, "frost breath"
    if not ch.is_npc():
        dam //= 3
    kbk_fight.damage(ch, victim, dam, sn_type, d_type, True)


@api.spell(
    "utter heal",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=811,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_utter_heal(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_utter_heal 9663-9701. As in KBK, the poison and the
    plague it looks for are the caster's, and it strips them from the target."""
    state = api.pack_module("kbk/lib/state.py")
    ch, victim = ctx.ch, _victim(ctx)
    if state.is_evil(ch):
        ch.send("The Gods of darkness do not grant such beneficial spells to their clerics.\n")
        return
    if victim.is_affected("atrophy"):
        victim.affect_strip("atrophy")
        victim.send("Your body stops wasting away.\n")
        handler_game.act("$n's body stops wasting away.", victim, None, None, merc.TO_ROOM)
        return
    if ch.is_affected("poison") or ch.is_affected("poisondust"):
        handler_game.act("$n looks better.", victim, None, None, merc.TO_ROOM)
        victim.send("You feel a warm sensation running through you.\n")
        victim.affect_strip("poison")
        victim.affect_strip("poisondust")
    if ch.is_affected("plague"):
        handler_game.act("The sores on $n's body disappear.", victim, None, None, merc.TO_ROOM)
        victim.send("The sores on your body disappear.\n")
        victim.affect_strip("plague")
    victim.send("You feel better!\n")
    victim.hit = min(victim.hit + 100, victim.max_hit)
    if victim is not ch:
        ch.send("Ok.\n")


@api.spell(
    "atrophy",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=812,
    min_mana=25,
    beats=12,
    noun_damage="atrophy",
    msg_off="Your body ceases wasting away.",
    msg_obj="",
)
def spell_atrophy(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_atrophy 9623-9656: the body wastes away (its
    regeneration falls by 10)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level, victim = ctx.ch, ctx.sn, ctx.level, _victim(ctx)
    if victim.is_affected(sn):
        ch.send("You are already wasting away.\n" if victim is ch else "They are already wasting away.\n")
        return
    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER) or victim.race.name == "troll":
        ch.send("Spell failed.\n")
        return
    victim.affect_add(
        handler.init_affect(sn, level, 2, location=state.APPLY_REGENERATION, modifier=-10, aftype=state.spell_aftype(ch))
    )
    victim.send("You feel an intense pain as your body begins to waste away.\n")
    handler_game.act("$n looks very sick as $s body starts wasting away before your eyes!", victim, None, None, merc.TO_ROOM)


@api.spell(
    "hold person",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=592,
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="The stiffness in your body wears off.",
    msg_obj="",
)
def spell_hold_person(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_hold_person 9760-9818. The affect only marks the
    victim; what it holds back is the business of the code that reads it."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level, victim = ctx.ch, ctx.sn, ctx.level, _victim(ctx)
    if state_checks.IS_IMMORTAL(victim):
        handler_game.act("$N shrugs off your spell.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("You shrug off $n's spell.", ch, None, victim, merc.TO_VICT)
        return
    if victim.is_affected(sn):
        ch.send("They are are already as paralyzed as they can be.\n")
        state.improve(ch, sn, False, 1)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
        return
    chance = int(55 + victim.saving_throw * 0.5)
    if chance < 35:
        chance = 35
    if victim.is_affected(AffectFlag.SLOW):
        chance = int(chance * 1.5)
    if victim.is_affected(AffectFlag.HASTE):
        chance = int(chance * 0.5)
    if victim.position == merc.POS_FIGHTING:
        chance -= 13
    if victim.is_affected("resist paralysis"):
        chance -= 25
    chance -= 10
    chance = min(chance, 35)
    if chance < game_utils.number_percent():
        ch.send("You failed.\n")
        victim.send("You feel a slight tightening of your muscles, but it goes away.\n")
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        return
    victim.affect_add(handler.init_affect("hold person", level, 1, aftype=state.AFT_SPELL, msg="restricts movement"))
    victim.send("Your body stiffens up, you can't do anything!\n")
    handler_game.act("$n suddenly stiffens up, $s face taut with agony.", victim, None, None, merc.TO_ROOM)
    state.improve(ch, sn, True, 1)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)


@api.spell(
    "power word fear",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=801,
    min_mana=20,
    beats=6,
    noun_damage="",
    msg_off="You feel the fear plaguing your mind fade away.",
    msg_obj="",
)
def spell_power_word_fear(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_power_word_fear 9273-9386. KBK's raw_kill (a death
    with no reward) is the engine's raw_kill here, until KBK's raw_kill_new
    is ported."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level, victim = ctx.ch, ctx.sn, ctx.level, _victim(ctx)
    if victim is ch:
        ch.send("That wouldn't work.\n")
        return
    handler_game.act("$n points at $N and utters the word 'Fear!'", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("$n points at you and utters the word 'Fear!'", ch, None, victim, merc.TO_VICT)
    handler_game.act("You point at $N and utter the word 'Fear!'", ch, None, victim, merc.TO_CHAR)
    if not state_checks.IS_AWAKE(victim):
        handler_game.act("$n shivers momentarily but it passes.", victim, None, None, merc.TO_ROOM)
        victim.send("You feel a brief terror, but it passes away in your dreams.\n")
        return
    if victim.is_affected(sn):
        ch.send("They are already affected by a word of power.\n")
        victim.send("You feel a shiver pass through you but it has no further affect.\n")
        return
    if (victim.is_npc() and state.mob_vnum(victim) in FEARLESS) or handler_magic.saves_spell(level, victim, merc.DAM_OTHER):
        handler_game.act("$n shivers momentarily but it passes.", victim, None, None, merc.TO_ROOM)
        victim.send("You feel a brief terror, but it passes.\n")
        return
    bad_fail = utter_fail = False
    if not handler_magic.saves_spell(level - 2, victim, merc.DAM_OTHER):
        bad_fail = True
        if not handler_magic.saves_spell(level - 5, victim, merc.DAM_OTHER):
            utter_fail = True
    if utter_fail:
        handler_game.act("$n's eyes widen and $s heart ruptures from shock!", victim, None, None, merc.TO_ROOM)
        victim.send("You feel a terror so intense your heart stops dead!\n")
        fight.raw_kill(victim)
        return
    handler_game.act(
        "$n's eyes widen in shock and $s entire body freezes in momentary terror.", victim, None, None, merc.TO_ROOM
    )
    victim.send("You feel an overwhelming terror and you shudder in momentary shock.\n")
    span = level // 10
    duration = game_utils.number_range(1, 5) + span
    for location, low, high in (
        (merc.APPLY_CON, 2, span + 1),
        (merc.APPLY_STR, 2, span + 1),
        (merc.APPLY_DEX, 1, span),
        (merc.APPLY_HIT, 2, span),
        (merc.APPLY_DAMROLL, 2, span),
    ):
        modifier = -game_utils.number_range(low, high)
        victim.affect_add(handler.init_affect(sn, level, duration, location=location, modifier=modifier, aftype=state.AFT_SPELL))
    for _ in range(3):
        if victim.position == merc.POS_FIGHTING:
            victim.do_flee("")
    if bad_fail:
        state_checks.WAIT_STATE(victim, 12)


@api.spell(
    "imbue regeneration",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=806,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="Your body stops regenerating.",
    msg_obj="",
)
def spell_regeneration(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_regeneration 9390-9460: it first ends a wasting
    (atrophy, prevent healing, wither); else the body heals faster."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level, victim = ctx.ch, ctx.sn, ctx.level, _victim(ctx)
    if victim.is_affected("atrophy"):
        handler_game.act("$n's body stops wasting away.", victim, None, None, merc.TO_ROOM)
        victim.send("Your body stops wasting away.\n")
        victim.affect_strip("atrophy")
        return
    if victim.is_affected("prevent healing"):
        handler_game.act("$n's sickly looking complexion clears up.", victim, None, None, merc.TO_ROOM)
        victim.send("You no longer feel so sick and weary.\n")
        victim.affect_strip("prevent healing")
        return
    if victim.is_affected("wither"):
        if victim is not ch:
            handler_game.act("$N's emanciated body heals up with your touch.", ch, None, victim, merc.TO_CHAR)
            handler_game.act("Your emanciated body heals up with $n's touch.", ch, None, victim, merc.TO_VICT)
            handler_game.act("$N's emanciated body heals up with $n's touch.", ch, None, victim, merc.TO_NOTVICT)
        else:
            ch.send("Your emaciated body parts heal up.\n")
            handler_game.act("$n's emaciated body heals up.", ch, None, None, merc.TO_ROOM)
        victim.affect_strip("wither")
        return
    if victim.is_affected(sn):
        ch.send(
            "You are already healing at an improved rate.\n" if victim is ch else "They are already healing at an improved rate.\n"
        )
        return
    if state.skill(ch, "greater regeneration") < 5:
        modifier = 10
    else:
        ch.send("Your deity enhances the potency of the regeneration!\n")
        modifier = 35
    victim.affect_add(
        handler.init_affect(sn, level, level // 5, location=state.APPLY_REGENERATION, modifier=modifier, aftype=state.AFT_COMMUNE)
    )
    victim.send("You feel your body warm with an inner health.\n")
    if victim is not ch:
        ch.send("You boost their recuperation ability.\n")


@api.spell(
    "restoration",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=807,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_restoration(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_restoration 9466-9524: it ends forget, wither,
    prevent healing and atrophy, and may dispel undead drain and rot."""
    helpers = api.pack_module("kbk/lib/spells_magicB_helpers.py")
    ch, level, victim = ctx.ch, ctx.level, _victim(ctx)
    success = False
    for sn, told, seen in (
        ("forget", "You feel your mind becoming clearer.\n", "$n looks less confused."),
        ("wither", "Your emaciated body is restored.\n", "$n's emaciated body looks healthier."),
        ("prevent healing", "You no longer feel so sickly and weary.\n", "$n's sickly complexion clears up."),
    ):
        if victim.is_affected(sn):
            victim.send(told)
            handler_game.act(seen, victim, None, None, merc.TO_ROOM)
            victim.affect_strip(sn)
            success = True
    if victim.is_affected("atrophy"):  # as in KBK, it does not count as a success
        handler_game.act("$n's body stops wasting away.", victim, None, None, merc.TO_ROOM)
        victim.send("Your body stops wasting away.\n")
        victim.affect_strip("atrophy")
    if victim.is_affected("undead drain") and helpers.check_dispel(level + 15, victim, "undead drain"):
        handler_game.act("$n looks much better.", victim, None, None, merc.TO_ROOM)
        victim.affect_strip("undead drain")
        success = True
    if victim.is_affected("rot") and helpers.check_dispel(level, victim, "rot"):
        handler_game.act("$n stops decomposing.", victim, None, None, merc.TO_ROOM)
        victim.affect_strip("rot")
        success = True
    if not success:
        ch.send("Spell had no effect.\n")


@api.spell(
    "channel",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=555,
    min_mana=100,
    beats=24,
    noun_damage="",
    msg_off="Your mind loses its mental strength and you feel less healthy.",
    msg_obj="",
)
def spell_channel(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_channel 4142-4172 (Arcana's power): 40% of one's
    own mana as health, for a day."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if cabals.cabal_down(ch, "arcana", True):
        return
    if ch.is_affected(sn) or ch.hit > ch.max_hit:
        ch.send("You are already as healthy as you can get.\n")
        return
    if ch.is_npc():
        return
    perm_mana = cast("Pc", ch).perm_mana  # Pc: not is_npc() above
    ch.hit = int(ch.hit + perm_mana * 0.4)
    ch.affect_add(
        handler.init_affect(sn, level, 24, location=merc.APPLY_HIT, modifier=int(perm_mana * 0.4), aftype=state.AFT_POWER)
    )
    ch.send("You feel your health improve as you control your body with your mind.\n")


@api.spell(
    "life transfer",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=609,
    min_mana=10,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_life_transfer(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_life_transfer 6248-6272."""
    ch, victim = ctx.ch, _victim(ctx)
    if victim is ch:
        ch.send("You can't grant life to yourself.\n")
        return
    hp = ch.hit if ch.hit < 10 else 10
    handler_game.act("$n transfers part of $s life to $N.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You transfer part of your life to $N.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n transfers part of $s life to you.", ch, None, victim, merc.TO_VICT)
    ch.hit -= hp
    hp += ch.level // 2
    hp += game_utils.number_range(0, ch.level)
    victim.hit = min(victim.hit + hp, victim.max_hit)


@api.spell(
    "safety",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=690,
    min_mana=75,
    beats=24,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_safety(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_safety 7588-7631: the group in the room goes to
    the caster's hometown. As in KBK, a cabal's room only warns the players
    (the second pass does not look at it), and the group's mobs go too."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    town = cast("int", state.char(ch).hometown)
    recall = api.pack_module("kbk/lib/spells_magicB_helpers.py").HOMETOWN_RECALL[town] if 0 <= town < len(api.pack_module("kbk/lib/spells_magicB_helpers.py").HOMETOWN_RECALL) else 0
    destination = ctx.room_at(recall) or ctx.room_at(api.pack_module("kbk/lib/spells_magicB_helpers.py").ROOM_VNUM_TEMPLE)
    room = _room(ch)
    present = [instance.characters[number] for number in room.people]
    cabal = api.pack_module("kbk/lib/cabals_helpers.py").of(room)
    for gch in present:
        if gch.is_npc() or not ch.is_same_group(gch):
            continue
        if room.room_flags & RoomFlag.NO_RECALL or gch.is_affected(AffectFlag.CURSE) or (cabal and state.char(ch).cabal != cabal):
            gch.send("Spell failed.\n")
        else:
            handler_game.act("$n suddenly vanishes!", gch, None, None, merc.TO_ROOM)
    for gch in present:
        if not ch.is_same_group(gch):
            continue
        if _room(gch).room_flags & RoomFlag.NO_RECALL or gch.is_affected(AffectFlag.CURSE):
            continue
        if gch.fighting is not None:
            fight.stop_fighting(gch, True)
        _room(gch).get(gch)
        cast("Room", destination).put(gch)  # Room: KBK's temple is in its areas
        handler_game.act("$n suddenly appears in the room.", gch, None, None, merc.TO_ROOM)
        gch.do_look("auto")
    ch.move //= 2


def _cabal_armor(ctx: api.SpellCtx, vnum: int, timer: int, aftype: int, mods: tuple[tuple[int, int], ...]) -> Items:
    """KBK magic.c spell_badge 7835-7876 and spell_protectorate_plate
    7690-7729: a piece of armor with its affects (TO_OBJECT, permanent)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    ch = ctx.ch
    plate = object_creator.create_item(instance.item_templates[vnum], 0)
    plate.level = ch.level
    plate.timer = timer
    for location, modifier in mods:
        plate.affect_add(
            handler.init_affect(ctx.sn, ctx.level, -1, location=location, modifier=modifier, where=merc.TO_OBJECT, aftype=aftype)
        )
    return plate


def _give(ch: Living, plate: Items) -> None:
    ch.put(plate)
    handler_game.act("$n creates $p!", ch, plate, None, merc.TO_ROOM)
    handler_game.act("You create $p!", ch, plate, None, merc.TO_CHAR)


@api.spell(
    "badge",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=640,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_badge(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_badge 7835-7876 (the Outlaw's power)."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if cabals.cabal_down(ch, "outlaw", True):
        return
    mod = min(2 + ch.level // 20, 4)
    plate = _cabal_armor(
        ctx,
        OBJ_VNUM_BADGE,
        45,
        state.AFT_POWER,
        (
            (merc.APPLY_HITROLL, mod),
            (merc.APPLY_DAMROLL, mod),
            (merc.APPLY_HIT, max(20, min(2 * ch.level, 75))),
            (merc.APPLY_STR, 1),
            (merc.APPLY_WIS, 1),
        ),
    )
    _give(ch, plate)


@api.spell(
    "protectorate plate",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=631,
    min_mana=75,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_protectorate_plate(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_protectorate_plate 7690-7729."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    plate = _cabal_armor(
        ctx,
        OBJ_VNUM_PROTECTORATE,
        48,
        state.AFT_SPELL,
        (
            (merc.APPLY_HITROLL, 10),
            (merc.APPLY_DAMROLL, 10),
            (merc.APPLY_HIT, max(20, min(2 * ch.level, 100))),
            (merc.APPLY_STR, 5),
            (merc.APPLY_WIS, 5),
        ),
    )
    if ch.level > 35:
        plate.extra_flags |= ExtraFlag.HUM
    if ch.level > 40:
        plate.extra_flags |= ExtraFlag.GLOW
    _give(ch, plate)


@api.spell(
    "decoy",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_DEFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=632,
    min_mana=40,
    beats=12,
    noun_damage="",
    msg_off="You are informed that more decoys are ready for your use.",
    msg_obj="",
)
def spell_decoy(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_decoy 7633-7688 (the Outlaw's power): one or two
    images of the target, of 1 hit point each."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level, victim = ctx.ch, ctx.sn, ctx.level, _victim(ctx)
    if cabals.cabal_down(ch, "outlaw", True):
        return
    if ch.is_affected(sn):
        ch.send("The Godfather has not yet prepared more decoys for you.\n")
        return
    if victim.is_npc():
        ch.send("They don't need decoys to elude the law.\n")
        return
    for _ in range(game_utils.number_range(1, 2)):
        decoy = object_creator.create_mobile(instance.npc_templates[MOB_VNUM_DECOY])
        decoy.long_descr = "%s is here.\n" % victim.name
        decoy.name = victim.name
        decoy.short_descr = victim.name
        decoy.max_hit = decoy.hit = 1
        decoy.master = victim.instance_id
        _room(victim).put(decoy)
    victim.send("You feel a little disoriented as images of you appear all around!\n")
    handler_game.act("Suddenly there are more of $n all around!", victim, None, None, merc.TO_ROOM)
    ch.affect_add(handler.init_affect(sn, level, 12, aftype=state.AFT_SPELL))


@api.spell(
    "alarm",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=634,
    min_mana=50,
    beats=12,
    noun_damage="",
    msg_off="",
    msg_obj="",
)
def spell_alarm(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_alarm 7752-7787: one alarm at a time, kept by its
    room's vnum (Char.alarm). A player who walks in sets it off
    (hooks/room_affects.py moved)."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    room = _room(ch)
    held = state.char(ch)
    cabal = api.pack_module("kbk/lib/cabals_helpers.py").of(room)
    if cabal and cabal != held.cabal:
        ch.send("You can't place alarms in an enemy Cabal.\n")
        return
    if room.room_flags & state.flag(RoomFlag, "no_alarm"):
        ch.send("Your spell fizzles and dies.\n")
        handler_game.act("$n's spell fizzles and dies.", ch, None, None, merc.TO_ROOM)
        return
    old = ctx.room_at(held.alarm) if held.alarm else None
    if old is not None and held.alarm == room.vnum:
        ch.send("You already have an alarm placed here.\n")
        return
    if old is not None:
        ch.send("You relocate your alarm from %s and place it here.\n" % old.name)
    else:
        ch.send("You create a new alarm and place it within the room.\n")
    held.alarm = room.vnum


@api.spell(
    "holy fire",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=636,
    min_mana=20,
    beats=12,
    noun_damage="holy fire",
    msg_off="",
    msg_obj="",
)
def spell_holy_fire(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_holy_fire 7789-7833: fire from the heavens, which
    may turn on a caster who is not good."""
    state = api.pack_module("kbk/lib/state.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    ch, sn, level, victim = ctx.ch, ctx.sn, ctx.level, _victim(ctx)
    chance, dam_mod = 100, 10
    if state.is_good(ch) and state.is_good(victim):
        dam_mod, chance = 5, 0
    elif state.is_evil(ch):
        dam_mod, chance = 7, 0
    elif state.is_good(ch) and state.is_neutral(victim):
        dam_mod = 8
    elif state.is_neutral(ch):
        dam_mod, chance = 6, 70
    dam = game_utils.dice(level, 7)
    if game_utils.number_percent() > chance:
        handler_game.act("$n's heavenly fire turns on $m!", ch, None, None, merc.TO_ROOM)
        handler_game.act("Your heavenly fire turns on you for your sins!", ch, None, None, merc.TO_CHAR)
        dam = dam * dam_mod // 10
        if handler_magic.saves_spell(level, ch, merc.DAM_HOLY):
            dam //= 2
        kbk_fight.damage(ch, ch, dam, sn, merc.DAM_HOLY, True)
        return
    handler_game.act("$n calls down fire from the heavens!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You call down fire from the heavens!", ch, None, None, merc.TO_CHAR)
    dam = dam * dam_mod // 10
    kbk_fight.damage(ch, victim, dam, sn, merc.DAM_HOLY, True)


@api.spell(
    "prevent healing",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=803,
    min_mana=20,
    beats=0,
    noun_damage="",
    msg_off="You feel your health returning.",
    msg_obj="",
)
def spell_prevent_healing(ctx: api.SpellCtx) -> None:
    """KBK magic.c spell_prevent_healing 9531-9562. The affect only marks
    the victim; the healing code that reads it is another part's."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level, victim = ctx.ch, ctx.sn, ctx.level, _victim(ctx)
    if victim.is_affected(sn):
        ch.send("Their body is already deficient in healing ability.\n")
        return
    if handler_magic.saves_spell(level, victim, merc.DAM_OTHER) or victim.race.name == "troll":
        ch.send("Spell failed.\n")
        return
    victim.send("You feel your body losing it's ability to heal.\n")
    handler_game.act("$n looks very sick.", victim, None, None, merc.TO_ROOM)
    victim.affect_add(handler.init_affect("prevent healing", level, level // 6, aftype=state.AFT_SPELL, msg="prevents healing"))
