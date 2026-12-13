"""KBK's death (fight.c raw_kill_new 3964-4360), on the engine's death: the
engine makes the corpse (fight.raw_kill) and these answer its decisions and
events around it. The pack's ghosts (hooks/ghosts.py) take the loss of
constitution; experience is hooks/experience.py's.

The rest of raw_kill_new is in hooks/sys_fight.py and lib/sys_fight.py (the
arena, the unholy bless, the short ghost) and hooks/cabals_bounty.py (the
bounties), what is strapped on the dead (hooks/sys_fight.py) and the duel
room (lib/sys_fight.py duel_won)."""

from __future__ import annotations

from typing import TYPE_CHECKING, cast

from rom24 import api, fight, game_utils, handler_game, instance, merc
from rom24.flags import AffectFlag

if TYPE_CHECKING:
    from rom24.handler_game import AFFECT_DATA
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.living import Living

MOB_VNUM_PRACTICE_DUMMY = 3059  # KBK fight.c 3994
MOB_VNUM_DECOY = 2916  # KBK merc.h 851
DARKSHOUT_NECRUVIAN = 6  # KBK merc.h 1980
QUEST_CREDITS_PER_PK = 5  # KBK merc.h 206
HOMETOWN_RECALL = (0, 3054, 9609, 768, 20463, 1213)  # KBK tables.c hometown_table


@api.hook(api.hooks.death_stopped)
def not_dead(victim: Living, killer: Living) -> bool | None:
    """KBK fight.c raw_kill_new 3994-4024: the practice dummy rises from its
    ashes; an immortal does too, after its death cry; a decoy vanishes in
    smoke and leaves no corpse."""
    state = api.pack_module("kbk/lib/state.py")
    vnum = state.mob_vnum(victim)
    if vnum == MOB_VNUM_PRACTICE_DUMMY:
        handler_game.act("$n's skull glows brightly and $n rises from $s ashes!", victim, None, None, merc.TO_ROOM)
        return True
    if vnum == MOB_VNUM_DECOY:
        fight.death_cry(victim)
        handler_game.act("$n vanishes in a poof of smoke!", victim, None, None, merc.TO_ROOM)
        _gone_with(victim)
        cast("Npc", victim).extract(True)
        return True
    if victim.is_pc and victim.is_immortal():
        fight.death_cry(victim)
        words = cast("str", state.char(victim).imm_death)
        if words:
            # KBK passes no text for $t here (and C would crash): its own words are meant.
            handler_game.act("$t.", victim, words, None, merc.TO_ROOM)
            handler_game.act("$t.", victim, words, None, merc.TO_CHAR)
        else:
            handler_game.act("$n's skull glows brightly and $n rises from $s ashes!", victim, None, None, merc.TO_ROOM)
            victim.send("Your skull glows brightly and you rise from your ashes!\n")
        return True
    return None


@api.hook(api.hooks.dying)
def siphon(victim: Living, killer: Living) -> None:
    """KBK fight.c raw_kill_new 3979-3992, before anything may stop the
    death: a bond with the lich Necruvian (darkshout) heals the killer of a
    good one, and the dying throws its cloak aside (do_cloak "auto")."""
    lib = api.pack_module("kbk/lib/fight.py")
    state = api.pack_module("kbk/lib/state.py")
    if lib.affect_modifier(killer, "darkshout", -1) == DARKSHOUT_NECRUVIAN and state.is_good(victim):
        killer.send(
            "You invoke your bond with The Lich Necruvian and siphon life from the lifeless body of %s.\n" % victim.name
        )
        killer.hit = min(killer.hit + game_utils.number_fuzzy(victim.level), killer.max_hit)
    if victim.is_affected("cloak"):
        state.do_cloak(victim, "auto")


@api.hook(api.hooks.character_died)
def followers_go(victim: Living, killer: Living) -> None:
    """KBK fight.c raw_kill_new 4176-4181: the dead one's charmed followers
    go with it."""
    _gone_with(victim)


def _gone_with(victim: Living) -> None:
    """KBK fight.c raw_kill_new 4176-4181: every mob that follows the dead
    one leaves the game."""
    for gch in list(instance.characters.values()):
        if gch.is_npc() and gch.master == victim.instance_id and gch is not victim:
            gch.extract(True)


@api.hook(api.hooks.kept_at_death)
def kept(victim: Living, paf: AFFECT_DATA) -> bool | None:
    """KBK fight.c raw_kill_new 4192-4219: an affect that is not dispelled at
    death stays."""
    return True if not api.pack_module("kbk/lib/state.py").affect(paf).dispel_at_death else None


@api.hook(api.hooks.character_dead)
def back_at_recall(victim: Living, killer: Living) -> None:
    """KBK fight.c raw_kill_new 4219-4358: a dead player has half its
    health, mana and moves, is fed, is no criminal, rises as a ghostly spirit
    at its hometown's recall, and looks. A player's kill of a player, not
    within the last 30 hours, gives the killer quest credits. The winner of
    a duel goes home (lib/sys_fight.py duel_won)."""
    if victim.is_npc():
        return
    state = api.pack_module("kbk/lib/state.py")
    pc = cast("Pc", victim)
    held = state.char(pc)
    killer = cast("Living", api.pack_module("kbk/lib/sys_fight.py").killer_of(killer))  # a charmie's master, a phantom's owner
    pc.hit = c_div(pc.perm_hit, 2)
    pc.mana = c_div(pc.perm_mana, 2)
    pc.move = c_div(pc.perm_move, 2)
    pc.condition[merc.COND_HUNGER] = 48
    pc.condition[merc.COND_THIRST] = 48
    pc.condition[merc.COND_DRUNK] = 0
    pc.condition[merc.COND_FULL] = 0
    held.dehydrated = 0
    held.starving = 0
    pc.act &= ~state.flag(api.PlrFlag, "criminal")
    pc.send("You have died and turned into an invincible ghost for a few minutes.\n")
    town = held.hometown
    vnum = HOMETOWN_RECALL[town] if 0 < town < len(HOMETOWN_RECALL) else merc.ROOM_VNUM_TEMPLE
    ids = instance.instances_by_room.get(vnum)
    if ids and pc.in_room is not None:
        pc.in_room.get(pc)
        instance.rooms[ids[0]].put(pc)
    spirit = handler_game.AFFECT_DATA(
        where=merc.TO_AFFECTS, type="infravision", duration=20, location=0, modifier=0, level=pc.level,
        bitvector=AffectFlag.INFRARED | AffectFlag.PASS_DOOR | AffectFlag.FLYING,
    )
    state.affect(spirit).aftype = state.AFT_SKILL
    state.affect(spirit).name = "ghost"
    state.affect(spirit).affect_list_msg = "turned into a ghostly spirit"
    pc.affect_add(spirit)
    if not pc.is_affected("quest guard") and killer.is_pc:
        handler_game.act(
            "As $N collapses, you find yourself holding %d quest credits!" % QUEST_CREDITS_PER_PK, killer, None, pc, merc.TO_CHAR
        )
        mine = state.char(killer)
        mine.quest_credits = max(0, mine.quest_credits + QUEST_CREDITS_PER_PK)
        guard = handler_game.AFFECT_DATA(where=merc.TO_AFFECTS, type="quest guard", duration=30, location=0, modifier=0, level=pc.level)
        state.affect(guard).aftype = state.AFT_SKILL
        state.affect(guard).name = "quest guard"
        state.affect(guard).affect_list_msg = "cannot be harvested for quest credits"
        state.affect(guard).dispel_at_death = False
        pc.affect_add(guard)
    held.last_fight_name = ""
    api.pack_module("kbk/lib/sys_fight.py").duel_won(killer, pc)
    held.last_fight_time = 0
    pc.do_look("auto")


def c_div(a: int, b: int) -> int:
    return game_utils.c_div(a, b)
