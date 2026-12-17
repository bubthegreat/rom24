"""KBK fight.c's rules of a fight and of a death that the engine asks a pack
about. hooks/sys_fight.py answers the engine with these.

Shared code of the pack: ``api.pack_module("kbk/lib/sys_fight.py")``.

- Who may attack whom: ``is_safe``, ``is_safe_spell`` (with KBK's short
  ghost, the newbies, the link-dead and the time-stopped).
- Who joins a fight: ``check_assist``. What a fight's start does:
  ``set_fighting``. Whether an attack makes a killer: ``check_killer``.
- What a kill gives: ``group_gain``, ``quest_credit_compute``. The corpse:
  ``make_corpse``. The severed head: ``death_cry_part``.
- The arena's death (``arena_death``), KBK's short ghost after a death
  (``ghost_tick``), the log of player kills
  (``temp_death_log``, ``pk_rows``), the unholy bless that steals a soul
  (``check_unholy_new``) and the lich's elixir (``lich_elixir``).

KBK's short ghost is KBK's char_data ``ghost``: for 8 ticks after a death a
player is an invincible ghost (Player.ghost_timer, state.ghost_timer). It is not the pack's
permanent ghost (hooks/ghosts.py, Player.ghost). The permanent ghost's rules
come first: ``is_safe`` and ``is_safe_spell`` ask ghosts.py's
``attack_refusal`` before KBK's own rules.
"""

from __future__ import annotations

import contextlib
import os
import sqlite3
import time
from typing import TYPE_CHECKING, Any, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    hooks,
    instance,
    merc,
    object_creator,
    settings,
    state_checks,
    update,
)
from rom24.flags import ActFlag, AffectFlag, ExtraFlag, FormFlag, OffFlag, PartFlag, PlrFlag, RoomFlag, WizFlag

if TYPE_CHECKING:
    import types
    from collections.abc import Generator

    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

MOB_VNUM_PHANTOM = 2929  # KBK merc.h 863
MOB_VNUM_ENFORCER = 4524  # KBK merc.h 864
MOB_VNUM_CENTURION = 8102  # KBK merc.h
MOB_VNUM_HYDRA = 13724  # KBK fight.c make_corpse 3663
OBJ_VNUM_HYDRA_HEAD = 13737  # KBK merc.h 1443
OBJ_VNUM_ARENA_TROPHY = 26010  # KBK merc.h 1394
ROOM_VNUM_ARENA = 26000  # KBK fight.c raw_kill_new 4058
SHORT_GHOST = 8  # KBK fight.c raw_kill_new 4212: ticks
WEAPON_UNHOLY = 1 << 11  # KBK merc.h 1651 (L)
# KBK fight.c raw_kill_new 4063-4076: what the arena takes from the dead.
ARENA_STRIPPED = (
    "plague",
    "poison",
    "blindness",
    "sleep",
    "curse",
    "decapitate",
    "shackles",
    "boneshatter",
    "gouge",
    "hex",
    "weaken",
    "impale",
    "crossslice",
    "insectswarm",
)
# KBK fight.c violence_update 157-166: what the lich's elixir teaches.
LICH_SKILLS = (
    "minion tactics",
    "minion sanc",
    "minion flight",
    "minion sneak",
    "minion recall",
    "minion haste",
    "minion trans",
    "ritual of abominations",
    "vampiric touch",
)
PK_LOG = "pk_logs.sqlite3"  # in the system folder: KBK's sqlite table pklogs


def _state() -> types.ModuleType:
    return api.pack_module("kbk/lib/state.py")


def _ghosts() -> types.ModuleType:
    return api.pack_module("kbk/hooks/ghosts.py")


def _held(ch: Living) -> Any:  # noqa: ANN401 sections.py's Player or Mob
    return _state().char(ch)


def _charmed(ch: Living) -> bool:
    return bool(ch.is_affected(AffectFlag.CHARM))


def is_centurion(ch: Living) -> bool:
    """KBK morecabal.c is_centurion 1033-1039."""
    return bool(_state().mob_vnum(ch) == MOB_VNUM_CENTURION)


def _protected(ch: Living, victim: Living) -> None:
    handler_game.act("The gods protect $N from $n.", ch, None, victim, merc.TO_NOTVICT)
    handler_game.act("The gods protect you from $n.", ch, None, victim, merc.TO_VICT)
    handler_game.act("The gods protect $N from you.", ch, None, victim, merc.TO_CHAR)


# --- who may attack whom ------------------------------------------------------------------


def is_safe(ch: Living, victim: Living) -> bool:
    """KBK fight.c is_safe 2186-2339. True: ``ch`` may not attack ``victim``,
    and has been told why. First a ghost's rules (ghosts.py attack_refusal).

    KBK has no safe room, shop or pet here: those are is_safe_spell's.
    pc_data death_status HAS_DIED is left out: KBK never sets it (only a
    player's file could hold it)."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    if victim.in_room is None or ch.in_room is None:
        return True
    if victim is not ch and (reason := _ghosts().attack_refusal(ch, victim)):
        ch.send(reason + "\n")
        return True
    if ch.is_npc() and victim.invis_level >= merc.LEVEL_HERO:
        return True
    if (
        ch.is_npc()
        and victim.is_npc()
        and not _charmed(ch)
        and not _charmed(victim)
        and ch.desc is None
        and not _held(ch).hunting
        and not _held(victim).hunting
        and victim is not ch
        and victim.desc is None
    ):
        return True
    if victim.is_pc and victim.desc is None and ch.is_pc and victim.fighting is not ch and ch.fighting is not victim:
        handler_game.act("The gods protect $N from $n.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("The gods protect $N from you.", ch, None, victim, merc.TO_CHAR)
        return True
    if _state().is_newbie(victim) and ch.is_pc:
        handler_game.act("$N is too young for $n to harm.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("$N is too young for you to harm.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("You are too young for $n to harm.", ch, None, victim, merc.TO_VICT)
        return True
    if _state().is_newbie(ch) and victim.is_pc:
        handler_game.act("$n is too young to harm $N.", ch, None, victim, merc.TO_NOTVICT)
        handler_game.act("You are too young to harm $N. Type newbie to change this.", ch, None, victim, merc.TO_CHAR)
        handler_game.act("$n is too young to harm you.", ch, None, victim, merc.TO_VICT)
        return True
    if victim.is_affected("timestop"):
        handler_game.act("$n is stuck in time and the gods protect $m.", victim, None, None, merc.TO_ROOM)
        handler_game.act(
            "$N tries to do something but you are stuck in time and unaffected.", victim, None, ch, merc.TO_CHAR
        )
        victim.fighting = None
        return True
    if victim.fighting is ch or victim is ch:
        return False
    if ch.is_npc() and _held(ch).last_fought == victim.instance_id:
        return False
    if _state().ghost_timer(victim) > 0:
        _protected(ch, victim)
        return True
    if _state().ghost_timer(ch) > 0:
        master = _state().by_id(victim.master)
        if victim.is_pc or (_charmed(victim) and master is not None and master.is_pc):
            _protected(ch, victim)
            return True
    if ch.is_immortal() and ch.is_affected("riot") and victim.is_pc:
        ch.send("You can't riot on mortals.\n")
        return True
    if ch.is_immortal() and ch.level > merc.LEVEL_IMMORTAL:
        return False
    criminal = victim.is_pc and victim.act & _state().flag(PlrFlag, "criminal")
    if criminal and _state().mob_vnum(ch) == MOB_VNUM_ENFORCER:
        return False
    if _state().mob_vnum(victim) == MOB_VNUM_ENFORCER:
        return False
    if victim.is_npc():
        if ch.is_pc:
            if _charmed(victim) and not handler.can_pk(ch, _state().by_id(victim.master)) and not is_centurion(victim):
                _protected(ch, victim)
                return True
        elif _charmed(ch) and _charmed(victim) and not _pk_of_masters(ch, victim):
            return True
        return False
    if ch.is_npc():
        master = _state().by_id(ch.master)
        if _charmed(ch) and master is not None and master.fighting is not victim and not is_centurion(ch):
            ch.send("Players are your friends!\n")
            return True
        return False
    if not handler.can_pk(ch, victim):
        if not victim.is_immortal():
            _protected(ch, victim)
        return True
    return False


def _pk_of_masters(ch: Living, victim: Living) -> bool:
    handler = api.pack_module("kbk/lib/sys_handler.py")
    master = _state().by_id(ch.master)
    return bool(master is not None and handler.can_pk(master, _state().by_id(victim.master)))


def is_safe_spell(ch: Living, victim: Living, area: bool) -> bool:
    """KBK fight.c is_safe_spell 2341-2434: stock's, with a newbie safe from
    players, and a cabal where stock asks for a clan. First a ghost's rules
    (ghosts.py attack_refusal)."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    if victim.in_room is None or ch.in_room is None:
        return True
    if victim is ch and area:
        return True
    if victim is not ch and _ghosts().attack_refusal(ch, victim):
        return True
    if victim.fighting is ch or victim is ch:
        return False
    if ch.is_immortal() and ch.level > merc.LEVEL_IMMORTAL and not area:
        return False
    if _state().is_newbie(victim) and ch.is_pc:
        return True
    if victim.is_npc():
        mob = cast("Npc", victim)
        if victim.in_room.room_flags & RoomFlag.SAFE or mob.pShop:
            return True
        if victim.act & (ActFlag.TRAIN | ActFlag.PRACTICE | ActFlag.HEALER | ActFlag.CHANGER):
            return True
        if ch.is_pc:
            if victim.act & ActFlag.PET:
                return True
            if _charmed(victim) and (area or ch.instance_id != victim.master):
                return True
            return victim.fighting is not None and not ch.is_same_group(victim.fighting)
        return bool(area and not victim.is_same_group(ch.fighting))
    if area and victim.is_immortal() and victim.level > merc.LEVEL_IMMORTAL:
        return True
    if ch.is_npc():
        master = _state().by_id(ch.master)
        if _charmed(ch) and master is not None and master.fighting is not victim:
            return True
        if victim.in_room.room_flags & RoomFlag.SAFE:
            return True
        return ch.fighting is not None and not ch.fighting.is_same_group(victim)
    if not cabals.is_cabal(ch):
        return True
    if victim.act & (PlrFlag.KILLER | PlrFlag.THIEF):
        return False
    return not cabals.is_cabal(victim) or ch.level > victim.level + 8


def check_killer(ch: Living, victim: Living) -> None:
    """KBK fight.c check_killer 2436-2463: nobody becomes a killer, and a
    charmed mob that attacks keeps its master. A player of a cabal who
    attacks a player who is no killer or thief, and not in a fight with it,
    is saved."""
    cabals = api.pack_module("kbk/lib/cabals_helpers.py")
    while _charmed(victim) and (master := cast("Living | None", _state().by_id(victim.master))) is not None:
        victim = master
    if victim.is_npc() or victim.act & (PlrFlag.KILLER | PlrFlag.THIEF):
        return
    if (
        ch.is_npc()
        or ch is victim
        or ch.level >= merc.LEVEL_IMMORTAL
        or not cabals.is_cabal(ch)
        or ch.act & PlrFlag.KILLER
        or ch.fighting is victim
    ):
        return
    cast("Pc", ch).save(force=True)


# --- who joins a fight, and how one starts ---------------------------------------------------


def check_assist(ch: Living, victim: Living) -> None:
    """KBK fight.c check_assist 280-352: stock's, but a short ghost joins no
    fight, and a charmed mob of ``ch``'s group joins at once."""
    room = cast("Room", ch.in_room)  # violence_update skips a fighter in no room
    for rch_id in room.people[:]:
        rch = instance.characters.get(rch_id)
        if rch is None or _state().ghost_timer(rch) > 0:
            continue
        if not (state_checks.IS_AWAKE(rch) and rch.fighting is None):
            continue
        if rch.is_npc() and _charmed(rch) and rch.is_same_group(ch):
            fight.multi_hit(rch, victim, merc.TYPE_UNDEFINED)
            continue
        off = cast("Npc", rch).off_flags if rch.is_npc() else OffFlag(0)
        if ch.is_pc and rch.is_npc() and off & OffFlag.ASSIST_PLAYERS and rch.level + 6 > victim.level:
            rch.do_emote("screams and attacks!")
            fight.multi_hit(rch, victim, merc.TYPE_UNDEFINED)
            continue
        if ch.is_pc or _charmed(ch):
            if (
                ((rch.is_pc and rch.act & PlrFlag.AUTOASSIST) or _charmed(rch))
                and ch.is_same_group(rch)
                and not fight.is_safe(rch, victim)
            ):
                fight.multi_hit(rch, victim, merc.TYPE_UNDEFINED)
            continue
        if rch.is_pc or not _assists(cast("Npc", rch), cast("Npc", ch)):
            continue
        if game_utils.number_bits(1) == 0:
            continue
        target, number = None, 0
        for vch_id in fight._char_list_from_room_head(room):
            vch = instance.characters.get(vch_id)
            if (
                vch is not None
                and rch.can_see(vch)
                and vch.is_same_group(victim)
                and game_utils.number_range(0, number) == 0
            ):
                target = vch
                number += 1
        if target is not None:
            rch.do_emote("screams and attacks!")
            fight.multi_hit(rch, target, merc.TYPE_UNDEFINED)


def _assists(rch: Npc, ch: Npc) -> bool:
    """KBK fight.c check_assist 325: does the mob ``rch`` take the side of the mob ``ch``?"""
    return bool(
        rch.off_flags & OffFlag.ASSIST_ALL
        or (rch.group and rch.group == ch.group)
        or (rch.race == ch.race and rch.off_flags & OffFlag.ASSIST_RACE)
        or (
            rch.off_flags & OffFlag.ASSIST_ALIGN
            and (
                (rch.is_good() and ch.is_good())
                or (rch.is_evil() and ch.is_evil())
                or (rch.is_neutral() and ch.is_neutral())
            )
        )
        or (rch.vnum == ch.vnum and rch.off_flags & OffFlag.ASSIST_VNUM)
    )


def set_fighting(ch: Living, victim: Living) -> None:
    """KBK fight.c set_fighting 3574-3629, what it adds to stock's: a fight
    breaks a resurrection and loses a trip wire, both fighters pause (they
    cannot quit for 10 ticks), and a centurion calls the empire.

    Not here: KBK's empire channel is no command yet, so a centurion's call
    goes to ``ccb`` (the cabal channel), as KBK's do_ccb is called."""
    for one in (victim, ch):
        if one.is_affected("resurrect"):
            one.send("You lose your focus and the resurrection fails!\n")
            one.affect_strip("resurrect")
    for one in (victim, ch):
        if one.is_affected("tripwire"):
            one.send("You lost your trip wire in the frey.\n")
            one.affect_strip("tripwire")
    for one in (ch, victim):
        _held(one).pause = max(_held(one).pause, 10)
    if is_centurion(victim):
        call = getattr(victim, "do_ccb", None)
        if call is not None:
            room = victim.in_room.name if victim.in_room else ""
            call("empire Help! %s is attacking me at %s!" % (state_checks.PERS(ch, victim), room))


def update_pc_last_fight(ch: Living, other: Living) -> None:
    """KBK extra.c update_pc_last_fight 602-614: two players remember their
    fight (the time and the other's name)."""
    if ch.is_npc() or other.is_npc() or ch is other:
        return
    for one, foe in ((ch, other), (other, ch)):
        _held(one).last_fight_time = merc.current_time
        _held(one).last_fight_name = foe.name


def last_fought(ch: Living) -> None:
    """KBK fight.c violence_update 243-249: a mob remembers the player it
    fights (it hunts it later); two players remember each other
    (update_pc_last_fight)."""
    victim = ch.fighting
    if victim is None or ch.in_room is None:
        return
    if (
        ch.is_npc()
        and victim.is_pc
        and not ch.act & (_state().flag(ActFlag, "no_track") | ActFlag.HEALER | _state().flag(ActFlag, "banker"))
        and not _charmed(ch)
    ):
        _held(ch).last_fought = victim.instance_id
    update_pc_last_fight(ch, victim)


# --- what a kill gives ---------------------------------------------------------------------------


def quest_credit_compute(ch: Living, victim: Living, group_amount: int) -> int:
    """KBK fight.c quest_credit_compute 4476-4522: a mob's own credits, or a
    share of one for each 18 levels of a mob of level 45 or more."""
    credits = cast("int", _held(victim).quest_credits)
    if victim.is_npc() and credits > 0:
        return credits
    if victim.level < 45:
        return 0
    share = game_utils.c_div(victim.level, 18)
    if group_amount == 1:
        return share
    if group_amount in (2, 3):
        return game_utils.c_div(share, 3)
    return game_utils.c_div(share, group_amount - 2) if group_amount > 3 else 0


def group_gain(ch: Living, victim: Living) -> None:
    """KBK fight.c group_gain 4367-4474. One more than 8 levels from the
    group's leader gets nothing. A kill of a mob is told, with the mob's quest
    credits; a kill of a player gives its experience untold. Then ``ch``'s
    gear zaps it, once for each player in the group (as KBK: ``ch``'s, not
    the member's), by alignment, by ethos, and an unholy weapon that is not
    its own. The experience is exp_for_kill's (hooks/experience.py)."""
    update_lib = api.pack_module("kbk/lib/sys_update.py")
    reach = cast("int", api.pack_module("kbk/lib/sys_handler.py").GROUP_RANGE)
    if victim is ch or ch.in_room is None:
        return
    room = ch.in_room
    members = group_levels = 0
    for gch_id in room.people[:]:
        gch = instance.characters[gch_id]
        if gch.is_same_group(ch):
            members += 0 if gch.is_npc() else 1
            group_levels += gch.level * (2 if gch.is_npc() else 1)
    members = members or 1
    lch = instance.characters.get(ch.leader or 0) or ch
    for gch_id in room.people[:]:
        gch = instance.characters.get(gch_id)
        if gch is None or not gch.is_same_group(ch) or gch.is_npc():
            continue
        if gch.level - lch.level > reach:
            gch.send("You are too high for this group.\n")
            continue
        if gch.level - lch.level < -reach:
            gch.send("You are too low for this group.\n")
            continue
        xp = hooks.exp_for_kill(cast("Pc", gch), victim, group_levels, members)
        credits = quest_credit_compute(gch, victim, members)
        if victim.is_npc():
            gch.send("You receive %d experience points.\n" % xp)
            if _held(victim).quest_credits > 0:
                gch.send(
                    "As %s collapses, you suddenly feel an unusually large weight of precious quest credits burden you.\n"
                    % victim.short_descr
                )
                gch.send("You find an extra %d quest credits in your possession!\n" % credits)
                update_lib.gain_quest_credits(gch, credits)
        update.gain_exp(gch, xp)
        _zapped(ch)


def _zapped(ch: Living) -> None:
    """KBK fight.c group_gain 4445-4470."""
    state = _state()
    ethos = cast("int", getattr(_held(ch), "ethos", 0))  # a mob has no pc_data: none
    not_its_own = False
    for item_id in ch.inventory[:]:
        item = instance.items.get(item_id)
        if item is None or not item.equipped_to:
            continue
        not_its_own = not_its_own or item.owner.lower() != ch.name.lower()
        flags = item.extra_flags
        if (
            (flags & ExtraFlag.ANTI_EVIL and ch.is_evil())
            or (flags & ExtraFlag.ANTI_GOOD and ch.is_good())
            or (flags & ExtraFlag.ANTI_NEUTRAL and not ch.is_good() and not ch.is_evil())
            or (flags & state.flag(ExtraFlag, "anti_neutral_ethos") and ethos == 0)
            or (flags & state.flag(ExtraFlag, "anti_chaotic") and ethos < 0)
            or (item.item_type == merc.ITEM_WEAPON and int(item.weapon_flags) & WEAPON_UNHOLY and not_its_own)
        ):
            handler_game.act("You are zapped by $p.", ch, item, None, merc.TO_CHAR)
            handler_game.act("$n is zapped by $p.", ch, item, None, merc.TO_ROOM)
            ch.get(item)
            cast("Any", ch.in_room).put(item)


# --- the corpse ------------------------------------------------------------------------------------


def _mob_gold(mob: Npc) -> int:
    """KBK fight.c make_corpse 3686-3723: a mob's coins, by its level, less
    for each of its kind killed before. C's float."""
    f32 = api.pack_module("kbk/lib/fight.py").f32
    level, killed = mob.level, instance.npc_templates[mob.vnum].killed
    if level < 30:
        return 10 * level + game_utils.number_range(1, 10)
    rows = (
        (53, 52.1, 30, 275, 300, 10),
        (60, 214.2, 53, 1300, 1500, 30),
        (70, 500, 60, 2700, 3000, 100),
        (75, 1200, 70, 7500, 8000, 250),
        (80, 16000, 75, 13300, 14000, 450),
    )
    _top, per, base, low, high, less = next(
        (row for row in rows if level <= row[0]), (0, 20000, 80, 90000, 94000, 1000)
    )
    gold = f32(per * (level - base) + game_utils.number_range(low, high))
    return int(f32(gold - killed * less))


def make_corpse(ch: Living, killer: Living) -> None:
    """KBK fight.c make_corpse 3651-3840. A mob's corpse holds KBK's coins
    for its level, not the mob's own; a player's holds all its gold and is
    its own (its original name). The coins of a ghost's kill are ghostly, as
    what else it leaves is (hooks/limits.py). The hydra drops a head. An owned thing
    follows its owner through death; a limited thing of which there are too
    many vaporizes (99 in 100) and gives a quest credit. Nothing floats or
    is lost: all goes into the corpse; a thing that rots at death rots in 2
    ticks. An undead's corpse cannot be animated.

    The corpse keeps whom it was (corpse_of: a mob's short description, a
    player's name), which disguise takes. A brand stays on the dead.

    Left out: the killer's name (corpse->talked) and the corpse's max hit
    points (ohp), which only KBK's ostat shows. A mob's coins under 1: KBK's
    create_money makes none."""
    state = _state()
    room = cast("Any", ch.in_room)
    if state.mob_vnum(ch) == MOB_VNUM_HYDRA:
        handler_game.act("One of $n's massive heads falls decapitated onto the ground.", ch, None, None, merc.TO_ROOM)
        if OBJ_VNUM_HYDRA_HEAD in instance.item_templates:
            room.put(object_creator.create_item(instance.item_templates[OBJ_VNUM_HYDRA_HEAD], 0))
    if ch.is_npc():
        name = ch.short_descr
        corpse = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_CORPSE_NPC], 0)
        corpse.packs["kbk"].corpse_of = ch.short_descr
        corpse.timer = game_utils.number_range(5, 8)
        gold = _mob_gold(cast("Npc", ch))
        if gold > 0:
            coins = object_creator.create_money(gold, 0)
            if _by_a_ghost(ch, killer):
                api.pack_module("kbk/hooks/limits.py")._make_ghostly(coins)
            corpse.put(coins)
    else:
        name = ch.name
        corpse = object_creator.create_item(instance.item_templates[merc.OBJ_VNUM_CORPSE_PC], 0)
        corpse.packs["kbk"].corpse_of = ch.name
        corpse.timer = game_utils.number_range(20, 35)
        if state.is_explore(room):
            corpse.timer = game_utils.number_range(6, 9)
        corpse.value[4] = _held(ch).hometown
        ch.act &= ~PlrFlag.CAN_LOOT
        corpse.owner = state.original_name(ch)
        if ch.gold > 1:
            corpse.put(object_creator.create_money(ch.gold, 0))
            ch.gold = 0
    corpse.cost = 0
    corpse.level = ch.level
    if ch.act & ActFlag.UNDEAD and ch.is_npc() or ch.form & FormFlag.UNDEAD:
        corpse.extra_flags |= state.flag(ExtraFlag, "corpse_no_animate")
    corpse.short_descr = corpse.short_descr % name
    corpse.description = corpse.description % name
    for item_id in ch.inventory[:]:
        item = instance.items.get(item_id)
        if item is not None:
            _into_corpse(ch, item, corpse)
    room.put(corpse)
    hooks.corpse_made(ch, corpse)


def _by_a_ghost(mob: Living, killer: Living) -> bool:
    """hooks/limits.py a_mob_died: is this a ghost's kill? A poison kills in
    the mob's own name, so there its last fight tells (ghosts.py)."""
    if killer is mob:
        return bool(_held(mob).ghosts)
    return bool(_state().is_permanent_ghost(handler_ch.answers_for(killer)))


def _into_corpse(ch: Living, item: Items, corpse: Items) -> None:
    """KBK fight.c make_corpse 3769-3837: one thing of the dead. A brand
    stays on it (3778, 3816)."""
    update_lib = api.pack_module("kbk/lib/sys_update.py")
    state = _state()
    own = bool(item.owner) and item.owner.lower() == state.original_name(ch).lower()
    brand = item.equipped_to == "brand"
    if own:
        handler_game.act("$p flashes brightly and returns to $n!", ch, item, None, merc.TO_ROOM)
        handler_game.act(
            "$p pulses brightly beside you as you collapse, following you through death itself.",
            ch,
            item,
            None,
            merc.TO_CHAR,
        )
    elif not brand:
        ch.get(item)
    if item.item_type == merc.ITEM_POTION:
        item.timer = game_utils.number_range(500, 1000)
    if item.item_type == merc.ITEM_SCROLL:
        item.timer = game_utils.number_range(1000, 2500)
    if item.extra_flags & ExtraFlag.ROT_DEATH:
        item.timer = 2
        item.extra_flags &= ~ExtraFlag.ROT_DEATH
    item.extra_flags &= ~ExtraFlag.VIS_DEATH
    limits = api.pack_module("kbk/hooks/limits.py")
    limit = limits._limit(item.vnum)
    if limit > 0 and limits.real_copies(item.vnum) > limit and ch.is_pc and game_utils.number_percent() < 100:
        handler_game.act("$p flashes brightly and vaporizes.", ch, item, None, merc.TO_ROOM)
        handler_game.act(
            "$p flashes brightly and vaporizes, and you find yourself with a quest credit as compensation.",
            ch,
            item,
            None,
            merc.TO_CHAR,
        )
        update_lib.gain_quest_credits(ch, 1)
        if own or brand:
            ch.get(item)
        item.extract()
        return
    if not own and not brand:
        corpse.put(item)


def death_cry_part(ch: Living, msg: str, vnum: int) -> tuple[str, int]:
    """KBK fight.c death_cry 3906-3910: a beheaded one's head falls."""
    if ch.parts & PartFlag.HEAD and ch.is_affected("decapitate"):
        return "$n's severed head plops on the ground.", merc.OBJ_VNUM_SEVERED_HEAD
    return msg, vnum


# --- the death ---------------------------------------------------------------------------------------


def killer_of(ch: Living) -> Living:
    """KBK fight.c raw_kill_new 4043-4048: a charmed mob kills for its
    master when the master is there; the bard's phantom for its owner."""
    master = cast("Living | None", _state().by_id(ch.master))
    if (
        ch.is_npc()
        and _charmed(ch)
        and master is not None
        and master.in_room is not None
        and master.in_room is ch.in_room
    ):
        ch = master
    if _state().mob_vnum(ch) == MOB_VNUM_PHANTOM and _held(ch).owner:
        ch = cast("Living | None", _state().by_id(_held(ch).owner)) or ch
    return ch


def arena_on() -> bool:
    """KBK's global ``arena``: the immortals' ``arena`` command sets it
    (commands/wiz_world.py)."""
    try:
        return bool(api.pack_module("kbk/commands/wiz_world.py")._arena["on"])
    except LookupError:
        return False


def arena_death(ch: Living, victim: Living) -> bool:
    """KBK fight.c raw_kill_new 4051-4097: in the arena a player does not
    die. The game hears who killed it; it wakes whole at the arena's start
    as a ghost for a tick, rid of what hurt it, and its killer gets a
    trophy. True when it was so."""
    if victim.is_npc() or not arena_on():
        return False
    ch = killer_of(ch)
    fight.stop_fighting(victim, True)
    fight.death_cry(victim)
    api.pack_module("kbk/commands/wiz_world.py").arena_echo(
        "%s is killed by %s!" % (victim.name, _state().original_name(ch))
    )
    ids = instance.instances_by_room.get(ROOM_VNUM_ARENA)
    if ids and victim.in_room is not None:
        victim.in_room.get(victim)
        instance.rooms[ids[0]].put(victim)
    _held(victim).ghost_timer = 1
    for name in ARENA_STRIPPED:
        victim.affect_strip(name)
    victim.hit, victim.mana, victim.move = victim.max_hit, victim.max_mana, victim.max_move
    fight.update_pos(victim)
    victim.send("You have died and turned into an invincible ghost a few seconds.\n")
    handler_game.act("$n suddenly appears as a ghost.", victim, None, None, merc.TO_ROOM)
    template = instance.item_templates.get(OBJ_VNUM_ARENA_TROPHY)
    if template is not None:
        trophy = object_creator.create_item(template, 0)
        trophy.short_descr = trophy.short_descr % _state().original_name(victim)
        trophy.description = trophy.description % _state().original_name(victim)
        ch.put(trophy)
        handler_game.act("You receive $p.", ch, trophy, None, merc.TO_CHAR)
        handler_game.act("$n receives $p.", ch, trophy, None, merc.TO_ROOM)
    return True


def ghost_tick(ch: Living) -> None:
    """KBK update.c char_update 825-832: a short ghost takes shape again."""
    held = _held(ch)
    if held.ghost_timer <= 0:
        return
    if held.ghost_timer == 5:
        ch.send("You start to regain your material form.\n")
    held.ghost_timer -= 1
    if held.ghost_timer == 0:
        ch.send("Your body regains it's material form.\n")


# --- the log of player kills ---------------------------------------------------------------------------


@contextlib.contextmanager
def _pk_db() -> Generator[sqlite3.Connection]:
    with contextlib.closing(sqlite3.connect(os.path.join(settings.SYSTEM_DIR, PK_LOG))) as db:
        db.execute("CREATE TABLE IF NOT EXISTS pklogs (dead TEXT, killer TEXT, room TEXT, time TEXT)")
        yield db


def temp_death_log(killer: Living, dead: Living) -> None:
    """KBK act_comm.c temp_death_log 2617-2675: a death by a mob counts for
    the dead player; a player's kill of a player who is no newbie goes into
    the log of player kills (KBK's sqlite table pklogs, which ``pktrack``
    searches) and counts for both, the kill by the dead one's alignment."""
    if killer.is_immortal():
        return
    if killer.is_npc() and dead.is_pc:
        _held(dead).killed[1] += 1  # MOB_KILLED
    master = cast("Living | None", _state().by_id(killer.master))
    if killer.is_npc() and master is not None:
        killer = master
    if killer.is_npc() or dead.is_npc() or _state().is_newbie(dead) or killer.in_room is None or dead is killer:
        return
    state = _state()
    with _pk_db() as db:
        db.execute(
            "INSERT INTO pklogs VALUES (?, ?, ?, ?)",
            (
                state.original_name(dead),
                state.original_name(killer),
                killer.in_room.name,
                time.ctime(merc.current_time),
            ),
        )
        db.commit()
    kills, killed = _held(killer).kills, _held(dead).killed
    kills[0] += 1  # PK_KILLS
    killed[0] += 1  # PK_KILLED
    kills[1 if dead.alignment > 0 else 2 if dead.alignment == 0 else 3] += 1  # PK_GOOD, PK_NEUTRAL, PK_EVIL
    handler_game.wiznet(
        "Recording PK Death [killer: %s victim: %s]" % (state.original_name(killer), state.original_name(dead)),
        None,
        None,
        WizFlag.DEATHS,
        0,
        0,
    )


PK_FIELDS = {
    "wins": "killer LIKE ?",
    "losses": "dead LIKE ?",
    "all": "killer LIKE ? OR dead LIKE ?",
    "date": "time LIKE ?",
    "location": "room LIKE ?",
}


def pk_rows(option: str, value: str) -> list[tuple[str, str, str, str]]:
    """KBK sqlite.c do_pktrack 470-480: the logged kills whose field is like
    ``value`` (SQL's LIKE: % is any text): dead, killer, room, time."""
    where = PK_FIELDS[option]
    with _pk_db() as db:
        rows = db.execute("SELECT * FROM pklogs WHERE " + where, (value,) * where.count("?")).fetchall()
    return cast("list[tuple[str, str, str, str]]", rows)


# --- the unholy bless -----------------------------------------------------------------------------------


def check_unholy_new(ch: Living, victim: Living, obj: Items | None) -> bool:
    """KBK fight.c check_unholy_new 9453-9532: a weapon of unholy bless
    steals the soul of a player that ``ch`` kills, who is not guarded: it
    grows by 1 hitroll and damroll and 50 health and mana, and is ``ch``'s.
    The second weapon (carried here, state.second_weapon) changes too."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    if obj is None or not any(paf.type == "unholy bless" for paf in obj.affected):
        return False
    if victim.is_npc() or victim.is_affected("unholy guard"):
        return False
    worn = obj.equipped_to
    if worn:
        ch.unequip(obj, silent=True)
    more = {merc.APPLY_HIT: 50, merc.APPLY_MANA: 50, merc.APPLY_HITROLL: 1, merc.APPLY_DAMROLL: 1}
    for paf in obj.affected[:]:
        if paf.type == "unholy bless" and paf.location in more:
            more[paf.location] += paf.modifier
            obj.affect_remove(paf)
    owner = _state().original_name(ch)
    for location in (merc.APPLY_HIT, merc.APPLY_MANA, merc.APPLY_HITROLL, merc.APPLY_DAMROLL):
        obj.affect_add(
            handler.init_affect(
                "unholy bless",
                ch.level,
                -1,
                location=location,
                modifier=more[location],
                where=merc.TO_OBJECT,
                owner=owner,
            )
        )
    if worn:
        ch.equip(obj, True, False, False, worn)
    handler_game.act(
        "$p writhes in your grip and you feel a new energy enter your body as you steal $N's soul.",
        ch,
        obj,
        victim,
        merc.TO_CHAR,
    )
    handler_game.act(
        "$p seems to twist and writhe in $n's grip as a chill runs down your spine.", ch, obj, None, merc.TO_ROOM
    )
    return True


def unholy_guard(victim: Living) -> None:
    """KBK fight.c raw_kill_new 4237-4254: one whose soul was stolen is safe
    from the next theft for 18 ticks, past its death."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    if victim.is_affected("unholy guard"):
        return
    guard = handler.init_affect(
        "unholy guard", victim.level, 18, aftype=_state().AFT_SPELL, msg="protects your soul from unholy bless"
    )
    _state().affect(guard).dispel_at_death = False
    victim.affect_add(guard)


# --- the lich's elixir ----------------------------------------------------------------------------------


def lich_elixir(ch: Living) -> None:
    """KBK fight.c violence_update 134-221: each round the elixir of the
    lich quest works on one who drank it (areas/skills2/progs2.py). The
    right one (level 59) makes a lich of it; the wrong one (60) kills it for
    good: KBK's age_death (8577-8614), here the pack's permanent ghost, as
    old age makes one (aging.py). As KBK's C, the modifier goes down on the
    affect itself, so it gives back less damage when it ends."""
    elixir = next((paf for paf in ch.affected if paf.type == "lich elixir affect"), None)
    if elixir is None or elixir.level not in (59, 60):
        return
    lines = {
        8: "You feel the elixir eating at your internal organs.",
        6: "Thin stripes of blackened energy play around you.",
        4: "Your limbs, muscles, and bones seem to grow, the pain of transformation crippling you.",
    }
    if elixir.modifier in lines:
        handler_game.act(lines[elixir.modifier], ch, None, None, merc.TO_CHAR)
        elixir.modifier -= 1
    elif elixir.modifier != 2:
        elixir.modifier -= 1
    elif elixir.level == 59:
        handler_game.act(
            "Chunks of skin fall from your body, and suddenly the pain is gone.", ch, None, None, merc.TO_CHAR
        )
        ch.affect_strip("lich elixir affect")
        _becomes_lich(cast("Pc", ch))
    else:
        handler_game.act(
            "Just as quickly, your body falls to the ground, the power leaving you.", ch, None, None, merc.TO_CHAR
        )
        ch.affect_strip("lich elixir affect")
        if not ch.is_immortal() and not _held(ch).ghost:
            played = cast("Pc", ch).played + int(merc.current_time - cast("Pc", ch).logon)
            _held(ch).die_for_good("OLD-AGE", played)
            fight.raw_kill(ch)


def _becomes_lich(ch: Pc) -> None:
    """KBK fight.c violence_update 161-185."""
    for name in LICH_SKILLS:
        ch.learned[name] = 1
    ch.race = "lich"
    lich = const.pc_race_table.get("lich")
    for stat in (merc.STAT_STR, merc.STAT_INT, merc.STAT_WIS, merc.STAT_DEX, merc.STAT_CON):
        if lich is not None:
            ch.perm_stat[stat] = lich.max_stats[stat]
        ch.mod_stat[stat] = 0
    ch.send(
        "The power of the undead courses through your veins as your soul becomes one with the Prime Negative Plane.\n"
    )
    _held(ch).ghost_timer += 10


# --- what is strapped on, and the duel room -------------------------------------------------------

OBJ_VNUM_STRAPPED_EXPLOSIVES, OBJ_VNUM_STRAPPED_VEST = 5750, 5751  # KBK fight.c do_strap 8538, 8567
ROOM_FORCE_DUEL = 4510  # KBK merc.h 1767
MOB_VNUM_ZOMBIE = 2901  # KBK merc.h 837


def do_strap(victim: Living, strap: Items) -> None:
    """KBK fight.c do_strap 8533-8574: at a death, a strapped bag of
    explosives (5750) blows up and kills every player in the room up to a
    hero, by the dead one's hand; it and a strapped vest (5751) are gone.
    KBK walks the room as it changes; here those who were there, still
    there."""
    room = victim.in_room
    if strap.vnum == OBJ_VNUM_STRAPPED_EXPLOSIVES and room is not None:
        handler_game.act("$n's $p explodes in a blinding flash of light!", victim, strap, None, merc.TO_ROOM)
        handler_game.act("Your $p explodes in a blinding flash of light!", victim, strap, None, merc.TO_CHAR)
        kfight = api.pack_module("kbk/lib/fight.py")
        for number in list(room.people):
            vch = instance.characters.get(number)
            if vch is None or vch is victim or vch.in_room is not room or vch.is_npc() or vch.level > merc.LEVEL_HERO:
                continue
            handler_game.act("$n detonates in an eruption of blood and fluids!", vch, strap, None, merc.TO_ROOM)
            handler_game.act("You detonate in an eruption of blood and fluids!", vch, strap, None, merc.TO_CHAR)
            handler_game.act("$n is DEAD!!", vch, None, None, merc.TO_ROOM)
            vch.send("You have been KILLED!!\n\n")
            kfight.raw_kill(victim, vch)
    if strap.vnum in (OBJ_VNUM_STRAPPED_EXPLOSIVES, OBJ_VNUM_STRAPPED_VEST):
        victim.get(strap)
        strap.extract()


def duel_won(ch: Living, victim: Living) -> None:
    """KBK fight.c raw_kill_new 4318-4355: a player who kills in the duel
    room (honorable combat) goes back to where it was called from; the dead
    one is safe from another call for 50 ticks; the corpse and the zombies
    go along. KBK's bugs, copied: its walks of the duel room's things and
    people go on into the other room's lists once one has moved, so only the
    first thing of the duel room goes, and the first charmed zombie (KBK
    could walk the other room's zombies for ever; here it does not). With no
    room to go back to, KBK's char_to_room sends one to room 1, and nothing
    goes along."""
    handler = api.pack_module("kbk/lib/sys_handler.py")
    if ch.is_npc() or ch.in_room is None or ch.in_room.vnum != ROOM_FORCE_DUEL:
        return
    state = _state()
    victim.affect_add(
        handler.init_affect("honorable combat", ch.level, 50, aftype=state.AFT_POWER, msg="safe from honorable combat")
    )
    arena = ch.in_room
    old = instance.instances_by_room.get(state.char(ch).old_room) or instance.instances_by_room.get(1)
    if not old:
        return
    old_room = instance.rooms[old[0]]
    arena.get(ch)
    old_room.put(ch)
    handler_game.act(
        "$n arrives in a blaze of white light, having triumphed honorably over $N!\n", ch, None, victim, merc.TO_ROOM
    )
    if old_room.vnum != state.char(ch).old_room:
        return
    if arena.items:
        first = instance.items[arena.items[0]]
        arena.get(first)
        old_room.put(first)
    for number in list(arena.people):
        zombie = instance.characters.get(number)
        if (
            zombie is not None
            and zombie.is_npc()
            and zombie.affected_by & AffectFlag.CHARM
            and state.mob_vnum(zombie) == MOB_VNUM_ZOMBIE
        ):
            arena.get(zombie)
            old_room.put(zombie)
            break
