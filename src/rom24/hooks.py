"""What a pack may listen to, and which rules it may change.

This module is the whole list. The engine calls each function below where the
thing happens. A pack's handler is a function with the same parameters:

    @api.hook(api.hooks.character_died)
    def count_the_death(victim, killer):
        ...

An event tells every listener and gives nothing back. A decision has one
answer: the pack's, or, when no pack answers or its handler returns None, the
stock rule, which is the body of the function below. Only one file may take a
decision, unless it says `override=True`. A question may be answered by any
number of files: the first answer that is not None counts (refusal), or all of
them together (marks, room_lines).

What belongs to one race, class, item or area is no hook: it is a method of
that race, or a function registered for that thing.

A handler that raises is reported, and the game goes on as if it had not been
there.
"""

from __future__ import annotations

import functools
import inspect
from typing import TYPE_CHECKING, Any, Literal, cast

import pluggy

from rom24 import boundary, registry

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable

    from rom24.const import Guild, PcRace, skill_type
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living
    from rom24.miniboa.telnet import TelnetClient
    from rom24.world_classes import Area

_manager = pluggy.PluginManager("rom24")
_spec = pluggy.HookspecMarker("rom24")
_impl = pluggy.HookimplMarker("rom24")
# Each hook's name to its parameters, the type of its answer (None: an event),
# and whether only one file may answer.
_points: dict[str, tuple[tuple[str, ...], type | None, bool]] = {}


def _holder(name: str, func: object) -> type:
    """pluggy finds a spec or a handler by its name on an object."""
    return type("Holder", (), {name: func})


def _point[**P, R](
    answer: type[R] | None, answers: Literal["one", "first", "all"] = "one"
) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def deco(spec: Callable[P, R]) -> Callable[P, R]:
        name = cast("Any", spec).__name__  # a def
        names = tuple(inspect.signature(spec).parameters)
        _points[name] = names, answer, answer is not None and answers == "one"
        _manager.add_hookspecs(_holder(name, _spec(spec, firstresult=answer is not None and answers != "all")))
        if answer:
            _manager.register(_holder(name, _impl(spec, trylast=True)), name="stock " + name)
        call = getattr(_manager.hook, name)

        @functools.wraps(spec)
        def ask(*args: P.args, **kwargs: P.kwargs) -> R:
            result = call(**dict(zip(names, args)), **kwargs)
            if answers == "all":
                result = "".join(text for text in result if text)
            return cast("R", result if answer else None)

        return ask

    return deco


# --- events ---------------------------------------------------------------------


@_point(None)
def boot_finished(port: int, areas: int, seconds: float) -> None:
    """The world is up, and players can connect."""


@_point(None)
def boot_failed(error: BaseException) -> None:
    """The boot raised. The process ends after this."""


@_point(None)
def recovered(started: str) -> None:
    """At a boot: the run that started then did not end cleanly."""


@_point(None)
def shutting_down(reason: str) -> None:
    """The game loop has ended. A shutdown or a reboot has saved and
    disconnected the players by then; that is no logged_out."""


@_point(None)
def load_failed(source: str, error: str) -> None:
    """A pack's code file or an area did not load. The rest did."""


@_point(None)
def reload_finished(target: str) -> None:
    """A pack or an area has its new version."""


@_point(None)
def reload_failed(target: str, error: str) -> None:
    """A pack or an area keeps its old version."""


@_point(None)
def logged_in(ch: Pc) -> None:
    """A player has entered the game and stands in a room."""


@_point(None)
def wrong_password(name: str, d: TelnetClient) -> None:
    """A returning character's password was wrong ("Wrong password."), on the
    connection ``d``. It closes right after."""


@_point(None)
def logged_out(ch: Pc) -> None:
    """A player quits, by hand or sent off for idling. The last save comes
    right after. A lost link is no quit: the character stays in the game."""


@_point(None)
def dying(victim: Living, killer: Living) -> None:
    """One is about to die, by ``killer`` (itself when nobody killed it):
    before anything is asked whether its death is stopped (fight.is_saved)."""


@_point(None)
def character_died(victim: Living, killer: Living) -> None:
    """A kill, or an immortal's slay. After the killer's experience and the
    victim's loss, before the corpse: the victim is still in its room with all
    that it wears."""


@_point(None)
def character_dead(victim: Living, killer: Living) -> None:
    """After a death and its corpse. A mob is out of the game; a player is
    where the engine puts the dead, resting, with only the affects that
    kept_at_death keeps."""


@_point(None)
def corpse_made(dead: Living, corpse: Items) -> None:
    """The corpse lies in the room, with what the dead one had."""


@_point(None)
def fight_started(ch: Living, victim: Living) -> None:
    """``ch`` begins to fight ``victim`` (fight.set_fighting): it is
    fighting now, and the victim's attack prog comes next."""


@_point(None)
def object_affect_ended(obj: Items, paf: AFFECT_DATA) -> None:
    """An affect has left an object: its time ran out, or something took it
    off. The object's flags are already without it."""


@_point(None)
def character_affect_ended(ch: Living, paf: AFFECT_DATA) -> None:
    """An affect has left a character (Living.affect_remove): its time ran
    out, a death or a spell took it, or something stripped it. Its changes
    and flags are already gone."""


@_point(None)
def carried(ch: Living, obj: Items) -> None:
    """``ch`` has an object it did not have: it took, bought or was given it,
    or a reset made it for a mob. Not asked when a player's file loads."""


@_point(bool)
def equip_char(ch: Living, obj: Items, slot: str) -> bool:
    """A reset puts ``obj``, which ``ch`` carries, on ``ch`` at ``slot``, a
    free place. True when done. Stock handler.c equip_char: an object
    against its alignment zaps it and falls to the floor; any other is worn
    (Living.raw_equip)."""
    if not ch.zapped_by(obj):
        ch.raw_equip(obj, slot)
    return True


@_point(None)
def put_on(ch: Living, obj: Items, slot: str) -> None:
    """``ch`` now wears ``obj`` at ``slot`` (Living.raw_equip), and its armor
    counts. Its affects and its wear prog come right after. Not asked when
    a player's file loads."""


@_point(None)
def taken_off(ch: Living, obj: Items, slot: str) -> None:
    """``ch`` no longer wears ``obj``, which was at ``slot``
    (Living.raw_unequip): its armor no longer counts. Its affects go and
    its remove prog runs right after."""


@_point(None)
def brought(ch: Living, obj: Items) -> None:
    """An object lies in the room by a deed of ``ch``: its spell made it, or it
    was torn from the hands of another. Not: one that ``ch`` dropped."""


@_point(None)
def pulse(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """After the engine's own work of that pulse (merc.PULSE_*)."""


@_point(None)
def item_expired(item: Items) -> None:
    """An object's timer has run out (update.c obj_update). It is still
    where it was; next it crumbles, dries up or decays, and goes."""


@_point(None)
def room_affect_ticked(room: Room, paf: AFFECT_DATA) -> None:
    """An affect of a room has time left, and is about to count down by one
    (handler_room.affect_update). Stock has no affects on rooms."""


@_point(None)
def room_affect_ended(room: Room, paf: AFFECT_DATA) -> None:
    """An affect of a room goes: it ran out, or was taken away. The room
    still has it. What is told of its end is the listener's."""


@_point(None)
def entered_room(ch: Living, room: Room) -> None:
    """``ch`` has been put in ``room``: by a walk, a recall, a spell, a
    login, a reset (stock handler.c char_to_room)."""


@_point(None)
def leaving_room(ch: Living, room: Room) -> None:
    """``ch`` is about to be taken out of ``room``, and is still in it
    (stock handler.c char_from_room)."""


@_point(None)
def moved(ch: Living, from_room: Room, to_room: Room) -> None:
    """A walk is over: ``ch`` came into ``to_room`` by an exit, and those who
    follow it came after it. Not when the exit leads back into the room."""


# --- decisions --------------------------------------------------------------------


@_point(bool)
def room_affects_count_down(kind: Literal["area", "tick"]) -> bool:
    """Whether the affects of rooms count down by one at this pulse. Stock
    has none; the engine counts them down at each tick."""
    return kind == "tick"


@_point(int)
def move_direction(ch: Living, door: int, to_room: Room) -> int:
    """``ch`` sets out by ``door`` (merc.DIR_*) toward ``to_room``, an exit
    it can see. The door it goes by; -1: it does not go, and the handler has
    told it why. Stock: the door it chose."""
    return door


@_point(int)
def exp_for_kill(ch: Pc, victim: Living, group_levels: int, members: int) -> int:
    """The experience one player gets for a kill, alone or in a group.
    ``group_levels`` is the sum of the group's levels in the room (a mob counts
    half) and ``members`` how many they are."""
    from rom24 import fight

    return fight.xp_compute(ch, victim, group_levels)


@_point(int)
def exp_change_at_death(victim: Pc) -> int:
    """What a dying player's experience changes by. Stock fight.c damage
    874-884: two thirds of the way back to the level's start, and 50 up."""
    from rom24 import game_utils

    start = exp_for_level(victim, victim.level)
    return game_utils.c_div(2 * (start - victim.exp), 3) + 50 if victim.exp > start else 0


@_point(int)
def age_of(ch: Living) -> int:
    """One's age in years. Stock merc.h GET_AGE, on the game's clock
    (merc.current_time). A mob that keeps no such times is just made."""
    from rom24 import game_utils, merc

    played, logon = getattr(ch, "played", 0), getattr(ch, "logon", merc.current_time)
    return 17 + game_utils.c_div(played + merc.current_time - logon, 72000)


@_point(int)
def exp_for_level(ch: Pc, level: int) -> int:
    """The experience at which a player reaches ``level``. Stock update.c
    gain_exp: a level's worth, by the creation points, times the level."""
    return ch.exp_per_level(ch.points) * level


@_point(int)
def lowest_exp(ch: Pc) -> int:
    """The least experience a player may have after a gain or a loss. Stock
    update.c gain_exp: the start of level 1."""
    return exp_for_level(ch, 1)


@_point(bool)
def weapon_too_heavy(ch: Living, weapon: Items) -> bool:
    """A player's wielded weapon has become too heavy (strength lost): see to
    it. Any answer but None counts, False too: the pack's answer is all that
    happens. Stock handler.c affect_modify: it falls to the floor."""
    from rom24 import handler_game, merc

    handler_game.act("You drop $p.", ch, weapon, None, merc.TO_CHAR)
    handler_game.act("$n drops $p.", ch, weapon, None, merc.TO_ROOM)
    ch.get(weapon)
    ch.in_room.put(weapon)  # ty: ignore[missing-union-attribute] a character in no room raises AttributeError here, as before: stock obj_to_room (handler.c 992, 1775) dereferences the NULL room
    return True


@_point(int)
def immunity(ch: Living, dam_type: int) -> int:
    """How ``ch`` takes damage of ``dam_type`` (merc.DAM_*, or a pack's
    own): merc.IS_IMMUNE, IS_RESISTANT, IS_VULNERABLE or IS_NORMAL; -1
    for DAM_NONE. Each damage and each saving throw asks it
    (Living.check_immune). Stock handler.c check_immune: by the
    character's imm, res and vuln flags."""
    return ch.stock_check_immune(dam_type)


@_point(bool)
def saving_throw(level: int, victim: Living, dam_type: int) -> bool:
    """Whether ``victim`` resists a spell, or another magic, of ``level`` and
    ``dam_type``. Each saving throw asks it (handler_magic.saves_spell).
    Stock magic.c saves_spell."""
    from rom24 import handler_magic

    return handler_magic.stock_saves_spell(level, victim, dam_type)


@_point(bool)
def dispel_save(dis_level: int, spell_level: int, duration: int) -> bool:
    """Whether an affect of ``spell_level`` and ``duration`` (-1: permanent)
    holds against a dispel of ``dis_level`` (handler_magic.saves_dispel).
    Stock magic.c saves_dispel."""
    from rom24 import handler_magic

    return handler_magic.stock_saves_dispel(dis_level, spell_level, duration)


@_point(bool)
def dispel(dis_level: int, victim: Living, sn: str) -> bool:
    """Try to end ``victim``'s affects of the spell ``sn`` by a dispel of
    ``dis_level`` (handler_magic.check_dispel); True when they went. Stock
    magic.c check_dispel: each affect of it that holds loses a level."""
    from rom24 import handler_magic

    return handler_magic.stock_check_dispel(dis_level, victim, sn)


@_point(int)
def skill_of(ch: Living, sn: str | int) -> int:
    """``ch``'s skill at ``sn`` (-1: by level alone), 0 to 100. Each
    Living.get_skill asks it. Stock handler.c get_skill: a player's learned
    share past the class's level, a mob's by its level and flags; less when
    dazed or drunk."""
    return ch.stock_get_skill(sn)


@_point(bool)
def improve_skill(ch: Pc, sn: str, success: bool, multiplier: int) -> bool:
    """A player used ``sn`` and may learn from it (Pc.check_improve). True
    when done. Stock skills.c check_improve: by intelligence, the skill's
    rating and the level, and experience for each gain."""
    ch.stock_check_improve(sn, success, multiplier)
    return True


@_point(int)
def joined_duration(old: AFFECT_DATA, new: AFFECT_DATA, holder: Living | Room) -> int:
    """The duration of ``new`` when it joins ``old``, an affect of the same
    spell that ``holder`` has (Living.affect_join, Room.affect_join). Stock
    handler.c affect_join: the two add."""
    return new.duration + old.duration


@_point(bool, "first")
def affect_refused(ch: Living, paf: AFFECT_DATA) -> bool:
    """An affect is about to be put on ``ch`` (Living.affect_add). True: it
    is not; the handler tells whom it will. Stock handler.c affect_to_char:
    every affect takes."""
    return False


@_point(bool)
def room_private(room: Room) -> bool:
    """Whether a room takes nobody more (Room.is_private). Stock handler.c
    room_is_private: an owner, private with two, solitary with one, or the
    implementors' alone."""
    return room.stock_is_private()


@_point(int)
def armor_cut(victim: Living, dam: int, dam_type: int) -> int:
    """The damage left of a blow or a spell after ``victim``'s armor, at the
    top of fight.damage. Stock: armor takes none (it is in swing_missed)."""
    return dam


@_point(bool)
def swing_missed(ch: Living, victim: Living, dt: int | str, dam_type: int, skill: int) -> bool:
    """Whether one blow of fight.one_hit misses. ``skill`` is 20 and the
    weapon skill. Stock: thac0 against armor, and the roll."""
    from rom24 import fight

    return fight.swing_missed(ch, victim, dt, dam_type, skill)


@_point(bool)
def deal_damage(ch: Living, victim: Living, dam: int, dt: int | str, dam_type: int, show: bool) -> bool:
    """``ch`` deals ``dam`` to ``victim``: by a blow (``dt`` TYPE_HIT and
    more), a skill or a spell (``dt`` its name), or nothing (TYPE_UNDEFINED).
    Each caller of fight.damage asks this; the answer is fight.damage's: True
    when the victim was hurt or died. Stock fight.c damage, all of it: the
    armor (armor_cut), the defenses, the message, the kill and the flight."""
    from rom24 import fight

    return fight.stock_damage(ch, victim, dam, dt, dam_type, show)


@_point(bool)
def round_of_blows(ch: Living, victim: Living, dt: int | str) -> bool:
    """``ch``'s blows at ``victim`` for one round of a fight, or for the
    attack that starts one (kill, backstab: ``dt``). Each caller of
    fight.multi_hit asks this. True when done. Stock fight.c multi_hit and
    mob_hit: one_hit, and the extra attacks."""
    from rom24 import fight

    fight.stock_multi_hit(ch, victim, dt)
    return True


@_point(bool)
def is_safe(ch: Living, victim: Living) -> bool:
    """May ``ch`` not attack ``victim``? True: it may not, and ``ch`` has
    been told why. Each caller of fight.is_safe asks this: at each blow, for
    a mob too, and by a skill that harms. A pack may add its own refusal
    (True, after telling ``ch``), allow (False), or pass to stock (None).
    Stock fight.c is_safe: the safe rooms, the shops, the pets and the
    clans."""
    from rom24 import fight

    return fight.stock_is_safe(ch, victim)


@_point(bool)
def is_safe_spell(ch: Living, victim: Living, area: bool) -> bool:
    """May ``ch``'s spell not hit ``victim``? ``area``: a spell at the whole
    room. Nobody is told. Each caller of fight.is_safe_spell asks this; it
    does not ask is_safe, so a pack's refusal of an attack answers both.
    Stock fight.c is_safe_spell."""
    from rom24 import fight

    return fight.stock_is_safe_spell(ch, victim, area)


@_point(bool)
def assist(ch: Living, victim: Living) -> bool:
    """Those in ``ch``'s room who join its fight against ``victim``, at the
    end of its round (violence_update). True when done. Stock fight.c
    check_assist: the group, the autoassist players and the mobs that
    assist their kind."""
    from rom24 import fight

    fight.stock_check_assist(ch, victim)
    return True


@_point(bool)
def check_killer(ch: Living, victim: Living) -> bool:
    """``ch`` attacks ``victim``: does that make it a killer? True when
    done. Stock fight.c check_killer: a charmed mob leaves its master, and a
    player of a clan who attacks one who is no killer or thief is a KILLER."""
    from rom24 import fight

    fight.stock_check_killer(ch, victim)
    return True


@_point(bool)
def group_gain(ch: Living, victim: Living) -> bool:
    """``ch`` killed ``victim``: what each in its group gets (the experience
    of exp_for_kill) and what their alignment no longer lets them wear.
    True when done. Stock fight.c group_gain."""
    from rom24 import fight

    fight.stock_group_gain(ch, victim)
    return True


@_point(bool)
def make_corpse(ch: Living, killer: Living) -> bool:
    """The corpse of ``ch``, who dies by ``killer`` (``ch`` itself when
    nobody killed it), with what it had, in its room; then corpse_made. True
    when done. Stock fight.c make_corpse."""
    from rom24 import fight

    fight.stock_make_corpse(ch)
    return True


@_point(tuple)
def death_cry_part(ch: Living, msg: str, vnum: int) -> tuple[str, int]:
    """What the room sees of ``ch``'s death, and the vnum of the part of it
    that falls (0: none), after the roll of fight.death_cry chose ``msg``
    and ``vnum``. Stock: those."""
    return (msg, vnum)


@_point(bool)
def affect_location(ch: Living, location: int, modifier: int) -> bool:
    """An affect changes a location (merc.APPLY_*) that the engine has no case
    for: apply ``modifier`` to ``ch`` (it is negative when the affect goes).
    True when done. Stock handler.c affect_modify: none is done; the engine
    logs the location and stops there."""
    return False


@_point(int)
def armor_times(slot: str) -> int:
    """How many times an armor's value counts when it is worn at ``slot``.
    Stock handler.c apply_ac; anything else (light, fingers, wield, float)
    counts none. A pack's place (api.wear_slot) says its own."""
    from rom24 import equipment

    place = equipment.PLACES.table.get(slot)
    return {
        "body": 3,
        "head": 2,
        "legs": 2,
        "about_body": 2,
        "feet": 1,
        "hands": 1,
        "arms": 1,
        "off_hand": 1,  # stock WEAR_SHIELD
        "neck": 1,  # stock WEAR_NECK_1
        "collar": 1,  # stock WEAR_NECK_2
        "waist": 1,
        "left_wrist": 1,
        "right_wrist": 1,
        "held": 1,  # stock WEAR_HOLD
    }.get(slot, place.armor if place else 0)


@_point(int)
def carry_count(ch: Living) -> int:
    """How many things one may carry. Stock handler.c can_carry_n; an
    immortal's and a pet's limits are the engine's."""
    from rom24 import merc

    return merc.MAX_WEAR + 2 * ch.stat(merc.STAT_DEX) + ch.level


@_point(int)
def carry_weight(ch: Living) -> int:
    """How much weight one may carry. Stock handler.c can_carry_w; an
    immortal's and a pet's limits are the engine's."""
    from rom24 import const, merc

    return const.str_app[ch.stat(merc.STAT_STR)].carry * 10 + ch.level * 25


@_point(int)
def carried_weight(ch: Living) -> int:
    """How much ``ch`` carries now, with its coins. Stock merc.h
    get_carry_weight: what it carries, a tenth of a pound for each silver
    coin and two fifths for each gold one."""
    from rom24 import game_utils

    return ch.carry_weight + game_utils.c_div(ch.silver, 10) + game_utils.c_div(ch.gold * 2, 5)


@_point(int)
def money_weight(gold: int, silver: int) -> int:
    """What a pile of coins weighs when it is made (create_money: a drop, a
    corpse). Stock handler.c create_money: one coin weighs what its object
    does; more weigh a fifth of a pound for each gold coin and a twentieth
    for each silver one."""
    from rom24 import game_utils, instance, merc

    if (gold, silver) == (1, 0):
        return instance.item_templates[merc.OBJ_VNUM_GOLD_ONE].weight
    if (gold, silver) == (0, 1):
        return instance.item_templates[merc.OBJ_VNUM_SILVER_ONE].weight
    return game_utils.c_div(gold, 5) + game_utils.c_div(silver, 20)


@_point(int)
def wield_weight(ch: Living) -> int:
    """The heaviest weapon a player may wield. Stock act_obj.c wear_obj."""
    from rom24 import const, merc

    return const.str_app[ch.stat(merc.STAT_STR)].wield * 10


@_point(bool)
def sees(ch: Living, victim: Living) -> bool:
    """Whether ``ch`` can see ``victim`` (Living.can_see). Asked at every
    look, act() and name lookup. Stock handler.c can_see."""
    return ch.stock_can_see(victim)


@_point(bool)
def sees_object(ch: Living, item: Items) -> bool:
    """Whether ``ch`` can see ``item`` (Living.can_see_item). Stock handler.c
    can_see_obj."""
    return ch.stock_can_see_item(item)


@_point(bool)
def name_matches(text: str, namelist: str) -> bool:
    """Whether ``text`` names a thing whose names are ``namelist``; neither
    is empty (game_utils.is_name). Stock handler.c is_name: each word of the
    text starts one of the names, or the whole text starts one."""
    from rom24 import game_utils

    return game_utils.stock_is_name(text, namelist)


@_point(int)
def wait_pulses(ch: Living, pulses: int, what: str) -> int:
    """How many pulses ``ch`` waits before its next command. ``what`` made it
    wait: a skill's or a spell's name (a skill_table key), else a command's
    ("shout"), "healer" for a healer (heal is a spell), "walk" for a step, "" when a pack's code did not say. One who
    already waits longer still does. quaff asks too, with 0: stock's makes no
    wait. Stock merc.h WAIT_STATE 1841: as many as the command asks."""
    return pulses


@_point(int)
def daze_pulses(ch: Living, pulses: int, what: str) -> int:
    """How many pulses ``ch`` is dazed (its skills are worse). ``what`` is as in
    wait_pulses, and "shock" for lightning. Stock merc.h DAZE_STATE 1842: as
    many as asked."""
    return pulses


# --- spells: one detail of any spell, stock's too ----------------------------------


@_point(bool, "first")
def spell_stopped(ch: Living, sn: str, target: Living | Items | None) -> bool:
    """Whether the spell ``sn`` of ``ch`` does nothing. True: the handler has
    told who must know why; None: another file may answer. Asked as the spell
    takes effect, from a cast (the mana is spent by then), a potion or a wand,
    also at oneself and with no target. (The question refusal "cast" is asked
    before the mana is spent, and only for another.) Stock: False, each
    spell's own function knows."""
    return False


@_point(list)
def spell_affects(ch: Living, sn: str, target: Living | Items, paf: AFFECT_DATA) -> list[AFFECT_DATA]:
    """What to put on ``target`` in the place of ``paf``, which the spell
    ``sn`` of ``ch`` made: ``paf`` with another strength or duration, more than
    one, or none ([]). A spell that puts on several asks for each. Stock: each
    spell's own (magic.c, affect_to_char and affect_to_obj)."""
    return [paf]


@_point(int)
def spell_damage(ch: Living, victim: Living, sn: str, level: int, roll: Callable[[], int]) -> int:
    """The damage of the spell ``sn`` at ``victim``, before its save halves it.
    ``roll()`` throws stock's dice and gives their sum: a pack that does not
    call it draws no random number. Stock: each spell's own (magic.c)."""
    return roll()


@_point(str)
def alignment_side(ch: Living) -> Literal["good", "neutral", "evil"]:
    """What ``ch`` counts as, wherever good and evil matter: spells, wearing,
    grouping, protection, auras. Stock merc.h IS_GOOD and IS_EVIL 1824-1825:
    from 350, and down from -350."""
    return "good" if ch.alignment >= 350 else "evil" if ch.alignment <= -350 else "neutral"


@_point(int)
def mob_trust(mob: Living) -> int:
    """The trust of a mob that has none of its own (Living.trust). Stock
    handler.c get_trust: its level, but LEVEL_HERO - 1 for a hero or more."""
    from rom24 import merc

    return merc.LEVEL_HERO - 1 if mob.level >= merc.LEVEL_HERO else mob.level


@_point(str)
def weapon_skill(weapon: Items) -> str:
    """The skill that wields ``weapon``; "" for none (exotic, -1). Stock
    handler.c get_weapon_sn, by the class's row of weapon_table."""
    from rom24 import const

    row = const.weapon_table.get(weapon.value[0])
    return row.gsn if row else ""


@_point(int)
def object_count(item: Items) -> int:
    """How many things ``item`` counts as among what one carries, by itself:
    not what it holds (contents_counted). Stock handler.c get_obj_number: a
    container, money, a gem or jewelry 0, anything else 1."""
    from rom24 import merc

    return 0 if item.item_type in (merc.ITEM_CONTAINER, merc.ITEM_MONEY, merc.ITEM_GEM, merc.ITEM_JEWELRY) else 1


@_point(bool)
def contents_counted(container: Items) -> bool:
    """Whether what ``container`` holds counts among the things its carrier
    carries. Stock handler.c get_obj_number and obj_to_obj: it does."""
    return True


@_point(int)
def contents_weight_percent(container: Items) -> int:
    """How much of the weight of what ``container`` holds is felt, in percent
    (get_obj_weight, obj_to_obj). Stock merc.h WEIGHT_MULT: a container's
    value[4], anything else 100."""
    from rom24 import state_checks

    return state_checks.WEIGHT_MULT(container)


@_point(int)
def room_light(ch: Living, room: Room, arriving: bool) -> int:
    """The light of ``room`` (Room.available_light) once ``ch`` has come in
    (``arriving``), or as it goes. Stock handler.c char_to_room and
    char_from_room: one more for a worn light that burns; one less as it
    goes, but not below 0."""
    light = ch.slots.light
    if light and light.value[2] != 0:
        if arriving:
            return room.available_light + 1
        if room.available_light > 0:
            return room.available_light - 1
    return room.available_light


@_point(bool)
def walk_runs_entry_progs(ch: Living, room: Room) -> bool:
    """Whether a walk into ``room`` runs its entry progs, after "$n has
    arrived." (act_move.c move_char). Stock has no progs; the engine runs
    them there. A pack that runs them at each arrival (entered_room) says
    no."""
    return True


@_point(bool)
def followers_at_extract(ch: Living, pulled: bool) -> bool:
    """``ch`` dies, or leaves the game (``pulled``): see to its pet and those
    who follow it. The one hook of what befalls them when their leader goes;
    a pack's answer is all of it. Any answer counts. Stock handler.c
    extract_char 1926-1931: the pet fades away (nuke_pets); pulled, the
    followers stop following (die_follower: one who follows ``ch`` stops,
    and one it leads leads itself)."""
    from rom24 import handler_ch

    handler_ch.nuke_pets(ch)
    ch.pet = None  # just in case
    if pulled:
        handler_ch.die_follower(ch)
    return True


@_point(bool)
def may_choose_class(race: PcRace, guild: Guild) -> bool:
    """May a new character of this race take this class? Creation offers only
    those it may. Stock comm.c CON_GET_NEW_CLASS: every race, every class."""
    return True


@_point(dict)
def alignment_choices(race: PcRace, guild: Guild) -> dict[str, int]:
    """What a new character of this race and class may be: each letter it may
    answer ("g", "n" or "e") to the alignment it then has. With one, it is
    told so and not asked; with none, it is not asked and stays as it is.
    Stock comm.c CON_GET_ALIGNMENT: good, neutral or evil, 750, 0 or -750."""
    return {"g": 750, "n": 0, "e": -750}


@_point(str)
def legal_name(name: str) -> str:
    """The name one gives at the login, as the game takes it, or "" when it is
    refused ("Illegal name, try another."). Asked of every name, new or old.
    Stock comm.c check_parse_name: the name as it is, when stock's rules
    allow it."""
    from rom24 import nanny

    return name if nanny.check_parse_name(name) else ""


@_point(bool)
def password_too_short(password: str) -> bool:
    """A new character's password is refused ("Password must be at least five
    characters long."). Stock comm.c CON_GET_NEW_PASSWORD: under five
    characters."""
    return len(password) < 5


@_point(bool)
def creation_begins(ch: Pc) -> bool:
    """A new character has its password: ask the first question of its
    creation and set its connection's next state (``ch.desc.set_connected``).
    True when done. A pack's own steps end as stock's do: the message of the
    day shown and the connection at nanny.con_read_motd. Stock comm.c
    CON_CONFIRM_NEW_PASSWORD: the races, then CON_GET_NEW_RACE."""
    from rom24 import nanny

    nanny.ask_race(ch)
    return True


@_point(bool)
def tell_login(ch: Pc, d: TelnetClient) -> bool:
    """A player made before has given its password on the connection ``d``
    (and is not link-dead): what the log and the immortals are told. True
    when done. Stock comm.c CON_GET_OLD_PASSWORD: "<name>@<host> has
    connected." to the log, and to wiznet's sites for those of its trust."""
    from rom24 import nanny

    nanny.stock_tell_login(ch, d)
    return True


@_point(bool)
def tell_reconnect(ch: Pc, d: TelnetClient) -> bool:
    """A link-dead player has its link back on the connection ``d``; it has
    been told "Reconnecting." and its room has seen it. What the log and the
    immortals are told, and what else comes of it. True when done. Stock
    comm.c check_reconnect: "<name>@<host> reconnected." to the log, and
    "$N groks the fullness of $S link." to wiznet's links."""
    from rom24 import comm

    comm.stock_tell_reconnect(ch, d)
    return True


@_point(bool)
def tell_link_lost(ch: Living, d: TelnetClient) -> bool:
    """A playing character has lost its link on the connection ``d`` (it
    stays in the game, link-dead; ch.desc is None by now). What its room and
    the immortals are told, and what else comes of it. True when done. Not
    asked while the game shuts down. Stock comm.c close_socket: "$n has lost
    $s link." to its room, and "Net death has claimed $N." to wiznet's
    links."""
    from rom24 import comm

    comm.stock_tell_link_lost(ch, d)
    return True


@_point(bool)
def unread_before_room(ch: Pc) -> bool:
    """Is a player who enters told of its unread notes before it is put in a
    room (and before ``entering``)? Stock comm.c CON_READ_MOTD: no, at the
    end, after it looks and the immortals are told."""
    return False


@_point(None)
def entering(ch: Pc) -> None:
    """A player past the message of the day is in the game's list, and in no
    room yet; a new one (level 0) is not made ready yet (first_login)."""


@_point(str)
def welcome(ch: Pc) -> str:
    """What a player reads once past the message of the day, before it
    enters. Stock comm.c CON_READ_MOTD."""
    return "\nWelcome to ROM 2.4.  Please do not feed the mobiles.\n"


@_point(bool)
def first_login(ch: Pc) -> bool:
    """A new character (level 0) enters the game for the first time: make it
    ready and put it in a room. True when done. Stock comm.c CON_READ_MOTD:
    level 1 and 3 more in its class's attribute, its gear and map, the school,
    and the help "newbie info"."""
    from rom24 import nanny

    nanny.stock_first_login(ch)
    return True


@_point(bool)
def level_gained(ch: Pc, hide: bool) -> bool:
    """A player has just gone up a level: its title, and what it gains.
    ``hide``: it is told nothing (an immortal's advance). True when done.
    Stock update.c advance_level: hit points, mana, moves, practices and a
    train."""
    from rom24 import update

    update.stock_advance_level(ch, hide)
    return True


@_point(int)
def pulse_length(kind: Literal["area", "mobile", "violence", "tick"]) -> int:
    """How many pulses (merc.PULSE_PER_SECOND each second) from one update of
    this kind to the next; asked each time one comes. Stock merc.h
    PULSE_AREA, PULSE_MOBILE, PULSE_VIOLENCE and PULSE_TICK."""
    from rom24 import merc

    return {
        "area": merc.PULSE_AREA,
        "mobile": merc.PULSE_MOBILE,
        "violence": merc.PULSE_VIOLENCE,
        "tick": merc.PULSE_TICK,
    }[kind]


@_point(bool)
def update_weather() -> bool:
    """At each tick: the hour turns, the sky changes, and those outside hear
    of it. True when done. Stock update.c weather_update."""
    from rom24 import update

    update.stock_weather_update()
    return True


@_point(bool)
def update_characters() -> bool:
    """At each tick, every character: its gains, its timers, its affects'
    time and the harm they do, and the autosave. True when done. Stock
    update.c char_update."""
    from rom24 import update

    update.stock_char_update()
    return True


@_point(bool)
def update_objects() -> bool:
    """At each tick, every object: its affects' time, and its own timer
    (a corpse decays). True when done. Stock update.c obj_update."""
    from rom24 import update

    update.stock_item_update()
    return True


@_point(bool)
def update_mobiles() -> bool:
    """At each mobile pulse, every mob: its special procedure, a shop's
    gold, its pulse prog, scavenging and wandering. True when done. Stock
    update.c mobile_update."""
    from rom24 import update

    update.stock_npc_update()
    return True


@_point(bool)
def update_aggression() -> bool:
    """At each pulse: an aggressive mob attacks a player near it. True when
    done. Stock update.c aggr_update."""
    from rom24 import update

    update.stock_aggr_update()
    return True


@_point(bool)
def may_wear(ch: Living, item: Items) -> bool:
    """May ``ch`` put on, wield or hold ``item``? When not, the handler tells
    ``ch`` (and the room, if it likes) why. Asked first by Living.wear_obj:
    the one check of wearing. A pack may lift stock's rule (True), refuse in
    its own words (False), or pass to it (None). Stock act_obj.c wear_obj
    1379-1386: the item's level must not be above one's own."""
    from rom24 import handler_game, merc

    if ch.level < item.level:
        ch.send("You must be level %d to use this object.\n" % item.level)
        handler_game.act("$n tries to use $p, but is too inexperienced.", ch, item, None, merc.TO_ROOM)
        return False
    return True


@_point(int)
def mob_comm(npc: Npc) -> int:
    """The comm flags (flags.CommFlag) a mob of a new-format template starts
    with. Stock db.c create_mobile 1562: no channels, no shouts, no tells."""
    from rom24.flags import CommFlag

    return int(CommFlag.NOCHANNELS | CommFlag.NOSHOUT | CommFlag.NOTELL)


@_point(bool)
def same_group(ach: Living, bch: Living) -> bool:
    """Whether two characters are in one group (Living.is_same_group; it
    has already turned away None). Stock act_comm.c is_same_group: each
    stands for its leader. A leader that is no longer in the game counts
    as none."""
    from rom24 import instance

    if ach.leader is not None:
        ach = instance.characters.get(ach.leader, ach)
    if bch.leader is not None:
        bch = instance.characters.get(bch.leader, bch)
    return ach == bch


@_point(bool)
def char_moves(ch: Living, door: int, follow: bool) -> bool:
    """``ch`` goes through the exit ``door`` (``follow``: after its
    master). Each caller of handler_ch.move_char asks this. True when
    done. Stock act_move.c move_char, all of it: the tests, the cost, the
    messages, the progs and the followers."""
    from rom24 import handler_ch

    handler_ch.stock_move_char(ch, door, follow)
    return True


@_point(bool)
def area_due(area: Area) -> bool:
    """Whether an area of age 3 or more resets at this area pulse. Stock
    db.c area_update 1659-1660: one that had players resets once none is
    left, or at 15; any at 31."""
    return (not area.empty and (area.player_count == 0 or area.age >= 15)) or area.age >= 31


@_point(bool)
def quick_reset(area: Area) -> bool:
    """Whether an area that has just reset does so again soon (its age
    goes to 13, not the 0 to 3 drawn). Stock db.c area_update 1666-1668:
    the mud school's."""
    from rom24 import instance, merc

    school = instance.rooms.get(instance.instances_by_room[merc.ROOM_VNUM_SCHOOL][0])
    return school is not None and school.in_area is area


@_point(str)
def text_out(ch: Living, text: str) -> str:
    """The text that goes to the player of ``ch``, as comm.write_to_buffer
    is about to queue it (colour codes not yet converted). Stock
    comm.c write_to_buffer: the text as it is."""
    return text


# --- questions ----------------------------------------------------------------------

# What one may do to another, to an object, or where it may go.
type Deed = Literal[
    "cast",
    "rescue",
    "follow",
    "group",
    "give",
    "give coins",
    "drop coins",
    "take",
    "sacrifice",
    "sell",
    "buy",
    "buy many",
    "use",
    "steal",
    "enter",
    "invoke",
    "transfer",
    "zap",
    "brandish",
    "drop",
    "put",
    "remove",
    "stand",
    "rest",
    "sit",
    "sleep",
    "wake",
    "kill",
    "quaff",
    "recite",
]


@_point(str, "first")
def refusal(ch: Living, deed: Deed, target: Living | Items | Room | None) -> str:
    """Why ``ch`` may not do this; "": it may. (Whether one may attack another
    is the decisions is_safe and is_safe_spell.) "cast" is asked by every spell
    at another; "take" of an object in a room or a container, also by a spell
    at one; "use" to drink of, fill from or go through what lies in the room;
    "buy" of what the keeper shows; "steal" by a thief among the mobs, at its
    victim; "enter" wherever the engine asks if one can see a room; "invoke" of the room
    where a spell from an object or a prog is cast (obj_cast_spell); "transfer"
    of each whom an immortal is about to transfer; "zap" and
    "brandish" of what one holds in hand, before a target is looked for;
    "quaff" and "recite" of the potion and the scroll, once one's level allows.
    "put" is of the object that goes into a container (put all: it is left
    out, and nothing is told); "remove" of what one wears. "stand", "rest",
    "sit" and "sleep" are asked twice: first of nothing (None), once one's
    position allows it, then of the furniture. "wake" is asked of oneself, as
    one stands, rests or sits up out of sleep, and of another one would wake.
    "kill" is of the one that the command kill has found (oneself too)."""
    return ""


def refused(ch: Living, deed: Deed, target: Living | Items | Room | None) -> bool:
    """Ask, and tell ``ch`` the reason."""
    reason = refusal(ch, deed, target)
    if reason:
        ch.send(reason + "\n")
    return bool(reason)


@_point(str, "first")
def command_refusal(ch: Living, command: str, position: int, argument: str) -> str:
    """Why ``ch`` may not run the command it typed now; "": it may. Asked by
    interpret after the log and the snoop, before the socials and the
    position check. ``command`` is the command's full name, "" when the
    word is no command; ``position`` is the least position it needs
    (merc.POS_*), POS_DEAD when it is no command; ``argument`` is the text
    typed after it. Stock refuses nothing there."""
    return ""


@_point(str, "all")
def marks(ch: Living) -> str:
    """What `look`, `who` and `whois` show before a name: "(Ghost) ". Each
    pack may add its own. (char_marks is all that `look` shows there.)"""
    return ""


@_point(str)
def prompt_code(ch: Living, code: str) -> str:
    """The text for one "%" code of a player's prompt (``code`` is the
    letter after it; "" for a "%" at the end). Stock comm.c bust_a_prompt's
    switch."""
    from rom24 import comm

    return comm.prompt_code(ch, code)


@_point(bool, "first")
def death_stopped(victim: Living, killer: Living) -> bool:
    """One is about to die. True: it does not; the handler sees to the rest."""
    return False


@_point(bool, "first")
def kept_at_death(victim: Living, paf: AFFECT_DATA) -> bool:
    """A dying player keeps this affect. Stock fight.c raw_kill: it keeps
    none."""
    return False


@_point(bool, "first")
def kept_at_extract(ch: Living, item: Items, pulled: bool) -> bool:
    """``ch`` dies, or leaves the game (``pulled``), and still carries
    ``item``. True: it keeps it. Stock handler.c extract_char: every object
    goes with it."""
    return False


@_point(bool, "first")
def arrived(ch: Living, from_room: Room, to_room: Room) -> bool:
    """``ch`` walked into ``to_room`` by an exit and has looked about. True:
    its walk ends here (it may be elsewhere now), and nobody follows it."""
    return False


@_point(bool, "first")
def special_may_run(mob: Npc) -> bool:
    """A mob's special procedure is about to run, at its turn in
    mobile_update. False: it does not run at this turn. Stock update.c 393:
    it always runs."""
    return True


@_point(bool, "first")
def may_reset(template: Items) -> bool:
    """A reset is about to make one for a room or a container."""
    return True


@_point(bool, "first")
def name_denied(name: str) -> bool:
    """A name that passes the rules is typed at the login: may no one play
    it? Then the connection is told "You are denied access." and closes.
    Stock: no."""
    return False


@_point(bool, "first")
def name_refused(name: str) -> bool:
    """A new character asks for a name that the stock rules allow."""
    return False


# --- the commands ---------------------------------------------------------------------
# What a command of stock's lets a pack change, so that the pack needs no copy
# of the command. (The deeds of `refusal` and `command_refusal` are above; the
# progs of one object are prog_triggers.py's.)


@_point(None)
def wakes(ch: Living, position: int, furniture: Items | None) -> None:
    """``ch`` slept, and now wakes to stand, rest or sit (``position``,
    merc.POS_*), on ``furniture`` if any. Nothing is told yet (stock
    act_move.c do_stand, do_rest, do_sit)."""


@_point(bool)
def quits(ch: Pc) -> bool:
    """``ch`` quits: by its own command, or because the game makes it (idle too
    long, denied, deleted). True: the pack did it all, the save and the end of
    the connection too (tell logged_out), or kept it in the game. Stock
    act_comm.c do_quit 1394: False, the command goes on."""
    return False


@_point(bool)
def looks_on_waking(ch: Living) -> bool:
    """Whether one who wakes and stands up looks about. Stock act_move.c
    do_stand: it does."""
    return True


@_point(int)
def recall_room(ch: Living) -> int:
    """The vnum of the room that ``ch`` recalls to, by the command or by the
    spell word of recall. Stock act_move.c do_recall, magic.c
    spell_word_of_recall: the temple."""
    from rom24 import merc

    return merc.ROOM_VNUM_TEMPLE


@_point(int)
def mana_cost(ch: Living, skill: skill_type) -> int:
    """How much mana ``ch`` pays for the spell ``skill`` (its row of
    skill_table); half when it loses its concentration. `spells` shows it.
    Stock magic.c do_cast 333-339: by the level, at least the spell's own, and
    50 two levels below it."""
    from rom24 import handler_magic

    return handler_magic.stock_mana_cost(ch, skill)


@_point(int)
def level_to_use(item: Items) -> int:
    """The level one needs to quaff or recite ``item``. (To wear it:
    may_wear.) Stock act_obj.c do_quaff 1863, do_recite 1907: its own."""
    return item.level


@_point(bool)
def may_join_fight(ch: Living, victim: Living, foe: Living | None) -> bool:
    """May ``ch`` attack ``victim``, who fights ``foe`` (None: nobody)? Asked
    by kill, murder, backstab, bash, dirt, trip and rescue (there ``foe`` is
    whom it rescues); all but kill ask it of a mob only. No: "Kill stealing is
    not permitted." Stock fight.c do_kill 2627, do_bash 2256...: yes, when
    ``foe`` is of its group. (steal has a rule of its own: no mob that
    fights.)"""
    return foe is None or ch.is_same_group(foe)


@_point(int)
def skill_chance(ch: Living, victim: Living, sn: str, chance: int) -> int:
    """The chance in percent that ``ch``'s skill ``sn`` works on ``victim``,
    just before the roll: of backstab, bash, dirt kicking, disarm, kick,
    rescue, steal and trip. ``chance`` is stock's, all of its own counted
    (size, speed, level). Stock fight.c, act_obj.c do_steal: that."""
    return chance


# --- what one sees -------------------------------------------------------------------


@_point(str)
def name_seen(ch: Living, viewer: Living) -> str:
    """What ``viewer`` calls ``ch``: "$n" and "$N" of every act(), and each
    list of people (state_checks.PERS). Stock merc.h PERS: a mob's short
    description or a player's name; "someone" when it cannot see it."""
    from rom24 import state_checks

    return state_checks.stock_pers(ch, viewer)


@_point(str)
def item_line(item: Items, viewer: Living, short: bool) -> str:
    """One object in a list, without the line's end: what `look`, `inventory`,
    `equipment` and a look in a thing show. ``short``: by its short
    description; else by the one it has on the ground. ``item.equipped_to``
    tells if it is worn. "": the list leaves it out, but a worn place still
    shows, and no "Nothing." comes; to hide a thing from all eyes answer
    ``sees_object``. Asked once for each object. Stock act_info.c format_obj_to_char: "(Glowing) a sword"."""
    from rom24 import handler_item

    return handler_item.format_item_to_char(item, viewer, short)


@_point(str)
def char_marks(victim: Living, viewer: Living) -> str:
    """The words before one in a room: "(Invis) (White Aura) ". A pack's
    answer is all of them. To add one to stock's, and to `who`, answer
    ``marks``, which stock's answer ends with; a pack's own should ask it too.
    Stock act_info.c show_char_to_char_0 249-263."""
    from rom24 import handler_ch

    return handler_ch.stock_char_marks(victim, viewer)


@_point(str)
def char_line(victim: Living, viewer: Living) -> str:
    """One who is in a room, as `look` shows it: the whole line, its marks
    (char_marks) and its end too. handler_ch.position_words has stock's
    " is resting at a bench.". Stock act_info.c show_char_to_char_0."""
    from rom24 import handler_ch

    return handler_ch.stock_char_line(victim, viewer)


@_point(bool)
def show_people(viewer: Living, people: Iterable[int]) -> bool:
    """Show ``viewer`` those in a room (``people``: their ids), each by
    char_line. True when done. Stock act_info.c show_char_to_char: those it
    sees, and the red eyes of those who see in the dark."""
    from rom24 import handler_ch

    handler_ch.stock_show_people(viewer, people)
    return True


@_point(str)
def description_seen(victim: Living, viewer: Living) -> str:
    """What a look at one tells first, with its line's end. "": "You see
    nothing special about him.". Stock act_info.c show_char_to_char_1 424-433:
    its description."""
    return victim.description or ""


@_point(str)
def condition_words(victim: Living, percent: int) -> str:
    """What a look at one says of its health, after its name: " has a few
    scratches.". ``percent``: of its hit points; -1 when it has none. Stock
    act_info.c show_char_to_char_1 438-457."""
    from rom24 import handler_ch

    return handler_ch.stock_condition_words(percent)


@_point(bool)
def gear_seen(victim: Living, viewer: Living) -> bool:
    """Whether a look at one shows what it wears, and lets a thief peek at
    what it carries. Stock act_info.c show_char_to_char_1: it does."""
    return True


@_point(bool)
def too_dark(ch: Living, room: Room) -> bool:
    """Is ``room`` too dark for ``ch`` to look at it? Then it is told "It is
    pitch black ... ", and shown only who show_people shows. Stock act_info.c
    do_look 1013: a dark room, to a player without holylight."""
    from rom24.flags import PlrFlag

    return not ch.is_npc() and not ch.act & PlrFlag.HOLYLIGHT and room.is_dark()


@_point(str)
def room_mark(room: Room, viewer: Living) -> str:
    """What `look` shows after a room's name. Stock act_info.c do_look
    1030-1034: " [Room 3001]", to an immortal with holylight. The port's omni
    mode adds the room's instance id."""
    from rom24.flags import PlrFlag

    words = ""
    if viewer.is_immortal() and (viewer.is_npc() or viewer.act & PlrFlag.HOLYLIGHT):
        words = " [[Room %d]]" % room.vnum
    # PLR_OMNI is ACT_GAIN's bit, so read it only on a player, as stock
    # reads every PLR_ bit (`!IS_NPC(ch) && IS_SET(ch->act, ...)`).
    if not viewer.is_npc() and viewer.act & PlrFlag.OMNI:
        words += " Room[[%d]]" % room.instance_id
    return words


@_point(str, "all")
def room_lines(room: Room, viewer: Living) -> str:
    """What `look` tells of a room after its description, before its exits:
    whole lines, each with its end ("The ground is icy.\\n"). Stock tells
    nothing more."""
    return ""


# --- talk ----------------------------------------------------------------------------

# ``channel`` is how one talks: "say", "tell", "reply", "yell", "shout",
# "emote", "pmote", "gtell", "clan", "immtalk", a channel's name ("gossip",
# api.channel), or a pack's own word for a command of its own (rom24.channels).


@_point(str)
def speech(ch: Living, text: str, channel: str) -> str:
    """The words that come out when ``ch`` says ``text``. "": none do, and the
    handler has told ``ch`` why. Asked after stock's own refusals, and not of
    no words; in pmote also for each listener. A tell that waits for one who
    is away has the channel "kept tell". Stock act_comm.c: the text as
    typed."""
    return text


@_point(bool)
def hears(ch: Living, listener: Living, channel: str) -> bool:
    """Whether ``listener`` hears ``ch``. Asked for each player who would, by
    stock's rules; a no to a tell or a reply tells ``ch`` "$E can't hear
    you.". A mob's speech prog runs all the same. Stock act_comm.c: it does."""
    return True


@_point(str)
def talk_line(ch: Living, listener: Living, line: str, channel: str) -> str:
    """The line by which ``listener`` reads what ``ch`` says, in act()'s
    format: ``line`` is stock's, "$n says '$t'" ($n is ``ch``, $t the words).
    Asked for each listener; in tell and reply also for the speaker's own,
    "You tell $N '$t'" ($N is ``listener``). Text put in goes through
    terminal.as_typed. Stock act_comm.c: its line."""
    return line


@_point(None)
def spoke(ch: Living, text: str, channel: str) -> None:
    """``ch`` has said ``text``, and all have heard it. In say the mobs' speech
    progs have run, and the objects' come next."""


# --- handlers ----------------------------------------------------------------------


def _changed(key: tuple[str, ...], handler: Callable[..., object] | None) -> None:
    plugin = ":".join(key)
    if _manager.has_plugin(plugin):
        _manager.unregister(name=plugin)
    if handler:
        _manager.register(_holder(key[0], handler), name=plugin)


# A decision's key is its name, so that two files cannot both take it. An
# event's and a question's has its file and function too.
HOOKS: registry.Kind[tuple[str, ...], Callable[..., object]] = registry.Kind("hook", {}, _changed)


def hook[**P, R](
    point: Callable[P, R], *, override: bool = False
) -> Callable[[Callable[P, R | None]], Callable[P, R | None]]:
    """Register a handler for one of the functions above."""
    name = getattr(point, "__name__", "")
    if globals().get(name) is not point or name not in _points:
        raise TypeError("%r is no hook of rom24.hooks" % (point,))
    names, answer, alone = _points[name]

    def deco(func: Callable[P, R | None]) -> Callable[P, R | None]:
        source = registry.loading()
        for parameter in inspect.signature(func).parameters.values():
            # One with a default would never get its value from pluggy.
            if parameter.name not in names or parameter.default is not parameter.empty:
                raise TypeError("%r is no parameter of the hook %s(%s)" % (str(parameter), name, ", ".join(names)))

        @functools.wraps(func)
        def guarded(*args: P.args, **kwargs: P.kwargs) -> R | None:
            with boundary.guard("hook %s (%s)" % (name, source), trips=False):
                result = func(*args, **kwargs)
                if answer and result is not None and type(result) is not answer:
                    raise TypeError("the answer must be of type %s, not %r" % (answer.__name__, result))
                return result
            return None

        key = (name,) if alone else (name, source, cast("Any", func).__name__)
        HOOKS.add(key, _impl(guarded), override)
        return func

    return deco
