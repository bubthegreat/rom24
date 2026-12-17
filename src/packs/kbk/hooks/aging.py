"""How long one lives: KBK update.c 1905-2030 and act_comm.c 2512-2541. KBK
has these numbers and lets nobody die of them; here one does, and becomes a
ghost (ghosts.py)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Literal, cast

from rom24 import api, fight, game_utils, hooks, instance, merc, state_checks

if TYPE_CHECKING:
    from rom24.handler_pc import Pc
    from rom24.living import Living

# A race's hours of play to a year, its age at the start, the age it reaches,
# and how many years each point of constitution adds.
LIVES: dict[str, tuple[float, int, int, int]] = {
    "human": (7, 18, 70, 1),
    **dict.fromkeys(("elf", "dark-elf"), (1.25, 70, 320, 20)),
    **dict.fromkeys(("dwarf", "duergar"), (1.25, 40, 270, 10)),
    **dict.fromkeys(("cloud", "fire", "storm"), (4.75, 75, 175, 6)),
    "draconian": (5.75, 20, 80, 2),
    "ethereal": (7, 20, 80, 1),
    "troll": (7, 18, 65, 1),
    "lich": (7, 18, 1000, 25),
}
OTHERS = (7, 18, 60, 3)
# The dice of the years that one lives less.
LESS = {
    "human": ((2, 6),),
    "dwarf": ((5, 6),),
    "gnome": ((6, 8), (10, 11)),
    **dict.fromkeys(("elf", "dark-elf", "svirfnebli"), ((6, 8), (6, 10))),
}
LESS_FOR_OTHERS = ((4, 5),)


def _held(ch: Living) -> Any:  # noqa: ANN401 KBK's section of a player (sections.py)
    return cast("Pc", ch).packs["kbk"]


@api.hook(api.hooks.age_of)
def age_of(ch: Living) -> int | None:
    """Answer age_of: a player's age in years, from hours played and the race's years per hour. None for a mob."""
    state = api.pack_module("kbk/lib/state.py")
    if ch.is_npc():
        return None
    per_year, start, _most, _con = LIVES.get(ch.race.name, OTHERS)
    return int(state.played(ch) // 3600 / per_year) + start


def last_year(ch: Living) -> int:
    """The age that one dies at (get_death_age)."""
    _per_year, _start, most, con = LIVES.get(ch.race.name, OTHERS)
    return most + con * ch.perm_stat[merc.STAT_CON] - cast("int", _held(ch).age_mod)


@api.hook(api.hooks.logged_in)
def logged_in(ch: Pc) -> None:
    """On login, roll the player's age modifier once if it has none. Warn those with two years or less left."""
    if not _held(ch).age_mod:
        _held(ch).age_mod = sum(game_utils.dice(*dice) for dice in LESS.get(ch.race.name, LESS_FOR_OTHERS))
    if not _held(ch).ghost and not state_checks.IS_IMMORTAL(ch) and last_year(ch) - hooks.age_of(ch) <= 2:
        ch.send("You feel very old. Your years are running out.\n")


@api.hook(api.hooks.pulse)
def years_pass(kind: Literal["area", "mobile", "violence", "tick"]) -> None:
    """On each tick, kill a living player whose age has reached the year they die at.
    Idle players in limbo, ghosts and immortals are skipped.
    """
    state = api.pack_module("kbk/lib/state.py")
    if kind != "tick":
        return
    for ch in list(instance.players.values()):
        if ch.in_room is None or not _held(ch).age_mod or _held(ch).ghost or state_checks.IS_IMMORTAL(ch):
            continue
        if ch.was_in_room is not None:
            continue  # it idles in limbo, where nobody could reach its corpse
        if hooks.age_of(ch) >= last_year(ch):
            ch.send("Your years are over. Your heart slows, and stops.\n")
            _held(ch).die_for_good("OLD-AGE", state.played(ch))
            fight.raw_kill(ch)
