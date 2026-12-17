"""KBK's fight skills of fight.c 8203-9338: shieldcleave, breath (fire), rear
(kick), forage, defend, pugil, protection (heat and cold), executioner (the
executioner's grace) and spike."""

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
from rom24.flags import AffectFlag, OffFlag

if TYPE_CHECKING:
    pass

OBJ_VNUM_BERRY = 2924  # KBK merc.h 1426
# KBK fight.c do_breath_fire 8430-8456: what the flames do to what one carries.
_BURNS = {
    merc.ITEM_CONTAINER: "$p ignites and burns!",
    merc.ITEM_POTION: "$p bubbles and boils!",
    merc.ITEM_SCROLL: "$p crackles and burns!",
    merc.ITEM_STAFF: "$p smokes and chars!",
    merc.ITEM_WAND: "$p sparks and sputters!",
    merc.ITEM_FOOD: "$p blackens and crisps!",
    merc.ITEM_PILL: "$p melts and drips!",
}


def do_shield_cleave(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_shield_cleave 8203-8358: cleave the shield of one's foe
    in two with an axe or a sword."""
    extra = api.pack_module("kbk/lib/extra_helpers.py")
    fight_kbk = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    arg = ctx.word()
    victim = ch.fighting if not arg else ch.get_char_room(arg)
    chance = state.skill(ch, "shield cleave")
    if chance == 0 or ch.level < state.skill_level(ch, "shield cleave"):
        ch.send("You don't know the methods to cleave a shield in two.\n")
        return
    using_primary = True
    weapon = ch.get_eq("main_hand")
    if weapon is None:
        weapon = state.second_weapon(ch)
        using_primary = False
    if weapon is None or weapon.value[0] not in ("sword", "axe"):
        ch.send("You must be wielding an axe or sword to shield cleave.\n")
        return
    if victim is None:
        ch.send("But they aren't here.\n")
        return
    if victim is ch:
        ch.send("That isn't possible.\n")
        return
    shield = victim.get_eq("off_hand")
    if shield is None:
        ch.send("But they aren't using a shield.\n")
        return
    chance = game_utils.c_div(chance * 9, 10)
    chance += (ch.level - victim.level) * 3
    chance -= shield.level
    if ch.is_affected(AffectFlag.BLIND):
        chance -= 50
    if not using_primary:
        chance -= 15
    if victim.is_pc and ch.fighting is not victim:
        extra.myell(victim, "Help! %s is trying to cleave my shield!" % state_checks.PERS(ch, victim))

    if victim.is_affected("shield of purity"):
        handler_game.act("$n attempts to strike a mighty blow to $N's shield!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n attempts to strike a mighty blow to your shield!", ch, None, victim, merc.TO_VICT)
        handler_game.act("You attempt to strike a mighty blow to $N's shield!", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "$N skillfully deflects your shield-cleave attempt and counters with a powerful strike!",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "You gracefully deflect $n's shield-cleave attempt and counter with a powerful strike!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "$N skillfully deflects $n's shield-cleave attempt and counters with a powerful strike!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        fight_kbk.one_hit_new(
            victim,
            ch,
            merc.TYPE_UNDEFINED,
            fight_kbk.HIT_NOSPECIALS,
            fight_kbk.HIT_UNBLOCKABLE,
            fight_kbk.HIT_NOADD,
            225,
            "strike of purity",
        )
        state.improve(ch, "shield cleave", False, 1)
        state_checks.WAIT_STATE(ch, 12)
        return
    if victim.is_affected("shield of justice"):
        handler_game.act("$n attempts to strike a mighty blow to $N's shield!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$n attempts to strike a mighty blow to your shield!", ch, None, victim, merc.TO_VICT)
        handler_game.act("You attempt to strike a mighty blow to $N's shield!", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "$N meets your shield-cleave attempt with incredible force using $S divine shield, reflecting your attack!",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "$N meets $n's shield-cleave attempt with incredible force using $S divine shield, reflecting $S attack!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act(
            "You meet $n's shield-cleave with incredible force using your divine shield, reflecting $S attack!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        fight_kbk.one_hit_new(
            victim,
            ch,
            merc.TYPE_UNDEFINED,
            fight_kbk.HIT_NOSPECIALS,
            fight_kbk.HIT_UNBLOCKABLE,
            fight_kbk.HIT_NOADD,
            150,
            "reflected attack",
        )
        state.improve(ch, "shield cleave", False, 1)
        state_checks.WAIT_STATE(ch, 12)
        return
    if victim.is_affected("shield of redemption"):
        handler_game.act(
            "$N positions $Mself to minimize the effectiveness of your shield-cleave.", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "$N positions $Mself to minimize the effectiveness of $n's shield-cleave.",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act(
            "You position yourself to minimize the effectiveness of $n's shield-cleave.", ch, None, victim, merc.TO_VICT
        )
        chance -= 25
    # KBK reads a mob's pcdata here, which it has not: here a mob has its skill (state.learned).
    if victim.is_affected("shield of truth") and state.learned(victim, "shieldbash") > 75:
        handler_game.act(
            "Striking preemptively, $N catches you offguard during your shield-cleave attempt and drives at you with $S shield!",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act("$N's slams into you with his shield and sends you flying!", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "Striking preemptively, $N catches $n offguard during $s shield-cleave attempt and drives at $n with $S shield!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        handler_game.act("$N's slams into $n with his shield and sends $M flying!", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act(
            "Striking preemptively, you catch $n offguard during $s shield-cleave attempt and drive at $M with your shield!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act("You slam into $n with your shield and send $M flying!", ch, None, victim, merc.TO_VICT)
        state_checks.WAIT_STATE(victim, const.skill_table["shieldbash"].beats + merc.PULSE_VIOLENCE)
        ch.position = merc.POS_RESTING
        state.improve(victim, "shieldbash", True, 1)
        handler_game.act("Your god senses the proximity of $n through your shield!", ch, None, victim, merc.TO_VICT)
        sap = int(state.damroll(victim) * 0.75)
        handler_game.act(
            "The shield's energy reaches out and saps $n's health, using it to fuel your own!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "The energy surrounding $N's divine shield reaches out and saps your health!",
            ch,
            None,
            victim,
            merc.TO_CHAR,
        )
        handler_game.act(
            "The energy surrounding $N's divine shield reaches out and saps $n's health!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        fight_kbk.damage_new(
            victim,
            ch,
            sap,
            merc.TYPE_UNDEFINED,
            merc.DAM_HOLY,
            True,
            fight_kbk.HIT_UNBLOCKABLE,
            fight_kbk.HIT_NOADD,
            100,
            "strike of truth",
        )
        handler_game.act("$N absorbs your lost health!", ch, None, victim, merc.TO_CHAR)
        victim.hit = min(victim.hit + sap, victim.max_hit)
        state.improve(ch, "shield cleave", False, 1)
        return

    if game_utils.number_percent() > chance:
        handler_game.act(
            "$n makes a mighty blow at $N's shield but fails to cleave it.", ch, None, victim, merc.TO_NOTVICT
        )
        handler_game.act(
            "$n lands a mighty blow to your shield but fails to cleave it.", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "You strike a mighty blow to $N's shield but fail to cleave it.", ch, None, victim, merc.TO_CHAR
        )
        state.improve(ch, "shield cleave", False, 1)
        state_checks.WAIT_STATE(ch, 12)
        fight_kbk.multi_hit(victim, ch, merc.TYPE_UNDEFINED)
        return
    handler_game.act("$n's mighty blow cleaves $N's shield in half!", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("Your mighty blow cleaves $N's shield in half!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n strikes your shield with powerful force, cleaving it in two!", ch, None, victim, merc.TO_VICT)
    if victim.is_affected("shield of redemption"):
        handler_game.act(
            "$N's divine shield shatters, consuming you in a torrent of holy energy!", ch, None, victim, merc.TO_CHAR
        )
        handler_game.act(
            "Your divine shield shatters, consuming $n in a torrent of holy energy!", ch, None, victim, merc.TO_VICT
        )
        handler_game.act(
            "$N's divine shield shatters, consuming $n in a torrent of holy energy!", ch, None, victim, merc.TO_NOTVICT
        )
        for _blast in range(5):
            fight_kbk.damage_new(
                victim,
                ch,
                victim.level * 2 + game_utils.number_range(1, 20),
                merc.TYPE_UNDEFINED,
                merc.DAM_HOLY,
                True,
                fight_kbk.HIT_UNBLOCKABLE,
                fight_kbk.HIT_NOADD,
                fight_kbk.HIT_NOMULT,
                "holy fire",
            )
    shield.extract()
    state_checks.WAIT_STATE(ch, 12)
    state.improve(ch, "shield cleave", True, 1)
    fight_kbk.multi_hit(victim, ch, merc.TYPE_UNDEFINED)


def do_breath_fire(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_breath_fire 8362-8475: a cone of flames, which may burn
    what the victim carries. KBK takes no mana when it works."""
    fight_kbk = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    level = helpers.drain(ch) + ch.level
    chance = state.skill(ch, "breath fire")
    if chance == 0 or ch.level < state.skill_level(ch, "breath fire"):
        ch.send("You aren't able to breath fire.\n")
        return
    if ch.is_affected("breath fire"):
        ch.send("You haven't yet regained the heat in your body to create more flames.\n")
        return
    arg = ctx.word()
    victim = ch.fighting if not arg else ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if ch.mana < 20:
        ch.send("You don't have the mana.\n")
        return
    if game_utils.number_percent() > chance:
        ch.send("You try to breath forth fire but only smokes comes out.\n")
        handler_game.act(
            "$n opens $s mouth but only a thick plume of black smoke comes forth.", ch, None, None, merc.TO_ROOM
        )
        ch.mana -= 10
        state.improve(ch, "breath fire", False, 1)
        return
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="breath fire",
        level=level,
        duration=4,
        location=merc.APPLY_NONE,
        modifier=0,
        bitvector=0,
    )
    state.affect(af).aftype = state.AFT_SKILL
    state.affect(af).affect_list_msg = "unable to breath fire"
    ch.affect_add(af)
    handler_game.act("$n breaths forth a cone of searing flames!", ch, None, None, merc.TO_ROOM)
    ch.send("You breath forth a cone of searing flames!\n")

    if game_utils.number_percent() < level and not handler_magic.saves_spell(level - 2, victim, merc.DAM_FIRE):
        for number in victim.items:
            obj = instance.items.get(number)
            if obj is None or game_utils.number_bits(2) != 0:
                continue
            msg = _BURNS.get(obj.item_type)
            if msg is None:
                continue
            handler_game.act(msg, victim, obj, None, merc.TO_CHAR)
            obj.extract()
    hpch = max(10, ch.hit)
    dam = game_utils.number_range(game_utils.c_div(hpch, 7) + 1, game_utils.c_div(hpch, 3))
    if handler_magic.saves_spell(level - 2, victim, merc.DAM_FIRE):
        dam = game_utils.c_div(dam, 2)
    fight_kbk.damage(ch, victim, dam, "breath fire", merc.DAM_FIRE, True)
    state.improve(ch, "breath fire", True, 1)


def do_rear_kick(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_rear_kick 8477-8531: a centaur kicks with its hind legs."""
    fight_kbk = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    if ch.race.name != "centaur":
        ch.send("You don't have a centaur's rear legs to kick like that.\n")
        return
    if ch.is_pc and ch.level < state.skill_level(ch, "rear kick"):
        ch.send("You do not have the ability to rear kick yet.\n")
        return
    if ch.is_npc() and not helpers.off(ch, OffFlag.KICK):
        return
    victim = ch.fighting
    if victim is None:
        ch.send("You are not fighting anyone.\n")
        return
    state_checks.WAIT_STATE(ch, 24)
    handler_game.act("$n whips about and kicks out with $s hind legs!", ch, None, None, merc.TO_ROOM)
    handler_game.act("You whip about and kick out with your hind legs!", ch, None, None, merc.TO_CHAR)
    if ch.is_npc() or game_utils.number_percent() < state.learned(ch, "rear kick"):
        levels = helpers.drain(ch) + ch.level
        dam = game_utils.number_range(game_utils.c_div(ch.level, 2), ch.level)
        dam += ch.stat(merc.STAT_STR)
        dam += game_utils.number_range(1, levels)
        dam += game_utils.number_range(game_utils.c_div(levels, 4), game_utils.c_div(levels, 2))
        dam = max(1, min(dam, 140))
        fight_kbk.damage(ch, victim, dam, "rear kick", merc.DAM_BASH, True)
        state.improve(ch, "rear kick", True, 1)
    else:
        fight_kbk.damage(ch, victim, 0, "rear kick", merc.DAM_BASH, True)
        state.improve(ch, "rear kick", False, 1)


def do_forage(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_forage 8616-8675: berries from a forest, one or two."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "forage")
    if chance == 0 or ch.level < state.skill_level(ch, "forage"):
        ch.send("You aren't able to decide on which plants are edible.\n")
        return
    if ch.in_room is None or ch.in_room.sector_type != merc.SECT_FOREST:
        ch.send("You aren't in a suitable forest region where you can apply your plant lore.\n")
        return
    chance = min(chance, 90)
    if game_utils.number_percent() > chance:
        handler_game.act(
            "$n messes about in the undergrowth but comes up looking perplexed.", ch, None, None, merc.TO_ROOM
        )
        ch.send("You search around but find nothing you can recognise as edible.\n")
        state.improve(ch, "forage", False, 2)
        state_checks.WAIT_STATE(ch, 12)
        return
    handler_game.act(
        "$n messes about in the nearby bushes and comes out with some berries.", ch, None, None, merc.TO_ROOM
    )
    ch.send("You search around and find some edible berries in the bushes.\n")
    state.improve(ch, "forage", True, 2)
    found = game_utils.number_range(1, 3)
    template = instance.item_templates.get(OBJ_VNUM_BERRY)
    if template is None:
        return
    ch.put(object_creator.create_item(template, 1))
    if found >= 2:
        ch.put(object_creator.create_item(template, 1))


def do_defend(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_defend 8677-8726: name the player one defends
    (Char.defending keeps its id). Nothing else in KBK reads it."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    arg = ctx.word()
    if state.skill(ch, "defend") == 0 or ch.level < state.skill_level(ch, "defend"):
        ch.send("You aren't able to defend other people.\n")
        return
    held = state.char(ch)
    defending = instance.characters.get(held.defending) if held.defending else None
    if not arg:
        if defending is None:
            ch.send("You aren't defending anyone right now.\n")
        else:
            ch.send("You are defending %s.\n" % defending.name)
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You no longer defend anyone.\n")
        held.defending = 0
        return
    if victim.is_npc():
        ch.send("They don't need to be defended.\n")
        return
    if defending is not None:
        handler_game.act("You stop defending $N.", ch, None, defending, merc.TO_CHAR)
        handler_game.act("$n stops defending you.", ch, None, defending, merc.TO_VICT)
    handler_game.act("You start defending %s." % victim.name, ch, None, victim, merc.TO_CHAR)
    held.defending = victim.instance_id
    handler_game.act("$n is now defending you.", ch, None, victim, merc.TO_VICT)


# KBK fight.c do_pugil 8958-8987: the range of the multiplier (in tenths) by level.
_PUGIL = ((20, 10, 13), (25, 11, 14), (30, 12, 15), (35, 12, 17), (40, 13, 18))


def do_pugil(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_pugil 8898-9002: a bone crushing blow of a staff."""
    fight_kbk = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    helpers = api.pack_module("kbk/lib/skills_fight_helpers.py")
    ch = ctx.ch
    arg = ctx.word()
    chance = state.skill(ch, "pugil")
    if chance == 0 or ch.is_npc() or ch.level < state.skill_level(ch, "pugil"):
        ch.send("You're not trained in the art of pugiling.\n")
        return
    if not arg:
        victim = ch.fighting
        if victim is None:
            ch.send("But you aren't fighting anyone.\n")
            return
    else:
        victim = ch.get_char_room(arg)
        if victim is None:
            ch.send("They aren't here.\n")
            return
    if ch.fighting is None:
        ch.send("You can't pugil someone like that.\n")
        return
    if victim is ch:
        ch.send("That would be a bit stupid.\n")
        return
    obj = ch.get_eq("main_hand")
    if obj is None or obj.value[0] != "staff":
        ch.send("You must be wielding a staff to pugil.\n")
        return
    chance += ch.level - victim.level
    chance = max(5, min(chance, 90))
    state_checks.WAIT_STATE(ch, const.skill_table["pugil"].beats)
    if game_utils.number_percent() < chance:
        handler_game.act("You smash $N with a bone crushing pugil!", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n smashes you with a bone crushing pugil!", ch, None, victim, merc.TO_VICT)
        handler_game.act("$n pugils $N with a bone crushing pugil!", ch, None, victim, merc.TO_NOTVICT)
        state.improve(ch, "pugil", True, 1)
        dam = game_utils.dice(cast("int", obj.value[1]), cast("int", obj.value[2]))
        dam += game_utils.c_div(state.skill(ch, "enhanced damage") * dam, 100)
        low, high = next(((lo, hi) for most, lo, hi in _PUGIL if ch.level <= most), (14, 20))
        dam *= game_utils.number_range(low, high)
        dam = game_utils.c_div(dam, 10)
        fight_kbk.damage(ch, victim, dam, "pugil", helpers.attack_damage(cast("int", obj.value[3])), True)
    else:
        state.improve(ch, "pugil", False, 1)
        fight_kbk.damage(ch, victim, 0, "pugil", merc.DAM_NONE, True)


def do_protection_heat_cold(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_protection_heat_cold 9004-9042: a protection from heat
    and cold for a while. What it lessens is the code of the spells that read
    it."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "protection heat cold")
    if chance == 0 or ch.level < state.skill_level(ch, "protection heat cold"):
        ch.send("You don't know how to protect yourself from the elements.\n")
        return
    if ch.is_affected("protection heat cold"):
        ch.send("You are already protected from the elements.\n")
        return
    if game_utils.number_percent() > chance:
        ch.send("You try to protect yourself from the elements but fail.\n")
        state.improve(ch, "protection heat cold", False, 1)
        return
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="protection heat cold",
        level=ch.level,
        duration=ch.level,
        location=merc.APPLY_NONE,
        modifier=0,
        bitvector=0,
    )
    state.affect(af).aftype = state.AFT_SKILL
    state.affect(af).affect_list_msg = "grants protection against heat and cold-elemental attacks"
    ch.affect_add(af)
    ch.send("You are protected from the elements.\n")
    state.improve(ch, "protection heat cold", True, 1)


def do_executioners_grace(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_executioners_grace 9207-9248: more damroll, more at
    night, and berserk; its strikes and ripostes are lib/fight.py's
    ripostes. KBK takes the 300 mana however much one has."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    chance = state.skill(ch, "executioners grace")
    if chance == 0:
        ch.send("You don't know how to move with the deadly grace of an executioner.\n")
        return
    if game_utils.number_percent() > chance:
        ch.send("You fail to move with the deadly grace of an executioner.\n")
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 4)
        return
    if ch.is_affected("executioners grace"):
        ch.send("You are already moving with the deadly grace of an executioner.\n")
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 4)
        return
    ch.send("You begin to flow with the deadly grace of an executioner.\n")
    night = handler_game.weather_info.sunlight == merc.SUN_DARK
    af = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS,
        type="executioners grace",
        level=ch.level,
        location=merc.APPLY_DAMROLL,
        modifier=25 if night else 15,
        duration=game_utils.c_div(ch.level, 2 if night else 4),
        bitvector=AffectFlag.BERSERK,
    )
    state.affect(af).aftype = state.AFT_SKILL
    ch.mana -= 300
    ch.affect_add(af)


def do_spike(ctx: api.CommandCtx) -> None:
    """KBK fight.c do_spike 9250-9337: a deadly strike at one who is not
    fighting; it kills, or it hurts."""
    fight_kbk = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    arg = ctx.word()
    if ch.is_npc():
        return
    if ch.position == merc.POS_FIGHTING:
        ch.send("You can't spike them in the heat of battle.\n")
        return
    if state.skill(ch, "spike") == 0 or ch.level < state.skill_level(ch, "spike"):
        ch.send("Huh?\n")
        return
    if not arg:
        ch.send("Attempt to spike which person?\n")
        return
    victim = ch.get_char_room(arg)
    if victim is None:
        ch.send("They aren't here.\n")
        return
    if victim is ch:
        ch.send("You can't do that.\n")
        return
    if victim.fighting is not None or victim.position == merc.POS_FIGHTING:
        ch.send("They are moving around too much to get in close for the kill.\n")
        return
    if fight.is_safe(ch, victim):
        return
    chance = game_utils.c_div(state.skill(ch, "spike"), 2)
    chance += ch.level
    chance -= game_utils.c_div(victim.level * 3, 2)
    chance -= game_utils.number_range(0, 15)
    if not victim.can_see(ch):
        chance += 10
    if victim.position == merc.POS_FIGHTING:
        chance -= 25
    elif victim.position == merc.POS_SLEEPING:
        chance += 10
    else:
        chance -= 10
    chance = game_utils.c_div(chance, 2)
    chance = max(2, min(chance, 90))
    handler_game.act("$n strikes out at $N with deadly intensity.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("You strike out at $N with deadly intensity.", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n strikes at you with deadly intensity.", ch, None, victim, merc.TO_VICT)
    if game_utils.number_percent() < chance:
        victim.send("With agonising pain your skull is smashed by the blow!\n")
        handler_game.act("Your blow shatters $N's skull into bloody fragments!", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "$N's skull is shattered into bits of mangled flesh and bone by $n's strike!",
            ch,
            None,
            victim,
            merc.TO_NOTVICT,
        )
        api.pack_module("kbk/lib/fight.py").raw_kill(ch, victim)
        state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 2)
        state.improve(ch, "spike", True, 2)
        return
    victim.send("You feel a sharp pain searing your skull!\n")
    handler_game.act("Your deathstrike smashes $N's skull but fails to kill.", ch, None, victim, merc.TO_CHAR)
    dam = ch.level * 2 + game_utils.dice(ch.level, 4)
    fight_kbk.damage(ch, victim, dam, "spike", merc.DAM_PIERCE, True)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE)
    state.improve(ch, "spike", False, 1)


# KBK interp.c: name, position, level, show.
api.register("shieldcleave", do_shield_cleave, pos=merc.POS_FIGHTING)
api.register("breath", do_breath_fire, pos=merc.POS_FIGHTING)
api.register("rear", do_rear_kick, pos=merc.POS_FIGHTING)
api.register("defend", do_defend, pos=merc.POS_FIGHTING)
api.register("forage", do_forage, pos=merc.POS_STANDING)
api.register("protection", do_protection_heat_cold, pos=merc.POS_STANDING)
api.register("pugil", do_pugil, pos=merc.POS_FIGHTING)
api.register("executioner", do_executioners_grace, pos=merc.POS_STANDING)
api.register("spike", do_spike, pos=merc.POS_STANDING, level=25, show=0)
