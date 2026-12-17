"""KBK fight.c's rules of a fight and of a death, as the engine's answers.
The code is the pack's shared code, lib/sys_fight.py; this file only
answers the engine (rom24.hooks) and keeps the ``pktrack`` command.

- is_safe, is_safe_spell, assist (check_assist), check_killer,
  group_gain, make_corpse and death_cry_part: KBK's.
- fight_started: what KBK's set_fighting adds.
- death_stopped: the arena's death. character_died: the log of player
  kills and the unholy bless. character_dead: KBK's short ghost.
- pulse: the short ghost's ticks, the lich's elixir, and whom a mob and a
  player last fought (violence_update)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from rom24 import api, comm, fight, instance, merc

if TYPE_CHECKING:
    import types

    from rom24.living import Living


def _lib() -> types.ModuleType:
    return api.pack_module("kbk/lib/sys_fight.py")


@api.hook(api.hooks.is_safe)
def is_safe(ch: Living, victim: Living) -> bool:
    """KBK fight.c is_safe 2186-2339."""
    return bool(_lib().is_safe(ch, victim))


@api.hook(api.hooks.is_safe_spell)
def is_safe_spell(ch: Living, victim: Living, area: bool) -> bool:
    """KBK fight.c is_safe_spell 2341-2434."""
    return bool(_lib().is_safe_spell(ch, victim, area))


@api.hook(api.hooks.assist)
def assist(ch: Living, victim: Living) -> bool:
    """KBK fight.c check_assist 280-352."""
    _lib().check_assist(ch, victim)
    return True


@api.hook(api.hooks.check_killer)
def check_killer(ch: Living, victim: Living) -> bool:
    """KBK fight.c check_killer 2436-2463."""
    _lib().check_killer(ch, victim)
    return True


@api.hook(api.hooks.group_gain)
def group_gain(ch: Living, victim: Living) -> bool:
    """KBK fight.c group_gain 4367-4474."""
    _lib().group_gain(ch, victim)
    return True


@api.hook(api.hooks.make_corpse)
def make_corpse(ch: Living, killer: Living) -> bool:
    """KBK fight.c make_corpse 3651-3840."""
    _lib().make_corpse(ch, killer)
    return True


@api.hook(api.hooks.death_cry_part)
def death_cry_part(ch: Living, msg: str, vnum: int) -> tuple[str, int]:
    """KBK fight.c death_cry 3906-3910."""
    said, part = _lib().death_cry_part(ch, msg, vnum)
    return (str(said), int(part))


@api.hook(api.hooks.fight_started)
def fight_started(ch: Living, victim: Living) -> None:
    """KBK fight.c set_fighting 3574-3629."""
    _lib().set_fighting(ch, victim)


@api.hook(api.hooks.death_stopped)
def arena(victim: Living, killer: Living) -> Literal[True] | None:
    """KBK fight.c raw_kill_new 4051-4097: the arena's death. An immortal's
    death is skills_fight_death.py's, a permanent ghost's ghosts.py's."""
    if victim.is_npc() or victim.is_immortal() or api.pack_module("kbk/lib/state.py").char(victim).ghost:
        return None
    return True if _lib().arena_death(killer, victim) else None


@api.hook(api.hooks.character_died)
def logged_and_reaped(victim: Living, killer: Living) -> None:
    """KBK fight.c raw_kill_new 4099-4128: the log of a player's kill
    (temp_death_log), then the unholy bless of the killer's weapons, which
    guards the dead one's soul for a while; then what is strapped on the
    dead goes off or is lost (do_strap)."""
    lib = _lib()
    state = api.pack_module("kbk/lib/state.py")
    ch = lib.killer_of(killer)
    lib.temp_death_log(ch, victim)
    if not victim.is_npc():
        unholy = (
            lib.check_unholy_new(ch, victim, ch.get_eq("main_hand"))
            or lib.check_unholy_new(ch, victim, state.second_weapon(ch))
            or victim.is_affected("unholy guard")
        )
        if unholy:
            lib.unholy_guard(victim)
    strap = victim.get_eq("strapped")
    if strap is not None:
        lib.do_strap(victim, strap)


@api.hook(api.hooks.character_dead)
def short_ghost(victim: Living, killer: Living) -> None:
    """KBK fight.c raw_kill_new 4212: a dead player is an invincible ghost
    for 8 ticks (KBK's char_data ghost). Not one who is a permanent ghost
    now: ghosts.py has its rules."""
    held = api.pack_module("kbk/lib/state.py").char(victim)
    if victim.is_pc and not held.ghost:
        held.ghost_timer = _lib().SHORT_GHOST


@api.hook(api.hooks.pulse)
def each_pulse(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """KBK update.c char_update 825-832 at each tick: a short ghost takes
    shape. KBK fight.c violence_update 134-249 at each round: the lich's
    elixir works, and a mob and two players remember whom they fought. KBK
    does these for each one before its blows; here, after the round."""
    lib = _lib()
    if kind == "tick":
        for player in list(instance.players.values()):
            lib.ghost_tick(player)
    elif kind == "violence":
        for number in fight._char_list_ids():
            ch = instance.characters.get(number)
            if ch is None:
                continue
            if ch.is_pc:
                lib.lich_elixir(ch)
            if ch.instance_id in instance.characters:
                lib.last_fought(ch)


@api.command("pktrack", pos=merc.POS_DEAD, level=54)
def do_pktrack(ctx: api.CommandCtx) -> None:
    """KBK sqlite.c do_pktrack 452-518: the log of player kills
    (lib/sys_fight.py temp_death_log), by killer, dead, either, date or
    place. The value is SQL's LIKE: % is any text."""
    ch = ctx.ch
    if not ctx.arg:
        ch.send("Syntax: pktrack <wins/losses/all/date/location> <value>\n")
        return
    option = ctx.word().lower()
    lib = _lib()
    if option not in lib.PK_FIELDS:
        ch.send("Invalid option.\n")
        return
    rows = lib.pk_rows(option, ctx.arg)
    if not rows:
        ch.send("No results found.\n")
        return
    comm.page_to_char(
        "".join(
            "%3d) %s killed %s at %s on %s\n" % (n, killer, dead, room, when)
            for n, (dead, killer, room, when) in enumerate(rows, 1)
        ),
        ch,
    )
