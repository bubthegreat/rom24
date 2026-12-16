"""The timed updates of the game (stock update.c): level gain, regeneration, mobs, weather, characters, objects,
aggression."""

from __future__ import annotations

import logging
import time
from typing import TYPE_CHECKING, cast

from rom24 import (
    boundary,
    const,
    db,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_magic,
    handler_room,
    hooks,
    instance,
    merc,
    music,
    settings,
    special,
    state_checks,
)
from rom24.flags import ActFlag, AffectFlag, ExitFlag, RoomFlag, WearFlag, WizFlag

if TYPE_CHECKING:
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living

logger = logging.getLogger(__name__)


# Advancement stuff.
def advance_level(ch: Pc, hide: bool) -> None:
    """A level gained: a pack may say what it brings (hooks.level_gained)."""
    hooks.level_gained(ch, hide)


def stock_advance_level(ch: Pc, hide: bool) -> None:
    """Stock update.c advance_level: a level is gained. Set the title, roll hit points, mana and moves from the guild
    and stats,
    add practices and a train, and tell the player unless `hide`.
    """
    ch.last_level = game_utils.c_div(ch.played + (int)(merc.current_time - ch.logon), 3600)

    buf = "the %s" % (
        ch.guild.titles[ch.level][  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            1 if ch.sex == merc.SEX_FEMALE else 0
        ]
    )
    game_utils.set_title(ch, buf)

    add_hp = const.con_app[ch.stat(merc.STAT_CON)].hitp + game_utils.number_range(
        ch.guild.hp_min, ch.guild.hp_max  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
    )
    # Stock number_range(2, (2*INT+WIS)/5) and number_range(1, (CON+DEX)/6):
    # for low stats, the computed upper bound can fall below the lower
    # bound, which random.randint raises on; number_range returns the
    # lower bound outright instead.
    add_mana = game_utils.number_range(
        2, game_utils.c_div(2 * ch.stat(merc.STAT_INT) + ch.stat(merc.STAT_WIS), 5)
    )
    if not ch.guild.fMana:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        add_mana = game_utils.c_div(add_mana, 2)
    add_move = game_utils.number_range(
        1, game_utils.c_div(ch.stat(merc.STAT_CON) + ch.stat(merc.STAT_DEX), 6)
    )
    add_prac = const.wis_app[ch.stat(merc.STAT_WIS)].practice

    add_hp = game_utils.c_div(add_hp * 9, 10)
    add_mana = game_utils.c_div(add_mana * 9, 10)
    add_move = game_utils.c_div(add_move * 9, 10)

    add_hp = max(2, add_hp)
    add_mana = max(2, add_mana)
    add_move = max(6, add_move)

    ch.max_hit += add_hp
    ch.max_mana += add_mana
    ch.max_move += add_move
    ch.practice += add_prac
    ch.train += 1

    ch.perm_hit += add_hp
    ch.perm_mana += add_mana
    ch.perm_move += add_move

    if not hide:
        ch.send(
            "You gain %d hit point%s, %d mana, %d move, and %d practice%s.\n"
            % (
                add_hp,
                "" if add_hp == 1 else "s",
                add_mana,
                add_move,
                add_prac,
                "" if add_prac == 1 else "s",
            )
        )


def gain_exp(ch: Living, gain: int) -> None:
    """Stock update.c gain_exp: add experience (it cannot fall below hooks.lowest_exp) and raise the levels it pays
    for, up to hero.
    NPCs and heroes get nothing. Each level is logged, announced on wiznet and saved.
    """
    if ch.is_npc() or ch.level >= merc.LEVEL_HERO:
        return

    ch.exp = max(hooks.lowest_exp(cast("Pc", ch)), ch.exp + gain)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    while ch.level < merc.LEVEL_HERO and ch.exp >= hooks.exp_for_level(cast("Pc", ch), ch.level + 1):
        ch.send("You raise a level!!  ")
        ch.level += 1
        # Stock update.c 132: log_string, which the port's log is.
        logger.info("%s gained level %d", ch.name, ch.level)
        handler_game.wiznet(
            "$N has attained level %d!" % ch.level, ch, None, WizFlag.LEVELS, 0, 0
        )
        advance_level(cast("Pc", ch), False)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        # Stock update.c 136: save_char_obj never skips a save.
        cast("Pc", ch).save(force=True)  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)


# * Regeneration stuff.
def hit_gain(ch: Living) -> int:
    """Stock update.c hit_gain: the hit points a character regains in one tick, from position, hunger, thirst,
    fast healing, affects and the room's heal rate. 0 when the character is in no room.
    """
    if not ch.in_room:
        return 0

    if ch.is_npc():
        gain = 5 + ch.level
        if ch.is_affected(AffectFlag.REGENERATION):
            gain *= 2

        if ch.position == merc.POS_SLEEPING:
            gain = game_utils.c_div(3 * gain, 2)
        elif ch.position == merc.POS_RESTING:
            pass
        elif ch.position == merc.POS_FIGHTING:
            gain = game_utils.c_div(gain, 3)
        else:
            gain = game_utils.c_div(gain, 2)
    else:
        gain = max(3, ch.stat(merc.STAT_CON) - 3 + game_utils.c_div(ch.level, 2))
        gain += ch.guild.hp_max - 10  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
        number = game_utils.number_percent()
        if number < ch.get_skill("fast healing"):
            gain += game_utils.c_div(number * gain, 100)
            if ch.hit < ch.max_hit:
                if ch.is_pc:
                    cast("Pc", ch).check_improve("fast healing", True, 8)  # Pc: is_pc above (see Living.is_npc)

        if ch.position == merc.POS_SLEEPING:
            pass
        elif ch.position == merc.POS_RESTING:
            gain = game_utils.c_div(gain, 2)
        elif ch.position == merc.POS_FIGHTING:
            gain = game_utils.c_div(gain, 6)
        else:
            gain = game_utils.c_div(gain, 4)

        if not cast("Pc", ch).condition[merc.COND_HUNGER]:  # Pc: the else of is_npc() (see Living.is_npc)
            gain = game_utils.c_div(gain, 2)

        if not cast("Pc", ch).condition[merc.COND_THIRST]:  # Pc: the else of is_npc() (see Living.is_npc)
            gain = game_utils.c_div(gain, 2)

    gain = game_utils.c_div(gain * ch.in_room.heal_rate, 100)

    furniture = instance.items.get(ch.on) if ch.on else None
    if furniture and furniture.item_type == merc.ITEM_FURNITURE:
        gain = game_utils.c_div(gain * cast("int", furniture.value[3]), 100)  # furniture's value[3] is its heal bonus, a number

    if ch.is_affected(AffectFlag.POISON):
        gain = game_utils.c_div(gain, 4)

    if ch.is_affected(AffectFlag.PLAGUE):
        gain = game_utils.c_div(gain, 8)

    if ch.is_affected(AffectFlag.HASTE) or ch.is_affected(AffectFlag.SLOW):
        gain = game_utils.c_div(gain, 2)

    return int(min(gain, ch.max_hit - ch.hit))


def mana_gain(ch: Living) -> int:
    """Stock update.c mana_gain: the mana a character regains in one tick, from position, meditation, hunger, thirst,
    affects and the room's mana rate. 0 when the character is in no room.
    """
    if ch.in_room is None:
        return 0

    if ch.is_npc():
        gain = 5 + ch.level
        if ch.position == merc.POS_SLEEPING:
            gain = game_utils.c_div(3 * gain, 2)
        elif ch.position == merc.POS_RESTING:
            pass
        elif ch.position == merc.POS_FIGHTING:
            gain = game_utils.c_div(gain, 3)
        else:
            gain = game_utils.c_div(gain, 2)
    else:
        gain = game_utils.c_div(ch.stat(merc.STAT_WIS) + ch.stat(merc.STAT_INT) + ch.level, 2)
        number = game_utils.number_percent()
        if number < ch.get_skill("meditation"):
            gain += game_utils.c_div(number * gain, 100)
            if ch.mana < ch.max_mana:
                if ch.is_pc:
                    cast("Pc", ch).check_improve("meditation", True, 8)  # Pc: is_pc above (see Living.is_npc)

        if not ch.guild.fMana:  # ty: ignore[missing-union-attribute] only a Pc gets here, and a Pc has a guild once creation chose one (nanny CON_GET_NEW_CLASS; a pfile with none loads as a mage); None raises AttributeError, as before
            gain = game_utils.c_div(gain, 2)
        if ch.position == merc.POS_SLEEPING:
            pass
        elif ch.position == merc.POS_RESTING:
            gain = game_utils.c_div(gain, 2)
        elif ch.position == merc.POS_FIGHTING:
            gain = game_utils.c_div(gain, 6)
        else:
            gain = game_utils.c_div(gain, 4)

        if not cast("Pc", ch).condition[merc.COND_HUNGER]:  # Pc: the else of is_npc() (see Living.is_npc)
            gain = game_utils.c_div(gain, 2)

        if not cast("Pc", ch).condition[merc.COND_THIRST]:  # Pc: the else of is_npc() (see Living.is_npc)
            gain = game_utils.c_div(gain, 2)

    gain = game_utils.c_div(gain * ch.in_room.mana_rate, 100)

    furniture = instance.items.get(ch.on) if ch.on else None
    if furniture and furniture.item_type == merc.ITEM_FURNITURE:
        gain = game_utils.c_div(gain * cast("int", furniture.value[4]), 100)  # furniture's value[4] is its mana bonus, a number

    if ch.is_affected(AffectFlag.POISON):
        gain = game_utils.c_div(gain, 4)

    if ch.is_affected(AffectFlag.PLAGUE):
        gain = game_utils.c_div(gain, 8)

    if ch.is_affected(AffectFlag.HASTE) or ch.is_affected(AffectFlag.SLOW):
        gain = game_utils.c_div(gain, 2)

    return int(min(gain, ch.max_mana - ch.mana))


def move_gain(ch: Living) -> int:
    """Stock update.c move_gain: the moves a character regains in one tick, from position, dexterity, hunger, thirst,
    affects and the room's heal rate. 0 when the character is in no room.
    """
    if not ch.in_room:
        return 0

    if ch.is_npc():
        gain = ch.level
    else:
        gain = max(15, ch.level)

        if ch.position == merc.POS_SLEEPING:
            gain += ch.stat(merc.STAT_DEX)
        elif ch.position == merc.POS_RESTING:
            gain += game_utils.c_div(ch.stat(merc.STAT_DEX), 2)

        if not cast("Pc", ch).condition[merc.COND_HUNGER]:  # Pc: the else of is_npc() (see Living.is_npc)
            gain = game_utils.c_div(gain, 2)

        if not cast("Pc", ch).condition[merc.COND_THIRST]:  # Pc: the else of is_npc() (see Living.is_npc)
            gain = game_utils.c_div(gain, 2)

    gain = game_utils.c_div(gain * ch.in_room.heal_rate, 100)

    furniture = instance.items.get(ch.on) if ch.on else None
    if furniture and furniture.item_type == merc.ITEM_FURNITURE:
        gain = game_utils.c_div(gain * cast("int", furniture.value[3]), 100)  # furniture's value[3] is its heal bonus, a number

    if ch.is_affected(AffectFlag.POISON):
        gain = game_utils.c_div(gain, 4)

    if ch.is_affected(AffectFlag.PLAGUE):
        gain = game_utils.c_div(gain, 8)

    if ch.is_affected(AffectFlag.HASTE) or ch.is_affected(AffectFlag.SLOW):
        gain = game_utils.c_div(gain, 2)

    return int(min(gain, ch.max_move - ch.move))


def gain_condition(ch: Living, iCond: int, value: int) -> None:
    """Stock update.c gain_condition: change a player's drunk, full, thirst or hunger by `value`, between 0 and 48.
    Tells the player when it hits 0. A condition of -1, an NPC and an immortal are left alone.
    """
    if value == 0 or ch.is_npc() or ch.level >= merc.LEVEL_IMMORTAL:
        return

    condition = cast("Pc", ch).condition[iCond]  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    if condition == -1:
        return

    cast("Pc", ch).condition[iCond] = max(0, min(condition + value, 48))  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
    if cast("Pc", ch).condition[iCond] == 0:  # Pc: the is_npc() test above returned for a mob (see Living.is_npc)
        if iCond == merc.COND_HUNGER:
            ch.send("You are hungry.\n")
        elif iCond == merc.COND_THIRST:
            ch.send("You are thirsty.\n")
        elif iCond == merc.COND_DRUNK:
            if condition != 0:
                ch.send("You are sober.\n")


# * Mob autonomous action.
# * This function takes 25% to 35% of ALL Merc cpu time.
# * -- Furey
def npc_update() -> None:
    """Stock's, or a pack's (hooks.update_mobiles)."""
    hooks.update_mobiles()


def stock_npc_update() -> None:
    """Stock update.c mobile_update: each tick every mob that is not charmed fires its random progs,
    then (in an area with players) runs its special function, and may gain shop gold, scavenge, and wander through
    an exit.
    """
    from rom24 import prog_triggers

    # Examine all mobs. */
    # Stock update.c 382: char_list, newest first (instance.characters
    # reversed).
    for npc in reversed(list(instance.characters.values())):
        with boundary.guard("npc_update", entity=npc, trips=False):
            if not npc.is_npc() or npc.in_room is None or npc.is_affected(AffectFlag.CHARM):
                continue

            # Random-tick progs fire each update for any mob that registered one.
            prog_triggers.fire_random(cast("Npc", npc))  # Npc: the is_npc() test above skipped a player (see Living.is_npc)

            # Mobs in areas with no players stay idle (ROM: area->empty).
            if npc.in_area.empty and not npc.act & ActFlag.UPDATE_ALWAYS:  # ty: ignore[missing-union-attribute] a character in a room is in an area (each room's holder is its area); a None raises AttributeError, as before
                continue

            # Examine call for special procedure */
            if hooks.special_may_run(cast("Npc", npc)) and special.run(cast("Npc", npc)):  # Npc: the is_npc() test above skipped a player (see Living.is_npc)
                continue

            # Npc: the is_npc() test above skipped a player (see Living.is_npc).
            if cast("Npc", npc).pShop:  # give him some gold */
                if (npc.gold * 100 + npc.silver) < cast("Npc", npc).wealth:  # Npc: the is_npc() test above skipped a player (see Living.is_npc)
                    npc.gold += game_utils.c_div(cast("Npc", npc).wealth * game_utils.number_range(1, 20), 5000000)  # Npc: the is_npc() test above skipped a player (see Living.is_npc)
                    npc.silver += game_utils.c_div(cast("Npc", npc).wealth * game_utils.number_range(1, 20), 50000)  # Npc: the is_npc() test above skipped a player (see Living.is_npc)

            # That's all for sleeping / busy monster, and empty zones */
            if npc.position != merc.POS_STANDING:
                continue

            # A pack's pulse prog of the mob (api.on_pulse(mob=)), while a
            # player is in its area or it always updates. Stock has none.
            if npc.in_area.player_chars or npc.act & ActFlag.UPDATE_ALWAYS:  # ty: ignore[missing-union-attribute] a character in a room is in an area, as above
                prog_triggers.fire_mob_pulse(cast("Npc", npc))  # Npc: the is_npc() test above skipped a player (see Living.is_npc)

            # Scavenge */
            # Stock update.c 412-414: `ch->in_room->contents != NULL`, so an
            # empty floor draws no number_bits(6).
            if (
                npc.act & ActFlag.SCAVENGER
                and npc.in_room.items
                and game_utils.number_bits(6) == 0
            ):
                top = 1
                item_best = None
                for item_id in npc.in_room.items:
                    item = instance.items[item_id]
                    if (
                        item.wear_flags & WearFlag.TAKE
                        and npc.can_loot(item)
                        and item.cost > top
                        and item.cost > 0
                    ):
                        item_best = item
                        top = item.cost

                if item_best:
                    npc.in_room.get(item_best)
                    npc.put(item_best)
                    handler_game.act("$n gets $p.", npc, item_best, None, merc.TO_ROOM)

            # Wander */
            if (
                not npc.act & ActFlag.SENTINEL
                and game_utils.number_bits(3) == 0
                and (door := game_utils.number_bits(5)) <= 5
                and (pexit := npc.in_room.exit[door])
                and pexit.to_room
                and not pexit.exit_info & ExitFlag.CLOSED
                and not instance.rooms[pexit.to_room].room_flags & RoomFlag.NO_MOB
                and (
                    not npc.act & ActFlag.STAY_AREA
                    or instance.rooms[pexit.to_room].area == npc.in_room.area
                )
                and (
                    not npc.act & ActFlag.OUTDOORS
                    or not instance.rooms[pexit.to_room].room_flags & RoomFlag.INDOORS
                )
                and (
                    not npc.act & ActFlag.INDOORS
                    or instance.rooms[pexit.to_room].room_flags & RoomFlag.INDOORS
                )
            ):
                handler_ch.move_char(npc, door, False)


#
# * Update the weather.
def weather_update() -> None:
    """Stock's, or a pack's (hooks.update_weather)."""
    hooks.update_weather()


def stock_weather_update() -> None:
    """Stock update.c weather_update: advance the hour, day, month and year, tell everyone the sunrise or sunset,
    and move the air pressure and the sky.
    """
    buf = ""
    handler_game.time_info.hour += 1
    if handler_game.time_info.hour == 5:
        handler_game.weather_info.sunlight = merc.SUN_LIGHT
        buf = "The day has begun.\n"
    elif handler_game.time_info.hour == 6:
        handler_game.weather_info.sunlight = merc.SUN_RISE
        buf = "The sun rises in the east.\n"
    elif handler_game.time_info.hour == 19:
        handler_game.weather_info.sunlight = merc.SUN_SET
        buf = "The sun slowly disappears in the west.\n"
    elif handler_game.time_info.hour == 20:
        handler_game.weather_info.sunlight = merc.SUN_DARK
        buf = "The night has begun.\n"
    elif handler_game.time_info.hour == 24:
        handler_game.time_info.hour = 0
        handler_game.time_info.day += 1

    if handler_game.time_info.day >= 35:
        handler_game.time_info.day = 0
        handler_game.time_info.month += 1
    if handler_game.time_info.month >= 17:
        handler_game.time_info.month = 0
        handler_game.time_info.year += 1

        #
        # * Weather change.
    if 9 <= handler_game.time_info.month <= 16:
        diff = -2 if handler_game.weather_info.mmhg > 985 else 2
    else:
        diff = -2 if handler_game.weather_info.mmhg > 1015 else 2

    handler_game.weather_info.change += (
        diff * game_utils.dice(1, 4) + game_utils.dice(2, 6) - game_utils.dice(2, 6)
    )
    handler_game.weather_info.change = max(handler_game.weather_info.change, -12)
    handler_game.weather_info.change = min(handler_game.weather_info.change, 12)

    handler_game.weather_info.mmhg += handler_game.weather_info.change
    handler_game.weather_info.mmhg = max(handler_game.weather_info.mmhg, 960)
    handler_game.weather_info.mmhg = min(handler_game.weather_info.mmhg, 1040)

    if handler_game.weather_info.sky == merc.SKY_CLOUDLESS:
        if handler_game.weather_info.mmhg < 990 or (
            handler_game.weather_info.mmhg < 1010 and game_utils.number_bits(2) == 0
        ):
            buf += "The sky is getting cloudy.\n"
            handler_game.weather_info.sky = merc.SKY_CLOUDY
    elif handler_game.weather_info.sky == merc.SKY_CLOUDY:
        if handler_game.weather_info.mmhg < 970 or (
            handler_game.weather_info.mmhg < 990 and game_utils.number_bits(2) == 0
        ):
            buf += "It starts to rain.\n"
            handler_game.weather_info.sky = merc.SKY_RAINING
        if handler_game.weather_info.mmhg > 1030 and game_utils.number_bits(2) == 0:
            buf += "The clouds disappear.\n"
            handler_game.weather_info.sky = merc.SKY_CLOUDLESS
    elif handler_game.weather_info.sky == merc.SKY_RAINING:
        if handler_game.weather_info.mmhg < 970 and game_utils.number_bits(2) == 0:
            buf += "Lightning flashes in the sky.\n"
            handler_game.weather_info.sky = merc.SKY_LIGHTNING
        if handler_game.weather_info.mmhg > 1030 or (
            handler_game.weather_info.mmhg > 1010 and game_utils.number_bits(2) == 0
        ):
            buf += "The rain stopped.\n"
            handler_game.weather_info.sky = merc.SKY_CLOUDY
    elif handler_game.weather_info.sky == merc.SKY_LIGHTNING:
        if handler_game.weather_info.mmhg > 1010 or (
            handler_game.weather_info.mmhg > 990 and game_utils.number_bits(2) == 0
        ):
            buf += "The lightning has stopped.\n"
            handler_game.weather_info.sky = merc.SKY_RAINING
    else:
        # Stock update.c 534: bug(), which goes to the log.
        logger.error("BUG: Weather_update: bad sky %d.", handler_game.weather_info.sky)
        handler_game.weather_info.sky = merc.SKY_CLOUDLESS

    if buf:
        from rom24 import nanny

        # Stock update.c 590-596: every playing descriptor's d->character,
        # so a switched immortal hears it through the mob it is in.
        # A playing descriptor's character is a Living: nanny's CharDummy
        # lasts only until the password.
        for d in list(merc.descriptor_list):
            char = d.character
            if (
                d.is_connected(nanny.con_playing)
                and char is not None
                and state_checks.IS_OUTSIDE(cast("Living", char))
                and state_checks.IS_AWAKE(cast("Living", char))
            ):
                char.send(buf)
    return


save_number = 0


def _tells_wear_off(affected: list[AFFECT_DATA], i: int) -> bool:
    """Stock update.c 720-722 (char_update) and 876-878 (obj_update): the
    wear-off message for affected[i] goes out when `paf_next == NULL ||
    paf_next->type != paf->type || paf_next->duration > 0`. paf_next is
    the next affect in the list, read before this one is removed."""
    paf = affected[i]
    paf_next = affected[i + 1] if i + 1 < len(affected) else None
    return paf_next is None or paf_next.type != paf.type or paf_next.duration > 0


#
# * Update all chars, including mobs.
def char_update() -> None:
    """Stock's, or a pack's (hooks.update_characters)."""
    hooks.update_characters()


def stock_char_update() -> None:
    """Stock update.c char_update: the per tick work for every character: regenerate, tick down affects and lights,
    count the idle timer (the void, quit), plague and poison damage, and hunger and thirst.
    """
    # update save counter */
    global save_number
    save_number += 1

    if save_number > 29:
        save_number = 0
    # Stock update.c char_update: `if (ch->timer > 30) ch_quit = ch;` inside
    # the main for-loop over char_list, with no break. char_list is
    # newest-first (instance.characters reversed), so the last overwrite
    # wins: the final ch_quit is the OLDEST-login character among the
    # matches. Only it is quit, once, in the closing walk.
    ch_quit = None
    id_list = list(reversed(instance.characters.keys()))
    for character_id in id_list:
        ch = instance.characters.get(character_id)
        if ch is None:  # extracted earlier this tick (e.g. a dead owner's pet)
            continue
        with boundary.guard("char_update", entity=ch, trips=False):
            if ch.timer > 30:
                ch_quit = ch

            # Stock update.c 631-657: the trip home and the hit, mana and
            # move gains all sit inside `if (ch->position >= POS_STUNNED)`.
            if ch.position >= merc.POS_STUNNED:
                # check to see if we need to go home */
                if (
                    ch.is_npc()
                    and ch.zone
                    and ch.zone != ch.in_room.area  # ty: ignore[missing-union-attribute] a character on the char list is in a room; a None raises AttributeError, as before
                    and not ch.desc
                    and not ch.fighting
                    and not ch.is_affected(AffectFlag.CHARM)
                    and game_utils.number_percent() < 5
                ):
                    handler_game.act("$n wanders on home.", ch, None, None, merc.TO_ROOM)
                    ch.extract(True)
                    continue

                if ch.hit < ch.max_hit:
                    ch.hit += hit_gain(ch)
                else:
                    ch.hit = ch.max_hit

                if ch.mana < ch.max_mana:
                    ch.mana += mana_gain(ch)
                else:
                    ch.mana = ch.max_mana

                if ch.move < ch.max_move:
                    ch.move += move_gain(ch)
                else:
                    ch.move = ch.max_move

            if ch.position == merc.POS_STUNNED:
                fight.update_pos(ch)

            if not ch.is_npc() and ch.level < merc.LEVEL_IMMORTAL:
                item = ch.get_eq("light")
                # The item-type test: a light's value[2] is its hours, a number.
                if item and item.item_type == merc.ITEM_LIGHT and cast("int", item.value[2]) > 0:
                    item.value[2] -= 1  # ty: ignore[unsupported-operator] a light's value[2] is its hours, a number; a name raises TypeError, as before (a cast cannot be the target of -=)
                    if item.value[2] == 0 and ch.in_room is not None:
                        ch.in_room.available_light -= 1
                        handler_game.act("$p goes out.", ch, item, None, merc.TO_ROOM)
                        handler_game.act(
                            "$p flickers and goes out.", ch, item, None, merc.TO_CHAR
                        )
                        item.extract()
                    elif cast("int", item.value[2]) <= 5 and ch.in_room:
                        handler_game.act("$p flickers.", ch, item, None, merc.TO_CHAR)

                if ch.is_immortal():
                    ch.timer = 0
                ch.timer += 1
                if ch.timer >= 12:
                    if not ch.was_in_room and ch.in_room:
                        ch.was_in_room = ch.in_room
                        if ch.fighting:
                            fight.stop_fighting(ch, True)
                        handler_game.act(
                            "$n disappears into the void.", ch, None, None, merc.TO_ROOM
                        )
                        ch.send("You disappear into the void.\n")
                        # Stock update.c 694-695: save_char_obj never skips.
                        if ch.level > 1:
                            cast("Pc", ch).save(force=True)  # Pc: the is_npc() test above (see Living.is_npc)
                        limbo_id = instance.instances_by_room[merc.ROOM_VNUM_LIMBO][0]
                        limbo = instance.rooms[limbo_id]
                        ch.in_room.get(ch)
                        limbo.put(ch)

                gain_condition(ch, merc.COND_DRUNK, -1)
                gain_condition(ch, merc.COND_FULL, -4 if ch.size > merc.SIZE_MEDIUM else -2)
                gain_condition(ch, merc.COND_THIRST, -1)
                gain_condition(
                    ch, merc.COND_HUNGER, -2 if ch.size > merc.SIZE_MEDIUM else -1
                )

            affected = ch.affected[:]
            for i, paf in enumerate(affected):
                if paf.duration > 0:
                    paf.duration -= 1
                    if game_utils.number_range(0, 4) == 0 and paf.level > 0:
                        paf.level -= 1  # spell strength fades with time */
                elif paf.duration < 0:
                    pass
                else:
                    if (
                        _tells_wear_off(affected, i)
                        and (spell := const.skill_table.get(cast("str", paf.type)))  # none when its pack is off
                        and spell.msg_off
                    ):
                        ch.send(spell.msg_off + "\n")

                    ch.affect_remove(paf)
                    #
                    # * Careful with the damages here,
                    # *   MUST NOT refer to ch after damage taken,
                    # *   as it may be lethal damage (on NPC).
                    # */

            if state_checks.is_affected(ch, "plague") and ch:
                if ch.in_room is None or ch.race.shrugs_off(ch, "plague", tick=True):
                    continue

                handler_game.act(
                    "$n writhes in agony as plague sores erupt from $s skin.",
                    ch,
                    None,
                    None,
                    merc.TO_ROOM,
                )
                ch.send("You writhe in agony from the plague.\n")
                af = next((a for a in ch.affected if a.type == "plague"), None)
                if not af:
                    ch.affected_by &= ~AffectFlag.PLAGUE
                    continue
                if af.level == 1:
                    continue
                plague = handler_game.AFFECT_DATA()
                plague.where = merc.TO_AFFECTS
                plague.type = "plague"
                plague.level = af.level - 1
                plague.duration = game_utils.number_range(1, 2 * plague.level)
                plague.location = merc.APPLY_STR
                plague.modifier = -5
                plague.bitvector = AffectFlag.PLAGUE

                for vch_id in ch.in_room.people[:]:
                    vch = instance.characters[vch_id]
                    if (
                        not handler_magic.saves_spell(
                            plague.level - 2, vch, merc.DAM_DISEASE
                        )
                        and not vch.is_immortal()
                        and not vch.is_affected(AffectFlag.PLAGUE)
                        # Stock: number_bits(4) == 0 (1/16), not randint(0, 4) == 0 (1/5).
                        and game_utils.number_bits(4) == 0
                    ):
                        vch.send("You feel hot and feverish.\n")
                        handler_game.act(
                            "$n shivers and looks very ill.", vch, None, None, merc.TO_ROOM
                        )
                        vch.affect_join(plague)
                dam = min(ch.level, game_utils.c_div(af.level, 5) + 1)
                ch.mana -= dam
                ch.move -= dam
                fight.damage(ch, ch, dam, "plague", merc.DAM_DISEASE, False)
            elif (
                ch.is_affected(AffectFlag.POISON) and ch and not ch.is_affected(AffectFlag.SLOW)
            ):
                poison = state_checks.affect_find(ch.affected, "poison")
                if poison and not ch.race.shrugs_off(ch, "poison", tick=True):
                    handler_game.act(
                        "$n shivers and suffers.", ch, None, None, merc.TO_ROOM
                    )
                    ch.send("You shiver and suffer.\n")
                    fight.damage(
                        ch, ch, game_utils.c_div(poison.level, 10) + 1, "poison", merc.DAM_POISON, False
                    )
            elif ch.position == merc.POS_INCAP and game_utils.number_range(0, 1) == 0:
                fight.damage(ch, ch, 1, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)
            elif ch.position == merc.POS_MORTAL:
                fight.damage(ch, ch, 1, merc.TYPE_UNDEFINED, merc.DAM_NONE, False)

    #
    # * Autosave and autoquit.
    # * Check that these chars still exist.
    # */
    # Stock update.c 824-836: a second newest-first walk. Each character
    # saves on its descriptor's turn (`ch->desc->descriptor % 30 ==
    # save_number`; the port's descriptor number is its socket's fileno),
    # and ch_quit quits. save_char_obj returns at once for an NPC (save.c
    # 111-112) and never skips a save.
    for character_id in list(reversed(instance.characters.keys())):
        ch = instance.characters.get(character_id)
        if ch is None:
            continue
        with boundary.guard("autosave", entity=ch, trips=False):
            if not ch.is_npc() and ch.desc and ch.desc.fileno % 30 == save_number:
                cast("Pc", ch).save(force=True)  # Pc: not is_npc() above (see Living.is_npc)
        if ch is ch_quit:
            with boundary.guard("autoquit", entity=ch, trips=False):
                ch.do_quit("")

    #
    # Update all items.
    # This function is performance sensitive.


def item_update() -> None:
    """Stock's, or a pack's (hooks.update_objects)."""
    hooks.update_objects()


def stock_item_update() -> None:
    """Stock update.c obj_update: the per tick work for every object: tick down its affects,
    and when its timer ends, say it rots away and extract it (a floating container spills its contents).
    """
    # Stock update.c 855-860: object_list, newest first (instance.items
    # reversed). extract_obj takes an object's contents out of object_list
    # with it, so the walk never reaches them: skip anything extracted
    # earlier in this walk.
    for item in reversed(list(instance.items.values())):
        if item.instance_id not in instance.items:
            continue
        # go through affects and decrement */
        if item:
            affected = item.affected[:]
            for i, paf in enumerate(affected):
                if paf.duration > 0:
                    paf.duration -= 1
                    if game_utils.number_range(0, 4) == 0 and paf.level > 0:
                        paf.level -= 1  # spell strength fades with time */
                elif paf.duration < 0:
                    pass
                else:
                    has_type = isinstance(paf.type, str) and paf.type in const.skill_table
                    if (
                        not item.in_item
                        and _tells_wear_off(affected, i)
                        and has_type
                        and const.skill_table[paf.type].msg_obj
                    ):
                        # Stock update.c 880-892: to obj->carried_by, or to
                        # the room when obj->in_room is set. A carried
                        # object has no in_room in stock; the port's
                        # item.in_room walks up to the carrier's room.
                        if item.in_living:
                            handler_game.act(
                                const.skill_table[paf.type].msg_obj,
                                item.in_living,
                                item,
                                None,
                                merc.TO_CHAR,
                            )

                        elif item.in_room is not None and item.in_room.people[:]:
                            rch = instance.characters[item.in_room.people[0]]
                            handler_game.act(
                                const.skill_table[paf.type].msg_obj,
                                rch,
                                item,
                                None,
                                merc.TO_ALL,
                            )
                    item.affect_remove(paf)

            if item.timer <= 0:
                continue
            item.timer -= 1
            if item.timer > 0:
                continue
            hooks.item_expired(item)
            if item.instance_id not in instance.items:
                continue  # the listener took it away

            if item.item_type == merc.ITEM_FOUNTAIN:
                message = "$p dries up."
            elif item.item_type == merc.ITEM_CORPSE_NPC:
                message = "$p decays into dust."
            elif item.item_type == merc.ITEM_CORPSE_PC:
                message = "$p decays into dust."
            elif item.item_type == merc.ITEM_FOOD:
                message = "$p decomposes."
            elif item.item_type == merc.ITEM_POTION:
                message = "$p has evaporated from disuse."
            elif item.item_type == merc.ITEM_PORTAL:
                message = "$p fades out of existence."
            elif item.item_type == merc.ITEM_CONTAINER:
                if item.wear_flags & WearFlag.FLOAT:
                    if item.inventory:
                        message = "$p flickers and vanishes, spilling its contents on the floor."
                    else:
                        message = "$p flickers and vanishes."
                else:
                    message = "$p crumbles into dust."
            else:
                message = "$p crumbles into dust."

            if item.in_item:
                # Nested inside another object: stock's obj_to_obj clears
                # carried_by and in_room, so neither branch below applies
                # and the object decays/extracts with nobody told.
                pass
            elif item.in_living:
                if state_checks.IS_NPC(item.in_living) and cast("Npc", item.in_living).pShop:  # Npc: IS_NPC on the line (see Living.is_npc)
                    item.in_living.silver += game_utils.c_div(item.cost, 5)
                else:
                    handler_game.act(
                        message,
                        item.in_living,
                        item,
                        None,
                        merc.TO_CHAR,
                    )
                    if item.equipped_to == "float":
                        handler_game.act(
                            message,
                            item.in_living,
                            item,
                            None,
                            merc.TO_ROOM,
                        )
            elif item.in_room and item.in_room.people[:]:
                # item.in_item is always None here (we only reach this
                # branch when it isn't set above), so this mirrors stock's
                # own dead code (update.c:943-944): obj->in_obj is NULL
                # whenever obj->in_room is set, making the pit check
                # unreachable there too. Kept as-is to match stock.
                if not (
                    item.in_item
                    and item.in_item.vnum == merc.OBJ_VNUM_PIT
                    and not item.in_item.wear_flags & WearFlag.TAKE
                ):
                    rch = instance.characters[item.in_room.people[0]]
                    handler_game.act(message, rch, item, None, merc.TO_ROOM)
                    handler_game.act(message, rch, item, None, merc.TO_CHAR)

            if (
                item.item_type == merc.ITEM_CORPSE_PC or item.equipped_to == "float"
            ) and item.inventory:
                # save the contents */
                for t_item_id in item.inventory[:]:
                    t_item = instance.items[t_item_id]
                    item.get(t_item)

                    if item.in_item:  # in another object */
                        item.in_item.put(t_item)
                    elif item.in_living:  # carried */
                        if item.equipped_to == "float":
                            if item.in_living.in_room is None:
                                t_item.extract()
                            else:
                                item.in_living.in_room.put(t_item)
                        else:
                            item.in_living.put(t_item)
                    elif not item.in_room:  # destroy it */
                        t_item.extract()
                    else:  # to a room */
                        item.in_room.put(t_item)
            item.extract()
    return


#
# * Aggress.
# *
# * for each mortal PC
# *     for each mob in room
# *         aggress on some random PC
# *
# * This function takes 25% to 35% of ALL Merc cpu time.
# * Unfortunately, checking on each PC move is too tricky,
# *   because we don't the mob to just attack the first PC
# *   who leads the party into the room.
# *
# * -- Furey
# */
def aggr_update() -> None:
    """Stock's, or a pack's (hooks.update_aggression)."""
    hooks.update_aggression()


def stock_aggr_update() -> None:
    """Stock update.c aggr_update: each aggressive mob in a room with a player may attack a random player there
    that it can see (half the time, not an immortal, not a calm or wimpy mob).
    """
    # A kill below can extract characters (a dead owner's pet), so walk a copy.
    # Stock update.c 1013: char_list, newest first (instance.characters
    # reversed).
    for wch in reversed(list(instance.characters.values())):
        with boundary.guard("aggr_update", entity=wch, trips=False):
            if (
                wch.is_npc()
                or wch.level >= merc.LEVEL_IMMORTAL
                or wch.in_room is None
                or wch.in_area.empty  # ty: ignore[missing-union-attribute] a character in a room is in an area (each room's holder is its area); a None raises AttributeError, as before
            ):
                continue

            for ch_id in wch.in_room.people[:]:
                ch = instance.characters.get(ch_id)
                if (
                    ch is None  # extracted by an earlier kill in this loop
                    or not ch.is_npc()
                    or not ch.act & ActFlag.AGGRESSIVE
                    or ch.in_room.room_flags & RoomFlag.SAFE  # ty: ignore[missing-union-attribute] a character on the char list is in a room; a None raises AttributeError, as before
                    or ch.is_affected(AffectFlag.CALM)
                    or ch.fighting is not None
                    or ch.is_affected(AffectFlag.CHARM)
                    or not ch.is_awake()
                    or (ch.act & ActFlag.WIMPY and wch.is_awake())
                    or not ch.can_see(wch)
                    or game_utils.number_bits(1) == 0  # update.c 1037
                ):
                    continue

                #
                # * Ok we have a 'wch' player character and a 'ch' npc aggressor.
                # * Now make the aggressor fight a RANDOM pc victim in the room,
                # *   giving each 'vch' an equal chance of selection.
                count = 0
                victim = None
                for vch_id in wch.in_room.people[:]:
                    vch = instance.characters[vch_id]
                    if (
                        not vch.is_npc()
                        and vch.level < merc.LEVEL_IMMORTAL
                        and ch.level >= vch.level - 5
                        and (not ch.act & ActFlag.WIMPY or not vch.is_awake())
                        and ch.can_see(vch)
                    ):
                        if game_utils.number_range(0, count) == 0:
                            victim = vch
                        count += 1

                if not victim:
                    continue

                fight.multi_hit(ch, victim, merc.TYPE_UNDEFINED)


def instance_number_save() -> None:
    """Write the highest instance id to its file when it has grown since the last write."""
    if instance.max_instance_id > instance.previous_max_instance_id:
        instance.previous_max_instance_id = instance.max_instance_id
        fp = open(settings.INSTANCE_NUM_FILE, "w")
        fp.write(str(instance.max_instance_id))
        fp.close()
        logger.info(
            "Saved the current instance number: %d" % (instance.max_instance_id,)
        )


#
# * Handle all kinds of updates.
# * Called once per pulse from game loop.
# * Random times to defeat tick-timing clients and players.
# */
previous_pulse = -1
pulse_area = 0
pulse_npc = 0
pulse_violence = 0
pulse_point = 0
pulse_music = 0
pulse_second = 0


def update_handler() -> None:
    """Run pulse_once() once for each pulse due by the pulse clock
    (get_precise_time).

    The live loop no longer calls this: comm.game_loop runs one
    comm.game_pulse() per due pulse, and game_pulse calls pulse_once()
    itself. Tests that drive the update loop by the clock still use it."""
    global previous_pulse

    current_time = get_precise_time()
    if previous_pulse == -1:
        previous_pulse = current_time - 1

    while current_time >= previous_pulse + merc.MILLISECONDS_PER_PULSE:
        previous_pulse += merc.MILLISECONDS_PER_PULSE
        pulse_once()


def pulse_once() -> None:
    """Stock update.c update_handler (1081-1127): one pulse of the
    autonomous updates, each subsystem behind its own boundary guard.

    The descriptor wait and daze countdown is not here. Stock does it in
    game_loop_unix's input pass (comm.c 750-757), before the hold check,
    so it lives in comm.process_input."""
    global pulse_area
    global pulse_npc
    global pulse_violence
    global pulse_point
    global pulse_music
    global pulse_second

    pulse_area -= 1
    pulse_npc -= 1
    pulse_violence -= 1
    pulse_point -= 1
    pulse_music -= 1
    pulse_second -= 1

    # Objects' pulse progs, once a second (none in stock: nothing runs).
    if pulse_second <= 0:
        pulse_second = merc.PULSE_PER_SECOND
        from rom24 import prog_triggers

        with boundary.guard("object_pulse"):
            prog_triggers.fire_pulses(pulse_point <= 0)

    if pulse_area <= 0:
        pulse_area = hooks.pulse_length("area")
        with boundary.guard("area_update"):
            db.area_update()
        if hooks.room_affects_count_down("area"):
            with boundary.guard("room_affect_update"):
                handler_room.affect_update()
        with boundary.guard("instance_number_save"):
            instance_number_save()  # Piggyback on area updates to save the instance number.
        hooks.pulse("area")

    if pulse_music <= 0:
        pulse_music = merc.PULSE_MUSIC
        with boundary.guard("song_update"):
            music.song_update()

    if pulse_npc <= 0:
        pulse_npc = hooks.pulse_length("mobile")
        with boundary.guard("npc_update"):
            npc_update()
        hooks.pulse("mobile")
    if pulse_violence <= 0:
        pulse_violence = hooks.pulse_length("violence")
        with boundary.guard("violence_update"):
            fight.violence_update()
        hooks.pulse("violence")
    if pulse_point <= 0:
        pulse_point = hooks.pulse_length("tick")
        with boundary.guard("wiznet_tick"):
            handler_game.wiznet("TICK!", None, None, WizFlag.TICKS, 0, 0)
        with boundary.guard("weather_update"):
            weather_update()
        with boundary.guard("char_update"):
            char_update()
        with boundary.guard("item_update"):
            item_update()
        if hooks.room_affects_count_down("tick"):
            with boundary.guard("room_affect_update"):
                handler_room.affect_update()
        hooks.pulse("tick")
    with boundary.guard("aggr_update"):
        aggr_update()


def get_precise_time() -> int:
    """The pulse clock, in milliseconds: time.monotonic, so a system clock
    stepped back cannot stall the pulse (final review Minor 4). Stock
    times its pulse sleep with gettimeofday (comm.c game_loop_unix
    807-847), so a clock stepped back made it sleep until the clock caught
    up; with input held for the pulse, the whole game froze. The game's
    own clock, merc.current_time, stays on the wall clock
    (comm.tick_clock), as stock's current_time does."""
    return int(round(time.monotonic() * 1000))
