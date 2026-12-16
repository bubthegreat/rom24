"""Combat (stock fight.c): the fight round, hits, damage, death, corpses, experience and disarm."""
from __future__ import annotations

import logging
from typing import TYPE_CHECKING, cast

from rom24 import (
    boundary,
    const,
    effects,
    game_utils,
    handler_ch,
    handler_game,
    handler_item,
    handler_magic,
    hooks,
    instance,
    merc,
    object_creator,
    prog_triggers,
    settings,
    state_checks,
    update,
)
from rom24.flags import (
    ActFlag,
    AffectFlag,
    ExtraFlag,
    FormFlag,
    OffFlag,
    PartFlag,
    PlrFlag,
    RoomFlag,
    WeaponFlag,
    WizFlag,
)
from rom24.miniboa import terminal

if TYPE_CHECKING:
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

logger = logging.getLogger(__name__)


def _char_list_ids() -> list[int]:
    """Stock char_list order: newest first. instance.characters keeps
    insertion order, and create_mobile / CON_READ_MOTD insert where stock
    prepends, so the stock order is that dict reversed."""
    return list(reversed(list(instance.characters.keys())))


def _char_list_from_room_head(room: Room) -> list[int]:
    """Stock `for (vch = room->people; vch; vch = vch->next)`: the loop
    starts at the room's first person but follows vch->next, the char_list
    link, not next_in_room. So it visits that person and then every OLDER
    character in the world, in any room. fight.c check_assist and mob_hit
    both walk this way."""
    if not room.people:
        return []
    char_list = _char_list_ids()
    head = room.people[0]
    if head not in instance.characters:
        return []
    return char_list[char_list.index(head):]


# Control the fights going on.
# Called periodically by update_handler.
def violence_update() -> None:
    """Stock fight.c violence_update: one round of every fight, run each combat pulse.
    Each fighter who is awake and in the victim's room hits (multi_hit); the others stop fighting.
    Fighters are walked newest first, as stock's char_list is, so the newer of two swings first."""
    # Stock fight.c violence_update walks char_list, which is newest first
    # (create_mobile and the nanny prepend). instance.characters is in
    # insertion order (oldest first), so walk it backward: in each round the
    # newer of two fighters swings first, as in stock.
    ch_list = _char_list_ids()
    for character in ch_list:
        ch = instance.characters.get(character, None)
        if ch:
            with boundary.guard("violence_update", entity=ch, trips=False):
                if not ch.fighting or not ch.in_room:
                    continue
                victim = ch.fighting
                if ch.is_awake() and ch.in_room == victim.in_room:
                    multi_hit(ch, victim, merc.TYPE_UNDEFINED)
                else:
                    stop_fighting(ch, False)
                if not ch.fighting:
                    continue
                for number in ch.inventory[:]:
                    if number in instance.items:
                        prog_triggers.fire_object("fight", instance.items[number], ch)
                victim = ch.fighting
                if not victim:
                    continue
                if ch.is_npc() and ch.wait <= 0:
                    prog_triggers.fire_fight(cast("Npc", ch), victim)  # Npc: is_npc() above (see Living.is_npc)
                    if ch.in_room is None:
                        continue  # its prog took it out of the game
                    victim = ch.fighting
                    if not victim:
                        continue  # its prog ended the fight
                #
                # * Fun for the whole family!
                # */
                check_assist(ch, victim)
    ch_list = None
    return


# for auto assisting */
def check_assist(ch: Living, victim: Living) -> None:
    """Who in the room joins ``ch``'s fight against ``victim``; a pack may say its own (hooks.assist)."""
    hooks.assist(ch, victim)


def stock_check_assist(ch: Living, victim: Living) -> None:
    """Stock fight.c check_assist."""
    for rch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock check_assist (fight.c 102) walks the NULL in_room's people (violence_update, the only caller, skips a fighter in no room)
        rch = instance.characters.get(rch_id)
        if rch is None:  # extracted by an earlier kill in this loop
            continue
        # Stock fight.c check_assist: every branch below sits inside
        # `if (IS_AWAKE(rch) && rch->fighting == NULL)`. Without it, a
        # character that is already fighting (the autoassisting fighter
        # itself, or a busy group member) got a second round each pulse.
        if not (state_checks.IS_AWAKE(rch) and rch.fighting is None):
            continue
        # quick check for ASSIST_PLAYER */
        if (
            not ch.is_npc()
            and rch.is_npc()
            and cast("Npc", rch).off_flags & OffFlag.ASSIST_PLAYERS  # Npc: is_npc() above (see Living.is_npc)
            and rch.level + 6 > victim.level
        ):
            rch.do_emote("screams and attacks!")
            multi_hit(rch, victim, merc.TYPE_UNDEFINED)
            continue

        # PCs next */
        if not ch.is_npc() or ch.is_affected(AffectFlag.CHARM):
            if (
                (
                    (not rch.is_npc() and rch.act & PlrFlag.AUTOASSIST)
                    or rch.is_affected(AffectFlag.CHARM)
                )
                and ch.is_same_group(rch)
                and not is_safe(rch, victim)
            ):
                multi_hit(rch, victim, merc.TYPE_UNDEFINED)
            continue

        # now check the NPC cases */
        if ch.is_npc() and not ch.is_affected(AffectFlag.CHARM):
            if (
                (rch.is_npc() and cast("Npc", rch).off_flags & OffFlag.ASSIST_ALL)  # Npc: is_npc() above (see Living.is_npc)
                or (rch.is_npc() and rch.group and rch.group == ch.group)
                or (
                    rch.is_npc()
                    and rch.race == ch.race
                    and cast("Npc", rch).off_flags & OffFlag.ASSIST_RACE  # Npc: is_npc() above (see Living.is_npc)
                )
                or (
                    rch.is_npc()
                    and cast("Npc", rch).off_flags & OffFlag.ASSIST_ALIGN  # Npc: is_npc() above (see Living.is_npc)
                    and (
                        (rch.is_good() and ch.is_good())
                        or (rch.is_evil() and ch.is_evil())
                        or (rch.is_neutral() and ch.is_neutral())
                    )
                )
                or (
                    rch.is_npc()
                    and cast("Npc", rch).vnum == cast("Npc", ch).vnum  # Npc: rch.is_npc() and ch.is_npc() above (see Living.is_npc)
                    and cast("Npc", rch).off_flags & OffFlag.ASSIST_VNUM  # Npc: is_npc() above (see Living.is_npc)
                )
            ):
                if game_utils.number_bits(1) == 0:  # fight.c 156
                    continue

                target = None
                number = 0
                # Stock: `for (vch = ch->in_room->people; vch; vch =
                # vch->next)` - vch->next is the char_list link, so this
                # walks from the room's first person through every older
                # character in the world. A group member of the victim in
                # another room can win; multi_hit then does nothing
                # (one_hit returns on the room mismatch).
                for vch_id in _char_list_from_room_head(ch.in_room):  # ty: ignore[invalid-argument-type] a character in no room raises AttributeError in _char_list_from_room_head, as before: stock check_assist (fight.c 161) reads the NULL in_room's people
                    vch = instance.characters.get(vch_id)
                    if vch is None:
                        continue
                    if (
                        rch.can_see(vch)
                        and vch.is_same_group(victim)
                        and game_utils.number_range(0, number) == 0
                    ):
                        target = vch
                        number += 1
                if target:
                    rch.do_emote("screams and attacks!")
                    multi_hit(rch, target, merc.TYPE_UNDEFINED)


# * Do one group of attacks.
def multi_hit(ch: Living, victim: Living, dt: int | str) -> None:
    """One round of ``ch``'s blows; a pack may give its own (hooks.round_of_blows)."""
    hooks.round_of_blows(ch, victim, dt)


def stock_multi_hit(ch: Living, victim: Living, dt: int | str) -> None:
    """Stock fight.c multi_hit."""
    # Stock fight.c multi_hit (~191-196): `if (ch->desc == NULL) ch->wait
    # = UMAX(0,ch->wait - PULSE_VIOLENCE); if (ch->desc == NULL) ch->daze
    # = UMAX(0,ch->daze - PULSE_VIOLENCE);`. comm.c game_loop's countdown
    # only reaches a character that HAS a descriptor; an NPC or a
    # link-dead PC (desc None) gets its wait/daze decremented here
    # instead, every violence pulse it fights.
    if ch.desc is None:
        ch.wait = max(0, ch.wait - merc.PULSE_VIOLENCE)
    if ch.desc is None:
        ch.daze = max(0, ch.daze - merc.PULSE_VIOLENCE)

    # no attacks for stunnies -- just a check */
    if ch.position < merc.POS_RESTING:
        return

    if ch.is_npc():
        mob_hit(cast("Npc", ch), victim, dt)  # Npc: is_npc() above (see Living.is_npc)
        return

    one_hit(ch, victim, dt)

    if ch.fighting != victim:
        return

    if ch.is_affected(AffectFlag.HASTE):
        one_hit(ch, victim, dt)

    if ch.fighting != victim or dt == "backstab":
        return

    chance = game_utils.c_div(ch.get_skill("second attack"), 2)

    if ch.is_affected(AffectFlag.SLOW):
        chance = game_utils.c_div(chance, 2)

    if game_utils.number_percent() < chance:
        one_hit(ch, victim, dt)
        if ch.is_pc:
            cast("Pc", ch).check_improve("second attack", True, 5)  # Pc: is_pc above (see Living.is_npc)
        if ch.fighting != victim:
            return

    chance = game_utils.c_div(ch.get_skill("third attack"), 4)

    if ch.is_affected(AffectFlag.SLOW):
        chance = 0

    if game_utils.number_percent() < chance:
        one_hit(ch, victim, dt)
        if ch.is_pc:
            cast("Pc", ch).check_improve("third attack", True, 6)  # Pc: is_pc above (see Living.is_npc)
        if ch.fighting != victim:
            return
    return


# procedure for all mobile attacks */
def mob_hit(ch: Npc, victim: Living, dt: int | str) -> None:
    """Stock fight.c mob_hit: a mob's round against ``victim``: one hit, a hit for each foe in the room
    when it has area attack, a hit more if it is hasted or fast, then second and third attack by
    skill. A mob that is not waiting may then use a skill (bash, berserk, disarm...) by its off flags."""
    one_hit(ch, victim, dt)
    if ch.fighting != victim:
        return
    # Area attack -- BALLS nasty! */
    if ch.off_flags & OffFlag.AREA_ATTACK:
        # Stock: `for (vch = ch->in_room->people; vch; vch = vch_next)
        # vch_next = vch->next` - the char_list link, not next_in_room. The
        # loop starts at the room's first person and walks only OLDER
        # characters, so an attacker newer than that person is skipped.
        for vch_id in _char_list_from_room_head(ch.in_room):  # ty: ignore[invalid-argument-type] a character in no room raises AttributeError in _char_list_from_room_head, as before: stock mob_hit (fight.c 264) walks the NULL in_room's people
            vch = instance.characters.get(vch_id)
            if vch is None:  # extracted by an earlier hit in this loop
                continue
            if vch != victim and vch.fighting == ch:
                one_hit(ch, vch, dt)

    if ch.is_affected(AffectFlag.HASTE) or (
        ch.off_flags & OffFlag.FAST and not ch.is_affected(AffectFlag.SLOW)
    ):
        one_hit(ch, victim, dt)

    if ch.fighting != victim or dt == "backstab":
        return

    chance = game_utils.c_div(ch.get_skill("second attack"), 2)

    if ch.is_affected(AffectFlag.SLOW) and not ch.off_flags & OffFlag.FAST:
        chance = game_utils.c_div(chance, 2)

    if game_utils.number_percent() < chance:
        one_hit(ch, victim, dt)
        if ch.fighting != victim:
            return
    chance = game_utils.c_div(ch.get_skill("third attack"), 4)

    if ch.is_affected(AffectFlag.SLOW) and not ch.off_flags & OffFlag.FAST:
        chance = 0

    if game_utils.number_percent() < chance:
        one_hit(ch, victim, dt)
        if ch.fighting != victim:
            return

    # oh boy!  Fun stuff! */
    if ch.wait > 0:
        return

    number = game_utils.number_range(0, 2)

    if number == 1 and ch.act & ActFlag.MAGE:
        pass
        # { mob_cast_mage(ch,victim) return } */

    if number == 2 and ch.act & ActFlag.CLERIC:
        pass
        # { mob_cast_cleric(ch,victim) return } */

    # now for the skills */

    number = game_utils.number_range(0, 8)

    if number == 0:
        if ch.off_flags & OffFlag.BASH:
            ch.do_bash("")
    elif number == 1:
        if ch.off_flags & OffFlag.BERSERK and not ch.is_affected(AffectFlag.BERSERK):
            ch.do_berserk("")
    elif number == 2:
        # Stock: get_weapon_sn(ch) != gsn_hand_to_hand. The port's
        # get_weapon_sn returns the skill NAME "hand to hand".
        if ch.off_flags & OffFlag.DISARM or (
            ch.get_weapon_sn() != "hand to hand"
            and (ch.act & ActFlag.WARRIOR or ch.act & ActFlag.THIEF)
        ):
            ch.do_disarm("")
    elif number == 3:
        if ch.off_flags & OffFlag.KICK:
            ch.do_kick("")
    elif number == 4:
        if ch.off_flags & OffFlag.DIRT_KICK:
            ch.do_dirt("")
    elif number == 5:
        if ch.off_flags & OffFlag.TAIL:
            pass  # do_function(ch, &do_tail, "") */
    elif number == 6:
        if ch.off_flags & OffFlag.TRIP:
            ch.do_trip("")
    elif number == 7:
        if ch.off_flags & OffFlag.CRUSH:
            pass  # do_function(ch, &do_crush, "") */
    elif number == 8:
        if ch.off_flags & OffFlag.BACKSTAB:
            ch.do_backstab("")


def swing_missed(ch: Living, victim: Living, dt: int | str, dam_type: int, skill: int) -> bool:
    """Stock fight.c one_hit: thac0 against armor, and the roll."""
    # * Calculate to-hit-armor-guild-0 versus armor.
    if ch.is_npc():
        thac0_00 = 20
        thac0_32 = -4  # as good as a thief */
        if ch.act & ActFlag.WARRIOR:
            thac0_32 = -10
        elif ch.act & ActFlag.THIEF:
            thac0_32 = -4
        elif ch.act & ActFlag.CLERIC:
            thac0_32 = 2
        elif ch.act & ActFlag.MAGE:
            thac0_32 = 6
    else:
        thac0_00 = ch.guild.thac0_00  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        thac0_32 = ch.guild.thac0_32  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before

    thac0 = game_utils.interpolate(ch.level, thac0_00, thac0_32)

    # thac0 and victim_ac can both be negative (good thac0/AC are negative in
    # stock), and GET_HITROLL/GET_AC/GET_DAMROLL can return negative values
    # (cursed gear, racial penalties). C's `/` truncates toward zero while
    # Python's `//` floors, so use c_div wherever the dividend can go
    # negative (stock fight.c one_hit, lines ~464-485, 577).
    if thac0 < 0:
        thac0 = game_utils.c_div(thac0, 2)

    if thac0 < -5:
        thac0 = -5 + game_utils.c_div(thac0 + 5, 2)

    thac0 -= game_utils.c_div(state_checks.GET_HITROLL(ch) * skill, 100)
    # skill is 20 + weapon skill (weapon skill clamps at 100), so it can
    # reach 120 and (100 - skill) can go negative; c_div matches stock.
    thac0 += game_utils.c_div(5 * (100 - skill), 100)

    if dt == "backstab":
        thac0 -= 10 * (100 - ch.get_skill("backstab"))

    if dam_type == merc.DAM_PIERCE:
        victim_ac = game_utils.c_div(state_checks.GET_AC(victim, merc.AC_PIERCE), 10)
    elif dam_type == merc.DAM_BASH:
        victim_ac = game_utils.c_div(state_checks.GET_AC(victim, merc.AC_BASH), 10)
    elif dam_type == merc.DAM_SLASH:
        victim_ac = game_utils.c_div(state_checks.GET_AC(victim, merc.AC_SLASH), 10)
    else:
        victim_ac = game_utils.c_div(state_checks.GET_AC(victim, merc.AC_EXOTIC), 10)

    if victim_ac < -15:
        victim_ac = game_utils.c_div(victim_ac + 15, 5) - 15

    if not ch.can_see(victim):
        victim_ac -= 4

    if victim.position < merc.POS_FIGHTING:
        victim_ac += 4

    if victim.position < merc.POS_RESTING:
        victim_ac += 6

    # * The moment of excitement! Stock fight.c 499:
    # `while ( ( diceroll = number_bits( 5 ) ) >= 20 ) ;`
    while (diceroll := game_utils.number_bits(5)) >= 20:
        pass
    return diceroll == 0 or (diceroll != 19 and diceroll < thac0 - victim_ac)


# * Hit one guy once.
# */
def one_hit(ch: Living, victim: Living, dt: int | str) -> None:
    """Stock fight.c one_hit: one swing of ``ch`` at ``victim``; ``dt`` is a TYPE_* number or a skill's name.
    Finds the damage type, may miss (hooks.swing_missed), else rolls damage from the weapon (or the mob's
    dice or bare hands), adds bonuses, and calls damage(). Then a poison, vampiric, flaming, frost or
    shocking weapon has its extra effect."""
    sn = -1
    # just in case */
    if victim.instance_id == ch.instance_id or ch is None or victim is None:
        return
    # * Can't beat a dead char!
    # * Guard against weird room-leavings.
    if victim.position == merc.POS_DEAD or ch.in_room != victim.in_room:
        return

        # * Figure out the type of damage message.
    wield = ch.get_eq("main_hand")
    if dt == merc.TYPE_UNDEFINED:
        dt = merc.TYPE_HIT
        if wield and wield.item_type == merc.ITEM_WEAPON:
            dt += cast("int", wield.value[3])  # a weapon's value[3] is its attack type, a number
        else:
            dt += ch.dam_type

    # A wielded object's value[3] is its attack type, a number, for every
    # main_hand object in the areas (262 weapons and one light). But an
    # immortal can make any object wieldable (`oset <obj> wear <bits>`), and
    # a wielded potion, pill or scroll holds spell names in value[1..3].
    # The reads below then raise, as before (the round's boundary guard
    # reports it); stock reads the sn numbers there.
    if type(dt) is int:
        if dt < merc.TYPE_HIT:
            if wield:
                dam_type = const.attack_table[wield.value[3]].damage  # ty: ignore[invalid-argument-type] value[3] is a number but on a wielded spell item (`oset <obj> wear`, see above), where a name raises KeyError, as before
            else:
                dam_type = const.attack_table[ch.dam_type].damage
        else:
            dam_type = const.attack_table[dt - merc.TYPE_HIT].damage
    else:
        # A skill-name dt (e.g. "backstab") is stock's dt < TYPE_HIT:
        # attack_table[wield->value[3]] or, unarmed, attack_table[ch->dam_type].
        if wield:
            dam_type = const.attack_table[wield.value[3]].damage  # ty: ignore[invalid-argument-type] value[3] is a number but on a wielded spell item (`oset <obj> wear`, see above), where a name raises KeyError, as before
        else:
            dam_type = const.attack_table[ch.dam_type].damage

    if dam_type == -1:
        dam_type = merc.DAM_BASH

    # get the weapon skill */
    sn = ch.get_weapon_sn()
    skill = 20 + ch.get_weapon_skill(sn)

    if hooks.swing_missed(ch, victim, dt, dam_type, skill):
        damage(ch, victim, 0, dt, dam_type, True)
        return
        # Hit.
        # Calc damage.
    if ch.is_npc() and (not cast("Npc", ch).new_format or wield is None):  # Npc: is_npc() above (see Living.is_npc)
        if not cast("Npc", ch).new_format:  # Npc: is_npc() above (see Living.is_npc)
            dam = game_utils.number_range(game_utils.c_div(ch.level, 2), game_utils.c_div(ch.level * 3, 2))
            if wield is not None:
                dam += game_utils.c_div(dam, 2)
        else:
            dam = game_utils.dice(cast("Npc", ch).damage[merc.DICE_NUMBER], cast("Npc", ch).damage[merc.DICE_TYPE])  # Npc: is_npc() above (see Living.is_npc)
    else:
        if sn != -1:
            if ch.is_pc:
                cast("Pc", ch).check_improve(sn, True, 5)  # Pc: is_pc above (see Living.is_npc)
        if wield:
            # A wielded object's value[1] and value[2] are its dice, numbers,
            # but on a wielded spell item (`oset <obj> wear`; see value[3]
            # above), where they are spell names.
            if wield.new_format:
                dam = game_utils.c_div(game_utils.dice(wield.value[1], wield.value[2]) * skill, 100)  # ty: ignore[invalid-argument-type] the dice are numbers but on a wielded spell item, where dice() raises TypeError for a name, as before
            else:
                dam = game_utils.number_range(
                    game_utils.c_div(wield.value[1] * skill, 100), game_utils.c_div(wield.value[2] * skill, 100)  # ty: ignore[invalid-argument-type] the dice are numbers but on a wielded spell item, where c_div raises TypeError for a name (a str times skill is a str), as before
                )

            if not ch.get_eq("off_hand"):  # no shield = more */
                dam = game_utils.c_div(dam * 11, 10)
            # sharpness! */
            if wield.weapon_flags & WeaponFlag.SHARP:
                percent = game_utils.number_percent()
                if percent <= game_utils.c_div(skill, 8):
                    dam = 2 * dam + game_utils.c_div(dam * 2 * percent, 100)
        else:
            # Stock fight.c 550 calls number_range even when the top is
            # below the bottom: it then returns the bottom with no draw.
            dam = game_utils.number_range(
                1 + game_utils.c_div(4 * skill, 100),
                game_utils.c_div(game_utils.c_div(2 * ch.level, 3) * skill, 100),
            )
    #
    # * Bonuses.
    if ch.get_skill("enhanced damage") > 0:
        diceroll = game_utils.number_percent()
        if diceroll <= ch.get_skill("enhanced damage"):
            if ch.is_pc:
                cast("Pc", ch).check_improve("enhanced damage", True, 6)  # Pc: is_pc above (see Living.is_npc)
            dam += 2 * game_utils.c_div(dam * diceroll, 300)
    if not state_checks.IS_AWAKE(victim):
        dam *= 2
    elif victim.position < merc.POS_FIGHTING:
        dam = game_utils.c_div(dam * 3, 2)

    if dt == "backstab" and wield:
        # Stock fight.c one_hit 571-575: `wield->value[0] != 2` (WEAPON_DAGGER).
        # The port keeps the weapon class as its name, so read stock's number.
        if handler_item.stock_value(wield, 0) != merc.WEAPON_DAGGER:
            dam *= 2 + game_utils.c_div(ch.level, 10)
        else:
            dam *= 2 + game_utils.c_div(ch.level, 8)
    # GET_DAMROLL can be negative; c_div stays truncating like stock's `/`.
    dam += game_utils.c_div(state_checks.GET_DAMROLL(ch) * min(100, skill), 100)

    if dam <= 0:
        dam = 1

    result = damage(ch, victim, dam, dt, dam_type, True)

    # but do we have a funky weapon? */
    if result and wield is not None:

        if ch.fighting == victim and wield.weapon_flags & WeaponFlag.POISON:
            poison = state_checks.affect_find(wield.affected, "poison")
            # Stock: `if ((poison = affect_find(...)) == NULL) level =
            # wield->level; else level = poison->level`. This was
            # inverted: a poisoned weapon with no poison affect (the
            # common case) hit `poison.level` on None and crashed.
            if poison:
                level = poison.level
            else:
                level = wield.level
            if not handler_magic.saves_spell(game_utils.c_div(level, 2), victim, merc.DAM_POISON):
                victim.send("You feel poison coursing through your veins.")
                handler_game.act(
                    "$n is poisoned by the venom on $p.", victim, wield, None, merc.TO_ROOM
                )
                af = handler_game.AFFECT_DATA()
                af.where = merc.TO_AFFECTS
                af.type = "poison"
                af.level = game_utils.c_div(level * 3, 4)
                af.duration = game_utils.c_div(level, 2)
                af.location = merc.APPLY_STR
                af.modifier = -1
                af.bitvector = AffectFlag.POISON
                victim.affect_join(af)

            # weaken the poison if it's temporary */
            if poison:
                poison.level = max(0, poison.level - 2)
                poison.duration = max(0, poison.duration - 1)
                if poison.level == 0 or poison.duration == 0:
                    handler_game.act(
                        "The poison on $p has worn off.", ch, wield, None, merc.TO_CHAR
                    )

        # Stock: the vampiric/flaming/frost/shocking blocks sit beside the
        # poison block, not inside it (fight.c one_hit 628-667).
        if ch.fighting == victim and wield.weapon_flags & WeaponFlag.VAMPIRIC:
            dam = game_utils.number_range(1, game_utils.c_div(wield.level, 5) + 1)
            handler_game.act("$p draws life from $n.", victim, wield, None, merc.TO_ROOM)
            handler_game.act(
                "You feel $p drawing your life away.", victim, wield, None, merc.TO_CHAR
            )
            damage(ch, victim, dam, 0, merc.DAM_NEGATIVE, False)
            ch.alignment = max(-1000, ch.alignment - 1)
            ch.hit += game_utils.c_div(dam, 2)
        if ch.fighting == victim and wield.weapon_flags & WeaponFlag.FLAMING:
            dam = game_utils.number_range(1, game_utils.c_div(wield.level, 4) + 1)
            handler_game.act("$n is burned by $p.", victim, wield, None, merc.TO_ROOM)
            handler_game.act("$p sears your flesh.", victim, wield, None, merc.TO_CHAR)
            effects.fire_effect(victim, game_utils.c_div(wield.level, 2), dam, merc.TARGET_CHAR)
            damage(ch, victim, dam, 0, merc.DAM_FIRE, False)
        if ch.fighting == victim and wield.weapon_flags & WeaponFlag.FROST:
            dam = game_utils.number_range(1, game_utils.c_div(wield.level, 6) + 2)
            handler_game.act("$p freezes $n.", victim, wield, None, merc.TO_ROOM)
            handler_game.act(
                "The cold touch of $p surrounds you with ice.",
                victim,
                wield,
                None,
                merc.TO_CHAR,
            )
            effects.cold_effect(victim, game_utils.c_div(wield.level, 2), dam, merc.TARGET_CHAR)
            damage(ch, victim, dam, 0, merc.DAM_COLD, False)
        if ch.fighting == victim and wield.weapon_flags & WeaponFlag.SHOCKING:
            dam = game_utils.number_range(1, game_utils.c_div(wield.level, 5) + 2)
            handler_game.act(
                "$n is struck by lightning from $p.", victim, wield, None, merc.TO_ROOM
            )
            handler_game.act("You are shocked by $p.", victim, wield, None, merc.TO_CHAR)
            effects.shock_effect(victim, game_utils.c_div(wield.level, 2), dam, merc.TARGET_CHAR)
            damage(ch, victim, dam, 0, merc.DAM_LIGHTNING, False)
    return


# * Inflict damage from a hit.
def damage(ch: Living, victim: Living, dam: int, dt: int | str, dam_type: int, show: bool) -> bool:
    """``ch`` hurts ``victim``; a pack may do it its own way (hooks.deal_damage)."""
    return hooks.deal_damage(ch, victim, dam, dt, dam_type, show)


def stock_damage(ch: Living, victim: Living, dam: int, dt: int | str, dam_type: int, show: bool) -> bool:
    """Stock fight.c damage."""
    if victim.position == merc.POS_DEAD:
        return False
    dam = hooks.armor_cut(victim, dam, dam_type)

    # Stop up any residual loopholes.
    if dam > 1200 and type(dt) is int and dt >= merc.TYPE_HIT:
        logger.warning("BUG: Damage: %d: more than 1200 points!", dam)
        dam = 1200
        if not ch.is_immortal():
            item = ch.slots.main_hand
            ch.send("You really shouldn't cheat.\n")
            if item:
                item.extract()

    # damage reduction */
    if dam > 35:
        dam = game_utils.c_div(dam - 35, 2) + 35
    if dam > 80:
        dam = game_utils.c_div(dam - 80, 2) + 80

    if victim != ch:
        # Certain attacks are forbidden.
        # Most other attacks are returned.
        if is_safe(ch, victim):
            return False
        check_killer(ch, victim)

        if victim.position > merc.POS_STUNNED:
            if not victim.fighting:
                set_fighting(victim, ch)
            if victim.timer <= 4:
                victim.position = merc.POS_FIGHTING

        if victim.position > merc.POS_STUNNED:
            if not ch.fighting:
                set_fighting(ch, victim)
        # More charm stuff.
        if victim.master == ch.instance_id:
            handler_ch.stop_follower(victim)
    # * Inviso attacks ... not.
    if ch.is_affected(AffectFlag.INVISIBLE):
        # Stock gsn_invis and gsn_mass_invis: the core pack registers both
        # spells (spell_invis.py, spell_mass_invis.py), so each lookup finds
        # a name.
        ch.affect_strip(cast("str", handler_magic.skill_lookup("invis")))
        ch.affect_strip(cast("str", handler_magic.skill_lookup("mass invis")))
        ch.affected_by &= ~AffectFlag.INVISIBLE
        handler_game.act("$n fades into existence.", ch, None, None, merc.TO_ROOM)

        # Damage modifiers.
    if dam > 1 and not victim.is_npc() and cast("Pc", victim).condition[merc.COND_DRUNK] > 10:  # Pc: not is_npc() above (see Living.is_npc)
        dam = game_utils.c_div(9 * dam, 10)
    if dam > 1 and victim.is_affected(AffectFlag.SANCTUARY):
        dam = game_utils.c_div(dam, 2)

    if dam > 1 and (
        (victim.is_affected(AffectFlag.PROTECT_EVIL) and ch.is_evil())
        or (victim.is_affected(AffectFlag.PROTECT_GOOD) and ch.is_good())
    ):
        dam -= game_utils.c_div(dam, 4)

    immune = False
    # Check for parry, and dodge.
    if type(dt) is int and dt >= merc.TYPE_HIT and ch != victim:
        if check_parry(ch, victim):
            return False
        if check_dodge(ch, victim):
            return False
        if check_shield_block(ch, victim):
            return False
    imm = victim.check_immune(dam_type)

    if imm == merc.IS_IMMUNE:
        immune = True
        dam = 0
    elif imm == merc.IS_RESISTANT:
        dam -= game_utils.c_div(dam, 3)
    elif imm == merc.IS_VULNERABLE:
        dam += game_utils.c_div(dam, 2)
    dam = int(dam)
    if show:
        dam_message(ch, victim, dam, dt, immune)

    if dam == 0:
        return False
        # Hurt the victim.
        # Inform the victim of his new state.
    victim.hit -= dam
    if not victim.is_npc() and victim.level >= merc.LEVEL_IMMORTAL and victim.hit < 1:
        victim.hit = 1
    update_pos(victim)

    tell_wounds(victim, dam)
    # Sleep spells and extremely wounded folks.
    if not state_checks.IS_AWAKE(victim):
        stop_fighting(victim, False)

    # Payoff for killing things.
    if victim.position == merc.POS_DEAD:
        slain(ch, victim)
        return True

    if victim == ch:
        return True

        # * Take care of link dead people.
    if not victim.is_npc() and victim.desc is None:
        if game_utils.number_range(0, victim.wait) == 0:
            victim.do_recall("")
            return True

    # * Wimp out?
    if victim.is_npc() and dam > 0 and victim.wait < merc.PULSE_VIOLENCE // 2:
        if (
            victim.act & ActFlag.WIMPY
            # Stock: number_bits(2) == 0 (1/4), not randint(0, 4) == 0 (1/5).
            and game_utils.number_bits(2) == 0
            and victim.hit < game_utils.c_div(victim.max_hit, 5)
        ) or (
            victim.is_affected(AffectFlag.CHARM)
            and victim.master
            and instance.characters[victim.master].in_room != victim.in_room
        ):
            victim.do_flee("")

    if (
        not victim.is_npc()
        and 0 < victim.hit <= victim.wimpy
        and victim.wait < merc.PULSE_VIOLENCE // 2
    ):
        victim.do_flee("")
    return True


def tell_wounds(victim: Living, dam: int) -> None:
    """Stock fight.c damage 835-857: how a hurt victim stands, to it and its room."""
    if victim.position == merc.POS_MORTAL:
        handler_game.act(
            "$n is mortally wounded, and will die soon, if not aided.",
            victim,
            None,
            None,
            merc.TO_ROOM,
        )
        victim.send("You are mortally wounded, and will die soon, if not aided.\n\r")
    elif victim.position == merc.POS_INCAP:
        handler_game.act(
            "$n is incapacitated and will slowly die, if not aided.",
            victim,
            None,
            None,
            merc.TO_ROOM,
        )
        victim.send("You are incapacitated and will slowly die, if not aided.\n\r")
    elif victim.position == merc.POS_STUNNED:
        handler_game.act(
            "$n is stunned, but will probably recover.", victim, None, None, merc.TO_ROOM
        )
        victim.send("You are stunned, but will probably recover.\n\r")
    elif victim.position == merc.POS_DEAD:
        handler_game.act("$n is DEAD!!", victim, None, None, merc.TO_ROOM)  # stock fight.c 843 passes 0, 0 (NULL)
        victim.send("You have been KILLED!!\n\r\n\r")
    else:
        if dam > game_utils.c_div(victim.max_hit, 4):
            victim.send("That really did HURT!\n")
        if victim.hit < game_utils.c_div(victim.max_hit, 4):
            victim.send("You sure are BLEEDING!\n")


def slain(ch: Living, victim: Living) -> None:
    """Stock fight.c damage 868-924, the payoff for killing things: ``victim``
    is dead by ``ch``'s deed. The experience, the death and its events, the
    corpse, and the killer's autoloot, autogold and autosac."""
    group_gain(ch, victim)
    if is_saved(victim, ch):
        return

    if not victim.is_npc():
        logger.warning(
            "%s killed by %s at %d",
            victim.name,
            ch.short_descr if ch.is_npc() else ch.name,
            ch.in_room.vnum,  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock damage (fight.c 873) reads the NULL in_room's vnum
        )
        change = hooks.exp_change_at_death(cast("Pc", victim))  # Pc: not is_npc() above (see Living.is_npc)
        if change:
            update.gain_exp(victim, change)

    # Stock fight.c 886-889: the names go into wiznet's act format as
    # typed.
    log_buf = "%s got toasted by %s at %s [[room %d]]" % (
        terminal.as_typed(victim.short_descr if victim.is_npc() else victim.name),
        terminal.as_typed(ch.short_descr if ch.is_npc() else ch.name),
        ch.in_room.name,  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock damage (fight.c 889) reads the NULL in_room's name
        ch.in_room.vnum,  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock damage (fight.c 889) reads the NULL in_room's vnum
    )

    if victim.is_npc():
        handler_game.wiznet(log_buf, None, None, WizFlag.MOBDEATHS, 0, 0)
    else:
        handler_game.wiznet(log_buf, None, None, WizFlag.DEATHS, 0, 0)

    hooks.character_died(victim, ch)
    if victim.in_room is None:
        return  # a handler took it out of the game
    raw_kill(victim, killer=ch)
    hooks.character_dead(victim, ch)
    # dump the flags */
    if ch != victim and not ch.is_npc() and not ch.is_same_clan(victim):
        if victim.act & PlrFlag.KILLER:
            victim.act &= ~PlrFlag.KILLER
        else:
            victim.act &= ~PlrFlag.THIEF
            # RT new auto commands */
    # Stock fight.c 908-909: `!IS_NPC(ch) && (corpse = get_obj_list(ch,
    # "corpse", ch->in_room->contents))`, the NPC test first. A mob that
    # killed itself (char_update's poison, plague or bleeding: ch ==
    # victim) has left the world, so it has no room to look in.
    corpse = None if ch.is_npc() else ch.get_item_list("corpse", ch.in_room.items)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock damage (fight.c 909) reads the NULL in_room's contents

    if (
        not ch.is_npc()
        and corpse
        and corpse.item_type == merc.ITEM_CORPSE_NPC
        and ch.can_see_item(corpse.instance_id)
    ):
        if (
            ch.act & PlrFlag.AUTOLOOT and corpse and corpse.inventory
        ):  # exists and not empty */
            ch.do_get("all corpse")

        if (
            ch.act & PlrFlag.AUTOGOLD
            and corpse
            and corpse.inventory
            and not ch.act & PlrFlag.AUTOLOOT
        ):
            coins = ch.get_item_list("gcash", corpse.inventory)
            if coins:
                ch.do_get("all.gcash corpse")

        if ch.act & PlrFlag.AUTOSAC:
            if ch.act & PlrFlag.AUTOLOOT and corpse and corpse.inventory:
                return  # leave if corpse has treasure */
            else:
                ch.do_sacrifice("corpse")
    return


def is_safe(ch: Living, victim: Living) -> bool:
    """May ``ch`` not attack ``victim``? A pack may say its own (hooks.is_safe)."""
    return hooks.is_safe(ch, victim)


def stock_is_safe(ch: Living, victim: Living) -> bool:
    """Stock fight.c is_safe."""
    if victim.in_room is None or ch.in_room is None:
        return True
    if victim.fighting == ch or victim == ch:
        return False
    if ch.is_immortal() and ch.level > merc.LEVEL_IMMORTAL:
        return False
    # killing mobiles */
    if victim.is_npc():
        # safe room? */
        if victim.in_room.room_flags & RoomFlag.SAFE:
            ch.send("Not in this room.\n")
            return True
        if cast("Npc", victim).pShop:  # Npc: is_npc() above (see Living.is_npc)
            ch.send("The shopkeeper wouldn't like that.\n")
            return True
        # no killing healers, trainers, etc */
        if (
            victim.act & ActFlag.TRAIN
            or victim.act & ActFlag.PRACTICE
            or victim.act & ActFlag.HEALER
            or victim.act & ActFlag.CHANGER
        ):
            ch.send("I don't think Mota would approve.\n")
            return True
        if not ch.is_npc():
            # no pets */
            if victim.act & ActFlag.PET:
                handler_game.act(
                    "But $N looks so cute and cuddly...", ch, None, victim, merc.TO_CHAR
                )
                return True

            # no charmed creatures unless owner */
            if victim.is_affected(AffectFlag.CHARM) and ch.instance_id != victim.master:
                ch.send("You don't own that monster.\n")
                return True
    # killing players */
    else:
        # NPC doing the killing */
        if ch.is_npc():
            # safe room check */
            if victim.in_room.room_flags & RoomFlag.SAFE:
                ch.send("Not in this room.\n")
                return True

            # charmed mobs and pets cannot attack players while owned */
            if (
                ch.is_affected(AffectFlag.CHARM)
                and ch.master
                and instance.characters[ch.master].fighting != victim
            ):
                ch.send("Players are your friends!\n")
                return True
        # player doing the killing */
        else:
            if not ch.is_clan():
                ch.send("Join a clan if you want to kill players.\n")
                return True

            if victim.act & PlrFlag.KILLER or victim.act & PlrFlag.THIEF:
                return False

            if not victim.is_clan():
                ch.send("They aren't in a clan, leave them alone.\n")
                return True

            if ch.level > victim.level + 8:
                ch.send("Pick on someone your own size.\n")
                return True
    return False


def is_safe_spell(ch: Living, victim: Living, area: bool) -> bool:
    """May ``ch``'s spell not hit ``victim``? A pack may say its own (hooks.is_safe_spell)."""
    return hooks.is_safe_spell(ch, victim, area)


def stock_is_safe_spell(ch: Living, victim: Living, area: bool) -> bool:
    """Stock fight.c is_safe_spell."""
    if victim.in_room is None or ch.in_room is None:
        return True
    if victim == ch and area:
        return True
    if victim.fighting == ch or victim == ch:
        return False
    if ch.is_immortal() and ch.level > merc.LEVEL_IMMORTAL and not area:
        return False
    # killing mobiles */
    if victim.is_npc():
        # safe room? */
        if victim.in_room.room_flags & RoomFlag.SAFE:
            return True
        if cast("Npc", victim).pShop:  # Npc: is_npc() above (see Living.is_npc)
            return True
        # no killing healers, trainers, etc */
        if (
            victim.act & ActFlag.TRAIN
            or victim.act & ActFlag.PRACTICE
            or victim.act & ActFlag.HEALER
            or victim.act & ActFlag.CHANGER
        ):
            return True
        if not ch.is_npc():
            # no pets */
            if victim.act & ActFlag.PET:
                return True
            # no charmed creatures unless owner */
            if victim.is_affected(AffectFlag.CHARM) and (
                area or ch.instance_id != victim.master
            ):
                return True
            # legal kill? -- cannot hit mob fighting non-group member */
            if victim.fighting is not None and not ch.is_same_group(victim.fighting):
                return True
        else:
            # area effect spells do not hit other mobs */
            if area and not victim.is_same_group(ch.fighting):
                return True
    # killing players */
    else:
        if area and state_checks.IS_IMMORTAL(victim) and victim.level > merc.LEVEL_IMMORTAL:
            return True

        # NPC doing the killing */
        if ch.is_npc():
            # charmed mobs and pets cannot attack players while owned */
            if (
                ch.affected_by & AffectFlag.CHARM
                and ch.master
                and instance.characters[ch.master].fighting != victim
            ):
                return True
            # safe room? */
            if victim.in_room.room_flags & RoomFlag.SAFE:
                return True

            # legal kill? -- mobs only hit players grouped with opponent*/
            if ch.fighting and not ch.fighting.is_same_group(victim):
                return True
        # player doing the killing */
        else:
            if not ch.is_clan():
                return True
            if victim.act & PlrFlag.KILLER or victim.act & PlrFlag.THIEF:
                return False
            if not victim.is_clan():
                return True
            if ch.level > victim.level + 8:
                return True
    return False


#
# * See if an attack justifies a KILLER flag.
def check_killer(ch: Living, victim: Living) -> None:
    """Does ``ch``'s attack make it a killer? A pack may say its own (hooks.check_killer)."""
    hooks.check_killer(ch, victim)


def stock_check_killer(ch: Living, victim: Living) -> None:
    """Stock fight.c check_killer."""
    # * Follow charm thread to responsible character.
    #     * Attacking someone's charmed char is hostile!
    while victim.is_affected(AffectFlag.CHARM) and victim.master is not None:
        victim_id = victim.master
        victim = instance.characters[victim_id]

        # NPC's are fair game.
        # So are killers and thieves.
    if victim.is_npc() or victim.act & PlrFlag.KILLER or victim.act & PlrFlag.THIEF:
        return

        # Charm-o-rama.
    if ch.affected_by & AffectFlag.CHARM:
        if ch.master is None:
            logger.warning(
                "BUG: Check_killer: %s bad AFF_CHARM",
                ch.short_descr if ch.is_npc() else ch.name,
            )
            ch.affect_strip("charm person")
            ch.affected_by &= ~AffectFlag.CHARM
            return
            #    send_to_char( "*** You are now a KILLER!! ***\n", ch.master )
            #    SET_BIT(ch.master.act, PLR_KILLER)
        handler_ch.stop_follower(ch)
        return

        # NPC's are cool of course (as long as not charmed).
        # Hitting yourself is cool too (bleeding).
        # So is being immortal (Alander's idea).
        # And current killers stay as they are.
    if (
        ch.is_npc()
        or ch == victim
        or ch.level >= merc.LEVEL_IMMORTAL
        or not ch.is_clan()
        or ch.act & PlrFlag.KILLER
        or ch.fighting == victim
    ):
        return

    ch.send("*** You are now a KILLER!! ***\n")
    ch.act |= PlrFlag.KILLER
    handler_game.wiznet(
        "$N is attempting to murder %s" % victim.name, ch, None, WizFlag.FLAGS, 0, 0
    )
    cast("Pc", ch).save(force=True)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    return


# Check for parry.
def check_parry(ch: Living, victim: Living) -> bool:
    """Stock fight.c check_parry: does ``victim`` parry the blow of ``ch``? A player needs a wielded
    weapon (a mob with none parries at half). The chance is halved when the attacker cannot see the victim. Says
    so and gives
    the parry skill a try to improve."""
    if not state_checks.IS_AWAKE(victim):
        return False
    chance = game_utils.c_div(victim.get_skill("parry"), 2)

    if not victim.get_eq("main_hand"):
        if victim.is_npc():
            chance = game_utils.c_div(chance, 2)
        else:
            return False
    if not ch.can_see(victim):
        chance = game_utils.c_div(chance, 2)

    if game_utils.number_percent() >= chance + victim.level - ch.level:
        return False

    handler_game.act("You parry $n's attack.", ch, None, victim, merc.TO_VICT)
    handler_game.act("$N parries your attack.", ch, None, victim, merc.TO_CHAR)
    if victim.is_pc:
        cast("Pc", victim).check_improve("parry", True, 6)  # Pc: is_pc above (see Living.is_npc)
    return True


# Check for shield block.
def check_shield_block(ch: Living, victim: Living) -> bool:
    """Stock fight.c check_shield_block: does ``victim`` block the blow of ``ch`` with a shield?
    False if nothing is held in the off hand. Says so and gives the shield block skill a try to improve."""
    if not state_checks.IS_AWAKE(victim):
        return False
    chance = game_utils.c_div(victim.get_skill("shield block"), 5) + 3
    if not victim.get_eq("off_hand"):
        return False
    if game_utils.number_percent() >= chance + victim.level - ch.level:
        return False
    handler_game.act(
        "You block $n's attack with your shield.", ch, None, victim, merc.TO_VICT
    )
    handler_game.act("$N blocks your attack with a shield.", ch, None, victim, merc.TO_CHAR)
    if victim.is_pc:
        cast("Pc", victim).check_improve("shield block", True, 6)  # Pc: is_pc above (see Living.is_npc)
    return True


# Check for dodge.
def check_dodge(ch: Living, victim: Living) -> bool:
    """Stock fight.c check_dodge: does ``victim`` dodge the blow of ``ch``? The chance is halved when
    the victim cannot see the attacker. Says so and gives the dodge skill a try to improve."""
    if not state_checks.IS_AWAKE(victim):
        return False
    chance = game_utils.c_div(victim.get_skill("dodge"), 2)
    if not victim.can_see(ch):
        chance = game_utils.c_div(chance, 2)
    if game_utils.number_percent() >= chance + victim.level - ch.level:
        return False
    handler_game.act("You dodge $n's attack.", ch, None, victim, merc.TO_VICT)
    handler_game.act("$N dodges your attack.", ch, None, victim, merc.TO_CHAR)
    if victim.is_pc:
        cast("Pc", victim).check_improve("dodge", True, 6)  # Pc: is_pc above (see Living.is_npc)
    return True


# Set position of a victim.
def update_pos(victim: Living) -> None:
    """Stock fight.c update_pos: set the position from the hit points. Above 0 a stunned or worse
    victim stands. A mob at 0 or less, or anyone at -11 or less, is dead; then mortal at -6, incapacitated
    at -3 and stunned above that."""
    if victim.hit > 0:
        if victim.position <= merc.POS_STUNNED:
            victim.position = merc.POS_STANDING
        return
    if victim.is_npc() and victim.hit < 1:
        victim.position = merc.POS_DEAD
        return
    if victim.hit <= -11:
        victim.position = merc.POS_DEAD
        return

    if victim.hit <= -6:
        victim.position = merc.POS_MORTAL
    elif victim.hit <= -3:
        victim.position = merc.POS_INCAP
    else:
        victim.position = merc.POS_STUNNED


# Start fights.
def set_fighting(ch: Living, victim: Living) -> None:
    """Stock fight.c set_fighting: start ``ch`` fighting ``victim`` (a bug is logged if it already is).
    Strips sleep, sets the fighting position, tells hooks.fight_started and fires the victim's attack prog."""
    if ch.fighting:
        logger.warning("BUG: Set_fighting: already fighting")
        return

    if ch.is_affected(AffectFlag.SLEEP):
        ch.affect_strip("sleep")

    ch.fighting = victim
    ch.position = merc.POS_FIGHTING
    hooks.fight_started(ch, victim)
    if victim.is_npc():
        prog_triggers.fire_attack(cast("Npc", victim), ch)  # Npc: is_npc() on the line above (see Living.is_npc)


# Stop fights.
def is_saved(victim: Living, killer: Living) -> bool:
    """Does something the victim carries, or the mob's own prog (api.on_death),
    or a pack's rule, stop its death? Its pack's handlers hear it is dying
    first (hooks.dying)."""
    hooks.dying(victim, killer)
    for number in victim.inventory[:]:
        if number in instance.items and prog_triggers.fire_object("death", instance.items[number], victim):
            victim.position = merc.POS_STANDING
            return True
    if victim.is_npc() and prog_triggers.fire_death(cast("Npc", victim), killer, victim.in_room):  # Npc: is_npc() first (see Living.is_npc)
        victim.position = merc.POS_STANDING
        return True
    if hooks.death_stopped(victim, killer):
        victim.position = merc.POS_STANDING
        return True
    return False


def stop_fighting(ch: Living, fBoth: bool) -> None:
    """Stock fight.c stop_fighting: ``ch`` stops fighting, and with ``fBoth`` so does everyone fighting
    ``ch``. Each one stands (a mob goes to its default position) and its position is worked out again."""
    for fch in instance.characters.values():
        if fch.instance_id == ch.instance_id or (fBoth and fch.fighting == ch):
            fch.fighting = None
            fch.position = cast("Npc", fch).default_pos if fch.is_npc() else merc.POS_STANDING  # Npc: is_npc() on the line (see Living.is_npc)
            update_pos(fch)
    return


#
# * Make a corpse out of a character.
def make_corpse(ch: Living, killer: Living | None = None) -> None:
    """The corpse of ``ch``, killed by ``killer`` (None: by itself); a pack
    may make its own (hooks.make_corpse)."""
    hooks.make_corpse(ch, killer or ch)


def stock_make_corpse(ch: Living) -> None:
    """Stock fight.c make_corpse."""
    if ch.is_npc():
        name = ch.short_descr
        corpse = object_creator.create_item(
            instance.item_templates[merc.OBJ_VNUM_CORPSE_NPC], 0
        )
        corpse.timer = game_utils.number_range(3, 6)
        if ch.gold > 0:
            corpse.put(object_creator.create_money(ch.gold, ch.silver))
            ch.gold = 0
            ch.silver = 0
        corpse.cost = 0
    else:
        name = ch.name
        corpse = object_creator.create_item(
            instance.item_templates[merc.OBJ_VNUM_CORPSE_PC], 0
        )
        corpse.timer = game_utils.number_range(25, 40)
        ch.act &= ~PlrFlag.CAN_LOOT
        if not ch.is_clan():
            corpse.owner = ch.name
        else:
            corpse.owner = ""
            if ch.gold > 1 or ch.silver > 1:
                corpse.put(object_creator.create_money(game_utils.c_div(ch.gold, 2), game_utils.c_div(ch.silver, 2)))
                ch.gold -= game_utils.c_div(ch.gold, 2)
                ch.silver -= game_utils.c_div(ch.silver, 2)
        corpse.cost = 0
    corpse.level = ch.level
    corpse.short_descr = corpse.short_descr % name
    corpse.description = corpse.description % name

    for item_id in ch.inventory[:]:
        item = instance.items[item_id]
        # Stock checks wear_loc == WEAR_FLOAT before obj_from_char clears it:
        # a float-capable item that merely sits in inventory, unworn, is not
        # floating. ch.get() unequips (silently, regardless of no_remove,
        # same as stock obj_from_char) and removes it in one step.
        floating = item.equipped_to == "float"
        ch.get(item)
        if item.item_type == merc.ITEM_POTION:
            item.timer = game_utils.number_range(500, 1000)
        if item.item_type == merc.ITEM_SCROLL:
            item.timer = game_utils.number_range(1000, 2500)
        if item.extra_flags & ExtraFlag.ROT_DEATH and not floating:
            item.timer = game_utils.number_range(5, 10)
            item.extra_flags &= ~ExtraFlag.ROT_DEATH
        item.extra_flags &= ~ExtraFlag.VIS_DEATH

        if item.extra_flags & ExtraFlag.INVENTORY:
            item.extract()
        elif floating:
            if item.extra_flags & ExtraFlag.ROT_DEATH:  # get rid of it! */
                if item.inventory:
                    handler_game.act(
                        "$p evaporates,scattering its contents.",
                        ch,
                        item,
                        None,
                        merc.TO_ROOM,
                    )
                    for contents_id in item.inventory[:]:
                        contents = instance.items[contents_id]
                        item.get(contents)
                        ch.in_room.put(contents)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock make_corpse (fight.c 1515) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
                else:
                    handler_game.act("$p evaporates.", ch, item, None, merc.TO_ROOM)
                item.extract()
            else:
                handler_game.act("$p falls to the floor.", ch, item, None, merc.TO_ROOM)
                ch.in_room.put(item)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock make_corpse (fight.c 1526) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
        else:
            corpse.put(item)
    ch.in_room.put(corpse)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock make_corpse (fight.c 1533) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
    hooks.corpse_made(ch, corpse)
    return


#
# Improved Death_cry contributed by Diavolo.
def death_cry(ch: Living) -> None:
    """Stock fight.c death_cry: tell the room of the death of ``ch``. Sometimes (a roll of 0 to 7)
    a part falls as an object (guts, head, heart, arm, leg, brains) if the body has it. A pack may change
    the part (hooks.death_cry_part). The parts of a mob's death are also told to nearby rooms."""
    vnum = 0
    msg = "You hear $n's death cry."
    # Stock: switch (number_bits(4)), 0..15. Values 8..15 match no case and
    # keep the plain death cry; number_range(0, 7) dropped a part every time.
    num = game_utils.number_bits(4)
    if num == 0:
        msg = "$n hits the ground ... DEAD."
    elif num in (1, 2):
        # Stock case 1 is `if (ch->material == 0) { ...; break; }` with no
        # break after it, so it falls through into case 2. material is a
        # char pointer: new_char() leaves it NULL for players, and
        # create_mobile always sets it, so only a player stops at case 1.
        if num == 1 and not ch.is_npc():
            msg = "$n splatters blood on your armor."
        elif ch.parts & PartFlag.GUTS:
            msg = "$n spills $s guts all over the floor."
            vnum = merc.OBJ_VNUM_GUTS
    elif num == 3:
        if ch.parts & PartFlag.HEAD:
            msg = "$n's severed head plops on the ground."
            vnum = merc.OBJ_VNUM_SEVERED_HEAD
    elif num == 4:
        if ch.parts & PartFlag.HEART:
            msg = "$n's heart is torn from $s chest."
            vnum = merc.OBJ_VNUM_TORN_HEART
    elif num == 5:
        if ch.parts & PartFlag.ARMS:
            msg = "$n's arm is sliced from $s dead body."
            vnum = merc.OBJ_VNUM_SLICED_ARM
    elif num == 6:
        if ch.parts & PartFlag.LEGS:
            msg = "$n's leg is sliced from $s dead body."
            vnum = merc.OBJ_VNUM_SLICED_LEG
    elif num == 7:
        if ch.parts & PartFlag.BRAINS:
            msg = "$n's head is shattered, and $s brains splash all over you."
            vnum = merc.OBJ_VNUM_BRAINS
    msg, vnum = hooks.death_cry_part(ch, msg, vnum)
    handler_game.act(msg, ch, None, None, merc.TO_ROOM)
    if vnum != 0:
        name = ch.short_descr if ch.is_npc() else ch.name
        item = object_creator.create_item(instance.item_templates[vnum], 0)
        item.timer = game_utils.number_range(4, 7)

        item.short_descr = item.short_descr % name
        item.description = item.description % name
        if item.item_type == merc.ITEM_FOOD:
            if ch.form & FormFlag.POISON:
                item.value[3] = 1
            elif not ch.form & FormFlag.EDIBLE:
                item.item_type = merc.ITEM_TRASH
        ch.in_room.put(item)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock death_cry (fight.c 1632) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)

    if ch.is_npc():
        msg = "You hear something's death cry."
    else:
        msg = "You hear someone's death cry."

    # Stock only sets ch->in_room to each neighbour for the act() and sets
    # it back; it never calls char_from_room/char_to_room. So, as stock,
    # point the environment and do not Room.get/put: those would spread a
    # carrier's plague into every neighbour and move ch to its room's head.
    was_in_room = ch.in_room
    for pexit in was_in_room.exit:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock death_cry (fight.c 1645) reads the NULL was_in_room's exits
        if pexit and pexit.to_room and pexit.to_room != was_in_room.instance_id:  # ty: ignore[missing-union-attribute] the loop above read was_in_room's exits, so it is a room
            ch.environment = pexit.to_room
            handler_game.act(msg, ch, None, None, merc.TO_ROOM)
    ch.environment = was_in_room.instance_id  # ty: ignore[missing-union-attribute] the loop above read was_in_room's exits, so it is a room
    return


def raw_kill(victim: Living, *, cry: bool = True, killer: Living | None = None) -> None:
    """The victim dies: its corpse, and its body is taken away. ``cry``: the
    room hears its death cry (always, in stock). ``killer``: who killed it
    (None: it died by itself), for the corpse."""
    stop_fighting(victim, True)
    if cry:
        death_cry(victim)
    make_corpse(victim, killer)

    # Stock extract_char takes the victim out of its room itself, after
    # nuke_pets and the objects; for a PC it then moves it to the death room.
    if victim.is_npc():
        instance.npc_templates[cast("Npc", victim).vnum].killed += 1  # Npc: is_npc() above (see Living.is_npc)
        # kill_table[max(0, min(victim.level, MAX_LEVEL-1))].killed += 1
        victim.extract(True)
        return
    victim.extract(False)
    for af in victim.affected[:]:
        if not hooks.kept_at_death(victim, af):
            victim.affect_remove(af)
    # Stock: victim->affected_by = race_table[victim->race].aff - a straight
    # assignment, not an OR. Any affect bit outside the race's base set must
    # be cleared at death, not kept alongside it.
    victim.affected_by = AffectFlag(victim.race.aff)
    victim.armor = [100 for i in range(4)]
    victim.position = merc.POS_RESTING
    victim.hit = max(1, victim.hit)
    victim.mana = max(1, victim.mana)
    victim.move = max(1, victim.move)
    # save_char_obj( victim ) we're stable enough to not need this :) */
    return


def group_gain(ch: Living, victim: Living) -> None:
    """What ``ch``'s group gets for the kill of ``victim``; a pack may say its own (hooks.group_gain)."""
    hooks.group_gain(ch, victim)


def stock_group_gain(ch: Living, victim: Living) -> None:
    """Stock fight.c group_gain."""
    # Monsters don't get kill xp's or alignment changes.
    # P-killing doesn't help either.
    # Dying of mortal wounds or poison doesn't give xp to anyone!
    if victim == ch:
        return
    members = 0
    group_levels = 0
    for gch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock group_gain (fight.c 1711) walks the NULL in_room's people
        gch = instance.characters[gch_id]
        if gch.is_same_group(ch):
            members += 1
            group_levels += game_utils.c_div(gch.level, 2) if gch.is_npc() else gch.level

    if members == 0:
        logger.warning("BUG: Group_gain: members. %s", members)
        members = 1
        group_levels = ch.level

    for gch_id in ch.in_room.people[:]:  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock group_gain (fight.c 1729) walks the NULL in_room's people
        gch = instance.characters[gch_id]
        if not gch.is_same_group(ch) or gch.is_npc():
            continue

        # Taken out, add it back if you want it
        # if gch.level - lch.level >= 5:
        #     gch.send("You are too high for this group.\n")
        #     continue
        # if gch.level - lch.level <= -5:
        #     gch.send("You are too low for this group.\n")
        #     continue

        xp = hooks.exp_for_kill(cast("Pc", gch), victim, group_levels, members)  # Pc: the is_npc() test above skipped a mob (see Living.is_npc)
        gch.send("You receive %d experience points.\n" % xp)
        update.gain_exp(gch, xp)
        # equipment
        # Stock walks ch->carrying (newest first) and skips objects with
        # wear_loc == WEAR_NONE, so the zaps go out in carrying order, not
        # wear-slot order.
        for item_id in ch.inventory[:]:
            item = instance.items.get(item_id)
            if item is None or not item.equipped_to:
                continue
            if (
                (item.extra_flags & ExtraFlag.ANTI_EVIL and ch.is_evil())
                or (item.extra_flags & ExtraFlag.ANTI_GOOD and ch.is_good())
                or (item.extra_flags & ExtraFlag.ANTI_NEUTRAL and ch.is_neutral())
            ):
                handler_game.act("You are zapped by $p.", ch, item, None, merc.TO_CHAR)
                handler_game.act("$n is zapped by $p.", ch, item, None, merc.TO_ROOM)
                # Stock obj_from_char: unequips and removes in one step.
                ch.get(item)
                ch.in_room.put(item)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock group_gain (fight.c 1769) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)


# Compute xp for a kill.
# Also adjust alignment of killer.
# Edit this function to change xp computations.
def xp_compute(gch: Pc, victim: Living, total_levels: int) -> int:
    """Stock fight.c xp_compute: the experience ``gch`` gets for killing ``victim``.
    It is set by the level gap, then changed by both alignments, low or high level, time played
    per level, a random 3/4 to 5/4, and the share of the group (``total_levels``)."""
    level_range = victim.level - gch.level
    # compute the base exp */
    if level_range == -9:
        base_exp = 1
    elif level_range == -8:
        base_exp = 2
    elif level_range == -7:
        base_exp = 5
    elif level_range == -6:
        base_exp = 9
    elif level_range == -5:
        base_exp = 11
    elif level_range == -4:
        base_exp = 22
    elif level_range == -3:
        base_exp = 33
    elif level_range == -2:
        base_exp = 50
    elif level_range == -1:
        base_exp = 66
    elif level_range == 0:
        base_exp = 83
    elif level_range == 1:
        base_exp = 99
    elif level_range == 2:
        base_exp = 121
    elif level_range == 3:
        base_exp = 143
    elif level_range == 4:
        base_exp = 165
    else:
        base_exp = 0

    if level_range > 4:
        base_exp = 160 + 20 * (level_range - 4)
    # do alignment computations */
    align = victim.alignment - gch.alignment
    if victim.act & ActFlag.NOALIGN:
        pass  # no change */
    elif align > 500:  # monster is more good than slayer */
        change = game_utils.c_div(game_utils.c_div((align - 500) * base_exp, 500) * gch.level, total_levels)
        change = max(1, change)
        gch.alignment = max(-1000, gch.alignment - change)
    elif align < -500:  # monster is more evil than slayer */
        change = game_utils.c_div(game_utils.c_div((-1 * align - 500) * base_exp, 500) * gch.level, total_levels)
        change = max(1, change)
        gch.alignment = min(1000, gch.alignment + change)
    else:  # improve this someday */
        # gch.alignment can be negative here. C's `/` truncates toward zero
        # while Python's `//` floors, so c_div keeps this (like every
        # game-state division) bit-for-bit faithful to stock.
        change = game_utils.c_div(
            game_utils.c_div(gch.alignment * base_exp, 500) * gch.level, total_levels
        )
        gch.alignment -= change
    # calculate exp multiplier */
    if victim.act & ActFlag.NOALIGN:
        xp = base_exp
    elif gch.alignment > 500:  # for goodie two shoes */
        if victim.alignment < -750:
            xp = game_utils.c_div(base_exp * 4, 3)
        elif victim.alignment < -500:
            xp = game_utils.c_div(base_exp * 5, 4)
        elif victim.alignment > 750:
            xp = game_utils.c_div(base_exp, 4)
        elif victim.alignment > 500:
            xp = game_utils.c_div(base_exp, 2)
        elif victim.alignment > 250:
            xp = game_utils.c_div(base_exp * 3, 4)
        else:
            xp = base_exp
    elif gch.alignment < -500:  # for baddies */
        if victim.alignment > 750:
            xp = game_utils.c_div(base_exp * 5, 4)
        elif victim.alignment > 500:
            xp = game_utils.c_div(base_exp * 11, 10)
        elif victim.alignment < -750:
            xp = game_utils.c_div(base_exp, 2)
        elif victim.alignment < -500:
            xp = game_utils.c_div(base_exp * 3, 4)
        elif victim.alignment < -250:
            xp = game_utils.c_div(base_exp * 9, 10)
        else:
            xp = base_exp
    elif gch.alignment > 200:  # a little good */
        if victim.alignment < -500:
            xp = game_utils.c_div(base_exp * 6, 5)
        elif victim.alignment > 750:
            xp = game_utils.c_div(base_exp, 2)
        elif victim.alignment > 0:
            xp = game_utils.c_div(base_exp * 3, 4)
        else:
            xp = base_exp
    elif gch.alignment < -200:  # a little bad */
        if victim.alignment > 500:
            xp = game_utils.c_div(base_exp * 6, 5)
        elif victim.alignment < -750:
            xp = game_utils.c_div(base_exp, 2)
        elif victim.alignment < 0:
            xp = game_utils.c_div(base_exp * 3, 4)
        else:
            xp = base_exp
    else:  # neutral */
        if victim.alignment > 500 or victim.alignment < -500:
            xp = game_utils.c_div(base_exp * 4, 3)
        elif 200 > victim.alignment > -200:
            xp = game_utils.c_div(base_exp, 2)
        else:
            xp = base_exp
    # more exp at the low levels */
    if gch.level < 6:
        xp = game_utils.c_div(10 * xp, gch.level + 4)

    # less at high */
    if gch.level > 35:
        xp = game_utils.c_div(15 * xp, gch.level - 25)
    # reduce for playing time */
    # compute quarter-hours per level */
    # Read merc.current_time live through the module: `from rom24.merc
    # import *` above only copied the value at import time, which would
    # stay stale. gch.played is always >= 0, but merc.current_time -
    # gch.logon can in principle still be negative (e.g. a pinned test
    # clock), so this dividend is not provably non-negative; use c_div for
    # C-exact truncation either way.
    time_per_level = game_utils.c_div(
        game_utils.c_div(
            4 * (gch.played + int(merc.current_time - gch.logon)), 3600
        ),
        gch.level,
    )
    time_per_level = max(2, min(time_per_level, 12))
    if gch.level < 15:  # make it a curve */
        time_per_level = max(time_per_level, (15 - gch.level))
    xp = game_utils.c_div(xp * time_per_level, 12)
    # randomize the rewards */
    xp = game_utils.number_range(int(game_utils.c_div(xp * 3, 4)), int(game_utils.c_div(xp * 5, 4)))
    # adjust for grouping */
    xp = game_utils.c_div(xp * gch.level, max(1, total_levels - 1))
    return xp


def dam_message(ch: Living, victim: Living, dam: int, dt: int | str, immune: bool) -> None:
    """Stock fight.c dam_message: tell the fight what a blow did, as words chosen by the size of ``dam``
    ("scratches" up to "does UNSPEAKABLE things to"). ``dt`` names the attack. ``immune``: the blow
    had no effect. Shows the number too if settings.SHOW_DAMAGE_NUMBERS is on."""
    if ch is None or victim is None:
        return

    if settings.SHOW_DAMAGE_NUMBERS:
        damnum = " (%d)" % dam
    else:
        damnum = ""

    if dam == 0:
        msg = {"vs": "miss", "vp": "misses"}
    elif dam <= 4:
        msg = {"vs": "scratch", "vp": "scratches"}
    elif dam <= 8:
        msg = {"vs": "graze", "vp": "grazes"}
    elif dam <= 12:
        msg = {"vs": "hit", "vp": "hits"}
    elif dam <= 16:
        msg = {"vs": "injure", "vp": "injures"}
    elif dam <= 20:
        msg = {"vs": "wound", "vp": "wounds"}
    elif dam <= 24:
        msg = {"vs": "maul", "vp": "mauls"}
    elif dam <= 28:
        msg = {"vs": "decimate", "vp": "decimates"}
    elif dam <= 32:
        msg = {"vs": "devastate", "vp": "devastates"}
    elif dam <= 36:
        msg = {"vs": "maim", "vp": "maims"}
    elif dam <= 40:
        msg = {"vs": "MUTILATE", "vp": "MUTILATES"}
    elif dam <= 44:
        msg = {"vs": "DISEMBOWEL", "vp": "DISEMBOWELS"}
    elif dam <= 48:
        msg = {"vs": "DISMEMBER", "vp": "DISMEMBERS"}
    elif dam <= 52:
        msg = {"vs": "MASSACRE", "vp": "MASSACRES"}
    elif dam <= 56:
        msg = {"vs": "MANGLE", "vp": "MANGLES"}
    elif dam <= 60:
        msg = {"vs": "*** DEMOLISH ***", "vp": "*** DEMOLISHES ***"}
    elif dam <= 75:
        msg = {"vs": "*** DEVASTATE ***", "vp": "*** DEVASTATES ***"}
    elif dam <= 100:
        msg = {"vs": "=== OBLITERATE ===", "vp": "=== OBLITERATES ==="}
    elif dam <= 125:
        msg = {"vs": ">>> ANNIHILATE <<<", "vp": ">>> ANNIHILATES <<<"}
    elif dam <= 150:
        msg = {"vs": "<<< ERADICATE >>>", "vp": "<<< ERADICATES >>>"}
    else:
        msg = {"vs": "do UNSPEAKABLE things to", "vp": "does UNSPEAKABLE things to"}
    vs = msg["vs"]
    vp = msg["vp"]
    punct = "." if dam <= 24 else "!"
    if dt == merc.TYPE_HIT:
        if ch == victim:
            buf1 = "$n %s $melf%c%s" % (vp, punct, damnum)
            buf2 = "You %s yourself%c%s" % (vs, punct, damnum)
        else:
            buf1 = "$n %s $N%c%s" % (vp, punct, damnum)
            buf2 = "You %s $N%c%s" % (vs, punct, damnum)
            buf3 = "$n %s you%c%s" % (vp, punct, damnum)
    else:
        if type(dt) is const.skill_type:
            attack = dt.noun_damage
        elif isinstance(dt, str):
            # A skill/spell name: stock prints skill_table[dt].noun_damage.
            skill = const.skill_table.get(dt)
            attack = skill.noun_damage if skill else dt
        elif merc.TYPE_HIT <= dt < merc.TYPE_HIT + len(const.attack_table):
            attack = const.attack_table[dt - merc.TYPE_HIT].noun
        else:
            logger.warning("BUG: Dam_message: bad dt %d.", dt)  # stock fight.c 2031
            dt = merc.TYPE_HIT
            attack = const.attack_table[0].name
        if immune:
            if ch == victim:
                buf1 = "$n is unaffected by $s own %s." % attack
                buf2 = "Luckily, you are immune to that."
            else:
                buf1 = "$N is unaffected by $n's %s!" % attack
                buf2 = "$N is unaffected by your %s!" % attack
                buf3 = "$n's %s is powerless against you." % attack
        else:
            if ch == victim:
                buf1 = "$n's %s %s $m%c%s" % (attack, vp, punct, damnum)
                buf2 = "Your %s %s you%c%s" % (attack, vp, punct, damnum)
            else:
                buf1 = "$n's %s %s $N%c%s" % (attack, vp, punct, damnum)
                buf2 = "Your %s %s $N%c%s" % (attack, vp, punct, damnum)
                buf3 = "$n's %s %s you%c%s" % (attack, vp, punct, damnum)

    if ch == victim:
        handler_game.act(buf1, ch, None, None, merc.TO_ROOM)
        handler_game.act(buf2, ch, None, None, merc.TO_CHAR)
    else:
        handler_game.act(buf1, ch, None, victim, merc.TO_NOTVICT)
        handler_game.act(buf2, ch, None, victim, merc.TO_CHAR)
        handler_game.act(buf3, ch, None, victim, merc.TO_VICT)  # ty: ignore[possibly-unresolved-reference] each branch above sets buf3 when ch != victim, and this is that case
    return


# * Disarm a creature.
# * Caller must check for successful attack.
def disarm(ch: Living, victim: Living) -> None:
    """Stock fight.c disarm: knock the weapon out of ``victim``'s main hand. A cursed weapon (no remove)
    will not budge. The weapon drops in the room, or goes to the victim's pack if it is no-drop or
    inventory-flagged.
    A mob may pick up what drops."""
    # Stock: `if ((obj = get_eq_char(victim, WEAR_WIELD)) == NULL) return;`
    # - silently.
    item = victim.slots.main_hand
    if not item:
        return

    if item.extra_flags & ExtraFlag.NO_REMOVE:
        handler_game.act("$S weapon won't budge!", ch, None, victim, merc.TO_CHAR)
        handler_game.act(
            "$n tries to disarm you, but your weapon won't budge!",
            ch,
            None,
            victim,
            merc.TO_VICT,
        )
        handler_game.act(
            "$n tries to disarm $N, but fails.", ch, None, victim, merc.TO_NOTVICT
        )
        return
    handler_game.act(
        "$n DISARMS you and sends your weapon flying!", ch, None, victim, merc.TO_VICT
    )
    handler_game.act("You disarm $N!", ch, None, victim, merc.TO_CHAR)
    handler_game.act("$n disarms $N!", ch, None, victim, merc.TO_NOTVICT)
    # Stock obj_from_char: unequip and remove from the victim in one step.
    victim.get(item)
    if item.extra_flags & ExtraFlag.NO_DROP or item.extra_flags & ExtraFlag.INVENTORY:
        victim.put(item)
    else:
        victim.in_room.put(item)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock disarm (fight.c 2113) hands obj_to_room the NULL in_room, which it dereferences (handler.c 1775)
        hooks.brought(ch, item)
        if victim.is_npc() and victim.wait == 0 and victim.can_see_item(item):
            handler_item.get_item(victim, item, None)
    return
