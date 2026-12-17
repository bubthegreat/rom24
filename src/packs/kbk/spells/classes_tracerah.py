"""KBK's spells of tracerah.c: true sight, resistance, charge weapon,
chromatic fire, blizzard (an affect on the room), sequester demon and sigil
of pain. Their rows (target, position, slot, mana, beats, messages) are KBK
const.c's."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import (
    api,
    fight,
    game_utils,
    handler_game,
    handler_magic,
    instance,
    merc,
    object_creator,
    state_checks,
)
from rom24.flags import AffectFlag, WeaponFlag

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_room import Room
    from rom24.living import Living

AC_PER_ONE_PERCENT_DECREASE_DAMAGE = -75.0  # KBK merc.h 1244
SEQUESTERED = (200, 201, 202)  # KBK tracerah.c 2124: the demons' vnums


# --- true sight, resistance ---------------------------------------------------------------------


@api.spell(
    "true sight",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_SELF,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=50,
    beats=24,
    msg_off="Your true vision fades.",
)
def spell_true_sight(ctx: api.SpellCtx) -> None:
    """KBK tracerah.c spell_true_sight 1190-1218."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if ch.is_affected("true sight"):
        ch.send("You already see truly.\n")
        return
    if ch.is_affected("blindness"):
        ch.send("You can see again!\n")
        ch.affect_strip("blindness")
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
    ch.affect_add(
        handler.init_affect(
            "true sight",
            level,
            ch.level // 2,
            bitvector=AffectFlag.DETECT_INVIS | AffectFlag.DETECT_MAGIC,
            aftype=state.AFT_POWER,
            msg="grants the ability to detect the magical and the invisible",
        )
    )
    ch.send("Your vision sharpens!\n")


@api.spell(
    "resistance",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=60,
    beats=12,
    msg_off="You feel less resistant as your skin softens.",
)
def spell_resistance(ctx: api.SpellCtx) -> None:
    """KBK tracerah.c spell_resistance 1220-1243: 20% less damage, as armor."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, level = ctx.ch, ctx.level
    if ch.is_affected("resistance"):
        ch.send("You already resist blows.\n")
        return
    if cabals.cabal_down(ch, "rager", True):
        return
    ch.affect_add(
        handler.init_affect(
            "resistance",
            level,
            ch.level // 3,
            location=merc.APPLY_AC,
            modifier=int(20 * AC_PER_ONE_PERCENT_DECREASE_DAMAGE),
            aftype=state.AFT_POWER,
        )
    )
    ch.send("You build up an intense mental resolve and prepare for coming battles.\n")


# --- charge weapon --------------------------------------------------------------------------------


@api.spell(
    "charge weapon",
    skill_level={},
    rating={},
    target=merc.TAR_OBJ_INV,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=85,
    beats=12,
    msg_obj="The electricity around $p fades.",
)
def spell_charge_weapon(ctx: api.SpellCtx) -> None:
    """KBK tracerah.c spell_charge_weapon 1700-1734: a weapon that cuts,
    pierces or bashes bites with lightning for a while (TO_WPN_V3: its attack
    becomes "shockingbite"; hooks/classes_hooks.py gives it back). KBK sets
    WEAPON_SHOCKING as the bitvector, which TO_WPN_V3 does not apply. The
    pack's attack table keeps stock's rows, which have no "shockingbite"
    (KBK's 29): stock's "shbite" is the same shocking bite of lightning."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/classes_helpers.py")
    fight_helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch, sn = ctx.ch, ctx.sn
    obj = cast("Items", ctx.target)  # TAR_OBJ_INV: an object
    if obj.item_type != merc.ITEM_WEAPON:
        ch.send("That is not a weapon.\n")
        return
    if obj.equipped_to:
        ch.send("You aren't carrying that.\n")
        return
    if state_checks.affect_find(obj.affected, sn) is not None:
        ch.send("That weapon is already charged.\n")
        return
    if fight_helpers.attack_damage(cast("int", obj.value[3])) not in (merc.DAM_SLASH, merc.DAM_PIERCE, merc.DAM_BASH):
        ch.send("You can't charge that weapon.\n")
        return
    af = handler.init_affect(
        sn,
        ch.level,
        game_utils.number_range(8, 16),
        modifier=handler.attack_lookup("shockingbite") or handler.attack_lookup("shbite"),
        bitvector=WeaponFlag.SHOCKING,
        where=helpers.TO_WPN_V3,
        owner=state.original_name(ch),
        msg="electrically charges your weapon",
    )
    obj.affect_add(af)
    obj.value[3] = af.modifier  # KBK handler.c affect_to_obj 1565-1567
    handler_game.act("$p becomes electrified.", ch, obj, None, merc.TO_CHAR)


# --- chromatic fire -----------------------------------------------------------------------------

# KBK tracerah.c 1804-1815, by the names skill_lookup finds ("blind" is
# blindness, "chill" chill touch). "resist cold" is there twice, as in KBK.
OFFENSIVE = (
    "blindness",
    "curse",
    "faerie fire",
    "fire and ice",
    "icelance",
    "forget",
    "power word kill",
    "energy drain",
    "chill touch",
    "hydrolic ram",
    "mental knife",
    "wither",
    "rot",
    "deafen",
    "spire of flames",
)
DEFENSIVE = (
    "rejuvenate",
    "resist weapon",
    "haste",
    "enlarge",
    "reduce",
    "shield",
    "armor",
    "cure critical",
    "stone skin",
    "detect invis",
    "resist acid",
    "resist cold",
    "resist cold",
    "resist mental",
    "resist negative",
    "fly",
    "aura",
    "shield",
    "static charge",
    "summon earth elemental",
)


@api.spell(
    "chromatic fire",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=50,
    beats=12,
    msg_off="You are no longer engulfed in the chromatic fire.",
)
def spell_chromatic_fire(ctx: api.SpellCtx) -> None:
    """KBK tracerah.c spell_chromatic_fire_new 1797-1863: a fire of many
    colors casts a random spell on its target, a helpful one on oneself. A
    spell that has no code here yet does nothing (lib/magic.py
    cast_spell)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn = ctx.ch, ctx.sn
    victim = cast("Living", ctx.target)  # TAR_CHAR_OFFENSIVE: a character
    if ch.is_affected(sn):
        ch.send("Nothing happens.\n")
        return
    handler_game.act(
        "A fiery mass appears at your bidding and flies a zig-zag course to $N.", ch, None, victim, merc.TO_CHAR
    )
    handler_game.act(
        "A large ball of strange flame appears in front of $n and flies around before striking you!",
        ch,
        None,
        victim,
        merc.TO_VICT,
    )
    handler_game.act(
        "A fiery mass appears at $n's bidding and flies around the room, nearly hitting you, before striking $N.",
        ch,
        None,
        victim,
        merc.TO_NOTVICT,
    )
    if victim is ch:
        spell = DEFENSIVE[game_utils.number_range(0, 19)]
    else:
        spell = OFFENSIVE[game_utils.number_range(0, 14)]
    slev = 70 if spell == "summon earth elemental" else ch.level
    api.pack_module("kbk/lib/magic.py").cast_spell(spell, slev, ch, victim, merc.TARGET_CHAR)
    if game_utils.number_range(1, 4) == 1 and not ch.is_affected("chromatic fire"):
        ch.affect_add(
            handler.init_affect(
                sn,
                ch.level,
                ch.level // 15,
                aftype=state.AFT_POWER,
                msg="prevents further usage of chromatic fire",
            )
        )
        ch.send("You are engulfed in the chromatic fire.\n")


# --- blizzard -------------------------------------------------------------------------------------


def blizzard_update(room: Room, raf: handler_game.AFFECT_DATA) -> None:
    """KBK tracerah.c blizzard_update 2021-2052, the blizzard's tick_fun at
    each area pulse (hooks/room_affects.py): the cold strikes each player in
    the room whom its maker may harm. A blizzard whose maker has left the
    game goes. KBK's blizzard_end ("The blizzard disappates.") never runs:
    affect_to_room clears the end_fun (handler.c 3996)."""
    state = api.pack_module("kbk/lib/state.py")
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    kbk_fight = api.pack_module("kbk/lib/fight.py")
    owner = state.by_name(raffects.owner_name(raf), case=False)
    if owner is None:
        room.affect_remove(raf)
        return
    dam = 2 * raf.level
    for victim in [instance.characters[i] for i in room.people[:] if i in instance.characters]:
        if victim.is_npc():
            continue
        if fight.is_safe(victim, owner):
            continue
        if victim.check_immune(merc.DAM_COLD) == merc.IS_IMMUNE:
            continue
        kbk_fight.damage_newer(
            owner,
            victim,
            dam,
            merc.TYPE_UNDEFINED,
            merc.DAM_COLD,
            True,
            kbk_fight.HIT_UNBLOCKABLE,
            kbk_fight.HIT_NOADD,
            kbk_fight.HIT_NOMULT,
            "The extreme cold",
            kbk_fight.PLURAL,
            kbk_fight.DAM_NOT_POSSESSIVE,
            None,
            False,
        )


@api.spell(
    "blizzard",
    skill_level={},
    rating={},
    target=merc.TAR_IGNORE,
    min_pos=merc.POS_STANDING,
    slot=1001,
    min_mana=200,
    beats=48,
)
def spell_blizzard(ctx: api.SpellCtx) -> None:
    """KBK tracerah.c spell_blizzard 2059-2099: a blizzard on the room, for
    level / 5 area pulses. The refusal's words are KBK's."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    state = api.pack_module("kbk/lib/state.py")
    raffects = api.pack_module("kbk/lib/room_affects_helpers.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    if not state_checks.IS_OUTSIDE(ch):
        ch.send("You can't cast this spell outside.\n")
        return
    if ch.is_affected(sn):
        ch.send("You can't cast this spell again so soon.\n")
        return
    if raffects.room_affected(ch.in_room, sn):
        ch.send("This room is already affected by a blizzard.\n")
        return
    owner = state.original_name(ch)
    ch.affect_add(handler.init_affect(sn, level, level // 5, aftype=state.AFT_INVIS, owner=owner))
    raffects.affect_to_room(ch.in_room, raffects.new_affect(sn, level, level // 5, aftype=state.AFT_SPELL, owner=owner))
    ch.send("You intone a word of magic, and with that create a fierce blizzard!\n")
    handler_game.act(
        "$n intones a word of magic, and with that creates a fierce blizzard!", ch, None, None, merc.TO_ROOM
    )


# --- sequester demon, sigil of pain ------------------------------------------------------------


@api.spell(
    "sequester demon",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_STANDING,
    slot=0,
    min_mana=350,
    beats=24,
)
def spell_sequester_demon(ctx: api.SpellCtx) -> None:
    """KBK tracerah.c spell_sequester_demon 2101-2139: a demon of the night
    (mob 200 to 202) hunts a player. Its progs (pulse_prog_sequestered,
    fight_prog_sequestered) are the progs part's."""
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    victim = ch.get_char_room(handler_magic.target_name) if handler_magic.target_name else None
    for check in list(instance.characters.values()):
        if check.is_npc() and state.char(check).owner == ch.instance_id:
            ch.send("You have already sequestered a being of the night.\n")
            return
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim.is_npc():
        ch.send("Nothing happens...\n")
        return
    if fight.is_safe(ch, victim):
        return
    vnum = game_utils.number_range(SEQUESTERED[0], SEQUESTERED[-1])
    template = instance.npc_templates.get(vnum)
    if template is None:
        return
    mob = object_creator.create_mobile(template)
    cast("Room", victim.in_room).put(mob)  # Room: one here is somewhere
    handler_game.act("You sequester a demonic creature to assault $N!", ch, None, victim, merc.TO_CHAR)
    state.char(mob).hunting = victim.instance_id
    state.char(mob).last_fought = victim.instance_id
    state.char(mob).owner = ch.instance_id
    fight_lib.multi_hit(mob, victim, merc.TYPE_UNDEFINED)


@api.spell(
    "sigil of pain",
    skill_level={},
    rating={},
    target=merc.TAR_CHAR_OFFENSIVE,
    min_pos=merc.POS_FIGHTING,
    slot=0,
    min_mana=200,
    beats=24,
    msg_off="The terrible sigil ends.",
)
def spell_sigil_of_pain(ctx: api.SpellCtx) -> None:
    """KBK tracerah.c spell_sigil_pain 2141-2183: negative damage, and one
    time in four a sigil that makes its victim take more and deal less. An
    anathema of the empire takes it as a true strike, and worse."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    handler = api.pack_module("kbk/lib/sys_handler.py")
    fight_lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch, sn, level = ctx.ch, ctx.sn, ctx.level
    victim = cast("Living", ctx.target)  # TAR_CHAR_OFFENSIVE: a character
    if cabals.cabal_down(ch, "empire", True):
        return
    dam = game_utils.dice(ch.level, 10)
    anathema = victim.is_pc and state.char(victim).empire == cabals.EMPIRE_ANATH
    nsn: int | str = cast("int", fight_lib.TYPE_TRUESTRIKE) if anathema else sn
    if anathema:
        dam = fight_lib.times(dam, 1.5)
    fight_lib.damage_new(
        ch,
        victim,
        dam,
        nsn,
        merc.DAM_NEGATIVE,
        True,
        fight_lib.HIT_UNBLOCKABLE,
        fight_lib.HIT_NOADD,
        fight_lib.HIT_NOMULT,
        "sigil of pain",
    )
    if victim.instance_id not in instance.characters:
        return  # KBK goes on with a freed mob; here it is gone
    if not victim.is_affected("sigil of pain") and game_utils.number_range(1, 4) == 1:
        af = handler.init_affect(
            sn,
            level * 2 if anathema else level,
            level // 2 if anathema else level // 6,
            location=state.APPLY_DAM_MOD,
            modifier=60 if anathema else 40,
            aftype=state.AFT_POWER,
        )
        victim.affect_add(af)
        af.location = merc.APPLY_DAMROLL
        af.modifier = -25 if anathema else -10
        victim.affect_add(af)
        handler_game.act(
            "You begin to feel weak and frail as $n's sigil claims your flesh!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act("$N looks weak and frail.", ch, None, victim, merc.TO_NOTVICT)
