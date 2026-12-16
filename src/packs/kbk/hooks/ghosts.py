"""Permanent ghosts (docs/superpowers/specs/2026-12-12-kbk-ghosts-design.md).

A character that runs out of constitution (here) or of years (aging.py) dies
once more, and a ghost rises from the corpse. It explores, hunts mobs and
talks. It has no part in what the living do to one another. After 1000 hours of
play, or when its player chooses, it goes to the light. What a ghost's things
are is in limits.py.
"""

from __future__ import annotations

import os
import time
from typing import TYPE_CHECKING, Any, Literal, cast

from rom24 import (
    api,
    const,
    fight,
    game_utils,
    handler_ch,
    handler_game,
    handler_pc,
    hooks,
    instance,
    merc,
    object_creator,
    settings,
    state_checks,
)

if TYPE_CHECKING:
    from rom24.handler_item import Items
    from rom24.handler_npc import Npc
    from rom24.handler_pc import Pc
    from rom24.handler_room import Room
    from rom24.living import Living

HOURS = 1000  # of play as a ghost
WARNINGS = (1, 10, 100)  # hours left
NAME_IS_KEPT = 15  # hours played in all, from which the name is never free again (KBK act_comm.c do_delete)
IS_LOGGED = 5  # and from which the death is written down (perm_death_log)


def _held(ch: Living) -> Any:  # noqa: ANN401 KBK's section of a player (sections.py)
    return cast("Pc", ch).packs["kbk"]


def _played(ch: Living) -> int:
    """Seconds played, in all."""
    player = cast("Pc", ch)
    return player.played + int(merc.current_time - player.logon)


def _hours_left(ch: Living) -> int:
    return HOURS - (_played(ch) - cast("int", _held(ch).ghost_since)) // 3600


# --- how one becomes a ghost ---------------------------------------------------------


@api.hook(api.hooks.character_died)
def con_death(victim: Living, killer: Living) -> None:
    """KBK raw_kill_new 4283-4296: each fourth death, and each by a lich,
    takes a point of constitution. Under 3, KBK deletes the character."""
    if victim.is_npc() or state_checks.IS_IMMORTAL(victim):
        return
    held = _held(victim)
    # fight.c 4043: a charmed mob kills for its master, if the master is there
    slayer = handler_ch.answers_for(killer)
    by_lich = (slayer if slayer.in_room is killer.in_room else killer).race.name == "lich"
    held.death_count = 4 if by_lich else held.death_count + 1
    if held.death_count >= 4:
        held.death_count = 0
        victim.perm_stat[merc.STAT_CON] -= 1
        victim.send("With this death you feel your vitality draining away from you.\n")
    if victim.perm_stat[merc.STAT_CON] < 3:
        victim.send("You gasp your final breaths. Your vitality has faded.\n")
        held.die_for_good("CON-DIE", _played(victim))
    elif victim.perm_stat[merc.STAT_CON] < 5:
        victim.send("The banshee wails as you feel closer to a permanent death.\n")


@api.hook(api.hooks.corpse_made)
def rise(dead: Living, corpse: Items) -> None:
    """The last corpse of one who is a ghost now. Anyone living may loot it."""
    state = api.pack_module("kbk/lib/state.py")
    if not state.is_permanent_ghost(dead):
        return
    corpse.owner = ""
    if dead.gold or dead.silver:  # stock lets one who is in no clan keep them
        corpse.put(object_creator.create_money(dead.gold, dead.silver))
        dead.gold = dead.silver = 0
    _leave_the_group(dead)
    dead.send("You have died and become a permanent ghost. Type 'go to the light' when you are ready to leave.\n")
    handler_game.act("The ghost of $n rises from $s body.", dead, None, None, merc.TO_ROOM)
    handler_game.wiznet("$N is a permanent ghost now.", dead, None, 0, 0, 0)


def _leave_the_group(ch: Living) -> None:
    handler_ch.nuke_pets(ch)
    api.pack_module("kbk/lib/sys_world.py").die_follower(ch)


@api.hook(api.hooks.logged_in)
def tell_the_hours(ch: Pc) -> None:
    state = api.pack_module("kbk/lib/state.py")
    if state.is_permanent_ghost(ch):
        ch.send("You are a ghost. The light will take you in %d hours.\n" % max(0, _hours_left(ch)))


@api.hook(api.hooks.marks)
def mark(ch: Living) -> str:
    """KBK act_info.c 362: "(Ghost)" for a short ghost (char_data ghost);
    this pack's permanent ghost shows it too."""
    state = api.pack_module("kbk/lib/state.py")
    return "(Ghost) " if state.is_ghost(ch) else ""


# --- what the living and the ghosts may not do to each other ----------------------


@api.hook(api.hooks.refusal)
def refusal(ch: Living, deed: hooks.Deed, target: Living | Items | Room | None) -> str | None:
    """Among characters, and of rooms. An immortal may do anything."""
    return _refused(ch, deed, target)


def attack_refusal(ch: Living, victim: Living) -> str | None:
    """Why ``ch`` may not attack ``victim``, as refusal's. KBK's is_safe and
    is_safe_spell ask it first (lib/sys_fight.py), as KBK's C does."""
    return _refused(ch, "attack", victim)


def _refused(ch: Living, deed: str, target: Living | Items | Room | None) -> str | None:
    state = api.pack_module("kbk/lib/state.py")
    one = handler_ch.answers_for(ch)
    if deed == "steal":
        return "The coins of the dead stick to their fingers." if state.is_permanent_ghost(cast("Living", target)) else None
    if one.is_npc() or state_checks.IS_IMMORTAL(one):
        return None
    ghost = state.is_permanent_ghost(one)
    if deed == "enter":
        return "The dead have no part in cabals." if ghost and cast("Room", target).packs["kbk"].cabal else None
    if deed == "drop coins":
        return "Your coins are as pale as you are. They stick to your fingers." if ghost else None
    if deed not in ("attack", "cast", "rescue", "follow", "group", "give", "give coins"):
        return None  # limits.py
    victim = cast("Living", target)
    other = handler_ch.answers_for(victim)
    if other is one:
        return None
    if other.is_npc():
        return _of_a_mob(ch, deed, other) if ghost else None
    if state_checks.IS_IMMORTAL(other):
        return None
    if ghost and state.is_permanent_ghost(other):
        return "The dead have nothing left to fight for." if deed == "attack" else None
    if ghost:
        return "You have no part in the affairs of the living."
    return "Your hand passes through the ghost." if state.is_permanent_ghost(other) else None


def _of_a_mob(ch: Living, deed: str, mob: Living) -> str | None:
    """What a ghost, or its charmed mob ``ch``, may not do to a mob."""
    state = api.pack_module("kbk/lib/state.py")
    if deed == "give coins":
        return None if mob.act & api.ActFlag.CHANGER else "Nobody living takes the coins of the dead."
    if deed not in ("attack", "cast"):
        return None
    if cast("Npc", mob).packs["kbk"].cabal:
        return "The dead have no part in cabals."
    if ch.fighting is mob:
        return None  # whose_fight settles it
    return "That is a fight of the living." if any(not state.is_permanent_ghost(one) for _foe, one in _foes_of(mob)) else None


def _foes_of(mob: Living) -> list[tuple[Living, Living]]:
    """Each who fights the mob for a player, and that player."""
    here = [instance.characters[number] for number in cast("Room", mob.in_room).people] if mob.in_room else []
    foes = [(foe, handler_ch.answers_for(foe)) for foe in here if foe.fighting is mob]
    return [(foe, one) for foe, one in foes if not one.is_npc()]


@api.hook(api.hooks.pulse)
def whose_fight(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """When the living join a ghost's fight it is theirs, and the ghost is out
    of it: it neither shields them nor keeps a mob from them."""
    state = api.pack_module("kbk/lib/state.py")
    if kind != "violence":
        return
    for mob in list(instance.npcs.values()):
        if mob.fighting is None or not (foes := _foes_of(mob)):
            continue
        ghosts = [foe for foe, one in foes if state.is_permanent_ghost(one)]
        mob.packs["kbk"].ghosts = len(ghosts) == len(foes)
        for foe in ghosts if len(ghosts) < len(foes) else ():
            fight.stop_fighting(foe, False)
            foe.send("The living have joined this fight, and it slips out of your hands.\n")
            if mob.fighting is foe:
                mob.fighting = next(other for other, one in foes if not state.is_permanent_ghost(one))


# --- a ghost's death --------------------------------------------------------------------


@api.hook(api.hooks.death_stopped)
def ghost_death(victim: Living, killer: Living) -> Literal[True] | None:
    """It cannot die. All it has crumbles, and it wakes at recall."""
    state = api.pack_module("kbk/lib/state.py")
    if not state.is_permanent_ghost(victim):
        return None
    handler_game.act("$n fades like mist in the wind.", victim, None, None, merc.TO_ROOM)
    fight.stop_fighting(victim, True)
    _crumble(victim)
    for af in victim.affected[:]:
        victim.affect_remove(af)
    victim.affected_by = api.AffectFlag(victim.race.aff)
    victim.position = merc.POS_RESTING
    victim.hit = victim.mana = victim.move = 1
    cast("Room", victim.in_room).get(victim)  # Room: it died somewhere
    instance.rooms[instance.instances_by_room[merc.ROOM_VNUM_TEMPLE][0]].put(victim)
    victim.send("You scatter like mist in the wind. All that you had crumbles to dust, and slowly you take shape again.\n")
    handler_game.act("A ghost slowly takes shape.", victim, None, None, merc.TO_ROOM)
    victim.do_look("auto")
    return True


def _crumble(ch: Living) -> None:
    for number in ch.inventory[:]:
        instance.items[number].extract()
    ch.gold = ch.silver = 0


# --- the light ---------------------------------------------------------------------------


@api.command("go", pos=merc.POS_STANDING, override=True, before="gossip")
def do_go(ctx: api.CommandCtx) -> None:
    """`go to the light`, for a ghost. Any other `go` is stock's: `enter`."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    words = ctx.arg.lower().split()
    if words[:3] != ["to", "the", "light"]:
        ch.do_enter(ctx.arg)
    elif not state.is_permanent_ghost(ch):
        ch.send("You see no light.\n")
    elif words[3:] == ["now"]:
        into_the_light(ch)
    else:
        ch.send(
            "A light waits for you. If you go, this life is over, and there is no way back.\n"
            "It will take you in %d hours, if you do not go before. To go, type 'go to the light now'.\n" % _hours_left(ch)
        )


def into_the_light(ch: Living) -> None:
    """The end, as a death by constitution is in KBK (fight.c 4297-4310)."""
    name, hours = ch.name, _played(ch) // 3600
    ch.send("You walk into the light, and it is warm.\n")
    handler_game.act("$n walks into a light that nobody else can see.", ch, None, None, merc.TO_ROOM)
    handler_game.wiznet("$N has gone to the light.", ch, None, 0, 0, 0)
    _write_down(ch, hours, cast("str", _held(ch).ghost))
    _crumble(ch)
    fight.stop_fighting(ch, True)
    ch.position = merc.POS_STANDING  # quit asks for one who is not fighting or dying
    ch.do_quit("")
    handler_pc.retire_pfile(name, dead=hours >= NAME_IS_KEPT)


def _write_down(ch: Living, hours: int, kind: str) -> None:
    """KBK act_comm.c perm_death_log 2580-2615: one who played 5 hours or
    more is written down when it dies for good or deletes itself. ``kind``
    is KBK's (DELETED, CON-DIE, OLD-AGE) or this pack's (BY-WORD). The kills
    are those KBK's temp_death_log counts (Player.kills, killed)."""
    if hours < IS_LOGGED:
        return
    held = _held(ch)
    empire = cast("int", held.empire)
    row = (
        kind,
        "[%2d %5s %s]" % (ch.level, const.pc_race_table[ch.race.name].who_name, cast("const.Guild", ch.guild).who_name),
        "%s%s%s%s%s" % (
            CABAL_WHO.get(cast("str", held.cabal), ""),
            EMPIRE_WHO[empire + 1] if -1 <= empire < len(EMPIRE_WHO) - 1 else "",
            api.pack_module("kbk/lib/state.py").original_name(ch),
            cast("Pc", ch).title,
            held.extitle,
        ),
        *(str(number) for number in (*held.kills, *held.killed)),
        str(hours),
        time.ctime(merc.current_time),
    )
    with open(os.path.join(settings.SYSTEM_DIR, "permanent_deaths.txt"), "a", encoding="utf-8") as fp:
        fp.write("||".join(row) + "\n")


# KBK tables.c cabal_table and empire_table: the who entries.
CABAL_WHO = {
    "ancient": "[ANCIENT] ", "knight": "[KNIGHT] ", "arcana": "[ARCANA] ", "rager": "[RAGER] ", "outlaw": "[OUTLAW] ",
    "empire": "[EMPIRE] ", "bounty": "[BOUNTY] ", "sylvan": "[SYLVAN] ", "enforcer": "[ENFORCER] ",
}
EMPIRE_WHO = ("[ANATHEMA] ", "", "", "[BLOODOATH] ", "[CITIZEN] ", "[LEADER] ", "[EMPEROR] ", "")


@api.command("delete", pos=merc.POS_STANDING, log=merc.LOG_ALWAYS, override=True)
def do_delete(ctx: api.CommandCtx) -> None:
    """KBK act_comm.c do_delete 45-99. A ghost has only the light. After
    15 hours of play the name is never free again, and the player is told
    so; the first `delete` costs 3 rounds; one who played 5 hours is
    written down (perm_death_log)."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    if ch.is_npc():
        return
    if state.is_permanent_ghost(ch):
        ch.send("You are dead already. Type 'go to the light'.\n")
        return
    player = cast("Pc", ch)
    hours = _played(ch) // 3600
    if player.confirm_delete:
        if ctx.arg:
            ch.send("Delete status removed.\n")
            player.confirm_delete = False
            return
        _write_down(ch, hours, "DELETED")
        name = api.pack_module("kbk/lib/state.py").original_name(ch)
        handler_game.wiznet("$N turns $Mself into line noise.", ch, None, 0, 0, 0)
        for af in ch.affected[:]:
            ch.affect_remove(af)
        fight.stop_fighting(ch, True)
        ch.position = merc.POS_STANDING  # KBK's do_quit_new(ch, "", TRUE) quits whatever the state
        ch.do_quit("")
        handler_pc.retire_pfile(name, dead=hours >= NAME_IS_KEPT)
        return
    if ctx.arg:
        ch.send("Just type delete. No argument.\n")
        return
    ch.send("Type delete again to confirm this command.\n")
    ch.send("WARNING: this command is irreversible.\n")
    ch.send("Typing delete with an argument will undo delete status.\n")
    player.confirm_delete = True
    if hours >= NAME_IS_KEPT:
        ch.send("ALERT: Deletion will render this name unusable.\n")
    handler_game.wiznet("$N is contemplating deletion.", ch, None, 0, 0, ch.trust)
    state_checks.WAIT_STATE(ch, merc.PULSE_VIOLENCE * 3)


@api.hook(api.hooks.name_denied)
def name_of_the_dead(name: str) -> Literal[True] | None:
    """KBK comm.c 1633-1640: a name whose file is among the dead is denied
    access. None, not False, for a free name: the first answer that is not
    None counts."""
    return True if os.path.isdir(os.path.join(settings.PLAYER_DIR, "dead", name.capitalize())) else None


@api.hook(api.hooks.pulse)
def the_light_comes(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    state = api.pack_module("kbk/lib/state.py")
    if kind != "tick":
        return
    for ch in list(instance.players.values()):
        if ch.in_room is None or not state.is_permanent_ghost(ch):
            continue
        held, left = _held(ch), _hours_left(ch)
        if left <= 0:
            ch.send("The light has come for you.\n")
            into_the_light(ch)
            continue
        warning = next((hours for hours in WARNINGS if left <= hours), 0)
        if warning and (not held.ghost_warned or warning < held.ghost_warned):
            held.ghost_warned = warning
            ch.send("The light grows brighter. It will take you in %d hour%s.\n" % (left, "" if left == 1 else "s"))


# --- an immortal's word ---------------------------------------------------------------


@api.command("ghost", pos=merc.POS_DEAD, level=merc.L6, log=merc.LOG_ALWAYS)
def do_ghost(ctx: api.CommandCtx) -> None:
    """ghost <name> yes|no. KBK act_wiz.c has one for the short ghosts."""
    state = api.pack_module("kbk/lib/state.py")
    ch = ctx.ch
    answer, name = game_utils.read_word(ctx.arg)
    answer = answer.strip().lower()
    victim = ch.get_char_world(name) if name else None
    if answer not in ("yes", "no"):
        ch.send("Syntax: ghost <name> <yes|no>\n")
    elif victim is None or victim.is_npc():
        ch.send("They aren't here.\n")
    elif victim is not ch and victim.trust >= ch.trust:
        ch.send("You failed.\n")
    elif state.is_permanent_ghost(victim) == (answer == "yes"):
        ch.send("They are one already.\n" if answer == "yes" else "They are no ghost.\n")
    elif answer == "yes":
        fight.stop_fighting(victim, True)
        _held(victim).die_for_good("BY-WORD", _played(victim))
        for number in victim.inventory:
            hooks.carried(victim, instance.items[number])  # limits.py: what a ghost has is ghostly
        _leave_the_group(victim)
        victim.send("You are a permanent ghost now.\n")
        ch.send("Ok.\n")
    else:
        _crumble(victim)
        _leave_the_group(victim)
        _held(victim).ghost = ""
        victim.perm_stat[merc.STAT_CON] = max(victim.perm_stat[merc.STAT_CON], 3)
        victim.send("Warmth comes back to your limbs. You live! All that the ghost had crumbles to dust.\n")
        ch.send("Ok.\n")
